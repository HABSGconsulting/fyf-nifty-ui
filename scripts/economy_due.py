#!/usr/bin/env python3
"""When is each Economy feed due, and which cards are overdue?

Release calendar (official sources; the figure for month M appears on about day R of month M+1, India time):
  CPI (MoSPI)            day 12      WPI (Office of the Economic Adviser)  day 14
  IIP (MoSPI)            day 28      GST collections (Finance Ministry)   day 1
  SIP, AUM (AMFI)        day 10      Forex reserves, month end (RBI)       day 10
  G-sec 10-year, T-bill  weekly: RBI's Friday supplement carries the week ended the Friday before
  Daily market series    every working day

Usage:
  python scripts/economy_due.py mospi | wpi | nas   exit 0 when that feed should run today, 1 when it can wait
  python scripts/economy_due.py report [--md PATH]  list overdue cards (also as GitHub warnings); always exits 0"""
import csv, json, os, sys
from datetime import date, datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ECO = os.path.join(ROOT, "data", "economy")
GRACE = 2                                     # days after the usual release day before a missing figure counts as overdue

MONTHLY = {   # card: (release day R, plain name)
    "cpi_headline": (12, "CPI inflation"), "cpi_food": (12, "Food inflation"), "cpi_core": (12, "Core CPI"),
    "real_repo": (12, "Real repo rate"), "wpi": (14, "WPI inflation"), "iip": (28, "Industrial output (IIP)"),
    "gst": (1, "GST collections"), "sip": (10, "SIP inflows"), "aum": (10, "Mutual fund AUM"),
    "category": (10, "Category flows"), "folios": (10, "Folios"), "forex": (10, "Forex reserves"),
}
WEEKLY = {"gsec10": "10-year G-sec yield", "curve": "Yield curve (10Y minus 1Y)", "yield_gap": "India-US yield gap"}
DAILY = {"usdinr": "Rupee", "brent": "Brent crude", "us10y": "US 10-year yield", "dxy": "Dollar index",
         "liquidity": "Banking liquidity", "fii_net": "FII flows", "dii_net": "DII flows"}


def today_ist():
    return (datetime.now(timezone.utc) + timedelta(hours=5, minutes=30)).date()


def month_add(ym, n):
    y, m = int(ym[:4]), int(ym[5:7])
    k = y * 12 + m - 1 + n
    return f"{k // 12:04d}-{k % 12 + 1:02d}"


def expected_month(today, release_day):
    """Newest month whose figure should be out by today (with GRACE days allowed after the usual release day)."""
    this = f"{today.year:04d}-{today.month:02d}"
    return month_add(this, -1) if today.day >= release_day + GRACE else month_add(this, -2)


def latest_month(path, ym=lambda r: f"{r['year']}-{r['month']}", keep=lambda r: True):
    if not os.path.isfile(path):
        return None
    with open(path, newline="", encoding="utf-8") as f:
        ms = [ym(r) for r in csv.DictReader(f) if keep(r)]
    return max(ms) if ms else None


def due(feed, today):
    """True when the feed should run: every Monday (history revisions), whenever its file is missing, and every day
    from the usual release day until the new month is stored."""
    if today.weekday() == 0:
        return True, "Monday refresh"
    if feed == "mospi":
        have = latest_month(os.path.join(ECO, "cpi2024_allindia.csv"))
        if have is None:
            return True, "file missing"
        want = month_add(f"{today.year:04d}-{today.month:02d}", -1)
        if have < want and today.day >= 12:
            return True, f"CPI has {have}, {want} is due from the 12th"
        return False, f"CPI has {have}"
    if feed == "wpi":
        have = latest_month(os.path.join(ECO, "wpi2022_headline.csv"))
        if have is None:
            return True, "file missing"
        want = month_add(f"{today.year:04d}-{today.month:02d}", -1)
        if have < want and today.day >= 14:
            return True, f"WPI has {have}, {want} is due from the 14th"
        return False, f"WPI has {have}"
    if feed == "nas":
        if not os.path.isfile(os.path.join(ECO, "nas_quarterly.csv")):
            return True, "file missing"
        if today.month in (3, 6, 9, 12) and today.day <= 5 or today.month in (2, 5, 8, 11) and today.day >= 27:
            return True, "quarterly GDP release window"
        return False, "outside the GDP release window"
    raise SystemExit(f"unknown feed {feed}")


def overdue(data, today):
    ind = data.get("indicators", {})
    out = []
    for k, (rday, name) in MONTHLY.items():
        e = ind.get(k)
        if not e or not e.get("asof"):
            continue
        want = expected_month(today, rday)
        if e["asof"][:7] < want:
            out.append((k, name, e["asof"], f"{want} figure usually out by day {rday}"))
    for k, name in WEEKLY.items():
        e = ind.get(k)
        if e and e.get("asof") and (today - date.fromisoformat(e["asof"])).days > 15:
            out.append((k, name, e["asof"], "RBI's weekly table should be at most about two weeks behind"))
    for k, name in DAILY.items():
        e = ind.get(k)
        if e and e.get("asof") and (today - date.fromisoformat(e["asof"])).days > 5:
            out.append((k, name, e["asof"], "daily series"))
    return out


def main(argv):
    if not argv:
        print(__doc__); return 2
    today = today_ist()
    if argv[0] in ("mospi", "wpi", "nas"):
        ok, why = due(argv[0], today)
        print(f"{argv[0]}: {'due' if ok else 'not due'} ({why})")
        return 0 if ok else 1
    if argv[0] == "report":
        path = os.path.join(ROOT, "public", "economy", "data.json")
        data = json.load(open(path, encoding="utf-8")) if os.path.isfile(path) else {}
        rows = overdue(data, today)
        lines = [f"- **{name}** ({k}): showing {asof}; {why}" for k, name, asof, why in rows]
        for k, name, asof, why in rows:
            print(f"::warning::Economy card overdue: {name} shows {asof} ({why})")
        print(f"economy freshness: {len(rows)} overdue card(s)")
        if "--md" in argv:
            with open(argv[argv.index("--md") + 1], "w", encoding="utf-8") as f:
                f.write("\n".join(lines))
        return 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
