#!/usr/bin/env python3
"""
futures_validate.py — Validation, expiry rule checks, schema-drift guards, and staleness checks
for the NIFTY Futures Term Structure module (markets.fundyourfreedom.in).
"""
from __future__ import annotations

import calendar
import csv
from datetime import date, timedelta
from pathlib import Path
from typing import Iterable

REQUIRED_UDIFF_COLS = {
    "FinInstrmTp", "TckrSymb", "XpryDt", "SttlmPric", "ClsPric", "OpnIntrst", "TtlTradgVol", "NewBrdLotQty"
}
REQUIRED_LEGACY_COLS = {
    "INSTRUMENT", "SYMBOL", "EXPIRY_DT", "SETTLE_PR", "CLOSE", "OPEN_INT", "CONTRACTS"
}

# First monthly series that expires on a Tuesday (verify against an older bhavcopy if in doubt).
TUESDAY_RULE_FROM = (2025, 9)

BANNED_WORDS = (
    "bullish", "bearish", "aggressive", "overheated", "cheap", "expensive",
    "sentiment", "signal", "heavy hedging",
)


class SchemaDriftError(ValueError):
    """Raised loudly when expected NSE bhavcopy columns are missing."""


def load_holidays(path: Path) -> set[date]:
    out: set[date] = set()
    if not path.is_file():
        return out
    with path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            raw = (row.get("holiday_date") or "").strip()
            if raw:
                out.add(date.fromisoformat(raw))
    return out


def is_trading_day(d: date, holidays: set[date]) -> bool:
    return d.weekday() < 5 and d not in holidays


def expected_monthly_expiry(year: int, month: int, holidays: set[date]) -> date:
    """
    NSE monthly index derivatives expire on the last Tuesday of the month from the
    September 2025 series onward (last Thursday before that), or the previous trading
    day if that day is a holiday.
    """
    last_dom = calendar.monthrange(year, month)[1]
    cur = date(year, month, last_dom)
    target_wd = 1 if (year, month) >= TUESDAY_RULE_FROM else 3  # Tue=1, Thu=3
    while cur.weekday() != target_wd:
        cur -= timedelta(days=1)
    while not is_trading_day(cur, holidays):
        cur -= timedelta(days=1)
    return cur


def _expiry_acceptable(exp: date, rule_exp: date) -> bool:
    """The exchange file is the authority; warn only on a real surprise.

    Accepted: the rule date; a date 1-3 days EARLIER on a weekday (a holiday we may not have
    listed, e.g. 2023-03-29 when 30 March was a holiday); and the Thursday date of the
    September 2025 series, which was listed before the Tuesday rule took effect.
    """
    if exp == rule_exp:
        return True
    if exp < rule_exp and (rule_exp - exp).days <= 3 and exp.weekday() < 5:
        return True
    if (exp.year, exp.month) == (2025, 9) and exp.weekday() == 3 and exp.day >= 22:
        return True
    return False


def check_schema_udiff(columns: Iterable[str]) -> None:
    col_set = {c.strip() for c in columns}
    missing = sorted(REQUIRED_UDIFF_COLS - col_set)
    if missing:
        raise SchemaDriftError(f"UDiFF F&O bhavcopy schema drift — missing columns: {missing}")


def check_schema_legacy(columns: Iterable[str]) -> None:
    col_set = {c.strip() for c in columns}
    missing = sorted(REQUIRED_LEGACY_COLS - col_set)
    if missing:
        raise SchemaDriftError(f"Legacy F&O bhavcopy schema drift — missing columns: {missing}")


def validate_daily_rows(
    trade_date: date,
    rows: list[dict],
    holidays: set[date],
    settings: dict,
    prev_spot: float | None = None,
    prev_lot_size: int | None = None,
    file_underlying_price: float | None = None,
) -> tuple[list[str], list[str]]:
    """
    Validates one trading day's Nifty index futures rows.
    Returns (errors, warnings). Any non-empty `errors` MUST block writing partial data.
    """
    errors: list[str] = []
    warnings: list[str] = []

    if len(rows) < 3:
        errors.append(f"{trade_date}: expected at least 3 Nifty index futures contracts, found {len(rows)}")
        return errors, warnings

    ordered = sorted(rows, key=lambda r: date.fromisoformat(str(r["expiry_date"])))
    expiries = [date.fromisoformat(str(r["expiry_date"])) for r in ordered]

    if expiries[0] < trade_date:
        errors.append(f"{trade_date}: near expiry {expiries[0]} is before trade_date")
    for i in range(len(expiries) - 1):
        if expiries[i + 1] <= expiries[i]:
            errors.append(f"{trade_date}: expiries are not strictly increasing ({expiries})")
            break

    # Expiry rule check (last Tuesday or previous trading day) -> warn on mismatch
    for exp in expiries[:3]:
        rule_exp = expected_monthly_expiry(exp.year, exp.month, holidays)
        if not _expiry_acceptable(exp, rule_exp):
            warnings.append(
                f"{trade_date}: contract expiry {exp} differs from the exchange expiry rule ({rule_exp}); verify NSE calendar"
            )

    max_basis_pct = float(settings.get("max_abs_basis_pct", 5.0))
    max_spot_move_pct = float(settings.get("max_spot_day_move_pct", 12.0))
    spot_warn_pts = float(settings.get("spot_crosscheck_warn_pts", 2.0))

    spot = float(ordered[0]["spot_close"])
    if spot <= 0:
        errors.append(f"{trade_date}: non-positive spot_close ({spot})")
    elif prev_spot and prev_spot > 0:
        spot_move = abs((spot - prev_spot) / prev_spot) * 100.0
        if spot_move >= max_spot_move_pct:
            errors.append(f"{trade_date}: spot move {spot_move:.2f}% exceeds sanity bound {max_spot_move_pct}%")

    if file_underlying_price is not None and spot > 0:
        diff_pts = abs(spot - float(file_underlying_price))
        if diff_pts > spot_warn_pts:
            warnings.append(
                f"{trade_date}: spot_close ({spot:.2f}) differs from bhavcopy underlying ({file_underlying_price:.2f}) by {diff_pts:.2f} pts"
            )

    for idx, r in enumerate(ordered[:3], start=1):
        f_settle = float(r["settle_price"])
        lot = int(r["lot_size"])
        if f_settle <= 0:
            errors.append(f"{trade_date}: rank {idx} non-positive settle_price ({f_settle})")
        if lot < 0:
            errors.append(f"{trade_date}: rank {idx} negative lot_size ({lot})")
        elif lot > 0 and prev_lot_size and lot != prev_lot_size:  # lot 0 = unknown (legacy files have no lot column)
            warnings.append(f"{trade_date}: lot_size changed from {prev_lot_size} to {lot}")
        if spot > 0 and f_settle > 0:
            bpct = abs((f_settle - spot) / spot) * 100.0
            if bpct >= max_basis_pct:
                errors.append(f"{trade_date}: rank {idx} |basis %|={bpct:.2f}% exceeds {max_basis_pct}%")

    # Calendar spread negative warning (flagged, not hard error — heavy dividend months can invert)
    for i in range(2):
        f_near = float(ordered[i]["settle_price"])
        f_next = float(ordered[i + 1]["settle_price"])
        if f_next < f_near:
            warnings.append(
                f"{trade_date}: negative calendar spread rank {i+1}->{i+2} ({f_next - f_near:+.2f} pts)"
            )

    return errors, warnings


def check_repo_staleness(latest_repo_date: date, as_of: date, max_days: int = 100) -> str | None:
    age = (as_of - latest_repo_date).days
    if age > max_days:
        return (
            f"Repo rate history is {age} days old (last entry {latest_repo_date}, limit {max_days}d). "
            "Check latest RBI MPC press release."
        )
    return None


def find_banned_words(text: str) -> list[str]:
    low = str(text or "").lower()
    return [w for w in BANNED_WORDS if w in low]
