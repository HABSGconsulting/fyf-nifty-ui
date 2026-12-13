"""Append each run's sector closes to data/sectors/sector_history.csv.

Reads engine/data/market_context.json (written by fetch_context.py). One row per
(date, sector); a date/sector pair already stored is never duplicated or changed.
Real closes only; nothing is estimated. History therefore starts from the first run.
"""
import csv
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CTX = os.environ.get("FYF_CONTEXT_PATH") or os.path.join(ROOT, "engine", "data", "market_context.json")
OUT = os.environ.get("FYF_SECTOR_HISTORY") or os.path.join(ROOT, "data", "sectors", "sector_history.csv")
FIELDS = ["date", "sector", "ticker", "close"]


def load(path=OUT):
    if not os.path.isfile(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def merge(rows, sectors):
    seen = {(r["date"], r["sector"]) for r in rows}
    new = []
    for s in sectors:
        try:
            d, n, c = str(s["date"]), str(s["name"]), float(s["close"])
        except (KeyError, TypeError, ValueError):
            continue
        if c <= 0 or (d, n) in seen:
            continue
        seen.add((d, n))
        new.append({"date": d, "sector": n, "ticker": s.get("ticker", ""), "close": f"{c:.2f}"})
    return rows + new, len(new)


def weekly_changes(rows, sessions=5):
    """Sector % change over `sessions` stored sessions; [] until enough sessions exist."""
    dates = sorted({r["date"] for r in rows})
    if len(dates) < sessions + 1:
        return []
    last, base = dates[-1], dates[-1 - sessions]
    px = {(r["date"], r["sector"]): float(r["close"]) for r in rows}
    out = []
    for n in sorted({r["sector"] for r in rows}):
        a, b = px.get((base, n)), px.get((last, n))
        if a and b:
            out.append({"sector": n, "pct": (b / a - 1) * 100, "from": base, "to": last})
    return sorted(out, key=lambda x: -x["pct"])


def main():
    if not os.path.isfile(CTX):
        print("No market_context.json; nothing to store.")
        return 0
    with open(CTX, encoding="utf-8") as f:
        ctx = json.load(f)
    rows, added = merge(load(), ctx.get("sectors") or [])
    rows.sort(key=lambda r: (r["date"], r["sector"]))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"Sector history: {added} new rows, {len(rows)} total.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
