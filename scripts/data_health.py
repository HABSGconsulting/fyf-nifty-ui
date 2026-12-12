#!/usr/bin/env python3
"""
data_health.py — freshness check for every dataset in config/data_registry.json.

Writes public/status.json (used for "data as of" stamps), prints a markdown table to the GitHub step
summary, and lists human reminders (repo-rate verification, next year's NSE holiday list, missing-date ledger).
Exit code 1 if any dataset is older than its allowed age in trading days.
"""
from __future__ import annotations

import json
import os
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from futures_validate import is_trading_day, load_holidays  # noqa: E402

IST = timezone(timedelta(hours=5, minutes=30))


def last_trading_day_on_or_before(d: date, holidays: set[date]) -> date:
    while not is_trading_day(d, holidays):
        d -= timedelta(days=1)
    return d


def trading_days_after(start_excl: date, end_incl: date, holidays: set[date]) -> int:
    n, cur = 0, start_excl + timedelta(days=1)
    while cur <= end_incl:
        n += is_trading_day(cur, holidays)
        cur += timedelta(days=1)
    return n


def dataset_last_date(ds: dict, root: Path) -> date | None:
    path = root / ds["path"]
    try:
        if ds["kind"] == "snapshots_dir":
            names = sorted(p.stem for p in path.glob("????-??-??.json"))
            return date.fromisoformat(names[-1]) if names else None
        if ds["kind"] == "json_field":
            return date.fromisoformat(str(json.loads(path.read_text(encoding="utf-8")).get(ds["field"]))[:10])
    except Exception:
        return None
    return None


def check(root: Path, now_ist: datetime) -> dict:
    reg = json.loads((root / "config/data_registry.json").read_text(encoding="utf-8"))
    holidays = load_holidays(root / "config/nse_holidays.csv")
    today = now_ist.date()
    # The newest session that should already be published: today's file only counts after 20:00 IST.
    ref = today if now_ist.hour >= 20 else today - timedelta(days=1)
    expected = last_trading_day_on_or_before(ref, holidays)

    out = []
    for ds in reg["datasets"]:
        last = dataset_last_date(ds, root)
        age = trading_days_after(last, expected, holidays) if last else None
        fresh = last is not None and age <= int(ds.get("max_age_trading_days", 2))
        out.append({"id": ds["id"], "label": ds["label"], "last_data_date": last.isoformat() if last else None,
                    "expected_latest": expected.isoformat(), "age_trading_days": age, "fresh": fresh})

    reminders = []
    rcfg = reg.get("reminders", {})
    try:
        st = json.loads((root / "config/futures_settings.json").read_text(encoding="utf-8"))
        ver = date.fromisoformat(st.get("repo_verified_as_of", ""))
        if (today - ver).days > int(rcfg.get("repo_verified_max_age_days", 60)):
            reminders.append(f"Verify the RBI repo rate in config/repo_rate_history.csv and update repo_verified_as_of (last verified {ver}).")
    except Exception:
        reminders.append("config/futures_settings.json has no valid repo_verified_as_of date.")
    try:
        dy = date.fromisoformat(st.get("dividend_yield_as_of", ""))
        if (today - dy).days > int(rcfg.get("dividend_yield_max_age_days", 90)):
            reminders.append(f"Refresh the Nifty 50 dividend yield from NSE Indices (P/E, P/B, Div Yield report) in config/futures_settings.json (last set {dy}).")
    except Exception:
        reminders.append("config/futures_settings.json has no valid dividend_yield_as_of date.")
    years = {d.year for d in holidays}
    need = today.year + 1 if today.month >= int(rcfg.get("holiday_list_min_year_from_month", 12)) else today.year
    if need not in years:
        reminders.append(f"config/nse_holidays.csv has no {need} entries. Add NSE's official {need} holiday list.")
    ledger_fp = root / "data/futures/missing_dates.json"
    if ledger_fp.is_file():
        miss = json.loads(ledger_fp.read_text(encoding="utf-8")).get("dates", {})
        if miss:
            reminders.append("NSE had no futures file on: " + ", ".join(sorted(miss)) + ". If these were exchange holidays, add them to config/nse_holidays.csv.")
    return {"checked_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "datasets": out, "reminders": reminders}


def main() -> int:
    res = check(ROOT, datetime.now(IST))
    (ROOT / "public").mkdir(exist_ok=True)
    (ROOT / "public/status.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8", newline="\n")
    lines = ["| Dataset | Last data | Expected | Age (trading days) | Status |", "|---|---|---|---|---|"]
    for d in res["datasets"]:
        lines.append(f"| {d['label']} | {d['last_data_date'] or '—'} | {d['expected_latest']} | {d['age_trading_days'] if d['age_trading_days'] is not None else '—'} | {'fresh' if d['fresh'] else 'STALE'} |")
    if res["reminders"]:
        lines += ["", "**Reminders**"] + [f"- {r}" for r in res["reminders"]]
    md = "\n".join(lines)
    print(md)
    summ = os.environ.get("GITHUB_STEP_SUMMARY")
    if summ:
        Path(summ).write_text(md + "\n", encoding="utf-8")
    return 0 if all(d["fresh"] for d in res["datasets"]) else 1


if __name__ == "__main__":
    sys.exit(main())
