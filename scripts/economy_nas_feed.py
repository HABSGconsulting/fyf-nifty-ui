#!/usr/bin/env python3
"""MoSPI API national accounts (quarterly): GDP, investment (GFCF), private consumption, both base years, to data/economy/nas_quarterly.csv.
Needs MOSPI_USERNAME / MOSPI_PASS. Never prints them or the token. Usage: python scripts/economy_nas_feed.py [--dry]"""
import csv, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from economy_mospi_feed import Api, OUT  # noqa: E402

FILE = os.path.join(OUT, "nas_quarterly.csv")
FIELDS = ["base_year", "period", "indicator", "current_price", "constant_price"]
CODES = {"5": "Gross Domestic Product", "9": "Gross Fixed Capital Formation", "10": "Private Final Consumption Expenditure"}
BASES = ("2011-12", "2022-23")
QEND = {"Q1": (0, "06"), "Q2": (0, "09"), "Q3": (0, "12"), "Q4": (1, "03")}


def period_end(fy, q):
    """('2025-26', 'Q4') -> '2026-03'; Q1 = Apr-Jun is '2025-06'."""
    add, mm = QEND[q]
    return f"{int(fy[:4]) + add}-{mm}"


def to_rows(api_rows):
    out = []
    for r in api_rows:
        try:
            out.append({"base_year": r["base_year"], "period": period_end(r["year"], r["quarter"]), "indicator": r["indicator"],
                        "current_price": float(r["current_price"]), "constant_price": float(r["constant_price"])})
        except (KeyError, TypeError, ValueError):
            continue
    return out


def yoy(rows, base, indicator, price="constant_price"):
    """Year-on-year % change by quarter within one base year. [(YYYY-MM, pct)] sorted."""
    d = {r["period"]: float(r[price]) for r in rows if r["base_year"] == base and r["indicator"] == indicator}
    out = []
    for p in sorted(d):
        prev = f"{int(p[:4]) - 1}{p[4:]}"
        if prev in d and d[prev]:
            out.append((p, (d[p] / d[prev] - 1) * 100))
    return out


def combined_yoy(rows, indicator, new="2022-23", old="2011-12"):
    """New-base growth where it exists, old-base growth for earlier quarters. The two bases are never mixed inside one figure."""
    n = dict(yoy(rows, new, indicator))
    o = dict(yoy(rows, old, indicator))
    return sorted({**o, **n}.items())


def load():
    if not os.path.isfile(FILE):
        return []
    with open(FILE, newline="", encoding="utf-8") as f:
        return [{**r, "current_price": float(r["current_price"]), "constant_price": float(r["constant_price"])} for r in csv.DictReader(f)]


def main(argv=None):
    dry = "--dry" in (argv if argv is not None else sys.argv[1:])
    api = Api(); api.login()
    rows = []
    for by in BASES:
        for code in CODES:
            got = api.pages("/api/nas/getNASData", {"base_year": by, "series": "Current", "frequency_code": "2", "indicator_code": code, "limit": "100"})
            rows += to_rows(got)
            print(f"  {by} {CODES[code]}: {len(got)} rows")
    rows.sort(key=lambda r: (r["base_year"], r["indicator"], r["period"]))
    for ind in CODES.values():
        c = combined_yoy(rows, ind)
        print(f"{ind}: {len(c)} growth points; last 4:", [(p, round(v, 1)) for p, v in c[-4:]])
    if rows and not dry:
        os.makedirs(OUT, exist_ok=True)
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
