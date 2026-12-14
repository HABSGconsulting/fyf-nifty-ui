#!/usr/bin/env python3
"""Build public/economy/links.json: history pairs and a correlation table for the "How the pieces connect" section.

Only data already stored in the repo is used (data/macro/*.csv, config/repo_rate_history.csv, data/economy/*.csv).
A panel is left out when it has too little history, and the page then does not show it.
Numbers are descriptive: how two series moved together over a stated window. Nothing here looks forward.
"""
import csv, json, math, os, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
OUT = os.path.join(ROOT, "public", "economy", "links.json")
MIN_MONTHS = 36           # a monthly panel needs at least this much history
MIN_QUARTERS = 20


def month_closes(fname):
    """{'YYYY-MM': last close of the month}"""
    path = os.path.join(ROOT, "data", "macro", fname)
    out = {}
    if not os.path.isfile(path):
        return out
    for r in csv.DictReader(open(path, encoding="utf-8")):
        try:
            out[r["date"][:7]] = float(r["close"])
        except (ValueError, KeyError):
            pass
    return out


def months_between(a, b):
    y, m = int(a[:4]), int(a[5:])
    out = []
    while f"{y:04d}-{m:02d}" <= b:
        out.append(f"{y:04d}-{m:02d}")
        m += 1
        if m > 12:
            y, m = y + 1, 1
    return out


def shift(month, n):
    y, m = int(month[:4]), int(month[5:]) - 1 + n
    return f"{y + m // 12:04d}-{m % 12 + 1:02d}"


def repo_by_month():
    path = os.path.join(ROOT, "config", "repo_rate_history.csv")
    rows = sorted((r["effective_date"], float(r["repo_rate_pct"])) for r in csv.DictReader(open(path, encoding="utf-8")))
    if not rows:
        return {}
    out, i, cur = {}, 0, None
    for m in months_between(rows[0][0][:7], datetime.now(timezone.utc).strftime("%Y-%m")):
        end = m + "-31"
        while i < len(rows) and rows[i][0] <= end:
            cur = rows[i][1]; i += 1
        out[m] = cur
    return out


def repo_now():
    """Repo rate in force today (it can be newer than the last CPI month) and the date it took effect."""
    path = os.path.join(ROOT, "config", "repo_rate_history.csv")
    rows = sorted((r["effective_date"], float(r["repo_rate_pct"])) for r in csv.DictReader(open(path, encoding="utf-8")))
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    cur = [r for r in rows if r[0] <= today]
    return {"value": cur[-1][1], "since": cur[-1][0]} if cur else None


def cpi_by_month():
    import economy_data as ed
    reg = json.load(open(ed.REG, encoding="utf-8"))
    ind = reg["indicators"]["cpi_headline"]; ind["_id"] = "cpi_headline"
    return ed.cpi_series(ind)


def gdp_yoy_by_quarter():
    import economy_nas_feed as nf
    rows = nf.load()
    return dict(nf.combined_yoy(rows, "Gross Domestic Product")) if rows else {}


def rebase(series, months):
    base = next((series[m] for m in months if m in series), None)
    return [None if (m not in series or not base) else round(series[m] / base * 100, 2) for m in months]


def pct_changes(series, months):
    out = {}
    for a, b in zip(months, months[1:]):
        if a in series and b in series and series[a]:
            out[b] = series[b] / series[a] - 1
    return out


def diff_changes(series, months):
    return {b: series[b] - series[a] for a, b in zip(months, months[1:]) if a in series and b in series}


def corr(x, y):
    keys = sorted(set(x) & set(y))
    if len(keys) < 24:
        return None, 0
    xs, ys = [x[k] for k in keys], [y[k] for k in keys]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sx = math.sqrt(sum((a - mx) ** 2 for a in xs)); sy = math.sqrt(sum((b - my) ** 2 for b in ys))
    if not sx or not sy:
        return None, 0
    return round(sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / (sx * sy), 2), len(keys)


def _pearson(xs, ys):
    n = len(xs)
    if n < 8:
        return None
    mx, my = sum(xs) / n, sum(ys) / n
    sx = math.sqrt(sum((a - mx) ** 2 for a in xs)); sy = math.sqrt(sum((b - my) ** 2 for b in ys))
    if not sx or not sy:
        return None
    return sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / (sx * sy)


def _ranks(v):
    order = sorted(range(len(v)), key=lambda i: v[i]); rk = [0.0] * len(v); i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for k in range(i, j + 1):
            rk[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return rk


def _ci(r, n):
    """95% interval for r by the Fisher transform, and a two-sided p-value (normal approximation)."""
    if n < 5 or abs(r) >= 0.9999:
        return None, None
    z, se = math.atanh(r), 1 / math.sqrt(n - 3)
    p = math.erfc(abs(z) / se / math.sqrt(2))
    return [round(math.tanh(z - 1.96 * se), 2), round(math.tanh(z + 1.96 * se), 2)], round(p, 3)


def more_stats(x, y, eff_div=1, skip=None, roll_w=None, lags=(-3, 3), periods=None, sx=1, sy=1):
    """Extra descriptive numbers for one pair of series (dicts keyed by period).
    eff_div: overlapping windows (a year-on-year figure every quarter overlaps its neighbours by 3 of 4 quarters),
    so the effective sample is n / eff_div and the interval widens to match.
    skip: periods left out for the 'without the shock' check."""
    keys = sorted(set(x) & set(y))
    xs, ys = [x[k] for k in keys], [y[k] for k in keys]
    r = _pearson(xs, ys)
    if r is None:
        return {}
    n = len(keys); neff = max(6, round(n / eff_div))
    ci, pv = _ci(r, neff)
    out = {"r2": round(r * r, 3), "n_eff": neff, "ci": ci, "p": pv}
    rho = _pearson(_ranks(xs), _ranks(ys))
    out["rho"] = None if rho is None else round(rho, 2)
    if skip:
        k2 = [k for k in keys if k not in skip]
        r2 = _pearson([x[k] for k in k2], [y[k] for k in k2])
        if r2 is not None:
            out["ex"] = {"r": round(r2, 2), "n": len(k2), "dropped": len(keys) - len(k2)}
    if roll_w and n > roll_w + 4:
        rr = [_pearson(xs[i - roll_w:i], ys[i - roll_w:i]) for i in range(roll_w, n + 1)]
        rr = [v for v in rr if v is not None]
        if rr:
            out["roll"] = {"w": roll_w, "min": round(min(rr), 2), "max": round(max(rr), 2), "last": round(rr[-1], 2),
                           "neg_share": round(sum(1 for v in rr if v < 0) / len(rr), 2), "k": len(rr)}
    if periods:
        best = None
        for L in range(lags[0], lags[1] + 1):
            pr = [(x[k], y[periods[periods.index(k) + L]]) for k in keys if k in periods and 0 <= periods.index(k) + L < len(periods) and periods[periods.index(k) + L] in y]
            if len(pr) >= 20:
                v = _pearson([a for a, b in pr], [b for a, b in pr])
                if v is not None and (best is None or abs(v) > abs(best["r"])):
                    best = {"k": L, "r": round(v, 2), "n": len(pr)}
        zero = out.get("r")
        out["lag"] = best
    step = max(1, n // 60)
    out["pts"] = [[round(a * sx, 2), round(b * sy, 2)] for a, b in list(zip(xs, ys))[::step]]
    out["xr"] = [round(min(xs) * sx, 2), round(max(xs) * sx, 2)]; out["yr"] = [round(min(ys) * sy, 2), round(max(ys) * sy, 2)]
    return out


def window(months, n):
    return months[-n:] if len(months) > n else months


def build():
    now_m = datetime.now(timezone.utc).strftime("%Y-%m")
    S = {k: month_closes(f + ".csv") for k, f in
         {"nifty": "nifty", "mid": "midcap50", "small": "smallcap250", "sp": "sp500", "inr": "usdinr", "dxy": "dxy",
          "brent": "brent", "gold": "gold", "vix": "vix", "us10y": "us10y"}.items()}
    allm = months_between("2007-09", now_m)
    panels = []

    # 1. policy rate, inflation, real rate
    repo, cpi = repo_by_month(), cpi_by_month()
    ms = [m for m in months_between("2012-01", now_m) if m in repo and m in cpi]
    if len(ms) >= MIN_MONTHS:
        real = {m: round(repo[m] - cpi[m], 2) for m in ms}
        panels.append({"id": "rates", "kind": "lines", "months": ms, "unit": "%",
                       "series": [{"key": "repo", "values": [repo[m] for m in ms]}, {"key": "cpi", "values": [cpi[m] for m in ms]},
                                  {"key": "real", "values": [real[m] for m in ms]}],
                       "stat": {"latest": {"repo": repo[ms[-1]], "cpi": cpi[ms[-1]], "real": real[ms[-1]]}, "repo_now": repo_now(), "from": ms[0], "to": ms[-1],
                                "below_zero_months": sum(1 for v in real.values() if v < 0), "months": len(ms)}})

    def paired(pid, a, b, years=10, extra=None):
        ms = window([m for m in allm if m in S[a] and m in S[b]], years * 12)
        if len(ms) < MIN_MONTHS:
            return
        w60 = window(ms, 60)
        r, n = corr(pct_changes(S[a], w60), pct_changes(S[b], w60))
        pa, pb = pct_changes(S[a], ms), pct_changes(S[b], ms)
        st = {"r": r, "n": n, "from": w60[0], "to": ms[-1]}
        st.update(more_stats({k: v for k, v in pa.items() if k >= w60[1]}, {k: v for k, v in pb.items() if k >= w60[1]}, 1, None, 24, periods=ms, sx=100, sy=100))
        panels.append({"id": pid, "kind": "rebased", "months": ms, "unit": "index, start = 100",
                       "series": [{"key": a, "values": rebase(S[a], ms)}, {"key": b, "values": rebase(S[b], ms)}],
                       "stat": st})

    paired("rupee", "inr", "dxy")
    paired("oil", "brent", "inr")
    paired("global", "nifty", "sp")

    # gold in dollars and in rupees
    ms = window([m for m in allm if m in S["gold"] and m in S["inr"]], 120)
    if len(ms) >= MIN_MONTHS:
        gi = {m: S["gold"][m] * S["inr"][m] for m in ms}
        r, n = corr(pct_changes(S["gold"], ms[-60:]), pct_changes(S["inr"], ms[-60:]))
        gx = pct_changes(S["gold"], ms), pct_changes(S["inr"], ms)
        gst = more_stats({k: v for k, v in gx[0].items() if k >= ms[-60:][0]}, {k: v for k, v in gx[1].items() if k >= ms[-60:][0]}, 1, None, 24, periods=ms, sx=100, sy=100)
        panels.append({"id": "gold", "kind": "rebased", "months": ms, "unit": "index, start = 100",
                       "series": [{"key": "gold_usd", "values": rebase(S["gold"], ms)}, {"key": "gold_inr", "values": rebase(gi, ms)}],
                       "stat": dict({"r": r, "n": n, "start": ms[0], "from": ms[-60:][0], "to": ms[-1], "usd_total": round(rebase(S["gold"], ms)[-1] - 100, 1),
                                "inr_total": round(rebase(gi, ms)[-1] - 100, 1)}, **gst)})

    # growth and the market, by quarter
    g = gdp_yoy_by_quarter()
    qs = [q for q in sorted(g) if q in S["nifty"] and shift(q, -12) in S["nifty"]]
    if len(qs) >= MIN_QUARTERS:
        ny = {q: round((S["nifty"][q] / S["nifty"][shift(q, -12)] - 1) * 100, 1) for q in qs}
        r, n = corr({q: g[q] for q in qs}, ny)
        shock = {q for q in qs if "2020-03" <= q <= "2021-06"}      # the 2020 fall and the rebound, left out in one check
        st = {"r": r, "n": n, "from": qs[0], "to": qs[-1], "span_quarters": len(qs)}
        st.update(more_stats({q: g[q] for q in qs}, ny, 4, shock, 20, periods=qs))
        panels.append({"id": "growth", "kind": "lines", "months": qs, "unit": "% year on year", "quarterly": True,
                       "series": [{"key": "gdp", "values": [round(g[q], 1) for q in qs]}, {"key": "nifty_yoy", "values": [ny[q] for q in qs]}],
                       "stat": st})

    # India VIX against the index
    ms = window([m for m in allm if m in S["vix"] and m in S["nifty"]], 120)
    if len(ms) >= MIN_MONTHS:
        r, n = corr(pct_changes(S["nifty"], ms[-60:]), diff_changes(S["vix"], ms[-60:]))
        vx = {k: v for k, v in pct_changes(S["nifty"], ms).items() if k >= ms[-60:][0]}, {k: v for k, v in diff_changes(S["vix"], ms).items() if k >= ms[-60:][0]}
        vst = more_stats(vx[0], vx[1], 1, None, 24, periods=ms, sx=100)
        panels.append({"id": "vix", "kind": "lines", "months": ms, "unit": "VIX level / index, start = 100", "dual": True,
                       "series": [{"key": "nifty", "values": rebase(S["nifty"], ms)}, {"key": "vix", "values": [round(S["vix"][m], 2) for m in ms]}],
                       "stat": dict({"r": r, "n": n, "from": ms[-60:][0], "to": ms[-1]}, **vst)})

    # correlation table: monthly changes over the last five years
    keys = ["nifty", "mid", "small", "sp", "inr", "dxy", "brent", "gold", "vix", "us10y"]
    ms60 = allm[-61:]
    chg = {k: (diff_changes(S[k], ms60) if k in ("vix", "us10y") else pct_changes(S[k], ms60)) for k in keys}
    cells = [[corr(chg[a], chg[b])[0] if a != b else 1.0 for b in keys] for a in keys]
    matrix = {"keys": keys, "cells": cells, "from": ms60[1], "to": ms60[-1]} if all(len(chg[k]) >= 36 for k in keys) else None
    return {"generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "panels": panels, "matrix": matrix}


def main():
    out = build()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print("economy links:", len(out["panels"]), "panel(s):", ", ".join(p["id"] for p in out["panels"]), "| table:", "yes" if out["matrix"] else "no")
    return 0


if __name__ == "__main__":
    sys.exit(main())
