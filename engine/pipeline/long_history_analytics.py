"""
long_history_analytics.py — Phase 1 Institutional Implications Engine (v5)

Computes long-horizon (10Y-19Y) investor analytics from merged daily closes:
  - Full-history percentiles (20D/60D realized volatility, drawdown, 1-sigma monthly range)
  - All-Time High (ATH) drawdown tracker, top 10 historical drawdowns, intra-year drawdowns
  - Rolling Returns (1Y, 3Y, 5Y, 10Y) — Lump-sum CAGR & Monthly SIP XIRR distributions
  - Cost of Missing the Best 5 / 10 / 20 Days (10Y & 15Y) + clustering near worst days
  - Tail-risk statistics (±2% and ±3% daily move frequencies)
  - v1 Conditional History Engine (Drawdown band x Volatility band -> forward 1Y/3Y/5Y ranges)
"""

import math
from datetime import datetime
from collections import defaultdict
import numpy as np


def _pctile_rank(arr: np.ndarray, val: float) -> int:
    if len(arr) == 0:
        return 50
    return int(round(float(np.sum(arr <= val)) / len(arr) * 100.0))


def _quantiles(vals: list) -> dict:
    a = np.array(vals, dtype=float)
    return {
        "min": round(float(np.min(a)), 2),
        "p25": round(float(np.percentile(a, 25)), 2),
        "median": round(float(np.median(a)), 2),
        "p75": round(float(np.percentile(a, 75)), 2),
        "max": round(float(np.max(a)), 2),
        "pct_positive": round(float(np.mean(a > 0) * 100.0), 1),
        "windows": int(len(a)),
    }


def _solve_monthly_sip_xirr(monthly_closes: np.ndarray, end_close: float) -> float:
    """
    Fast bisection XIRR for equal monthly investments (1 unit each month)
    over N months ending at end_close. Returns annualized % (e.g. 12.4).
    """
    n = len(monthly_closes)
    if n < 6 or end_close <= 0:
        return 0.0
    units = float(np.sum(1.0 / monthly_closes))
    terminal_val = units * float(end_close)
    # Cashflows: -1 at t = 0, 1, ..., n-1 months; +terminal_val at t = n months
    # Find monthly rate r_m such that sum((1+r_m)^(n - i) for i=0..n-1) == terminal_val
    # Since f(r_m) is strictly increasing for r_m > -1, bisection is rock-solid.
    lo, hi = -0.15, 0.25
    for _ in range(36):
        mid = (lo + hi) * 0.5
        if abs(mid) < 1e-9:
            fv = float(n)
        else:
            fv = ((1.0 + mid) ** n - 1.0) / mid * (1.0 + mid)
        if fv < terminal_val:
            lo = mid
        else:
            hi = mid
    r_m = (lo + hi) * 0.5
    ann = ((1.0 + r_m) ** 12 - 1.0) * 100.0
    return round(ann, 2)


def _compute_rolling_returns(dates: list, closes: np.ndarray) -> dict:
    # Build monthly first-trading-day series for fast SIP XIRR
    month_dates = []
    month_closes = []
    seen_ym = set()
    for d, c in zip(dates, closes):
        ym = d[:7]
        if ym not in seen_ym:
            seen_ym.add(ym)
            month_dates.append(d)
            month_closes.append(float(c))
    m_arr = np.array(month_closes, dtype=float)

    windows_spec = [
        ("1y", 252, 12, 1.0),
        ("3y", 756, 36, 3.0),
        ("5y", 1260, 60, 5.0),
        ("10y", 2520, 120, 10.0),
    ]
    out = {}
    n_days = len(closes)
    n_months = len(m_arr)

    for key, td_win, m_win, yrs in windows_spec:
        if n_days <= td_win + 20:
            continue
        # Daily rolling lump-sum CAGR
        ratios = closes[td_win:] / closes[:-td_win]
        cagrs = ((ratios ** (1.0 / yrs)) - 1.0) * 100.0
        lump_stats = _quantiles(cagrs.tolist())

        # Monthly rolling SIP XIRR
        sip_stats = None
        if n_months > m_win + 3:
            sip_vals = []
            for i in range(0, n_months - m_win):
                xirr = _solve_monthly_sip_xirr(m_arr[i:i + m_win], m_arr[i + m_win])
                sip_vals.append(xirr)
            if sip_vals:
                sip_stats = _quantiles(sip_vals)

        out[key] = {
            "years": int(yrs),
            "lumpsum": lump_stats,
            "sip": sip_stats,
        }
    return out


def _compute_drawdown_tracker(dates: list, closes: np.ndarray) -> dict:
    n = len(closes)
    peaks = np.maximum.accumulate(closes)
    dds = (closes - peaks) / peaks * 100.0

    ath_idx = int(np.argmax(closes))
    ath_val = round(float(closes[ath_idx]), 2)
    ath_date = dates[ath_idx]
    latest_date = dates[-1]
    days_since_ath = (
        datetime.strptime(latest_date, "%Y-%m-%d").date()
        - datetime.strptime(ath_date, "%Y-%m-%d").date()
    ).days
    current_dd_pct = round(float(dds[-1]), 2)

    # Identify distinct peak-to-recovery drawdown episodes
    episodes = []
    in_dd = False
    peak_i = 0
    trough_i = 0
    trough_dd = 0.0

    for i in range(1, n):
        if closes[i] >= peaks[i - 1]:
            if in_dd and trough_dd <= -3.0:
                p_dt = datetime.strptime(dates[peak_i], "%Y-%m-%d").date()
                t_dt = datetime.strptime(dates[trough_i], "%Y-%m-%d").date()
                r_dt = datetime.strptime(dates[i], "%Y-%m-%d").date()
                episodes.append({
                    "depth_pct": round(float(trough_dd), 2),
                    "peak_date": dates[peak_i],
                    "trough_date": dates[trough_i],
                    "recovery_date": dates[i],
                    "days_to_trough": (t_dt - p_dt).days,
                    "days_to_recover": (r_dt - p_dt).days,
                })
            in_dd = False
            peak_i = i
            trough_i = i
            trough_dd = 0.0
        else:
            if not in_dd:
                in_dd = True
                peak_i = i - 1
                trough_i = i
                trough_dd = float(dds[i])
            elif dds[i] < trough_dd:
                trough_dd = float(dds[i])
                trough_i = i

    if in_dd and trough_dd <= -3.0:
        p_dt = datetime.strptime(dates[peak_i], "%Y-%m-%d").date()
        t_dt = datetime.strptime(dates[trough_i], "%Y-%m-%d").date()
        episodes.append({
            "depth_pct": round(float(trough_dd), 2),
            "peak_date": dates[peak_i],
            "trough_date": dates[trough_i],
            "recovery_date": "Ongoing",
            "days_to_trough": (t_dt - p_dt).days,
            "days_to_recover": None,
        })

    episodes.sort(key=lambda x: x["depth_pct"])
    top_10 = episodes[:10]

    # Intra-year max drawdown & calendar year return
    by_yr = defaultdict(list)
    for d, c in zip(dates, closes):
        by_yr[d[:4]].append((d, float(c)))

    years_sorted = sorted(by_yr.keys())
    intra_year = []
    for idx_y, yr in enumerate(years_sorted):
        pts = by_yr[yr]
        if len(pts) < 10:
            continue
        yr_closes = np.array([p[1] for p in pts], dtype=float)
        yr_peaks = np.maximum.accumulate(yr_closes)
        yr_dd = float(np.min((yr_closes - yr_peaks) / yr_peaks * 100.0))
        if idx_y > 0 and len(by_yr[years_sorted[idx_y - 1]]) > 0:
            base_c = by_yr[years_sorted[idx_y - 1]][-1][1]
        else:
            base_c = pts[0][1]
        yr_ret = (pts[-1][1] - base_c) / base_c * 100.0 if base_c else 0.0
        intra_year.append({
            "year": int(yr),
            "max_dd_pct": round(yr_dd, 1),
            "return_pct": round(yr_ret, 1),
        })

    dd_pctile = _pctile_rank(dds, current_dd_pct)
    return {
        "ath_value": ath_val,
        "ath_date": ath_date,
        "current_dd_pct": current_dd_pct,
        "days_since_ath": days_since_ath,
        "dd_percentile": dd_pctile,
        "top_drawdowns": top_10,
        "intra_year": intra_year[-18:],
    }


def _compute_missing_best_days(dates: list, closes: np.ndarray) -> dict:
    rets = (closes[1:] / closes[:-1]) - 1.0
    ret_dates = dates[1:]
    out = {}

    for key, td_count, yrs in [("10y", 2520, 10.0), ("15y", 3780, 15.0)]:
        if len(rets) < td_count:
            continue
        sub_r = rets[-td_count:]
        sub_d = ret_dates[-td_count:]
        order_desc = np.argsort(sub_r)[::-1]
        order_asc = np.argsort(sub_r)

        def _cagr_and_val(r_arr):
            growth = float(np.prod(1.0 + r_arr))
            cagr = (growth ** (1.0 / yrs) - 1.0) * 100.0
            return {"cagr_pct": round(cagr, 2), "lakh_value": round(100000.0 * growth)}

        def _drop_top(k):
            mask = np.ones(len(sub_r), dtype=bool)
            mask[order_desc[:k]] = False
            return _cagr_and_val(sub_r[mask])

        # Clustering check: how many of top 10 best days occurred within 14 calendar days of top 10 worst days
        best10_dts = [datetime.strptime(sub_d[i], "%Y-%m-%d").date() for i in order_desc[:10]]
        worst10_dts = [datetime.strptime(sub_d[i], "%Y-%m-%d").date() for i in order_asc[:10]]
        clustered = sum(
            1 for bd in best10_dts
            if any(abs((bd - wd).days) <= 14 for wd in worst10_dts)
        )

        out[key] = {
            "years": int(yrs),
            "start_date": sub_d[0],
            "end_date": sub_d[-1],
            "stayed_invested": _cagr_and_val(sub_r),
            "missed_5": _drop_top(5),
            "missed_10": _drop_top(10),
            "missed_20": _drop_top(20),
            "best_near_worst_count": clustered,
        }
    return out


def _compute_conditional_history(dates: list, closes: np.ndarray, dds: np.ndarray, vol20: np.ndarray) -> dict:
    """
    v1 Conditional History Engine:
    Matches today's (Drawdown Band x Volatility Tercile) against historical sessions
    and summarizes subsequent 1Y, 3Y, 5Y CAGR ranges with effective independent periods.
    """
    valid_vol = vol20[~np.isnan(vol20)]
    if len(valid_vol) < 500:
        return {"available": False}

    v_p33 = float(np.percentile(valid_vol, 33.3))
    v_p67 = float(np.percentile(valid_vol, 66.7))

    def dd_band(v):
        if v > -5.0:
            return "0% to -5% from Peak"
        if v > -10.0:
            return "-5% to -10% Pullback"
        if v > -20.0:
            return "-10% to -20% Correction"
        return "Beyond -20% Bear Phase"

    def vol_band(v):
        if np.isnan(v):
            return None
        if v < v_p33:
            return "Calm Volatility (Bottom Third)"
        if v <= v_p67:
            return "Moderate Volatility (Middle Third)"
        return "Elevated Volatility (Top Third)"

    cur_dd_b = dd_band(float(dds[-1]))
    cur_vol_b = vol_band(float(vol20[-1]))
    if not cur_vol_b:
        return {"available": False}

    matching_indices = [
        i for i in range(len(closes))
        if dd_band(float(dds[i])) == cur_dd_b and vol_band(float(vol20[i])) == cur_vol_b
    ]

    horizons = {}
    for key, td_fwd, yrs in [("1y", 252, 1.0), ("3y", 756, 3.0), ("5y", 1260, 5.0)]:
        valid_i = [i for i in matching_indices if i + td_fwd < len(closes)]
        if not valid_i:
            horizons[key] = {"suppressed": True, "effective_periods": 0}
            continue
        # Count effective non-overlapping independent periods (spaced >= td_fwd/2 apart)
        indep = []
        last_i = -999999
        min_gap = max(63, td_fwd // 2)
        for idx in valid_i:
            if idx - last_i >= min_gap:
                indep.append(idx)
                last_i = idx
        if len(indep) < 3:
            horizons[key] = {"suppressed": True, "effective_periods": len(indep), "total_sessions": len(valid_i)}
            continue
        fwd_cagrs = [
            (((float(closes[i + td_fwd]) / float(closes[i])) ** (1.0 / yrs)) - 1.0) * 100.0
            for i in valid_i
        ]
        stats = _quantiles(fwd_cagrs)
        stats["suppressed"] = False
        stats["total_sessions"] = len(valid_i)
        stats["effective_periods"] = len(indep)
        horizons[key] = stats

    return {
        "available": True,
        "state_label": f"{cur_dd_b} + {cur_vol_b}",
        "drawdown_band": cur_dd_b,
        "volatility_band": cur_vol_b,
        "horizons": horizons,
    }




def _compute_vol_cone(rets: np.ndarray) -> list:
    """
    Computes annualized realized volatility cone across 1M (21d), 3M (63d),
    6M (126d), and 12M (252d) rolling windows.
    """
    specs = [("1M", 21), ("3M", 63), ("6M", 126), ("12M", 252)]
    out = []
    n = len(rets)
    for lbl, w in specs:
        if n < w + 20:
            continue
        # Strided rolling std for speed
        vols = []
        step = 1 if w <= 63 else 2
        for i in range(w, n + 1, step):
            vols.append(float(np.std(rets[i - w:i], ddof=1) * math.sqrt(252) * 100.0))
        cur_v = float(np.std(rets[-w:], ddof=1) * math.sqrt(252) * 100.0)
        a = np.array(vols, dtype=float)
        out.append({
            "window": lbl,
            "days": w,
            "current": round(cur_v, 1),
            "min": round(float(np.min(a)), 1),
            "p25": round(float(np.percentile(a, 25)), 1),
            "median": round(float(np.median(a)), 1),
            "p75": round(float(np.percentile(a, 75)), 1),
            "max": round(float(np.max(a)), 1),
            "percentile": _pctile_rank(a, cur_v),
        })
    return out


def _compute_risk_adjusted(dates: list, closes: np.ndarray, rets: np.ndarray, rf_ann: float = 6.5) -> dict:
    """
    Computes 1Y, 3Y, 5Y Sharpe, Sortino, and Max Drawdown using an explicit
    annualized risk-free rate assumption (default 6.5% T-Bill proxy).
    """
    rf_daily = (1.0 + rf_ann / 100.0) ** (1.0 / 252.0) - 1.0
    horizons = {}
    for key, td, yrs in [("1y", 252, 1.0), ("3y", 756, 3.0), ("5y", 1260, 5.0)]:
        if len(rets) < td:
            continue
        sub_r = rets[-td:]
        sub_c = closes[-(td + 1):]
        cagr = ((float(sub_c[-1]) / float(sub_c[0])) ** (1.0 / yrs) - 1.0) * 100.0
        vol_ann = float(np.std(sub_r, ddof=1) * math.sqrt(252) * 100.0)
        sharpe = round((cagr - rf_ann) / vol_ann, 2) if vol_ann > 0 else None

        down = np.minimum(0.0, sub_r - rf_daily)
        down_dev = float(np.sqrt(np.mean(down ** 2)) * math.sqrt(252) * 100.0)
        sortino = round((cagr - rf_ann) / down_dev, 2) if down_dev > 0 else None

        peaks = np.maximum.accumulate(sub_c)
        max_dd = round(float(np.min((sub_c - peaks) / peaks * 100.0)), 2)

        horizons[key] = {
            "years": int(yrs),
            "cagr_pct": round(cagr, 2),
            "vol_ann_pct": round(vol_ann, 1),
            "sharpe": sharpe,
            "sortino": sortino,
            "max_dd_pct": max_dd,
        }

    # Best & worst calendar months across full history
    by_m = defaultdict(list)
    for d, c in zip(dates, closes):
        by_m[d[:7]].append(float(c))
    m_keys = sorted(by_m.keys())
    best_m = worst_m = None
    for idx in range(1, len(m_keys)):
        prev_c = by_m[m_keys[idx - 1]][-1]
        cur_c = by_m[m_keys[idx]][-1]
        if prev_c > 0:
            mp = round((cur_c - prev_c) / prev_c * 100.0, 2)
            if best_m is None or mp > best_m["pct"]:
                best_m = {"month": m_keys[idx], "pct": mp}
            if worst_m is None or mp < worst_m["pct"]:
                worst_m = {"month": m_keys[idx], "pct": mp}

    return {
        "risk_free_rate_pct": rf_ann,
        "horizons": horizons,
        "best_month": best_m,
        "worst_month": worst_m,
    }


def compute_long_history(archive_rows: list, snapshots: list) -> dict:
    # Merge archive [date, close] with newer snapshots
    merged = {}
    for row in archive_rows or []:
        if isinstance(row, (list, tuple)) and len(row) >= 2 and row[1]:
            merged[str(row[0])[:10]] = float(row[1])
    for s in snapshots or []:
        if s.get("date") and s.get("close"):
            merged[str(s["date"])[:10]] = float(s["close"])

    if len(merged) < 260:
        return {"available": False, "sessions": len(merged)}

    dates = sorted(merged.keys())
    closes = np.array([merged[d] for d in dates], dtype=float)
    rets = (closes[1:] / closes[:-1]) - 1.0
    rets_pct = rets * 100.0

    # Rolling 20D & 60D annualized realized volatility
    vol20 = np.full(len(closes), np.nan)
    vol60 = np.full(len(closes), np.nan)
    for i in range(20, len(closes)):
        vol20[i] = float(np.std(rets[i - 20:i], ddof=1) * math.sqrt(252) * 100.0)
    for i in range(60, len(closes)):
        vol60[i] = float(np.std(rets[i - 60:i], ddof=1) * math.sqrt(252) * 100.0)

    valid_v20 = vol20[~np.isnan(vol20)]
    valid_v60 = vol60[~np.isnan(vol60)]
    cur_v20 = round(float(vol20[-1]), 1) if not np.isnan(vol20[-1]) else None
    cur_v60 = round(float(vol60[-1]), 1) if not np.isnan(vol60[-1]) else None
    v20_pctile = _pctile_rank(valid_v20, cur_v20) if cur_v20 is not None else None
    v60_pctile = _pctile_rank(valid_v60, cur_v60) if cur_v60 is not None else None
    exp_1sig_m = round(cur_v20 / math.sqrt(12.0), 2) if cur_v20 is not None else None

    # Tail-risk counts across full history
    tail_2_cnt = int(np.sum(np.abs(rets_pct) >= 2.0))
    tail_3_cnt = int(np.sum(np.abs(rets_pct) >= 3.0))
    best_i = int(np.argmax(rets_pct))
    worst_i = int(np.argmin(rets_pct))

    peaks = np.maximum.accumulate(closes)
    dds = (closes - peaks) / peaks * 100.0

    years_cov = round(
        (datetime.strptime(dates[-1], "%Y-%m-%d") - datetime.strptime(dates[0], "%Y-%m-%d")).days / 365.25, 1
    )

    return {
        "available": True,
        "meta": {
            "start_date": dates[0],
            "end_date": dates[-1],
            "total_sessions": len(dates),
            "years_covered": years_cov,
        },
        "percentiles": {
            "vol_20d_ann": cur_v20,
            "vol_60d_ann": cur_v60,
            "vol_20d_percentile": v20_pctile,
            "vol_60d_percentile": v60_pctile,
            "expected_1sigma_monthly_pct": exp_1sig_m,
        },
        "tail_risk": {
            "days_beyond_2pct": tail_2_cnt,
            "pct_beyond_2pct": round(tail_2_cnt / len(rets_pct) * 100.0, 2),
            "days_beyond_3pct": tail_3_cnt,
            "pct_beyond_3pct": round(tail_3_cnt / len(rets_pct) * 100.0, 2),
            "best_day": {"date": dates[best_i + 1], "pct": round(float(rets_pct[best_i]), 2)},
            "worst_day": {"date": dates[worst_i + 1], "pct": round(float(rets_pct[worst_i]), 2)},
        },
        "drawdown_tracker": _compute_drawdown_tracker(dates, closes),
        "rolling_returns": _compute_rolling_returns(dates, closes),
        "missing_best_days": _compute_missing_best_days(dates, closes),
        "vol_cone": _compute_vol_cone(rets),
        "risk_adjusted": _compute_risk_adjusted(dates, closes, rets, rf_ann=6.5),
        "conditional_history": _compute_conditional_history(dates, closes, dds, vol20),
    }
