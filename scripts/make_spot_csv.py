#!/usr/bin/env python3
"""Turn data/history_archive.json ([[YYYY-MM-DD, close], ...]) into a date,close CSV for futures_backfill --spot-csv."""
import csv, json, sys
from pathlib import Path

src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data/history_archive.json")
dst = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("data/futures/_spot_from_archive.csv")
rows = json.loads(src.read_text(encoding="utf-8"))
dst.parent.mkdir(parents=True, exist_ok=True)
with dst.open("w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["date", "close"])
    for d, c in rows:
        w.writerow([d, c])
print(f"wrote {len(rows)} rows to {dst}")
