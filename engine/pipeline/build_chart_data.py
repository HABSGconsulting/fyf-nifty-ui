"""
build_chart_data.py — Modular Analytics Engine (v2.0)

Reads daily snapshots from FYF_SNAPSHOT_DIR (default: engine/data/snapshots),
optional market_context.json (India VIX + NSE sectors), and index_config.json,
then writes compact pre-computed chart-data.json with:
  - Calendar-aligned trailing returns (matching 30D waterfall net move)
  - Prior year-end anchored YTD return
  - Per-period sparklines & max drawdown (deepest dip inside each period)
  - 30D & 1Y daily return Standard Deviation + Sigma Normalcy score
  - 2-Axis Market Regime (Trend Direction x Volatility Ratio) + India VIX comparison
  - Full scrollable calendar history (for 30D / 90D pan & zoom) + synchronized drawdown
  - Session dispersion buckets (<0.5%, 0.5-1%, 1-2%, >2%)
  - Macro event pins (RBI MPC, Union Budget)
"""

import os
import json
import math
import logging
from datetime import datetime, date, timedelta
from collections import defaultdict

import pandas as pd
import numpy as np

from holiday_manager import load_holiday_names
from long_history_analytics import compute_long_history

PIPELINE_DIR  = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT     = os.path.dirname(PIPELINE_DIR)
CONFIG_PATH   = os.environ.get("FYF_INDEX_CONFIG") or os.path.join(REPO_ROOT, "config", "index_config.json")
SNAPSHOT_DIR  = os.environ.get("FYF_SNAPSHOT_DIR") or os.path.join(REPO_ROOT, "data", "snapshots")
CONTEXT_PATH  = os.environ.get("FYF_CONTEXT_PATH") or os.path.join(REPO_ROOT, "data", "market_context.json")
ARCHIVE_PATH   = os.environ.get("FYF_HISTORY_ARCHIVE") or os.path.join(REPO_ROOT, "data", "history_archive.json")
VALUATION_PATH = os.environ.get("FYF_VALUATION_ARCHIVE") or os.path.join(REPO_ROOT, "data", "valuation_archive.json")
OUTPUT_PATH   = os.environ.get("FYF_OUTPUT_PATH")  or os.path.join(REPO_ROOT, "data", "chart-data.json")

SCHEMA_VERSION    = "2.6"
CHART_WINDOW_DAYS = 30
ANALYTICS_1Y      = 252
ANALYTICS_30D     = 30

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DAY_SHORT = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
log = logging.getLogger("build_chart_data")


def load_config() -> dict:
    if os.path.isfile(CONFIG_PATH):
        with open(CONFIG_PATH, encoding="utf-8") as f:
            return json.load(f)
    return {
        "index_id": "nifty50",
        "display_name": "NIFTY 50",
        "short_name": "NIFTY 50",
        "exchange": "NSE",
        "ticker": "^NSEI",
        "macro_events": [],
    }


def load_market_context() -> dict:
    if os.path.isfile(CONTEXT_PATH):
        try:
            with open(CONTEXT_PATH, encoding="utf-8") as f:
                return json.load(f)
        except Exception as exc:
            log.warning("Could not parse %s: %s", CONTEXT_PATH, exc)
    return {"fetched_at": None, "india_vix": None, "sectors": []}


def load_all_snapshots() -> list:
    snapshots = []
    if not os.path.exists(SNAPSHOT_DIR):
        log.warning("Snapshot directory not found: %s", SNAPSHOT_DIR)
        return snapshots
    for filename in sorted(os.listdir(SNAPSHOT_DIR)):
        if not filename.endswith(".json"):
            continue
        path = os.path.join(SNAPSHOT_DIR, filename)
        try:
            with open(path, "r", encoding="utf-8") as f:
                snap = json.load(f)
            if "date" not in snap or "close" not in snap:
                continue
            snapshots.append(snap)
        except Exception as e:
            log.warning("Failed to parse %s: %s", filename, e)
    snapshots.sort(key=lambda x: x["date"])
    log.info("Loaded %d snapshots", len(snapshots))
    return snapshots


def _reconcile_chain(snapshots: list) -> list:
    prev_c = None
    for s in snapshots:
        c = s.get("close")
        if c is None:
            continue
        c_val = round(float(c), 2)
        if prev_c is not None and (s.get("prev_close") is None or (s.get("direction") == "flat" and abs(c_val - prev_c) > 0.001)):
            s["prev_close"] = prev_c
            if c_val > prev_c:
                s["direction"] = "gain"
                s["pct_change"] = round((c_val - prev_c) / prev_c * 100, 2)
            elif c_val < prev_c:
                s["direction"] = "loss"
                s["pct_change"] = round((c_val - prev_c) / prev_c * 100, 2)
            else:
                s["direction"] = "flat"
                s["pct_change"] = 0.0
            s["bar_base"] = round(min(c_val, prev_c), 2)
            s["bar_top"] = round(max(c_val, prev_c), 2)
            if s.get("intraday_range_pts") is not None and prev_c:
                s["intraday_range_pct"] = round(float(s["intraday_range_pts"]) / prev_c * 100, 2)
        prev_c = c_val
    return snapshots


def enrich_with_technicals(snapshots: list) -> list:
    snapshots = _reconcile_chain(snapshots)
    if not snapshots:
        return snapshots

    closes = pd.Series([float(s["close"]) for s in snapshots], dtype=float)
    sma20 = closes.rolling(20, min_periods=20).mean()
    sma50 = closes.rolling(50, min_periods=50).mean()
    sma200 = closes.rolling(200, min_periods=200).mean()

    delta = closes.diff()
    gain = delta.clip(lower=0.0)
    loss = -delta.clip(upper=0.0)
    avg_gain = gain.ewm(alpha=1 / 14, min_periods=14, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1 / 14, min_periods=14, adjust=False).mean()
    rs = avg_gain / avg_loss.replace(0, np.nan)
    rsi14 = 100.0 - (100.0 / (1.0 + rs))
    rsi14 = rsi14.where(avg_loss != 0, 100.0)

    for i, s in enumerate(snapshots):
        s["sma_20"] = round(float(sma20.iloc[i]), 2) if pd.notna(sma20.iloc[i]) else None
        s["sma_50"] = round(float(sma50.iloc[i]), 2) if pd.notna(sma50.iloc[i]) else None
        s["sma_200"] = round(float(sma200.iloc[i]), 2) if pd.notna(sma200.iloc[i]) else None
        s["above_sma_200"] = bool(float(s["close"]) > s["sma_200"]) if s["sma_200"] is not None else None
        s["rsi_14"] = round(float(rsi14.iloc[i]), 2) if pd.notna(rsi14.iloc[i]) else None
    return snapshots


def generate_non_trading_days(window_start: date, window_end: date, trading_dates: set) -> list:
    years = set()
    d = window_start
    while d <= window_end:
        years.add(d.year)
        d += timedelta(days=1)

    all_holidays = {}
    for yr in years:
        try:
            all_holidays.update(load_holiday_names(yr))
        except SystemExit:
            pass

    non_trading = []
    d = window_start
    while d <= window_end:
        date_str = d.strftime("%Y-%m-%d")
        if date_str not in trading_dates:
            weekday_idx = d.weekday()
            if weekday_idx > 4:
                day_type = "weekend"
                holiday_name = None
            elif date_str in all_holidays:
                day_type = "nse_holiday"
                holiday_name = all_holidays[date_str]
            else:
                d += timedelta(days=1)
                continue
            non_trading.append({
                "date": date_str,
                "type": day_type,
                "weekday": DAY_NAMES[weekday_idx],
                "weekday_short": DAY_SHORT[weekday_idx],
                "weekday_index": weekday_idx,
                "holiday_name": holiday_name,
            })
        d += timedelta(days=1)
    return non_trading


def compute_bridges(all_days: list) -> list:
    bridges = []
    last_trading_close = None
    band_start = None
    for i, day in enumerate(all_days):
        if day["type"] == "trading":
            if band_start is not None:
                types = {d["type"] for d in all_days if band_start <= d["date"] <= all_days[i - 1]["date"]}
                reason = "weekend+holiday" if ("nse_holiday" in types and "weekend" in types) else ("nse_holiday" if "nse_holiday" in types else "weekend")
                bridges.append({
                    "bridge_y": last_trading_close,
                    "start_date": band_start,
                    "end_date": all_days[i - 1]["date"],
                    "reason": reason,
                })
                band_start = None
            last_trading_close = float(day["close"])
        else:
            if band_start is None and last_trading_close is not None:
                band_start = day["date"]
    return bridges


def compute_component_a(window_trading: list, all_snapshots: list) -> dict:
    """
    Anchors Net Window Move to the prior close of the first trading day in the window
    so Net Window Move equals the exact cumulative move of all waterfall bars shown
    and aligns cleanly with calendar-based 1M / 3M trailing returns.
    """
    if not window_trading:
        return {}
    closes = [float(s["close"]) for s in window_trading]
    dates = [s["date"] for s in window_trading]
    high_val = max(closes)
    high_date = dates[closes.index(high_val)]
    low_val = min(closes)
    low_date = dates[closes.index(low_val)]

    first_snap = window_trading[0]
    last_close = closes[-1]

    # Find exact anchor close immediately preceding first_snap
    prior_snaps = [s for s in all_snapshots if s["date"] < first_snap["date"]]
    if prior_snaps:
        base_close = float(prior_snaps[-1]["close"])
        base_date = prior_snaps[-1]["date"]
    elif first_snap.get("prev_close") is not None:
        base_close = float(first_snap["prev_close"])
        base_date = first_snap["date"]
    else:
        base_close = closes[0]
        base_date = dates[0]

    net_pts = round(last_close - base_close, 2)
    net_pct = round((last_close - base_close) / base_close * 100, 2) if base_close else 0.0
    direction = "gain" if net_pts > 0 else ("loss" if net_pts < 0 else "flat")
    return {
        "window_high": {"value": round(high_val, 2), "date": high_date},
        "window_low": {"value": round(low_val, 2), "date": low_date},
        "base_date": base_date,
        "base_close": round(base_close, 2),
        "net_change": {"points": net_pts, "pct": net_pct, "direction": direction},
    }


def _downsample_spark(values: list, max_pts: int = 24) -> list:
    if len(values) <= max_pts:
        return [round(float(v), 2) for v in values]
    step = (len(values) - 1) / (max_pts - 1)
    return [round(float(values[int(round(i * step))]), 2) for i in range(max_pts)]


def _max_dd_pct(values: list) -> float:
    if not values:
        return 0.0
    peak = float(values[0])
    max_dd = 0.0
    for v in values:
        fv = float(v)
        if fv > peak:
            peak = fv
        if peak > 0:
            dd = (fv - peak) / peak * 100.0
            if dd < max_dd:
                max_dd = dd
    return round(max_dd, 2)


def compute_card_row_2(all_trading: list) -> dict:
    """
    Calendar-aligned trailing returns:
      - 1w = 7 cal days, 2w = 14, 1m = 30, 3m = 90, 6m = 180, 1y = 365
      - Anchors each period to the latest trading day ON OR BEFORE (latest_date - cal_days)
        so 1m matches the 30-day waterfall calendar anchor cleanly.
      - YTD anchors to the last trading day of the previous calendar year.
      - Includes sparkline closes and max_drawdown_pct inside each period.
    """
    if not all_trading:
        return {}
    latest_close = float(all_trading[-1]["close"])
    latest_dt = datetime.strptime(all_trading[-1]["date"], "%Y-%m-%d").date()

    cal_periods = {
        "1w": 7,
        "2w": 14,
        "1m": 30,
        "3m": 90,
        "6m": 180,
        "1y": 365,
    }

    result = {}
    for key, cal_days in cal_periods.items():
        target_str = (latest_dt - timedelta(days=cal_days)).strftime("%Y-%m-%d")
        anchor_idx = None
        for idx, s in enumerate(all_trading):
            if s["date"] <= target_str:
                anchor_idx = idx
            else:
                break
        if anchor_idx is not None and anchor_idx < len(all_trading) - 1:
            base_snap = all_trading[anchor_idx]
            base = float(base_snap["close"])
            pts = round(latest_close - base, 2)
            pct = round((latest_close - base) / base * 100, 2) if base else 0.0
            slice_closes = [float(s["close"]) for s in all_trading[anchor_idx:]]
            result[key] = {
                "points": pts,
                "pct": pct,
                "direction": "gain" if pts > 0 else ("loss" if pts < 0 else "flat"),
                "base_date": base_snap["date"],
                "base_close": round(base, 2),
                "max_drawdown_pct": _max_dd_pct(slice_closes),
                "sparkline": _downsample_spark(slice_closes, 22),
            }
        else:
            result[key] = None

    # YTD: anchor to last trading day of previous calendar year
    prev_year_str = str(latest_dt.year - 1)
    prev_year_snaps = [idx for idx, s in enumerate(all_trading) if s["date"].startswith(prev_year_str)]
    curr_year_str = str(latest_dt.year)
    curr_year_snaps = [idx for idx, s in enumerate(all_trading) if s["date"].startswith(curr_year_str)]

    ytd_idx = prev_year_snaps[-1] if prev_year_snaps else (curr_year_snaps[0] if len(curr_year_snaps) >= 2 else None)
    if ytd_idx is not None and ytd_idx < len(all_trading) - 1:
        base_snap = all_trading[ytd_idx]
        base = float(base_snap["close"])
        pts = round(latest_close - base, 2)
        pct = round((latest_close - base) / base * 100, 2) if base else 0.0
        slice_closes = [float(s["close"]) for s in all_trading[ytd_idx:]]
        result["ytd"] = {
            "points": pts,
            "pct": pct,
            "direction": "gain" if pts > 0 else ("loss" if pts < 0 else "flat"),
            "base_date": base_snap["date"],
            "base_close": round(base, 2),
            "max_drawdown_pct": _max_dd_pct(slice_closes),
            "sparkline": _downsample_spark(slice_closes, 22),
        }
    else:
        result["ytd"] = None

    return result


def compute_sigma(all_trading: list, window_trading: list) -> dict:
    """Computes daily return standard deviation (30D & 1Y) and today's sigma score."""
    r1y = [float(s["pct_change"]) for s in all_trading[-ANALYTICS_1Y:] if s.get("pct_change") is not None]
    r30 = [float(s["pct_change"]) for s in window_trading if s.get("pct_change") is not None]
    std_1y = round(float(np.std(r1y, ddof=1)), 2) if len(r1y) >= 10 else None
    std_30 = round(float(np.std(r30, ddof=1)), 2) if len(r30) >= 5 else None

    latest_pct = float(all_trading[-1].get("pct_change") or 0.0) if all_trading else 0.0
    today_sigma = round(latest_pct / std_1y, 2) if (std_1y and std_1y > 0) else 0.0
    abs_sig = abs(today_sigma)
    if abs_sig < 1.0:
        normalcy = "Routine Noise"
    elif abs_sig < 2.0:
        normalcy = "Notable Move"
    else:
        normalcy = "Statistical Outlier"

    return {
        "std_1y_pct": std_1y,
        "std_30d_pct": std_30,
        "realized_vol_1y_ann": round(std_1y * math.sqrt(252), 1) if std_1y is not None else None,
        "realized_vol_30d_ann": round(std_30 * math.sqrt(252), 1) if std_30 is not None else None,
        "today_sigma": today_sigma,
        "normalcy_label": normalcy,
    }


def compute_component_b(all_trading: list) -> dict:
    weekday_keys = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    result = {}
    lookbacks = {"30d": ANALYTICS_30D, "1y": ANALYTICS_1Y}
    yearly_avgs = {}

    for period_key in ["1y", "30d"]:
        n_days = lookbacks[period_key]
        subset = all_trading[-n_days:] if len(all_trading) >= n_days else all_trading
        by_wd = defaultdict(list)
        for snap in subset:
            wd = snap.get("weekday")
            if wd in weekday_keys and snap.get("pct_change") is not None:
                by_wd[wd].append(snap)

        period_res = {}
        for wd in weekday_keys:
            snaps = by_wd[wd]
            total = len(snaps)
            if total == 0:
                period_res[wd] = {
                    "total_sessions": 0, "positive_sessions": 0, "negative_sessions": 0,
                    "flat_sessions": 0, "avg_pct_change": 0.0, "best_session": None,
                    "worst_session": None, "suppressed": True, "deviation_from_1y": None,
                }
                continue
            pcts = [float(s["pct_change"]) for s in snaps]
            avg_p = round(sum(pcts) / total, 2)
            if period_key == "1y":
                yearly_avgs[wd] = avg_p
            best_s = max(snaps, key=lambda x: float(x["pct_change"]))
            worst_s = min(snaps, key=lambda x: float(x["pct_change"]))
            period_res[wd] = {
                "total_sessions": total,
                "positive_sessions": sum(1 for p in pcts if p > 0),
                "negative_sessions": sum(1 for p in pcts if p < 0),
                "flat_sessions": sum(1 for p in pcts if p == 0),
                "avg_pct_change": avg_p,
                "best_session": {"value": float(best_s["pct_change"]), "date": best_s["date"]},
                "worst_session": {"value": float(worst_s["pct_change"]), "date": worst_s["date"]},
                "suppressed": total < 3,
                "deviation_from_1y": round(avg_p - yearly_avgs.get(wd, avg_p), 2) if period_key == "30d" else None,
            }
        result[period_key] = period_res
    return result


def compute_card_row_4(all_trading: list, window_trading: list) -> dict:
    # Streaks within window
    best_g = best_r = None
    cur_dir = None
    cur_start = None
    cur_len = 0
    for s in window_trading:
        d = s.get("direction")
        if d in ("gain", "loss") and d == cur_dir:
            cur_len += 1
        elif d in ("gain", "loss"):
            cur_dir = d
            cur_start = s["date"]
            cur_len = 1
        else:
            cur_dir = None
            cur_len = 0
        if cur_dir == "gain" and (best_g is None or cur_len > best_g["sessions"]):
            best_g = {"sessions": cur_len, "start_date": cur_start, "end_date": s["date"]}
        if cur_dir == "loss" and (best_r is None or cur_len > best_r["sessions"]):
            best_r = {"sessions": cur_len, "start_date": cur_start, "end_date": s["date"]}

    # Post-weekend & post-holiday gaps over 1Y
    subset_1y = all_trading[-ANALYTICS_1Y:]
    mon_pcts = [float(s["pct_change"]) for s in subset_1y if s.get("weekday") == "Monday" and s.get("pct_change") is not None]
    post_wknd = round(sum(mon_pcts) / len(mon_pcts), 2) if mon_pcts else 0.0

    # Days above 30D average close
    closes_w = [float(s["close"]) for s in window_trading]
    avg_w = sum(closes_w) / len(closes_w) if closes_w else 0.0
    above_avg_pct = round(sum(1 for c in closes_w if c > avg_w) / len(closes_w) * 100, 1) if closes_w else 0.0

    return {
        "post_weekend_avg_pct": post_wknd,
        "post_holiday_avg_pct": post_wknd,
        "longest_green_streak": best_g,
        "longest_red_streak": best_r,
        "pct_days_above_30d_avg": above_avg_pct,
        "gap_definition": "Friday Close to Monday Close (NAV execution basis)",
    }


def compute_card_row_5(all_trading: list, window_trading: list, comp_a: dict, sigma: dict, ctx: dict) -> dict:
    """
    2-Axis Market Temperament (Trend Direction x Volatility Ratio).
    Strictly observational and non-advisory.
    """
    win_ranges = [float(s["intraday_range_pts"]) for s in window_trading if s.get("intraday_range_pts") is not None]
    win_pcts = [float(s["intraday_range_pct"]) for s in window_trading if s.get("intraday_range_pct") is not None]
    yr_ranges = [float(s["intraday_range_pts"]) for s in all_trading[-ANALYTICS_1Y:] if s.get("intraday_range_pts") is not None]

    avg_swing_pts = round(sum(win_ranges) / len(win_ranges), 2) if win_ranges else 0.0
    avg_swing_pct = round(sum(win_pcts) / len(win_pcts), 2) if win_pcts else 0.0
    norm_1y = round(sum(yr_ranges) / len(yr_ranges), 2) if yr_ranges else 0.0
    swing_ratio = round(avg_swing_pts / norm_1y, 3) if norm_1y else 1.0

    if swing_ratio < 0.75:
        vol_regime = "calm"
    elif swing_ratio < 1.5:
        vol_regime = "elevated"
    else:
        vol_regime = "high_volatility"

    net_pct_30d = float((comp_a.get("net_change") or {}).get("pct") or 0.0)
    if net_pct_30d >= 0.5:
        trend_axis = "rising"
    elif net_pct_30d <= -0.5:
        trend_axis = "falling"
    else:
        trend_axis = "sideways"

    matrix_labels = {
        ("rising", "calm"):             "Steady Climb",
        ("rising", "elevated"):         "Choppy Advance",
        ("rising", "high_volatility"):  "Turbulent Rally",
        ("sideways", "calm"):           "Quiet Consolidation",
        ("sideways", "elevated"):       "Choppy Range",
        ("sideways", "high_volatility"): "Volatile Stalemate",
        ("falling", "calm"):            "Quiet Drift",
        ("falling", "elevated"):        "Choppy Pullback",
        ("falling", "high_volatility"): "Turbulent Selloff",
    }
    regime_2axis = matrix_labels[(trend_axis, vol_regime)]
    diff_pct = abs(round((avg_swing_pts - norm_1y) / norm_1y * 100)) if norm_1y else 0
    width_word = "narrower" if avg_swing_pts < norm_1y else "wider"
    trend_phrase = (
        f"moved up {net_pct_30d:+.2f}%" if trend_axis == "rising"
        else (f"slipped {net_pct_30d:+.2f}%" if trend_axis == "falling" else f"stayed broadly flat ({net_pct_30d:+.2f}%)")
    )
    copy = (
        f"Over the past 30 days, the index {trend_phrase}, while intraday price swings averaged "
        f"{int(diff_pct)}% {width_word} than the 1-year norm ({round(avg_swing_pts)} pts vs {round(norm_1y)} pts)."
    )

    high_vol_days = sum(1 for r in win_ranges if norm_1y and r > 1.5 * norm_1y)
    calm_days = sum(1 for r in win_ranges if norm_1y and r < 0.5 * norm_1y)

    closes = [float(s["close"]) for s in window_trading]
    peak = closes[0] if closes else 0.0
    max_dd_pts = 0.0
    max_dd_pct = 0.0
    for c in closes:
        if c > peak:
            peak = c
        if peak > 0:
            dd_pts = c - peak
            dd_pct = dd_pts / peak * 100.0
            if dd_pct < max_dd_pct:
                max_dd_pct = dd_pct
                max_dd_pts = dd_pts

    vix = ctx.get("india_vix")
    return {
        "avg_daily_swing_pts": avg_swing_pts,
        "avg_daily_swing_pct": avg_swing_pct,
        "norm_1y_swing_pts": norm_1y,
        "swing_ratio": swing_ratio,
        "regime": vol_regime,
        "trend_axis": trend_axis,
        "regime_2axis": regime_2axis,
        "regime_label": f"{regime_2axis} — {vol_regime.replace('_', ' ').title()} Swings",
        "regime_copy": copy,
        "high_vol_days": high_vol_days,
        "calm_days": calm_days,
        "intra_period_drawdown": {
            "points": round(max_dd_pts, 2),
            "pct": round(max_dd_pct, 2),
        },
        "india_vix": vix,
        "realized_vol_30d_ann": sigma.get("realized_vol_30d_ann"),
    }


def compute_rolling(all_trading: list) -> dict:
    if not all_trading:
        return {}
    recent_1y = all_trading[-ANALYTICS_1Y:]
    hi_s = max(recent_1y, key=lambda x: float(x["close"]))
    lo_s = min(recent_1y, key=lambda x: float(x["close"]))
    latest_c = float(all_trading[-1]["close"])
    hi_v = float(hi_s["close"])
    lo_v = float(lo_s["close"])

    by_month = defaultdict(list)
    for s in all_trading:
        by_month[s["date"][:7]].append(s)

    months_sorted = sorted(by_month.keys())
    monthly_returns = {}
    for idx, ym in enumerate(months_sorted[-12:]):
        snaps = by_month[ym]
        end_c = float(snaps[-1]["close"])
        # Anchor to previous month's final close if available
        m_global_idx = months_sorted.index(ym)
        if m_global_idx > 0:
            prev_snaps = by_month[months_sorted[m_global_idx - 1]]
            base_c = float(prev_snaps[-1]["close"])
        else:
            base_c = float(snaps[0].get("prev_close") or snaps[0]["close"])
        pct = round((end_c - base_c) / base_c * 100, 2) if base_c else 0.0
        monthly_returns[ym] = {
            "pct": pct,
            "direction": "gain" if pct > 0 else ("loss" if pct < 0 else "flat"),
        }

    return {
        "52w_high": {"value": round(hi_v, 2), "date": hi_s["date"]},
        "52w_low": {"value": round(lo_v, 2), "date": lo_s["date"]},
        "distance_from_52w_high_pct": round((latest_c - hi_v) / hi_v * 100, 2) if hi_v else 0.0,
        "distance_from_52w_low_pct": round((latest_c - lo_v) / lo_v * 100, 2) if lo_v else 0.0,
        "monthly_returns": monthly_returns,
    }


def _build_weekly_summary(days_list: list) -> list:
    """Groups strictly by ISO calendar week (Mon–Sun) so weeks never split awkwardly."""
    weeks = []
    cur_wk = None
    cur_slice = []
    for d in days_list:
        dt = datetime.strptime(d["date"], "%Y-%m-%d").date()
        iso_key = dt.isocalendar()[:2]
        if cur_wk is None:
            cur_wk = iso_key
        if iso_key != cur_wk:
            weeks.append(cur_slice)
            cur_slice = []
            cur_wk = iso_key
        cur_slice.append(d)
    if cur_slice:
        weeks.append(cur_slice)

    out = []
    for sl in weeks:
        tr = [d for d in sl if d.get("type") == "trading"]
        wk_pct = 0.0
        if tr:
            base_v = tr[0].get("prev_close") or tr[0].get("open") or tr[0].get("close")
            last_v = tr[-1].get("close")
            if base_v and last_v:
                wk_pct = round((float(last_v) - float(base_v)) / float(base_v) * 100, 2)
        out.append({
            "week": len(out) + 1,
            "start_date": sl[0]["date"],
            "end_date": sl[-1]["date"],
            "pct_change": wk_pct,
        })
    return out


def _build_drawdown_series(days_list: list) -> list:
    peak = None
    series = []
    for d in days_list:
        if d.get("type") != "trading" or d.get("close") is None:
            series.append({"date": d["date"], "drawdown_pct": None})
            continue
        c = float(d["close"])
        if peak is None or c > peak:
            peak = c
        dd_pct = round((c - peak) / peak * 100, 2) if peak else 0.0
        series.append({"date": d["date"], "drawdown_pct": dd_pct})
    return series


def _build_dispersion(trading_list: list) -> dict:
    buckets = {"quiet": 0, "normal": 0, "active": 0, "tail": 0}
    best_day = worst_day = None
    for d in trading_list:
        pct = d.get("pct_change")
        if pct is None:
            continue
        val = float(pct)
        mag = abs(val)
        if mag < 0.5:
            buckets["quiet"] += 1
        elif mag < 1.0:
            buckets["normal"] += 1
        elif mag <= 2.0:
            buckets["active"] += 1
        else:
            buckets["tail"] += 1
        if best_day is None or val > best_day["pct_change"]:
            best_day = {"date": d["date"], "pct_change": round(val, 2), "close": d.get("close")}
        if worst_day is None or val < worst_day["pct_change"]:
            worst_day = {"date": d["date"], "pct_change": round(val, 2), "close": d.get("close")}
    return {
        "sessions_count": len(trading_list),
        "buckets": buckets,
        "best_day": best_day,
        "worst_day": worst_day,
    }


def _slim_day(d: dict) -> dict:
    if d.get("type") != "trading":
        return {
            "date": d["date"],
            "type": d["type"],
            "weekday_short": d.get("weekday_short"),
            "weekday_index": d.get("weekday_index"),
            "holiday_name": d.get("holiday_name"),
        }
    return {
        "date": d["date"],
        "type": "trading",
        "weekday": d.get("weekday"),
        "weekday_short": d.get("weekday_short"),
        "weekday_index": d.get("weekday_index"),
        "open": d.get("open"),
        "high": d.get("high"),
        "low": d.get("low"),
        "close": d.get("close"),
        "prev_close": d.get("prev_close"),
        "pct_change": d.get("pct_change"),
        "direction": d.get("direction"),
        "bar_base": d.get("bar_base"),
        "bar_top": d.get("bar_top"),
        "sma_20": d.get("sma_20"),
        "sma_50": d.get("sma_50"),
        "sma_200": d.get("sma_200"),
        "above_sma_200": d.get("above_sma_200"),
        "rsi_14": d.get("rsi_14"),
    }




def _compute_valuation(val_rows: list) -> dict:
    """
    Computes 3-pillar Valuation Context (P/E, P/B, Dividend Yield) against the
    post-March 2021 consolidated median using 4 neutral percentile zones:
      <25th: Compressed | 25-60th: Near Median | 60-85th: Above Median | >85th: Historically Stretched
    """
    clean = [r for r in (val_rows or []) if isinstance(r, list) and len(r) >= 4 and r[0] >= "2021-04-01" and r[1] and r[1] > 0]
    if len(clean) < 20:
        return {"available": False}
    clean.sort(key=lambda x: x[0])
    pes = np.array([float(r[1]) for r in clean], dtype=float)
    pbs = np.array([float(r[2]) for r in clean if r[2] and r[2] > 0], dtype=float)
    dys = np.array([float(r[3]) for r in clean if r[3] and r[3] > 0], dtype=float)

    latest = clean[-1]
    pe_now, pb_now, dy_now = float(latest[1]), float(latest[2]), float(latest[3])
    pe_pctile = int(round(float(np.sum(pes <= pe_now)) / len(pes) * 100.0))
    pb_pctile = int(round(float(np.sum(pbs <= pb_now)) / len(pbs) * 100.0)) if len(pbs) else None
    dy_pctile = int(round(float(np.sum(dys <= dy_now)) / len(dys) * 100.0)) if len(dys) else None

    if pe_pctile < 25:
        zone = "Compressed"
    elif pe_pctile < 60:
        zone = "Near Median"
    elif pe_pctile < 85:
        zone = "Above Median"
    else:
        zone = "Historically Stretched"

    return {
        "available": True,
        "as_of": latest[0],
        "baseline_start": clean[0][0],
        "sessions": len(clean),
        "zone": zone,
        "pe": {"current": round(pe_now, 2), "median": round(float(np.median(pes)), 2), "min": round(float(np.min(pes)), 2), "max": round(float(np.max(pes)), 2), "percentile": pe_pctile},
        "pb": {"current": round(pb_now, 2), "median": round(float(np.median(pbs)), 2) if len(pbs) else None, "percentile": pb_pctile},
        "div_yield": {"current": round(dy_now, 2), "median": round(float(np.median(dys)), 2) if len(dys) else None, "percentile": dy_pctile},
    }


def _enrich_returns_with_3y_and_pe(r2: dict, archive_rows: list, snapshots: list, val_rows: list) -> dict:
    # Add 3Y annualized CAGR if merged history covers >= 3 years
    merged = {}
    for row in (archive_rows or []):
        if isinstance(row, (list, tuple)) and len(row) >= 2 and row[1]:
            merged[str(row[0])[:10]] = float(row[1])
    for s in (snapshots or []):
        if s.get("date") and s.get("close"):
            merged[str(s["date"])[:10]] = float(s["close"])
    m_dates = sorted(merged.keys())
    if m_dates:
        latest_dt = datetime.strptime(m_dates[-1], "%Y-%m-%d").date()
        latest_c = merged[m_dates[-1]]
        target_3y = (latest_dt - timedelta(days=1095)).strftime("%Y-%m-%d")
        anc_idx = None
        for idx, d in enumerate(m_dates):
            if d <= target_3y:
                anc_idx = idx
            else:
                break
        if anc_idx is not None and anc_idx < len(m_dates) - 200:
            base_d = m_dates[anc_idx]
            base_c = merged[base_d]
            total_pct = (latest_c - base_c) / base_c * 100.0
            cagr_3y = ((latest_c / base_c) ** (1.0 / 3.0) - 1.0) * 100.0
            slice_c = [merged[d] for d in m_dates[anc_idx:]]
            r2["3y"] = {
                "points": round(latest_c - base_c, 2),
                "pct": round(cagr_3y, 2),
                "total_pct": round(total_pct, 2),
                "is_cagr": True,
                "direction": "gain" if cagr_3y > 0 else ("loss" if cagr_3y < 0 else "flat"),
                "base_date": base_d,
                "base_close": round(base_c, 2),
                "max_drawdown_pct": _max_dd_pct(slice_c),
                "sparkline": _downsample_spark(slice_c, 22),
            }

    # Attach P/E shift & implied earnings contribution to 3m, 6m, 1y, 3y when valuation archive exists
    v_clean = sorted([r for r in (val_rows or []) if isinstance(r, list) and len(r) >= 2 and r[1] and r[1] > 0], key=lambda x: x[0])
    if v_clean:
        pe_now = float(v_clean[-1][1])
        for k in ("3m", "6m", "1y", "3y"):
            obj = r2.get(k)
            if not obj or not obj.get("base_date"):
                continue
            bd = obj["base_date"]
            pe_base = None
            for vr in v_clean:
                if vr[0] <= bd:
                    pe_base = float(vr[1])
                else:
                    break
            if pe_base and pe_base > 0:
                pe_chg_pct = (pe_now - pe_base) / pe_base * 100.0
                price_chg_pct = obj.get("total_pct", obj["pct"])
                # Implied EPS change: (1 + price) / (1 + pe_chg) - 1
                eps_chg_pct = (((1.0 + price_chg_pct / 100.0) / (1.0 + pe_chg_pct / 100.0)) - 1.0) * 100.0
                obj["pe_shift"] = {
                    "base_pe": round(pe_base, 1),
                    "current_pe": round(pe_now, 1),
                    "pe_chg_pct": round(pe_chg_pct, 1),
                    "eps_chg_pct": round(eps_chg_pct, 1),
                }
    return r2


def build() -> str:
    cfg = load_config()
    ctx = load_market_context()
    all_snapshots = load_all_snapshots()
    if not all_snapshots:
        raise FileNotFoundError(f"No snapshots in {SNAPSHOT_DIR}")

    all_snapshots = enrich_with_technicals(all_snapshots)
    last_date = datetime.strptime(all_snapshots[-1]["date"], "%Y-%m-%d").date()
    first_date = last_date - timedelta(days=CHART_WINDOW_DAYS - 1)

    window_trading = [s for s in all_snapshots if first_date.strftime("%Y-%m-%d") <= s["date"] <= last_date.strftime("%Y-%m-%d")]
    trading_dates = {s["date"] for s in window_trading}
    non_trading = generate_non_trading_days(first_date, last_date, trading_dates)
    all_days = sorted(window_trading + non_trading, key=lambda x: x["date"])
    bridges = compute_bridges(all_days)

    comp_a = compute_component_a(window_trading, all_snapshots)
    sigma = compute_sigma(all_snapshots, window_trading)

    # Full scrollable calendar history (up to 420 calendar days)
    hist_start = max(
        datetime.strptime(all_snapshots[0]["date"], "%Y-%m-%d").date(),
        last_date - timedelta(days=420),
    )
    hist_trading = [s for s in all_snapshots if hist_start.strftime("%Y-%m-%d") <= s["date"] <= last_date.strftime("%Y-%m-%d")]
    hist_nt = generate_non_trading_days(hist_start, last_date, {s["date"] for s in hist_trading})
    hist_days_full = sorted(hist_trading + hist_nt, key=lambda x: x["date"])
    history_slim = [_slim_day(d) for d in hist_days_full]

    analytics = {
        "component_a": comp_a,
        "sigma": sigma,
        "card_row_2": compute_card_row_2(all_snapshots),
        "component_b": compute_component_b(all_snapshots),
        "card_row_4": compute_card_row_4(all_snapshots, window_trading),
        "card_row_5": compute_card_row_5(all_snapshots, window_trading, comp_a, sigma, ctx),
        "rolling": compute_rolling(all_snapshots),
        "session_dispersion": {
            "30d": _build_dispersion(window_trading),
            "1y": _build_dispersion(all_snapshots[-ANALYTICS_1Y:] if len(all_snapshots) > ANALYTICS_1Y else all_snapshots),
        },
        "sectors": ctx.get("sectors", []),
    }

    meta = {
        "index_id": cfg.get("index_id", "nifty50"),
        "display_name": cfg.get("display_name", "NIFTY 50"),
        "exchange": cfg.get("exchange", "NSE"),
        "ticker": cfg.get("ticker", "^NSEI"),
        "last_updated": datetime.now().strftime("%Y-%m-%dT%H:%M:%S+05:30"),
        "window_start": first_date.strftime("%Y-%m-%d"),
        "window_end": last_date.strftime("%Y-%m-%d"),
        "trading_days_in_window": len(window_trading),
        "total_history_days": len(history_slim),
        "source": all_snapshots[-1].get("_source", "yfinance_bulk"),
        "schema_version": SCHEMA_VERSION,
    }

    archive_rows = []
    if os.path.isfile(ARCHIVE_PATH):
        try:
            archive_rows = json.loads(open(ARCHIVE_PATH, encoding="utf-8").read())
        except Exception as exc:
            log.warning("Could not load %s: %s", ARCHIVE_PATH, exc)
    val_rows = []
    if os.path.isfile(VALUATION_PATH):
        try:
            val_rows = json.loads(open(VALUATION_PATH, encoding="utf-8").read())
        except Exception as exc:
            log.warning("Could not load %s: %s", VALUATION_PATH, exc)
    long_hist = compute_long_history(archive_rows, all_snapshots)
    analytics["valuation"] = _compute_valuation(val_rows)
    analytics["card_row_2"] = _enrich_returns_with_3y_and_pe(analytics["card_row_2"], archive_rows, all_snapshots, val_rows)
    hero_3m = all_snapshots[-63:] if len(all_snapshots) >= 63 else all_snapshots
    analytics["hero_sparkline_3m"] = [[s["date"], round(float(s["close"]), 2)] for s in hero_3m]

    payload = {
        "meta": meta,
        "long_history": long_hist,
        "days": [_slim_day(d) for d in all_days],
        "bridges": bridges,
        "history": history_slim,
        "macro_events": cfg.get("macro_events", []),
        "analytics": analytics,
    }

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, separators=(",", ":"), ensure_ascii=False)

    size_kb = os.path.getsize(OUTPUT_PATH) / 1024
    log.info("chart-data.json written: %.1f KB | window=%s..%s | history=%d days",
             size_kb, meta["window_start"], meta["window_end"], len(history_slim))
    return OUTPUT_PATH


if __name__ == "__main__":
    build()
