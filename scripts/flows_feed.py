#!/usr/bin/env python3
"""FII/FPI and DII daily cash-market flows (NSE provisional figures) appended to data/flows/fii_dii.csv.
Real values only, one row per (date, category), never changed once stored. History starts from the first run.
Usage: python scripts/flows_feed.py [--dry]"""
import csv, os, sys
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.environ.get("FYF_FLOWS") or os.path.join(ROOT, "data", "flows", "fii_dii.csv")
FIELDS = ["date", "category", "buy", "sell", "net"]
URL = "https://www.nseindia.com/api/fiidiiTradeReact"


def parse(items):
    out = []
    for r in items or []:
        try:
            d = datetime.strptime(str(r["date"]), "%d-%b-%Y").date().isoformat()
            cat = {"FII/FPI": "FII", "DII": "DII"}[str(r["category"]).strip()]
            b, s_, n = float(r["buyValue"]), float(r["sellValue"]), float(r["netValue"])
        except (KeyError, ValueError):
            continue
        if abs((b - s_) - n) > 1.0:                      # buy - sell must equal net (rounding allowed)
            continue
        out.append({"date": d, "category": cat, "buy": b, "sell": s_, "net": n})
    return out


def load(path=None):
    path = path or FILE
    if not os.path.isfile(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return [{**r, "buy": float(r["buy"]), "sell": float(r["sell"]), "net": float(r["net"])} for r in csv.DictReader(f)]


def merge(rows, new):
    have = {(r["date"], r["category"]) for r in rows}
    add = [r for r in new if (r["date"], r["category"]) not in have]
    return sorted(rows + add, key=lambda r: (r["date"], r["category"])), len(add)


def window_sum(rows, category, sessions):
    """Net flow summed over the last `sessions` stored dates; None until that many dates exist."""
    d = sorted({r["date"] for r in rows if r["category"] == category})
    if len(d) < sessions:
        return None
    keep = set(d[-sessions:])
    return sum(r["net"] for r in rows if r["category"] == category and r["date"] in keep), d[-sessions], d[-1]


def fetch():
    import requests
    s = requests.Session()
    s.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36", "Accept-Language": "en-US,en;q=0.9"})
    s.get("https://www.nseindia.com/reports/fii-dii", timeout=30)
    r = s.get(URL, headers={"Referer": "https://www.nseindia.com/reports/fii-dii", "Accept": "application/json"}, timeout=40)
    r.raise_for_status()
    return r.json()


def main(argv=None):
    dry = "--dry" in (argv if argv is not None else sys.argv[1:])
    new = parse(fetch())
    rows, added = merge(load(), new)
    print(f"FII/DII: {len(new)} rows read, {added} new, {len(rows)} stored")
    if added and not dry:
        os.makedirs(os.path.dirname(FILE), exist_ok=True)
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
