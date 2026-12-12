#!/usr/bin/env python3
"""Phase 1 deep analytics for the NIFTY 50 terminal.

Reads data/history_archive.json (closes since 2007) and data/snapshots/*.json (OHLC since 2025-04),
writes public/deep/latest.json. Pure numpy/scipy, deterministic (fixed bootstrap seed), no forecasts:
every statistic describes what already happened, with its sample size.

Blocks: today, temperament, range, distribution, quality, meta.
"""
import glob, json, math, os, sys
from datetime import datetime, timezone

import numpy as np
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCHIVE = os.path.join(ROOT, "data", "history_archive.json")
SNAPDIR = os.path.join(ROOT, "data", "snapshots")
CHART = os.path.join(ROOT, "public", "chart-data.json")
OUT = os.path.join(ROOT, "public", "deep", "latest.json")
VERSION = "1.0"
EWMA_LAMBDA = 0.94
TD = 252


# ---------------------------------------------------------------- loading

def load_series(archive_path=ARCHIVE, snapdir=SNAPDIR):
    """Return (dates, closes, ohlc) - closes from archive overridden by snapshots; ohlc list of dicts."""
    px = {}
    if os.path.isfile(archive_path):
        for d, c in json.load(open(archive_path, encoding="utf-8")):
            px[d] = float(c)
    ohlc = {}
    for f in sorted(glob.glob(os.path.join(snapdir, "*.json"))):
        try:
            s = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        if s.get("type", "trading") != "trading" or s.get("close") is None:
            continue
        px[s["date"]] = float(s["close"])
        ohlc[s["date"]] = {k: s.get(k) for k in ("open", "high", "low", "close", "prev_close", "volume")}
    dates = sorted(px)
    return dates, np.array([px[d] for d in dates]), ohlc


# ---------------------------------------------------------------- helpers

def pctl_rank(arr, v):
    """Share (0-100) of observations <= v."""
    arr = np.asarray(arr, float)
    arr = arr[~np.isnan(arr)]
    return float(100.0 * np.mean(arr <= v)) if len(arr) else None


def r2(x, d=2):
    return None if x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))) else round(float(x), d)


def ewma_sigma(rets, lam=EWMA_LAMBDA, seed_n=30):
    """Conditional daily sigma path. sig[t] is the estimate known BEFORE day t's return."""
    rets = np.asarray(rets, float)
    var = np.var(rets[:seed_n]) if len(rets) >= seed_n else np.var(rets)
    sig = np.empty(len(rets))
    for i, r in enumerate(rets):
        sig[i] = math.sqrt(var)
        var = lam * var + (1 - lam) * r * r
    return sig, math.sqrt(var)           # path, and next-day estimate


def efficiency_ratio(closes, n=30):
    """Kaufman: |net move| / sum |daily moves| over the last n steps (0 = pure chop, 1 = straight line)."""
    c = np.log(np.asarray(closes, float))
    if len(c) < n + 1:
        return None
    seg = c[-(n + 1):]
    path = np.abs(np.diff(seg)).sum()
    return float(abs(seg[-1] - seg[0]) / path) if path > 0 else None


def rolling_efficiency(closes, n=30):
    c = np.log(np.asarray(closes, float))
    d = np.abs(np.diff(c))
    cs = np.concatenate([[0], np.cumsum(d)])
    out = np.full(len(c), np.nan)
    for i in range(n, len(c)):
        path = cs[i] - cs[i - n]
        out[i] = abs(c[i] - c[i - n]) / path if path > 0 else np.nan
    return out


def variance_ratio(rets, q=5):
    """Lo-MacKinlay VR(q) with heteroskedasticity-robust z. VR>1: moves tended to continue; <1: to reverse."""
    r = np.asarray(rets, float)
    n = len(r)
    if n < q * 10:
        return None
    mu = r.mean()
    d = r - mu
    s1 = (d ** 2).sum() / (n - 1)
    rq = np.convolve(r, np.ones(q), "valid")
    m = q * (n - q + 1) * (1 - q / n)
    sq = ((rq - q * mu) ** 2).sum() / m
    vr = sq / s1
    theta = 0.0
    den = (d ** 2).sum() ** 2
    for j in range(1, q):
        dj = (d[j:] ** 2 * d[:-j] ** 2).sum() / den * n
        theta += (2 * (q - j) / q) ** 2 * dj
    z = (vr - 1) * math.sqrt(n) / math.sqrt(theta) if theta > 0 else None
    p = float(2 * (1 - stats.norm.cdf(abs(z)))) if z is not None else None
    return {"q": q, "vr": r2(vr, 3), "z": r2(z, 2), "p": r2(p, 3), "n": n}


def stationary_bootstrap(x, stat, n_boot=1000, mean_block=10, seed=7):
    rng = np.random.default_rng(seed)
    x = np.asarray(x, float)
    n = len(x)
    p = 1.0 / mean_block
    vals = []
    for _ in range(n_boot):
        idx = np.empty(n, int)
        idx[0] = rng.integers(n)
        jumps = rng.random(n) < p
        starts = rng.integers(n, size=n)
        for i in range(1, n):
            idx[i] = starts[i] if jumps[i] else (idx[i - 1] + 1) % n
        vals.append(stat(x[idx]))
    lo, hi = np.percentile(vals, [2.5, 97.5])
    return [r2(lo), r2(hi)]


def hill(losses, frac=0.05):
    """Hill tail index from the top `frac` of positive magnitudes; lower = fatter tail."""
    x = np.sort(np.asarray(losses, float))[::-1]
    k = max(10, int(len(x) * frac))
    if len(x) <= k + 1 or x[k] <= 0:
        return None
    return float(1.0 / np.mean(np.log(x[:k] / x[k])))


# ---------------------------------------------------------------- blocks

def block_today(dates, closes, ohlc, rets, chart=None):
    last = dates[-1]
    c, pc = closes[-1], closes[-2]
    r = rets[-1]
    sig, nxt = ewma_sigma(rets)
    sig_prior = sig[-1]
    last252 = rets[-TD:]
    abs252 = np.abs(last252)
    out = {
        "date": last, "close": r2(c), "prev_close": r2(pc), "ret_pct": r2(r * 100),
        "ewma_sigma_pct": r2(sig_prior * 100, 3), "ewma_z": r2(r / sig_prior, 2),
        "fixed_sigma_pct": r2(np.std(last252, ddof=1) * 100, 3), "fixed_z": r2(r / np.std(last252, ddof=1), 2),
        "rank_signed_1y": r2(pctl_rank(last252, r), 1),
        "rank_abs_1y": r2(100.0 * np.mean(abs252 < abs(r)), 1),
        "one_in_n_1y": r2(1.0 / max(np.mean(abs252 >= abs(r)), 1.0 / TD), 1),
        "one_in_n_all": r2(1.0 / max(np.mean(np.abs(rets) >= abs(r)), 1.0 / len(rets)), 1),
        "n_1y": int(len(last252)), "n_all": int(len(rets)),
        "ewma_next_sigma_pct": r2(nxt * 100, 3),
    }
    # headline yardstick = the one the hero card uses (simple returns, 1-year sample std), so both show the same number
    sg = ((chart or {}).get("analytics") or {}).get("sigma") or {}
    if sg.get("today_sigma") is not None and sg.get("std_1y_pct"):
        out["fixed_z"] = r2(sg["today_sigma"], 2)
        out["fixed_sigma_pct"] = r2(sg["std_1y_pct"], 3)
    o = ohlc.get(last)
    if o and o.get("open") and o.get("prev_close") and o.get("high") and o.get("low"):
        gap = math.log(o["open"] / o["prev_close"])
        intra = math.log(o["close"] / o["open"])
        rng = o["high"] - o["low"]
        out.update({
            "open": r2(o["open"]), "high": r2(o["high"]), "low": r2(o["low"]),
            "gap_pct": r2(gap * 100, 3), "intraday_pct": r2(intra * 100, 3),
            "gap_share_pct": r2(100 * abs(gap) / (abs(gap) + abs(intra)), 0) if (abs(gap) + abs(intra)) > 0 else None,
            "close_location": r2((o["close"] - o["low"]) / rng, 2) if rng > 0 else None,
            "range_pct": r2(100 * rng / o["prev_close"], 3),
        })
    flags = []
    if o is not None and not o.get("volume"):
        flags.append("volume is 0, so the day's bar may be incomplete")
    # overnight vs intraday over the OHLC window we hold
    gaps, intras, rngs = [], [], []
    ds = sorted(d for d in ohlc if ohlc[d].get("open") and ohlc[d].get("prev_close") and ohlc[d].get("high"))
    if flags and ds and ds[-1] == last:
        ds = ds[:-1]                            # leave out the unconfirmed bar
    for d in ds[-TD:]:
        o = ohlc[d]
        gaps.append(math.log(o["open"] / o["prev_close"]))
        intras.append(math.log(o["close"] / o["open"]))
        rngs.append(100 * (o["high"] - o["low"]) / o["prev_close"])
    if len(gaps) >= 60:
        g, i = np.array(gaps), np.array(intras)
        out["overnight_vs_intraday"] = {
            "n": int(len(g)), "overnight_cum_pct": r2((math.exp(g.sum()) - 1) * 100, 1),
            "intraday_cum_pct": r2((math.exp(i.sum()) - 1) * 100, 1),
            "overnight_vol_ann_pct": r2(g.std(ddof=1) * math.sqrt(TD) * 100, 1),
            "intraday_vol_ann_pct": r2(i.std(ddof=1) * math.sqrt(TD) * 100, 1),
            "gap_dominated_days_pct": r2(100 * np.mean(np.abs(g) > np.abs(i)), 0),
        }
        if "range_pct" in out:
            out["range_pctile_1y"] = r2(pctl_rank(rngs[:-1], out["range_pct"]), 0)
            if out["range_pct"] <= min(rngs[:-1]):
                flags.append("today's range is the narrowest in the past year")
    out["ohlc_flags"] = flags
    if flags:                                   # do not show readings built on a bar that may be unfinished
        for k in ("open", "high", "low", "gap_pct", "intraday_pct", "gap_share_pct", "close_location", "range_pct", "range_pctile_1y"):
            out.pop(k, None)
        out["bar_unconfirmed"] = True
    return out


STATE_TERCILES = (33.3, 66.7)


def _states(closes, rets):
    """Rule-based regime per day: volatility tercile (20d realised vs all history) x 60d trend direction."""
    n = len(rets)
    vol20 = np.full(n, np.nan)
    cs = np.cumsum(np.insert(rets, 0, 0)); cs2 = np.cumsum(np.insert(rets ** 2, 0, 0))
    for i in range(20, n + 1):
        s, s2 = cs[i] - cs[i - 20], cs2[i] - cs2[i - 20]
        vol20[i - 1] = math.sqrt(max((s2 - s * s / 20) / 19, 0)) * math.sqrt(TD) * 100
    t1, t2 = np.nanpercentile(vol20, STATE_TERCILES)
    c = np.asarray(closes, float)
    trend = np.full(n, np.nan)
    for i in range(60, n):                       # rets[i] ends at closes[i+1]
        trend[i] = c[i + 1] / c[i + 1 - 60] - 1
    vband = np.where(vol20 <= t1, 0, np.where(vol20 <= t2, 1, 2))
    tband = np.where(trend > 0.02, 2, np.where(trend < -0.02, 0, 1))
    valid = ~np.isnan(vol20) & ~np.isnan(trend)
    raw = np.where(valid, vband * 3 + tband, -1).astype(int)
    # causal smoothing: most common state among the last 5 sessions, so one noisy day does not flip the regime
    state = raw.copy()
    for i in range(n):
        w = raw[max(0, i - 4): i + 1]
        if (w >= 0).all():
            state[i] = np.bincount(w, minlength=9).argmax()
    return state, vol20, (t1, t2)


STATE_NAMES = {}
for _v, _vn in enumerate(["Calm", "Moderate", "Volatile"]):
    for _t, _tn in enumerate(["Falling", "Sideways", "Rising"]):
        STATE_NAMES[_v * 3 + _t] = f"{_vn} · {_tn}"


def block_temperament(dates, closes, rets, chart):
    n = len(rets)
    state, vol20, (t1, t2) = _states(closes, rets)
    cur = int(state[-1])
    # runs
    runs, i = [], 0
    while i < n:
        j = i
        while j + 1 < n and state[j + 1] == state[i]:
            j += 1
        if state[i] >= 0:
            runs.append((int(state[i]), j - i + 1, i, j))
        i = j + 1
    cur_runs = [r[1] for r in runs if r[0] == cur and r[3] < n - 1]
    cur_len = next((r[1] for r in runs if r[3] == n - 1), None)
    # where did days that sat in this state go 20 sessions later (historical frequency; windows overlap)
    idx = [k for k in range(n - 20) if state[k] == cur]
    nxt = {}
    for k in idx:
        s = int(state[k + 20])
        if s >= 0:
            nxt[s] = nxt.get(s, 0) + 1
    tot = sum(nxt.values())
    trans = sorted(([STATE_NAMES[s], r2(100 * v / tot, 0)] for s, v in nxt.items()), key=lambda x: -x[1]) if tot else []
    er_series = rolling_efficiency(closes, 30)
    er_now = er_series[-1]
    er_hist = er_series[~np.isnan(er_series)]
    rv30 = float(np.std(rets[-30:], ddof=1) * math.sqrt(TD) * 100)
    out = {
        "efficiency_ratio_30d": r2(er_now, 3),
        "efficiency_pctile_all": r2(pctl_rank(er_hist, er_now), 0),
        "efficiency_median_all": r2(np.median(er_hist), 3),
        "efficiency_n": int(len(er_hist)),
        "variance_ratio_1y": variance_ratio(rets[-TD:], 5),
        "variance_ratio_all": variance_ratio(rets, 5),
        "vol20_ann_pct": r2(vol20[-1], 1), "vol20_pctile_all": r2(pctl_rank(vol20[~np.isnan(vol20)], vol20[-1]), 0),
        "vol_tercile_cuts_pct": [r2(t1, 1), r2(t2, 1)],
        "regime": {
            "state": STATE_NAMES.get(cur), "days_in_state": cur_len,
            "typical_run_median": int(np.median(cur_runs)) if cur_runs else None,
            "typical_run_p25_p75": [int(np.percentile(cur_runs, 25)), int(np.percentile(cur_runs, 75))] if cur_runs else None,
            "episodes": len(cur_runs), "sessions_in_state": int(len(idx)),
            "after_20_sessions": trans[:4], "after_20_n": tot,
            "note": "Historical frequency of where days in this state stood 20 sessions later. Windows overlap, so read the episode count as the honest sample size.",
        },
    }
    vix = (chart or {}).get("analytics", {}).get("card_row_5", {}).get("india_vix")
    if vix and vix.get("close"):
        out["vix_vs_realised"] = {"india_vix": r2(vix["close"], 2), "realised_30d_ann_pct": r2(rv30, 2),
                                  "spread_pts": r2(vix["close"] - rv30, 2),
                                  "reading": "implied below realised" if vix["close"] < rv30 else "implied above realised"}
    return out


def drawdown_episodes(dates, closes, min_depth=0.05):
    c = np.asarray(closes, float)
    peak, peak_i = c[0], 0
    eps, cur = [], None
    for i in range(1, len(c)):
        if c[i] >= peak:
            if cur and cur["depth"] <= -min_depth:
                cur["recover_i"] = i
                eps.append(cur)
            cur = None
            peak, peak_i = c[i], i
        else:
            dd = c[i] / peak - 1
            if cur is None:
                cur = {"peak_i": peak_i, "trough_i": i, "depth": dd}
            elif dd < cur["depth"]:
                cur["depth"], cur["trough_i"] = dd, i
    if cur and cur["depth"] <= -min_depth:
        cur["recover_i"] = None
        eps.append(cur)
    out = []
    for e in eps:
        out.append({"peak": dates[e["peak_i"]], "trough": dates[e["trough_i"]],
                    "recovered": dates[e["recover_i"]] if e["recover_i"] is not None else None,
                    "depth_pct": r2(e["depth"] * 100, 1), "to_trough": e["trough_i"] - e["peak_i"],
                    "to_recover": (e["recover_i"] - e["trough_i"]) if e["recover_i"] is not None else None,
                    "total": (e["recover_i"] - e["peak_i"]) if e["recover_i"] is not None else None})
    return out


def block_range(dates, closes, rets):
    c = np.asarray(closes, float)
    last = c[-1]
    sma200 = np.convolve(c, np.ones(200) / 200, "valid")
    dist = np.log(c[199:] / sma200)                      # log distance to the 200-day average, whole history
    d_now = dist[-1]
    ath = c.max(); ath_i = int(c.argmax())
    runmax = np.maximum.accumulate(c)
    dd = c / runmax - 1
    eps = drawdown_episodes(dates, c, 0.05)
    done = [e for e in eps if e["recovered"]]
    summ = {}
    if done:
        summ = {"count_5pct": len(eps), "recovered": len(done),
                "median_depth_pct": r2(np.median([e["depth_pct"] for e in done]), 1),
                "median_to_trough": int(np.median([e["to_trough"] for e in done])),
                "median_to_recover": int(np.median([e["to_recover"] for e in done])),
                "median_total": int(np.median([e["total"] for e in done])),
                "p75_total": int(np.percentile([e["total"] for e in done], 75))}
    dd1 = dd[-TD:]
    ulcer = math.sqrt(np.mean((dd1 * 100) ** 2))
    n3 = min(len(c) - 1, 3 * TD)
    cagr3 = (c[-1] / c[-1 - n3]) ** (TD / n3) - 1
    mdd3 = (c[-n3 - 1:] / np.maximum.accumulate(c[-n3 - 1:]) - 1).min()
    step = 5
    uw = [[dates[i], r2(dd[i] * 100, 2)] for i in range(len(c) - 1, max(len(c) - 10 * TD, 0), -step)][::-1]
    last_year = c[-TD:]
    return {
        "dist_200dma_pct": r2((math.exp(d_now) - 1) * 100, 2),
        "dist_200dma_pctile_all": r2(pctl_rank(dist, d_now), 0), "dist_200dma_n": int(len(dist)),
        "dist_200dma_p5_p95": [r2((math.exp(np.percentile(dist, 5)) - 1) * 100, 1), r2((math.exp(np.percentile(dist, 95)) - 1) * 100, 1)],
        "ath": r2(ath), "ath_date": dates[ath_i], "dd_from_ath_pct": r2(dd[-1] * 100, 2),
        "sessions_since_ath": int(len(c) - 1 - ath_i),
        "range_52w_position_pct": r2(100 * (last - last_year.min()) / (last_year.max() - last_year.min()), 0),
        "episodes": eps[-8:], "episode_summary": summ,
        "ulcer_index_1y": r2(ulcer, 2), "calmar_3y": r2(cagr3 / abs(mdd3), 2) if mdd3 < 0 else None,
        "cagr_3y_pct": r2(cagr3 * 100, 1), "max_dd_3y_pct": r2(mdd3 * 100, 1),
        "underwater_10y": uw,
    }


def block_distribution(rets):
    out = {}
    for label, x in (("1y", rets[-TD:]), ("all", rets)):
        p = x * 100
        n = len(p)
        mu, sd = p.mean(), p.std(ddof=1)
        sk, ku = stats.skew(p), stats.kurtosis(p)
        jb = n / 6 * (sk ** 2 + ku ** 2 / 4)
        z = (p - mu) / sd
        edges = np.arange(-5, 5.01, 0.5)
        counts = np.histogram(np.clip(p, -4.999, 4.999), bins=edges)[0]
        expected = n * np.diff(stats.norm.cdf(edges, mu, sd))
        expected[0] += n * stats.norm.cdf(edges[0], mu, sd)
        expected[-1] += n * (1 - stats.norm.cdf(edges[-1], mu, sd))
        row = {
            "n": n, "mean_pct": r2(mu, 3), "sd_pct": r2(sd, 3), "skew": r2(sk, 2), "excess_kurtosis": r2(ku, 2),
            "jb_p": r2(float(1 - stats.chi2.cdf(jb, 2)), 4),
            "hist": {"edges": [r2(e, 1) for e in edges], "counts": [int(v) for v in counts], "normal": [r2(v, 1) for v in expected]},
            "beyond_2sd": {"actual": int(np.sum(np.abs(z) > 2)), "normal_expects": r2(n * 2 * (1 - stats.norm.cdf(2)), 1)},
            "beyond_3sd": {"actual": int(np.sum(np.abs(z) > 3)), "normal_expects": r2(n * 2 * (1 - stats.norm.cdf(3)), 2)},
            "var_hist": {}, "var_normal": {},
            "hill_left": r2(hill(-p[p < 0]), 2), "hill_right": r2(hill(p[p > 0]), 2),
            "worst_pct": r2(p.min(), 2), "best_pct": r2(p.max(), 2),
        }
        for q in (95, 99):
            v = np.percentile(p, 100 - q)
            row["var_hist"][str(q)] = {"var": r2(-v, 2), "cvar": r2(-p[p <= v].mean(), 2)}
            vn = mu + sd * stats.norm.ppf(1 - q / 100)
            row["var_normal"][str(q)] = {"var": r2(-vn, 2),
                                         "cvar": r2(-(mu - sd * stats.norm.pdf(stats.norm.ppf(1 - q / 100)) / (1 - q / 100)), 2)}
        out[label] = row
    y = rets[-TD:]
    out["ci_1y_vol_ann_pct"] = stationary_bootstrap(y, lambda a: np.std(a, ddof=1) * math.sqrt(TD) * 100, 600)
    out["ci_1y_excess_kurtosis"] = stationary_bootstrap(y, lambda a: stats.kurtosis(a), 600)
    out["ci_method"] = "stationary block bootstrap, mean block 10 sessions, 600 resamples, 95% interval"
    return out


def block_quality(ohlc):
    ds = sorted(ohlc)
    bad = {"zero_volume": 0, "high_below_body": [], "low_above_body": [], "flat_range": [], "narrow_range": []}
    n = 0
    for d in ds:
        o = ohlc[d]
        if not all(o.get(k) for k in ("open", "high", "low", "close")):
            continue
        n += 1
        if not o.get("volume"):
            bad["zero_volume"] += 1
        if o["high"] < max(o["open"], o["close"]) - 0.01:
            bad["high_below_body"].append(d)
        if o["low"] > min(o["open"], o["close"]) + 0.01:
            bad["low_above_body"].append(d)
        if o["high"] == o["low"]:
            bad["flat_range"].append(d)
        pc = o.get("prev_close") or o["open"]
        if 100 * (o["high"] - o["low"]) / pc < 0.15:
            bad["narrow_range"].append(d)
    return {"ohlc_days_checked": n, "zero_volume_days": bad["zero_volume"],
            "high_below_body_days": len(bad["high_below_body"]), "low_above_body_days": len(bad["low_above_body"]),
            "flat_range_days": len(bad["flat_range"]), "narrow_range_days": len(bad["narrow_range"]),
            "narrow_range_recent": bad["narrow_range"][-5:],
            "note": "Range-based statistics (Parkinson, Garman-Klass) stay switched off until the OHLC source is cross-checked against an exchange file."}


# ---------------------------------------------------------------- build

def build(dates, closes, ohlc, chart=None):
    closes = np.asarray(closes, float)
    rets = np.diff(np.log(closes))
    return {
        "meta": {"version": VERSION, "as_of": dates[-1], "sessions": len(dates), "first_date": dates[0],
                 "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                 "ewma_lambda": EWMA_LAMBDA,
                 "wording": "Descriptive statistics of past data with sample sizes. Not a forecast or a recommendation."},
        "today": block_today(dates, closes, ohlc, rets, chart),
        "temperament": block_temperament(dates, closes, rets, chart),
        "range": block_range(dates, closes, rets),
        "distribution": block_distribution(rets),
        "quality": block_quality(ohlc),
    }


def main():
    dates, closes, ohlc = load_series()
    if len(dates) < 500:
        print("not enough history", len(dates)); sys.exit(1)
    chart = json.load(open(CHART, encoding="utf-8")) if os.path.isfile(CHART) else None
    res = build(dates, closes, ohlc, chart)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, separators=(",", ":"))
    print("wrote", OUT, os.path.getsize(OUT), "bytes; as_of", dates[-1])


if __name__ == "__main__":
    main()
