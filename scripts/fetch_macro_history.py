#!/usr/bin/env python3
"""Download daily history for the cross-asset series listed in config/macro_series.json.

Writes data/macro/<id>.csv (date,open,high,low,close,volume) and updates incrementally: only dates after the last
stored one are requested (plus a 7-day overlap that overwrites revised bars). Failures for one series never stop the
others; the exit code is 0 unless NOTHING could be fetched or stored.
"""
import csv, json, os, sys
from datetime import date, datetime, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = os.path.join(ROOT, "config", "macro_series.json")
OUT = os.path.join(ROOT, "data", "macro")
FIELDS = ["date", "open", "high", "low", "close", "volume"]


def read_csv(path):
    if not os.path.isfile(path):
        return {}
    with open(path, newline="", encoding="utf-8") as f:
        return {r["date"]: r for r in csv.DictReader(f)}


def write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for d in sorted(rows):
            w.writerow({k: rows[d].get(k, "") for k in FIELDS})


def fetch(ticker, start):
    import yfinance as yf
    import pandas as pd
    df = yf.Ticker(ticker).history(start=start, interval="1d", auto_adjust=False)
    if df is None or df.empty:
        return {}
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    out = {}
    for ts, r in df.iterrows():
        c = r.get("Close")
        if c is None or pd.isna(c) or c <= 0:
            continue
        d = ts.date().isoformat()
        out[d] = {"date": d, "open": round(float(r["Open"]), 4), "high": round(float(r["High"]), 4),
                  "low": round(float(r["Low"]), 4), "close": round(float(c), 4),
                  "volume": int(r["Volume"]) if not pd.isna(r.get("Volume")) else 0}
    return out


def trim(rows, floor):
    """Drop bars dated before `floor` (a series' own start date, used to cut a known bad opening bar)."""
    return {d: v for d, v in rows.items() if d >= floor}


def main():
    cfg = json.load(open(CFG, encoding="utf-8"))
    os.makedirs(OUT, exist_ok=True)
    ok = 0
    for s in cfg["series"]:
        path = os.path.join(OUT, s["id"] + ".csv")
        have = read_csv(path)
        floor = s.get("start", cfg["start"])
        if have and min(have) < floor:
            have = trim(have, floor)
            write_csv(path, have)
            print(f"[{s['id']}] bars before {floor} removed")
        start = floor
        if have:
            start = (datetime.fromisoformat(max(have)) - timedelta(days=7)).date().isoformat()
        try:
            new = fetch(s["ticker"], start)
        except Exception as e:
            print(f"[{s['id']}] fetch failed: {e}", file=sys.stderr)
            new = {}
        if new:
            have.update(new)
            write_csv(path, have)
            print(f"[{s['id']}] {len(new)} bars fetched, {len(have)} stored, last {max(have)}")
            ok += 1
        elif have:
            print(f"[{s['id']}] nothing new; keeping {len(have)} stored bars")
            ok += 1
        else:
            print(f"[{s['id']}] no data", file=sys.stderr)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
