"""Rules that keep half-finished daily bars out of the data.

A bar is final once the NSE session for its date is over and the vendor has had time to settle it
(15:45 IST, the same guard fetch_nifty.py uses). A snapshot is only trusted if it was written as final.
"""
from datetime import date, datetime, time, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30))
FINAL_AFTER = time(15, 45)
REFRESH_DAYS = 14          # re-fetch this many calendar days back, so older unverified bars heal themselves


def now_ist():
    return datetime.now(IST)


def bar_is_final(bar_date: date, now: datetime = None) -> bool:
    now = now or now_ist()
    today = now.astimezone(IST).date()
    if bar_date < today:
        return True
    if bar_date == today:
        return now.astimezone(IST).time() >= FINAL_AFTER
    return False


def needs_write(existing: dict, bar_date: date, now: datetime = None) -> bool:
    """Decide whether to (re)write the snapshot for bar_date."""
    if not bar_is_final(bar_date, now):
        return False                                  # never store a partial bar
    if not existing:
        return True
    if existing.get("_final") is True:
        return False
    return (now or now_ist()).astimezone(IST).date() - bar_date <= timedelta(days=REFRESH_DAYS)


def stamp() -> str:
    """Real IST wall-clock time (the old code printed the runner's UTC time with a +05:30 suffix)."""
    return now_ist().strftime("%Y-%m-%dT%H:%M:%S+05:30")
