#!/usr/bin/env python3
"""Valuation in history: P/E, P/B, dividend yield, earnings yield vs repo, price = earnings x P/E, and what happened next.

Inputs : data/valuation/pe_history.csv (scripts/valuation_ingest.py), data/history_archive.json (closes), config/repo_rate_history.csv
Output : public/deep/valuation.json
Descriptive statistics of past data. 'What happened next' tables show historical outcomes from similar starting
valuations, with the number of independent periods behind them; they are not forecasts.
NSE moved the index P/E from standalone to consolidated earnings on 2021-03-31, so statistics are shown both on the
whole record and on the consistent post-break basis, and windows that cross the break are not decomposed.
"""
import bisect, csv, json, math, os, sys
from datetime import datetime, timezone

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HIST = os.path.join(ROOT, "data", "valuation", "pe_history.csv")
ARCHIVE = os.path.join(ROOT, "data", "history_archive.json")
REPO = os.path.join(ROOT, "config", "repo_rate_history.csv")
OUT = os.path.join(ROOT, "public", "deep", "valuation.json")
BREAK = "2021-04-01"
TD = 252
VERSION = "1.0"


def r2(x, d=2):
    return None if x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))) else round(float(x), d)


def pct_rank(arr, v):
    arr = np.asarray(arr, float)
    return float(100.0 * np.mean(arr <= v)) if len(arr) else None


def load_val(path=HIST):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            try:
                rows.append((r["date"], float(r["pe"]), float(r["pb"]) if r["pb"] else None, float(r["dy"]) if r["dy"] else None))
            except (ValueError, KeyError):
                continue
    return sorted(rows)


def load_closes(path=ARCHIVE):
    return {d: float(c) for d, c in json.load(open(path, encoding="utf-8"))}


def snapshot_closes(after, folder=os.path.join(ROOT, "data", "snapshots")):
    """Closes from the daily snapshots newer than `after`. The price archive can lag the P/E file by several days,
    which would leave today's P/E with no matching price. Partial bars (volume 0) are skipped."""
    out = {}
    if os.path.isdir(folder):
        for fn in sorted(os.listdir(folder)):
            d = fn[:-5]
            if not fn.endswith(".json") or d <= after:
                continue
            try:
                x = json.load(open(os.path.join(folder, fn), encoding="utf-8"))
                if x.get("type", "trading") == "trading" and x.get("close") and (x.get("volume") or 0) > 0 and x.get("_final", True):
                    out[d] = float(x["close"])
            except (ValueError, OSError):
                pass
    return out


def load_repo(path=REPO):
    out = []
    if os.path.isfile(path):
        for r in csv.DictReader(open(path, encoding="utf-8")):
            try:
                out.append((r["effective_date"], float(r["repo_rate_pct"])))
            except (ValueError, KeyError):
                pass
    return sorted(out)


def repo_at(repo, d):
    i = bisect.bisect_right([x[0] for x in repo], d) - 1
    return repo[i][1] if i >= 0 else None


def add_years(d, n):
    """ISO date shifted by n years; 29 Feb moves to 28 Feb in non-leap years."""
    y, m, dd = d.split("-")
    y = int(y) + n
    if m == "02" and dd == "29" and not (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)):
        dd = "28"
    return f"{y}-{m}-{dd}"


def cagr(a, b, years):
    return (b / a) ** (1 / years) - 1 if a > 0 and b > 0 and years > 0 else None


def block_bootstrap_slope(x, y, block, n_boot=500, seed=5):
    rng = np.random.default_rng(seed)
    n = len(x)
    block = max(1, min(block, n // 2))
    nb = int(math.ceil(n / block))
    slopes = []
    for _ in range(n_boot):
        starts = rng.integers(0, n - block + 1, nb)
        idx = np.concatenate([np.arange(s, s + block) for s in starts])[:n]
        xs, ys = x[idx], y[idx]
        if np.std(xs) > 0:
            slopes.append(np.polyfit(xs, ys, 1)[0])
    return [r2(np.percentile(slopes, 2.5), 3), r2(np.percentile(slopes, 97.5), 3)] if slopes else None


def forward_table(dates, pes, closes_by_date, years):
    """PE at each date vs the compound annual return over the next `years` calendar years."""
    cd = sorted(closes_by_date)
    X, Y, D = [], [], []
    for d, pe in zip(dates, pes):
        if d not in closes_by_date:
            continue
        target = add_years(d, years)
        j = bisect.bisect_left(cd, target)
        if j >= len(cd) or (datetime.fromisoformat(cd[j]) - datetime.fromisoformat(target)).days > 7:
            continue
        g = cagr(closes_by_date[d], closes_by_date[cd[j]], years)
        if g is None:
            continue
        X.append(pe); Y.append(g * 100); D.append(d)
    return np.array(X), np.array(Y), D


def block_forward(rows, closes, years, pe_now):
    dates = [r[0] for r in rows]; pes = [r[1] for r in rows]
    X, Y, D = forward_table(dates, pes, closes, years)
    if len(X) < 250:
        return None
    edges = np.percentile(X, [20, 40, 60, 80])
    q = np.searchsorted(edges, X, side="right")                # 0..4
    cur_q = int(np.searchsorted(edges, pe_now, side="right"))
    span_years = (datetime.fromisoformat(D[-1]) - datetime.fromisoformat(D[0])).days / 365.25
    tab = []
    for k in range(5):
        y = Y[q == k]
        if len(y) == 0:
            continue
        lo = X[q == k].min(); hi = X[q == k].max()
        tab.append({"quintile": k + 1, "pe_range": [r2(lo, 1), r2(hi, 1)], "n_days": int(len(y)),
                    "median_cagr": r2(np.median(y), 1), "p10_p90": [r2(np.percentile(y, 10), 1), r2(np.percentile(y, 90), 1)],
                    "worst": r2(y.min(), 1), "best": r2(y.max(), 1), "share_positive": r2(100 * np.mean(y > 0), 0),
                    "first": D[int(np.argmax(q == k))], "last": D[len(q) - 1 - int(np.argmax((q == k)[::-1]))]})
    A = np.vstack([X, np.ones(len(X))]).T
    slope, icpt = np.linalg.lstsq(A, Y, rcond=None)[0]
    pred = A @ np.array([slope, icpt])
    r_sq = 1 - np.sum((Y - pred) ** 2) / np.sum((Y - Y.mean()) ** 2)
    ci = block_bootstrap_slope(X, Y, block=int(years * TD))
    sample = [[r2(X[i], 1), r2(Y[i], 1)] for i in range(0, len(X), max(1, len(X) // 220))]
    return {"years": years, "n_days": int(len(X)), "first_start": D[0], "last_start": D[-1],
            "independent_periods": r2(span_years / years, 1), "current_quintile": cur_q + 1, "quintile_edges": [r2(e, 1) for e in edges],
            "table": tab, "slope_pp_per_pe_point": r2(slope, 3), "slope_ci": ci, "intercept": r2(icpt, 2), "r_squared": r2(r_sq, 3),
            "scatter": sample}


def block_decomp(rows, closes, pe_now, as_of, price_now):
    out = []
    pe_by = {r[0]: r[1] for r in rows}
    cd = sorted(closes)
    for years in (1, 3, 5):
        start = add_years(as_of, -years)
        i = bisect.bisect_right([r[0] for r in rows], start) - 1
        if i < 0:
            continue
        d0 = rows[i][0]
        j = bisect.bisect_right(cd, d0) - 1
        if j < 0 or d0 not in closes:
            continue
        crosses = d0 < BREAK <= as_of
        p0, pe0 = closes[d0], rows[i][1]
        e0, e1 = p0 / pe0, price_now / pe_now
        item = {"years": years, "from": d0, "price_cagr": r2(100 * cagr(p0, price_now, years), 1), "crosses_basis_break": crosses}
        if not crosses:
            item.update({"earnings_cagr": r2(100 * cagr(e0, e1, years), 1), "pe_change_cagr": r2(100 * cagr(pe0, pe_now, years), 1),
                         "pe_then": r2(pe0, 1), "pe_now": r2(pe_now, 1)})
        out.append(item)
    return out


def build(rows, closes, repo):
    if len(rows) < 250:
        return None
    last = rows[-1]
    as_of, pe_now = last[0], last[1]
    pes = np.array([r[1] for r in rows])
    post = [r for r in rows if r[0] >= BREAK]
    pes_post = np.array([r[1] for r in post])
    res = {"meta": {"version": VERSION, "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"), "as_of": as_of,
                    "rows": len(rows), "first": rows[0][0], "post_break_rows": len(post), "break_date": BREAK,
                    "break_note": "On 2021-03-31 NSE changed the index P/E from standalone to consolidated earnings. Percentiles are shown on the whole record and on the consistent post-break basis.",
                    "wording": "Descriptive statistics of past data with sample sizes. Not a forecast or a recommendation."}}
    cur = {"as_of": as_of, "pe": r2(pe_now, 2), "pb": r2(last[2], 2), "dy": r2(last[3], 2),
           "pe_pctile_all": r2(pct_rank(pes, pe_now), 0), "pe_median_all": r2(np.median(pes), 1),
           "pe_pctile_post": r2(pct_rank(pes_post, pe_now), 0) if len(pes_post) > 100 else None,
           "pe_median_post": r2(np.median(pes_post), 1) if len(pes_post) > 100 else None, "n_post": len(pes_post),
           "pe_p10_p90_all": [r2(np.percentile(pes, 10), 1), r2(np.percentile(pes, 90), 1)]}
    pbs = np.array([r[2] for r in rows if r[2]]); dys = np.array([r[3] for r in rows if r[3]])
    if last[2] and len(pbs) > 100:
        cur["pb_pctile_all"] = r2(pct_rank(pbs, last[2]), 0)
    if last[3] and len(dys) > 100:
        cur["dy_pctile_all"] = r2(pct_rank(dys, last[3]), 0)
    ey = 100 / pe_now
    rp = repo_at(repo, as_of)
    if rp is not None:
        ey_series = np.array([100 / r[1] - (repo_at(repo, r[0]) or 0) for r in rows if repo_at(repo, r[0]) is not None])
        cur.update({"earnings_yield": r2(ey, 2), "repo_rate": r2(rp, 2), "ey_minus_repo": r2(ey - rp, 2),
                    "ey_minus_repo_pctile": r2(pct_rank(ey_series, ey - rp), 0), "ey_minus_repo_n": int(len(ey_series))})
    res["current"] = cur
    step = max(1, len(rows) // 330)
    res["pe_series"] = [[r[0], r[1]] for r in rows[::step]] + ([[rows[-1][0], rows[-1][1]]] if (len(rows) - 1) % step else [])
    res["pe_bands"] = {str(p): r2(np.percentile(pes, p), 1) for p in (10, 25, 50, 75, 90)}
    common = [r for r in rows if r[0] in closes]          # latest day that has both a P/E and a close
    if common and (datetime.fromisoformat(as_of) - datetime.fromisoformat(common[-1][0])).days <= 10:
        d_c, pe_c = common[-1][0], common[-1][1]
        res["decomposition"] = block_decomp(rows, closes, pe_c, d_c, closes[d_c])
        res["decomposition_as_of"] = d_c
    fw = {}
    for yrs in (3, 5):
        b = block_forward(rows, closes, yrs, pe_now)
        if b:
            fw[f"{yrs}y"] = b
    if fw:
        res["forward"] = fw
    return res


def main():
    if not os.path.isfile(HIST):
        print("no data/valuation/pe_history.csv yet; nothing to do"); return 0
    rows = load_val()
    closes = load_closes()
    closes.update(snapshot_closes(max(closes) if closes else ""))
    res = build(rows, closes, load_repo())
    if not res:
        print("not enough valuation rows yet"); return 0
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, separators=(",", ":"))
    print("wrote", OUT, os.path.getsize(OUT), "bytes; as_of", res["meta"]["as_of"], "rows", res["meta"]["rows"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
