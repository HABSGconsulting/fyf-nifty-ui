#!/usr/bin/env python3
"""
futures_metrics.py — Implements Formulas F1–F15, Section 7 descriptive templates,
and builds latest.json, history.json, lifecycle.json, and derived_nifty_futures.csv.
"""
from __future__ import annotations

import csv
import json
import statistics
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

MONTH_ABBR = ("", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
MONTH_FULL = ("", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")


def load_repo_history(path: Path) -> list[dict]:
    rows = []
    with path.open("r", encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            rows.append({
                "effective_date": date.fromisoformat(r["effective_date"].strip()),
                "repo_rate_pct": float(r["repo_rate_pct"]),
                "source": (r.get("source") or "").strip(),
                "status": (r.get("status") or "").strip(),
            })
    rows.sort(key=lambda x: x["effective_date"])
    return rows


def repo_for_date(trade_date: date, repo_rows: list[dict]) -> tuple[float, date]:
    chosen = repo_rows[0]
    for r in repo_rows:
        if r["effective_date"] <= trade_date:
            chosen = r
        else:
            break
    return chosen["repo_rate_pct"], chosen["effective_date"]


def fmt_date_human(d: date) -> str:
    return f"{d.day} {MONTH_FULL[d.month]} {d.year}"


def fmt_date_short(d: date) -> str:
    return f"{d.strftime('%a')} {d.day} {MONTH_ABBR[d.month]} {d.year}"


def fmt_num(val: float, decimals: int = 2) -> str:
    return f"{val:,.{decimals}f}"


def compute_contract_metrics(
    trade_date: date,
    expiry_date: date,
    rank: int,
    settle_price: float,
    close_price: float,
    spot_close: float,
    open_interest: int,
    volume: int,
    lot_size: int,
    repo_rate_pct: float,
    div_yield_pct: float | None,
    prev_same_expiry_settle: float | None,
    settings: dict,
) -> dict:
    """Computes per-contract formulas F1–F4, F7, F9, F11, F14."""
    dte = (expiry_date - trade_date).days  # F1
    basis_pts = settle_price - spot_close  # F2
    basis_pct = (basis_pts / spot_close) * 100.0  # F3 (in %)

    min_dte = int(settings.get("headline_min_dte", 7))
    ann_basis_pct = (basis_pct * 365.0 / dte) if dte >= min_dte else None  # F4
    excess_over_repo_pp = (ann_basis_pct - repo_rate_pct) if ann_basis_pct is not None else None  # F7

    fair_value = None
    premium_over_fair_pts = None
    if div_yield_pct is not None and dte >= 0:
        # F9: S * (1 + (repo - q) * DTE / 365)
        fair_value = spot_close * (1.0 + ((repo_rate_pct - div_yield_pct) / 100.0) * (dte / 365.0))
        premium_over_fair_pts = settle_price - fair_value

    notional_inr = lot_size * settle_price  # F11
    contract_value_lakh = notional_inr / 100000.0

    day_change_pct = None
    if prev_same_expiry_settle and prev_same_expiry_settle > 0:
        day_change_pct = ((settle_price / prev_same_expiry_settle) - 1.0) * 100.0  # F14

    return {
        "trade_date": trade_date.isoformat(),
        "expiry_date": expiry_date.isoformat(),
        "expiry_label": fmt_date_short(expiry_date),
        "month_abbr": MONTH_ABBR[expiry_date.month],
        "month_full": MONTH_FULL[expiry_date.month],
        "rank": rank,
        "settle_price": round(settle_price, 2),
        "close_price": round(close_price, 2),
        "spot_close": round(spot_close, 2),
        "open_interest": int(open_interest),
        "volume": int(volume),
        "lot_size": int(lot_size),
        "dte": dte,
        "basis_pts": round(basis_pts, 2),
        "basis_pct": round(basis_pct, 3),
        "ann_basis_pct": round(ann_basis_pct, 2) if ann_basis_pct is not None else None,
        "excess_over_repo_pp": round(excess_over_repo_pp, 2) if excess_over_repo_pp is not None else None,
        "fair_value": round(fair_value, 2) if fair_value is not None else None,
        "premium_over_fair_pts": round(premium_over_fair_pts, 2) if premium_over_fair_pts is not None else None,
        "notional_inr": round(notional_inr, 2),
        "contract_value_lakh": round(contract_value_lakh, 2),
        "day_change_pct": round(day_change_pct, 2) if day_change_pct is not None else None,
    }


def compute_calendar_spread(near_c: dict, next_c: dict) -> dict:
    """Formula F10: Calendar spread (k to k+1)."""
    d1 = date.fromisoformat(near_c["expiry_date"])
    d2 = date.fromisoformat(next_c["expiry_date"])
    days_between = (d2 - d1).days
    pts = next_c["settle_price"] - near_c["settle_price"]
    pct = (pts / near_c["settle_price"]) * 100.0
    ann = (pct * 365.0 / days_between) if days_between > 0 else None
    return {
        "pair": f"{next_c['month_abbr']} minus {near_c['month_abbr']}",
        "near_month": near_c["month_abbr"],
        "next_month": next_c["month_abbr"],
        "near_expiry": near_c["expiry_date"],
        "next_expiry": next_c["expiry_date"],
        "days_between": days_between,
        "spread_pts": round(pts, 2),
        "spread_pct": round(pct, 3),
        "ann_spread_pct": round(ann, 2) if ann is not None else None,
    }


def classify_state(basis_pts: float, settings: dict) -> str:
    """Formula F15: Neutral state label."""
    close_thr = float(settings.get("close_to_index_pts", 10.0))
    if abs(basis_pts) <= close_thr:
        return "Close to the index"
    return "Premium" if basis_pts > 0 else "Discount"


def build_wording(daily: dict, headline: dict, near_c: dict, next_c: dict, spreads: list[dict], stale: bool = False) -> dict:
    """Generates Section 7 compliant plain-English copy (strictly neutral, zero banned words)."""
    td = date.fromisoformat(daily["trade_date"])
    date_str = fmt_date_human(td)
    mon = headline["month_full"]
    f_str = fmt_num(headline["settle_price"])
    s_str = fmt_num(daily["spot_close"])
    pts = headline["basis_pts"]
    abs_pts_str = fmt_num(abs(pts))
    dte = headline["dte"]
    repo_str = f"{daily['repo_rate']:.2f}"
    state = daily["state_label"]
    ann = headline["ann_basis_pct"]

    if ann is None:
        live_sentence = (
            f"The {mon} Nifty future closed at {f_str} on {date_str}, {abs_pts_str} points "
            f"{'above' if pts >= 0 else 'below'} the index. With {dte} days left an annualised figure is not shown, "
            f"because a gap of a few points would become a very large yearly number. The gap is {pts:+.2f} points."
        )
    elif state == "Close to the index":
        direction = "above" if pts >= 0 else "below"
        live_sentence = (
            f"The {mon} Nifty future closed at {f_str} on {date_str}, only {abs_pts_str} points {direction} the index. "
            f"Over {dte} days to expiry that is {ann:.2f}% a year, against an RBI repo rate of {repo_str}%. "
            "Gaps like this reflect dividends, funding and margin costs and demand for leveraged exposure; they are not a forecast."
        )
    elif state == "Discount":
        disc_n = daily["discount_days_1y"]
        disc_N = daily["discount_obs_1y"]
        live_sentence = (
            f"The {mon} Nifty future closed at {f_str} on {date_str}, {abs_pts_str} points below the index. "
            f"In the past year the near-month future closed below the index on {disc_n} of {disc_N} days. "
            "Gaps like this reflect dividends, funding and margin costs and demand for leveraged exposure; they are not a forecast."
        )
    else:
        live_sentence = (
            f"The {mon} Nifty future closed at {f_str} on {date_str}, {abs_pts_str} points above the index. "
            f"Over {dte} days to expiry that is {ann:.2f}% a year, against an RBI repo rate of {repo_str}%. "
            "Gaps like this reflect dividends, funding and margin costs and demand for leveraged exposure; they are not a forecast."
        )

    med5 = daily.get("headline_5d_median")
    pct_1y = daily.get("pct_1y")
    excess = headline.get("excess_over_repo_pp")

    is_discount = state == "Discount"
    if is_discount:
        first_sent = f"The {mon} Nifty future closed at {f_str} on {date_str}, {abs_pts_str} points below the index close of {s_str}, a discount."
    else:
        dir_w = "above" if pts >= 0 else "below"
        first_sent = f"The {mon} Nifty future closed at {f_str} on {date_str}, {abs_pts_str} points {dir_w} the index close of {s_str}."

    extra_parts = []
    if ann is not None:
        med_txt = f" ({med5:.2f}% on a 5-day median)" if med5 is not None else ""
        extra_parts.append(f"With {dte} days to expiry that is {ann:.2f}% a year{med_txt}, against an RBI repo rate of {repo_str}%.")
    if excess is not None and pct_1y is not None:
        extra_parts.append(f"The gap over repo, {excess:+.2f} percentage points, was at or above its level on {pct_1y:.0f}% of days in the past year.")

    mislead = (
        "Annualising stretches a small gap over a short period into a yearly figure, so a few points of difference can move it a lot, especially close to expiry. "
        "The premium is not a forecast of where the index will go. It mostly reflects the cost of funding, dividends the index pays but futures do not, margin and trading costs, and demand for leveraged exposure."
    )
    if is_discount:
        mislead += " Heavy dividend months narrow the premium and can push it below zero, so a discount does not by itself say what the market expects."

    # Smaller popups
    sp0 = spreads[0] if spreads else None
    cal_popup = ""
    if sp0 and sp0["ann_spread_pct"] is not None:
        cal_popup = (
            f"The {sp0['next_month']} future is {fmt_num(sp0['spread_pts'])} points above the {sp0['near_month']} future "
            f"({sp0['spread_pct']:.3f}%, {sp0['ann_spread_pct']:.2f}% a year over {sp0['days_between']} days). "
            "Anyone keeping a position open past expiry closes the near contract and opens the next, and this is the price difference between the two today. "
            "It describes current prices, not future cost."
        )

    fv_popup = ""
    if headline.get("fair_value") is not None and headline.get("premium_over_fair_pts") is not None:
        pof = headline["premium_over_fair_pts"]
        fv_popup = (
            f"A rough fair value is the index plus interest at the repo rate, less dividends: {fmt_num(headline['fair_value'])}. "
            f"The future closed {fmt_num(abs(pof))} points {'above' if pof >= 0 else 'below'} it. "
            "The estimate is rough: real funding costs differ from repo, dividends arrive unevenly, and costs and margin matter."
        )

    roll_popup = ""
    if daily.get("rollover_pct") is not None:
        med_r = daily.get("rollover_median_12_expiries")
        med_clause = f"; the median at this point in the last 12 expiries was {med_r:.1f}%" if med_r is not None else ""
        roll_popup = (
            f"In the last week before expiry traders move positions into the next contract. "
            f"{daily['rollover_pct']:.1f}% of open interest across the two contracts now sits in {next_c['month_full']}{med_clause}. "
            "It describes positioning mechanics, not direction."
        )

    stale_banner = (
        f"Futures data not updated since {date_str}. NSE’s end-of-day file had not been published or could not be read; showing the last verified values."
        if stale else ""
    )

    return {
        "live_sentence": live_sentence,
        "stale_banner": stale_banner,
        "main_popup": {
            "kicker": "FUTURES TERM STRUCTURE",
            "title": "Futures Discount Explained" if is_discount else "Futures Premium Explained",
            "live_paragraph": " ".join([first_sent] + extra_parts),
            "why_misleads": mislead,
            "how_it_works": (
                "Holding the shares means paying for them today; holding a future means paying later. "
                "So the future is priced above the index by roughly the interest on the money you keep, less the dividends you miss. "
                "Arbitrageurs trade away gaps that grow too large, and the premium shrinks to zero on expiry day."
            ),
            "question_to_keep": "If the future must meet the index on expiry day, what is the premium paying for in between?",
            "guide_label": "Read the full guide: Investors, Hedgers, Speculators and Arbitrageurs",
            "guide_url": "https://guides.fundyourfreedom.in/futures-hedgers-speculators-arbitrageurs/",
            "personal_context_note": (
                "An index reading can explain how futures are priced, but it cannot know your goals, time horizon or risk tolerance. "
                "Futures use leverage and losses can exceed the margin deposited. This page is for education and does not encourage trading."
            ),
        },
        "small_popups": {
            "calendar_spread": cal_popup,
            "rough_fair_value": fv_popup,
            "lifecycle": "Each line shows one contract’s premium over its life. They converge on zero at expiry because the future then settles at the index.",
            "rollover": roll_popup,
        },
    }


def compute_all_series(
    raw_rows: list[dict],
    repo_rows: list[dict],
    settings: dict,
    stale: bool = False,
) -> tuple[list[dict], dict, dict, dict]:
    """
    Processes full raw_nifty_futures rows in chronological order.
    Returns (derived_contract_rows, latest_json, history_json, lifecycle_json).
    """
    by_date: dict[date, list[dict]] = defaultdict(list)
    for r in raw_rows:
        td = date.fromisoformat(str(r["trade_date"]).strip())
        by_date[td].append(r)

    sorted_dates = sorted(by_date.keys())
    if not sorted_dates:
        raise ValueError("No rows in raw_nifty_futures")

    div_q = settings.get("default_dividend_yield_pct")
    div_q_val = float(div_q) if div_q is not None else None
    min_dte = int(settings.get("headline_min_dte", 7))
    roll_max_dte = int(settings.get("rollover_max_dte", 7))
    w_1y = int(settings.get("window_1y_trading_days", 250))
    w_3y = int(settings.get("window_3y_trading_days", 750))
    min_obs = int(settings.get("min_observations_percentile", 120))

    prev_settle_by_expiry: dict[str, float] = {}
    prev_spot_close: float | None = None
    prev_total_oi: int | None = None

    derived_all: list[dict] = []
    daily_summaries: list[dict] = []
    excess_history: list[float] = []  # excludes DTE 0
    ann_headline_history: list[float] = []
    near_discount_flags: list[int] = []  # 1 if near basis < 0 (excl DTE 0)
    rollover_by_dte: dict[int, list[float]] = defaultdict(list)
    lifecycle_by_expiry: dict[str, list[dict]] = defaultdict(list)

    for td in sorted_dates:
        day_rows = sorted(by_date[td], key=lambda x: date.fromisoformat(str(x["expiry_date"]).strip()))
        repo_rate, repo_eff = repo_for_date(td, repo_rows)
        spot = float(day_rows[0]["spot_close"])
        spot_day_chg = ((spot / prev_spot_close) - 1.0) * 100.0 if (prev_spot_close and prev_spot_close > 0) else None

        contracts = []
        for idx, r in enumerate(day_rows[:3], start=1):
            exp_d = date.fromisoformat(str(r["expiry_date"]).strip())
            exp_iso = exp_d.isoformat()
            cm = compute_contract_metrics(
                trade_date=td,
                expiry_date=exp_d,
                rank=idx,
                settle_price=float(r["settle_price"]),
                close_price=float(r.get("close_price") or r["settle_price"]),
                spot_close=spot,
                open_interest=int(float(r.get("open_interest") or 0)),
                volume=int(float(r.get("volume") or 0)),
                lot_size=int(float(r.get("lot_size") or 0)),
                repo_rate_pct=repo_rate,
                div_yield_pct=div_q_val,
                prev_same_expiry_settle=prev_settle_by_expiry.get(exp_iso),
                settings=settings,
            )
            contracts.append(cm)
            derived_all.append(cm)
            prev_settle_by_expiry[exp_iso] = cm["settle_price"]
            lifecycle_by_expiry[exp_iso].append({
                "trade_date": td.isoformat(),
                "dte": cm["dte"],
                "basis_pts": cm["basis_pts"],
                "basis_pct": cm["basis_pct"],
            })

        # F5: Headline contract = lowest-ranked contract with DTE >= 7
        headline = next((c for c in contracts if c["dte"] >= min_dte), contracts[0])
        near_c = contracts[0]
        next_c = contracts[1] if len(contracts) > 1 else contracts[0]

        # F10: Calendar spreads
        spreads = []
        for i in range(len(contracts) - 1):
            spreads.append(compute_calendar_spread(contracts[i], contracts[i + 1]))

        # Exclude expiry day (DTE 0) from statistics
        is_expiry_day = near_c["dte"] == 0
        if not is_expiry_day:
            if headline["ann_basis_pct"] is not None:
                ann_headline_history.append(headline["ann_basis_pct"])
            if headline["excess_over_repo_pp"] is not None:
                excess_history.append(headline["excess_over_repo_pp"])
            near_discount_flags.append(1 if near_c["basis_pts"] < 0 else 0)

        # F6: 5-day median of headline annualised basis
        med_5d = round(statistics.median(ann_headline_history[-5:]), 2) if ann_headline_history else None

        # F8: Percentile of excess over repo (1Y=250d, 3Y=750d; min 120 obs)
        cur_excess = headline["excess_over_repo_pp"]
        win_1y = excess_history[-w_1y:]
        win_3y = excess_history[-w_3y:]
        n_1y, n_3y = len(win_1y), len(win_3y)
        pct_1y = round((sum(1 for v in win_1y if v <= cur_excess) / n_1y) * 100.0, 1) if (cur_excess is not None and n_1y >= min_obs) else None
        pct_3y = round((sum(1 for v in win_3y if v <= cur_excess) / n_3y) * 100.0, 1) if (cur_excess is not None and n_3y >= min_obs) else None
        n_all = len(excess_history)
        pct_all = round((sum(1 for v in excess_history if v <= cur_excess) / n_all) * 100.0, 1) if (cur_excess is not None and n_all >= min_obs) else None
        p25_1y = round(statistics.quantiles(win_1y, n=4)[0], 2) if n_1y >= 20 else None
        p75_1y = round(statistics.quantiles(win_1y, n=4)[2], 2) if n_1y >= 20 else None

        # F12: Discount days in trailing 1Y (excl expiry day)
        disc_win = near_discount_flags[-w_1y:]
        disc_days_1y = sum(disc_win)
        disc_obs_1y = len(disc_win)
        above_repo_days_1y = sum(1 for v in win_1y if v > 0)

        # F13: Rollover % (only when near DTE <= 7)
        total_oi = sum(c["open_interest"] for c in contracts)
        oi_chg_pct = round(((total_oi / prev_total_oi) - 1.0) * 100.0, 2) if (prev_total_oi and prev_total_oi > 0) else None
        rollover_pct = None
        rollover_median = None
        if len(contracts) >= 2 and near_c["dte"] <= roll_max_dte:
            denom = near_c["open_interest"] + next_c["open_interest"]
            if denom > 0:
                rollover_pct = round((next_c["open_interest"] / denom) * 100.0, 1)
                hist_same_dte = rollover_by_dte[near_c["dte"]][-12:]
                if hist_same_dte:
                    rollover_median = round(statistics.median(hist_same_dte), 1)
                rollover_by_dte[near_c["dte"]].append(rollover_pct)

        state_label = classify_state(headline["basis_pts"], settings)

        daily_rec = {
            "trade_date": td.isoformat(),
            "trade_date_human": fmt_date_human(td),
            "spot_close": round(spot, 2),
            "spot_day_change_pct": round(spot_day_chg, 2) if spot_day_chg is not None else None,
            "spot_source": str(day_rows[0].get("spot_source") or "NSE Index Close"),
            "headline_rank": headline["rank"],
            "headline_expiry": headline["expiry_date"],
            "headline_month": headline["month_abbr"],
            "headline_dte": headline["dte"],
            "headline_settle": headline["settle_price"],
            "headline_basis_pts": headline["basis_pts"],
            "headline_basis_pct": headline["basis_pct"],
            "headline_ann_basis": headline["ann_basis_pct"],
            "headline_excess_over_repo_pp": headline["excess_over_repo_pp"],
            "headline_5d_median": med_5d,
            "state_label": state_label,
            "pct_1y": pct_1y,
            "pct_3y": pct_3y,
            "pct_all": pct_all,
            "n_all": n_all,
            "n_1y": n_1y,
            "n_3y": n_3y,
            "p25_excess_1y": p25_1y,
            "p75_excess_1y": p75_1y,
            "discount_days_1y": disc_days_1y,
            "discount_obs_1y": disc_obs_1y,
            "above_repo_days_1y": above_repo_days_1y,
            "repo_rate": repo_rate,
            "repo_effective_date": repo_eff.isoformat(),
            "repo_effective_human": fmt_date_human(repo_eff),
            "div_yield_used": div_q_val,
            "div_yield_source": str(settings.get("dividend_yield_source") or ""),
            "div_yield_as_of": str(settings.get("dividend_yield_as_of") or ""),
            "calendar_spreads": spreads,
            "rollover_pct": rollover_pct,
            "rollover_median_12_expiries": rollover_median,
            "total_oi": total_oi,
            "oi_change_pct": oi_chg_pct,
            "lot_size": near_c["lot_size"],
            "one_lot_value_lakh": headline["contract_value_lakh"],
            "contracts": contracts,
            "rolled_today": bool(daily_summaries and daily_summaries[-1]["headline_expiry"] != headline["expiry_date"]),
        }
        daily_summaries.append(daily_rec)
        prev_spot_close = spot
        prev_total_oi = total_oi

    latest = dict(daily_summaries[-1])
    latest_contracts = latest["contracts"]
    headline_c = next((c for c in latest_contracts if c["rank"] == latest["headline_rank"]), latest_contracts[0])
    near_c = latest_contracts[0]
    next_c = latest_contracts[1] if len(latest_contracts) > 1 else latest_contracts[0]
    latest["stale"] = stale
    latest["data_badge"] = "Official NSE data"
    latest["wording"] = build_wording(latest, headline_c, near_c, next_c, latest["calendar_spreads"], stale=stale)

    # history.json: trailing 1Y (250 trading days)
    hist_slice = daily_summaries[-w_1y:]
    history_json = {
        "as_of": latest["trade_date"],
        "window_days": len(hist_slice),
        "p25_excess_1y": latest["p25_excess_1y"],
        "p75_excess_1y": latest["p75_excess_1y"],
        "series": [
            {
                "date": d["trade_date"],
                "spot": d["spot_close"],
                "headline_ann_basis": d["headline_ann_basis"],
                "repo_rate": d["repo_rate"],
                "excess_over_repo_pp": d["headline_excess_over_repo_pp"],
                "headline_expiry": d["headline_expiry"],
                "rolled": d["rolled_today"],
            }
            for d in hist_slice
        ],
    }

    # history_long.json: one point per ISO week (last session of the week) for the whole record
    weekly: dict[tuple, dict] = {}
    for d in daily_summaries:
        iso = date.fromisoformat(d["trade_date"]).isocalendar()
        weekly[(iso[0], iso[1])] = d
    history_json["long_series"] = {
        "as_of": latest["trade_date"],
        "start": daily_summaries[0]["trade_date"],
        "sessions": len(daily_summaries),
        "series": [
            {"date": d["trade_date"], "ann": d["headline_ann_basis"], "repo": d["repo_rate"],
             "gap": d["headline_excess_over_repo_pp"]}
            for d in weekly.values()
        ],
    }

    # lifecycle.json: last 12 contracts + median path by DTE
    n_life = int(settings.get("lifecycle_contracts_count", 12))
    sorted_exps = sorted(lifecycle_by_expiry.keys())[-n_life:]
    dte_buckets: dict[int, list[float]] = defaultdict(list)
    contracts_life = []
    for exp_iso in sorted_exps:
        pts_list = sorted(lifecycle_by_expiry[exp_iso], key=lambda p: -p["dte"])
        contracts_life.append({"expiry_date": exp_iso, "points": pts_list})
        for p in pts_list:
            dte_buckets[p["dte"]].append(p["basis_pts"])

    median_path = [
        {"dte": dte_k, "median_basis_pts": round(statistics.median(vals), 2), "n": len(vals)}
        for dte_k, vals in sorted(dte_buckets.items(), key=lambda kv: -kv[0])
    ]
    lifecycle_json = {
        "as_of": latest["trade_date"],
        "current_expiry": near_c["expiry_date"],
        "contracts": contracts_life,
        "median_path": median_path,
    }

    return derived_all, latest, history_json, lifecycle_json


def write_outputs(out_dir: Path, derived_rows: list[dict], latest: dict, history: dict, lifecycle: dict) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    if derived_rows:
        fieldnames = list(derived_rows[0].keys())
        with (out_dir / "derived_nifty_futures.csv").open("w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(derived_rows)
    (out_dir / "latest.json").write_text(json.dumps(latest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    history = dict(history)
    long_series = history.pop("long_series", None)
    (out_dir / "history.json").write_text(json.dumps(history, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    if long_series:
        (out_dir / "history_long.json").write_text(json.dumps(long_series, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    (out_dir / "lifecycle.json").write_text(json.dumps(lifecycle, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
