#!/usr/bin/env python3
"""Phase 2 deep analytics: linked markets, volatility model, event study.

Inputs : data/macro/<id>.csv (scripts/fetch_macro_history.py), data/history_archive.json, config/events.csv,
         public/chart-data.json (macro_events).
Output : public/deep/phase2.json. Descriptive statistics of past data with sample sizes; no forecasts of price.
Every block degrades on its own: missing series or too little data leaves that block out, never the whole file.
"""
import bisect, csv, json, math, os, sys
from datetime import datetime, timezone

import numpy as np
from scipy import optimize, stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MACRO = os.path.join(ROOT, "data", "macro")
CFG = os.path.join(ROOT, "config", "macro_series.json")
EVENTS = os.path.join(ROOT, "config", "events.csv")
CHART = os.path.join(ROOT, "public", "chart-data.json")
OUT = os.path.join(ROOT, "public", "deep", "phase2.json")
VERSION = "1.0"
TD = 252


def r2(x, d=2):
    return None if x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))) else round(float(x), d)


# ---------------------------------------------------------------- loading

def load_series(path):
    """CSV -> dict date -> row of floats."""
    out = {}
    if not os.path.isfile(path):
        return out
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            try:
                out[r["date"]] = {k: float(r[k]) if r.get(k) not in (None, "") else None
                                  for k in ("open", "high", "low", "close", "volume")}
            except Exception:
                continue
    return out


def load_all():
    cfg = json.load(open(CFG, encoding="utf-8"))
    data = {}
    for s in cfg["series"]:
        rows = load_series(os.path.join(MACRO, s["id"] + ".csv"))
        if rows:
            data[s["id"]] = rows
    return cfg, data


# ---------------------------------------------------------------- alignment

def changes(rows, kind):
    """date -> daily change: log return in % ('ret'), difference in basis points ('diff')."""
    ds = sorted(rows)
    out = {}
    for a, b in zip(ds[:-1], ds[1:]):
        ca, cb = rows[a]["close"], rows[b]["close"]
        if not ca or not cb or ca <= 0 or cb <= 0:
            continue
        out[b] = 100 * math.log(cb / ca) if kind == "ret" else (cb - ca) * 100
    return out


def align_to_nifty(nifty_dates, x_changes, us_close):
    """Assign each change to a Nifty trading-day index.

    A US-close series belongs to the first Nifty day that opens AFTER its session ended (strictly later date);
    otherwise it belongs to the Nifty day with the same date, or the next trading day if there was none.
    Several changes landing on one Nifty day are summed (log returns add)."""
    arr = np.full(len(nifty_dates), np.nan)
    for d, v in x_changes.items():
        i = bisect.bisect_right(nifty_dates, d) if us_close else bisect.bisect_left(nifty_dates, d)
        if i >= len(nifty_dates):
            continue
        arr[i] = v if np.isnan(arr[i]) else arr[i] + v
    return arr


def lagged_corr(y, x, k):
    """corr(y[i], x[i+k]) on rows where both exist."""
    if k > 0:
        a, b = y[:-k], x[k:]
    elif k < 0:
        a, b = y[-k:], x[:k]
    else:
        a, b = y, x
    m = ~np.isnan(a) & ~np.isnan(b)
    n = int(m.sum())
    if n < 30:
        return None, n
    return float(np.corrcoef(a[m], b[m])[0, 1]), n


def corr_ci(r, n):
    if r is None or n < 10:
        return None
    z = np.arctanh(max(min(r, 0.999999), -0.999999)); se = 1 / math.sqrt(n - 3)
    return [r2(np.tanh(z - 1.96 * se), 2), r2(np.tanh(z + 1.96 * se), 2)]


def block_linked(cfg, data):
    if "nifty" not in data:
        return None
    ndates = sorted(data["nifty"])
    nret = np.full(len(ndates), np.nan)
    ch = changes(data["nifty"], "ret")
    for i, d in enumerate(ndates):
        if d in ch:
            nret[i] = ch[d]
    out = {"assets": [], "n_nifty_days": len(ndates), "last_date": ndates[-1]}
    aligned = {}
    for s in cfg["series"]:
        sid = s["id"]
        if sid in ("nifty", "vix") or sid not in data:
            continue
        us = bool(s.get("us_close"))
        x = align_to_nifty(ndates, changes(data[sid], s["kind"]), us)
        aligned[sid] = x
        k_main = 0
        r_all, n_all = lagged_corr(nret, x, 0)
        if r_all is None:
            continue
        lags = {}
        for k in (-1, 0, 1):
            r, n = lagged_corr(nret, x, k)
            lags[str(k)] = r2(r, 2)
        r1, n1 = lagged_corr(nret[-TD:], x[-TD:], 0)
        r3, n3 = lagged_corr(nret[-3 * TD:], x[-3 * TD:], 0)
        m = ~np.isnan(nret) & ~np.isnan(x)
        sl = stats.linregress(x[m], nret[m]) if m.sum() > 60 else None
        # rolling 60-day correlation, sampled every 5 sessions, last three years
        roll = []
        for i in range(len(ndates) - 3 * TD, len(ndates), 5):
            if i < 60:
                continue
            r, n = lagged_corr(nret[i - 60:i + 1], x[i - 60:i + 1], 0)
            if r is not None:
                roll.append([ndates[i], r2(r, 2)])
        out["assets"].append({
            "id": sid, "label": s["label"], "kind": s["kind"], "us_close": us,
            "corr_all": r2(r_all, 2), "corr_all_ci": corr_ci(r_all, n_all), "n_all": n_all,
            "corr_1y": r2(r1, 2), "corr_1y_ci": corr_ci(r1, n1), "n_1y": n1,
            "corr_3y": r2(r3, 2), "lags": lags,
            "beta": r2(sl.slope, 3) if sl else None, "beta_se": r2(sl.stderr, 3) if sl else None,
            "r_squared": r2(sl.rvalue ** 2, 3) if sl else None,
            "rolling_60d": roll,
            "corr_range_3y": [r2(min(v for _, v in roll), 2), r2(max(v for _, v in roll), 2)] if roll else None,
        })
    # one-year correlation matrix at lag 0
    ids = [a["id"] for a in out["assets"]]
    mat = []
    cols = {"nifty": nret, **{i: aligned[i] for i in ids}}
    names = list(cols)
    for a in names:
        row = []
        for b in names:
            r, _ = lagged_corr(cols[a][-TD:], cols[b][-TD:], 0) if a != b else (1.0, TD)
            row.append(r2(r, 2))
        mat.append(row)
    out["matrix_1y"] = {"labels": ["NIFTY 50"] + [a["label"] for a in out["assets"]], "values": mat}
    return out


# ---------------------------------------------------------------- volatility

def garch11(rets_pct):
    """Gaussian quasi-ML GARCH(1,1) on returns in %. Returns dict or None."""
    r = np.asarray(rets_pct, float)
    r = r - r.mean()
    n = len(r)
    if n < 500:
        return None
    v0 = r.var()

    def nll(p):
        w, a, b = p
        h = np.empty(n); h[0] = v0
        for t in range(1, n):
            h[t] = w + a * r[t - 1] ** 2 + b * h[t - 1]
        h = np.maximum(h, 1e-8)
        return 0.5 * np.sum(np.log(h) + r ** 2 / h)

    best = None
    for start in ((0.05 * v0, 0.08, 0.90), (0.02 * v0, 0.12, 0.85)):
        res = optimize.minimize(nll, start, method="SLSQP",
                                bounds=[(1e-8, None), (1e-4, 0.5), (0.3, 0.9995)],
                                constraints=[{"type": "ineq", "fun": lambda p: 0.9999 - p[1] - p[2]}])
        if best is None or res.fun < best.fun:
            best = res
    w, a, b = best.x
    h = np.empty(n); h[0] = v0
    for t in range(1, n):
        h[t] = w + a * r[t - 1] ** 2 + b * h[t - 1]
    h_next = w + a * r[-1] ** 2 + b * h[-1]
    pers = a + b
    lr_var = w / (1 - pers)

    def avg_vol(H):
        v = [lr_var + pers ** (k) * (h_next - lr_var) for k in range(H)]
        return math.sqrt(np.mean(v) * TD)

    return {"omega": r2(w, 5), "alpha": r2(a, 3), "beta": r2(b, 3), "persistence": r2(pers, 3),
            "half_life_days": r2(math.log(0.5) / math.log(pers), 0) if pers < 1 else None,
            "long_run_vol_ann_pct": r2(math.sqrt(lr_var * TD), 1),
            "current_vol_ann_pct": r2(math.sqrt(h[-1] * TD), 1),
            "next_day_vol_ann_pct": r2(math.sqrt(h_next * TD), 1),
            "term": [[H, r2(avg_vol(H), 1)] for H in (1, 5, 10, 21, 63)],
            "n": n, "converged": bool(best.success)}


def realised(rets_pct, n):
    return float(np.std(rets_pct[-n:], ddof=1) * math.sqrt(TD))


def block_vol(data):
    if "nifty" not in data:
        return None
    nd = sorted(data["nifty"])
    ch = changes(data["nifty"], "ret")
    dates = [d for d in nd if d in ch]
    rets = np.array([ch[d] for d in dates])
    out = {"as_of": nd[-1]}
    g = garch11(rets[-10 * TD:])
    if g:
        out["garch"] = g
    out["realised"] = {"d20": r2(realised(rets, 20), 1), "d60": r2(realised(rets, 60), 1), "d252": r2(realised(rets, 252), 1)}
    if "vix" in data:
        vx = {d: v["close"] for d, v in data["vix"].items() if v["close"]}
        series, spreads = [], []
        for i in range(21, len(dates)):
            d = dates[i]
            if d in vx:
                rv = float(np.std(rets[i - 20:i + 1], ddof=1) * math.sqrt(TD))
                spreads.append(vx[d] - rv)
                series.append([d, r2(vx[d], 2), r2(rv, 2)])
        if len(spreads) > 250:
            cur = spreads[-1]
            out["vix"] = {"current": r2(series[-1][1], 2), "realised_20d": r2(series[-1][2], 2),
                          "spread": r2(cur, 2), "spread_pctile": r2(100 * np.mean(np.array(spreads) <= cur), 0),
                          "spread_median": r2(np.median(spreads), 2),
                          "share_vix_above_realised": r2(100 * np.mean(np.array(spreads) > 0), 0),
                          "n": len(spreads), "first": series[0][0],
                          "series": series[-3 * TD::5]}
    # range-based estimators, only from clean OHLC
    ohlc = [(d, data["nifty"][d]) for d in nd[-(TD + 30):]]
    bad = [d for d, r in ohlc if not all(r.get(k) for k in ("open", "high", "low", "close"))
           or r["high"] < max(r["open"], r["close"]) - 0.01 or r["low"] > min(r["open"], r["close"]) + 0.01 or r["high"] == r["low"]]
    if len(ohlc) > 60 and len(bad) <= 2:
        o = np.array([r["open"] for _, r in ohlc]); h = np.array([r["high"] for _, r in ohlc])
        l = np.array([r["low"] for _, r in ohlc]); c = np.array([r["close"] for _, r in ohlc])
        hl = np.log(h / l)
        park = np.sqrt(np.mean(hl[-20:] ** 2) / (4 * math.log(2)) * TD) * 100
        gk = np.sqrt(np.mean(0.5 * hl[-20:] ** 2 - (2 * math.log(2) - 1) * np.log(c[-20:] / o[-20:]) ** 2) * TD) * 100
        rv20 = realised(rets, 20)
        out["range_vol"] = {"parkinson_20d": r2(park, 1), "garman_klass_20d": r2(gk, 1), "close_to_close_20d": r2(rv20, 1),
                            "bars_checked": len(ohlc), "bars_flagged": len(bad),
                            "note": "Range-based estimates use each day's high and low, so they react to swings inside the session that close-to-close misses."}
    else:
        out["range_vol"] = {"available": False, "bars_checked": len(ohlc), "bars_flagged": len(bad),
                            "note": "Held back: the OHLC bars failed basic checks. Switch on after cross-checking against an exchange file."}
    return out


# ---------------------------------------------------------------- events

def read_events(path=EVENTS, chart_path=CHART):
    ev = {}
    if os.path.isfile(path):
        for r in csv.DictReader(open(path, encoding="utf-8")):
            ev[(r["date"], r["tag"])] = r.get("note", "")
    if os.path.isfile(chart_path):
        try:
            for e in json.load(open(chart_path, encoding="utf-8")).get("macro_events", []):
                ev.setdefault((e["date"], e["tag"]), e.get("title", ""))
        except Exception:
            pass
    return [{"date": d, "tag": t, "note": n} for (d, t), n in sorted(ev.items())]


def block_events(data, events, pre=5, post=10):
    if "nifty" not in data:
        return None
    nd = sorted(data["nifty"])
    c = np.array([data["nifty"][d]["close"] for d in nd])
    lr = np.diff(np.log(c))
    mu = lr.mean()
    typical_abs = float(np.mean(np.abs(lr[-3 * TD:])))
    by = {}
    for e in events:
        i = bisect.bisect_left(nd, e["date"])
        if i - pre - 1 < 0 or i + post >= len(nd) or i >= len(nd):
            continue
        base = math.log(c[i - 1])
        path = [math.log(c[i + k]) - base - (mu * (k + 1) if k >= 0 else mu * k) for k in range(-pre, post + 1)]
        by.setdefault(e["tag"], []).append({"date": nd[i], "event_date": e["date"], "path": [x * 100 for x in path],
                                           "day0_pct": 100 * (math.log(c[i]) - base), "note": e.get("note", "")})
    out = {"window": [-pre, post], "tags": {}, "typical_abs_daily_pct": r2(typical_abs * 100, 2),
           "method": "Cumulative log return from the close before the event, minus the long-run average daily drift."}
    rng = np.random.default_rng(11)
    for tag, rows in by.items():
        P = np.array([r["path"] for r in rows])
        n = len(rows)
        mean = P.mean(axis=0)
        ci = None
        if n >= 8:
            boots = np.array([P[rng.integers(n, size=n)].mean(axis=0) for _ in range(1000)])
            ci = [[r2(a, 2) for a in np.percentile(boots, 2.5, axis=0)], [r2(a, 2) for a in np.percentile(boots, 97.5, axis=0)]]
        d0 = np.array([r["day0_pct"] for r in rows])
        out["tags"][tag] = {
            "n": n, "mean_path": [r2(x, 2) for x in mean], "ci": ci,
            "day0_median_pct": r2(np.median(d0), 2), "day0_up_share": r2(100 * np.mean(d0 > 0), 0),
            "day0_abs_vs_typical": r2(np.mean(np.abs(d0)) / (typical_abs * 100), 2),
            "events": [{"date": r["date"], "day0_pct": r2(r["day0_pct"], 2), "plus5_pct": r2(r["path"][pre + 5], 2)} for r in rows][-12:],
        }
    return out


# ---------------------------------------------------------------- build

def build(cfg, data, events):
    res = {"meta": {"version": VERSION, "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    "series": {k: {"first": min(v), "last": max(v), "bars": len(v)} for k, v in data.items()},
                    "wording": "Descriptive statistics of past data with sample sizes. Not a forecast or a recommendation."}}
    for name, fn in (("linked", lambda: block_linked(cfg, data)), ("volatility", lambda: block_vol(data)),
                     ("events", lambda: block_events(data, events))):
        try:
            b = fn()
        except Exception as e:                     # one block failing must not remove the others
            print(f"block {name} failed: {e}", file=sys.stderr)
            b = None
        if b:
            res[name] = b
    return res


def main():
    cfg, data = load_all()
    if "nifty" not in data:
        print("no data/macro/nifty.csv yet; nothing to do"); sys.exit(0)
    res = build(cfg, data, read_events())
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, separators=(",", ":"))
    print("wrote", OUT, os.path.getsize(OUT), "bytes; blocks:", [k for k in res if k != "meta"])


if __name__ == "__main__":
    main()
