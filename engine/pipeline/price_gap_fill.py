#!/usr/bin/env python3
"""NIFTY 50 gap filler: compare what the site holds with what it should hold, and fetch every missing trading day.

  1. Latest day the site shows (public/chart-data.json meta.window_end) and latest stored snapshot (data/snapshots).
  2. Latest day that should be there: the last NSE trading day, counting today only after 15:45 IST.
  3. Every trading day after the stored one up to that day is a gap. For each, try the sources in order
     (NSE, Yahoo daily history, Yahoo raw chart, Stooq; see fetch_nifty.py) and write the snapshot.
  4. Exit 0 if no gap remains, 1 if any day is still missing (so the workflow can raise an alert). Nothing partial is ever written.

Usage: python engine/pipeline/price_gap_fill.py [--dry]        (--dry only reports)
"""
import json, os, sys
from datetime import date, datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fetch_nifty as fn
from holiday_manager import load_trading_holidays, load_holiday_names

ROOT = os.path.dirname(os.path.dirname(HERE))
SNAP_DIR = os.environ.get("FYF_SNAPSHOT_DIR") or os.path.join(ROOT, "data", "snapshots")
CHART = os.path.join(ROOT, "public", "chart-data.json")
FINAL_AFTER = (15, 45)
SOURCES = [("NSE", fn._fetch_nse), ("Yahoo daily history", fn._fetch_yfinance), ("Yahoo raw chart", fn._fetch_yahoo_chart), ("Stooq", fn._fetch_stooq)]


def stored_dates(snap_dir=None):
    d = snap_dir or SNAP_DIR
    return sorted(date.fromisoformat(f[:-5]) for f in os.listdir(d) if len(f) == 15 and f.endswith(".json") and f[:4].isdigit()) if os.path.isdir(d) else []


def site_latest(chart_path=None):
    try:
        return date.fromisoformat(json.load(open(chart_path or CHART, encoding="utf-8"))["meta"]["window_end"])
    except Exception:
        return None


def holidays_for(years):
    h = set()
    for y in years:
        try:
            h |= load_trading_holidays(y)
        except SystemExit:
            pass
    return h


def expected_latest(now_ist, holidays):
    d = now_ist.date() if (now_ist.hour, now_ist.minute) >= FINAL_AFTER else now_ist.date() - timedelta(days=1)
    while not fn._is_trading_day(d, holidays):
        d -= timedelta(days=1)
    return d


def missing_days(stored, expected, holidays):
    if not stored:
        return []
    out, cur = [], stored[-1] + timedelta(days=1)
    while cur <= expected:
        if fn._is_trading_day(cur, holidays):
            out.append(cur)
        cur += timedelta(days=1)
    return out


def fetch_one(day, sources=None):
    """Return (ohlcv, source_name, errors). ohlcv is None when every source failed."""
    errors = []
    for name, f in (sources or SOURCES):
        try:
            return f(day), name, errors
        except BaseException as e:                       # fetchers may call sys.exit
            if isinstance(e, KeyboardInterrupt):
                raise
            errors.append(f"{name}: {e}")
    return None, None, errors


def sane(ohlcv, prev_close):
    o = ohlcv
    if not (o["low"] <= min(o["open"], o["close"]) and o["high"] >= max(o["open"], o["close"])):
        return "high/low do not bracket open/close"
    if prev_close and abs(o["close"] / prev_close - 1) > 0.12:
        return f"close {o['close']} is more than 12% from the previous close {prev_close}"
    return None


def run(now_ist=None, dry=False, sources=None, snap_dir=None, chart_path=None):
    now_ist = now_ist or datetime.now(fn.timezone(timedelta(hours=5, minutes=30)))
    snap_dir = snap_dir or SNAP_DIR
    fn.SNAPSHOT_DIR = snap_dir                          # prev-close lookup and snapshot writes use the committed folder
    stored = stored_dates(snap_dir)
    hol = holidays_for({now_ist.year, now_ist.year - 1})
    exp = expected_latest(now_ist, hol)
    gaps = missing_days(stored, exp, hol)
    report = {"site_shows": (site_latest(chart_path).isoformat() if site_latest(chart_path) else None),
              "stored_latest": stored[-1].isoformat() if stored else None, "expected_latest": exp.isoformat(),
              "gaps": [g.isoformat() for g in gaps], "filled": [], "failed": {}}
    print(f"site shows {report['site_shows']} | stored {report['stored_latest']} | expected {report['expected_latest']} | gaps {report['gaps'] or 'none'}")
    if dry:
        return report, 0 if not gaps else 1
    names = load_holiday_names(now_ist.year)
    for g in gaps:
        ohlcv, src, errs = fetch_one(g, sources)
        if ohlcv is None:
            report["failed"][g.isoformat()] = errs
            print(f"  {g}: NOT FETCHED ({' | '.join(errs)})")
            break                                       # keep order: a later day needs this one as its previous close
        prev = fn._get_prev_close(g)
        bad = sane(ohlcv, prev)
        if bad:
            report["failed"][g.isoformat()] = [f"rejected: {bad}"]
            print(f"  {g}: REJECTED ({bad})")
            break
        fn._write_snapshot(g, ohlcv, prev, names)
        report["filled"].append({"date": g.isoformat(), "source": src, "close": ohlcv["close"]})
        print(f"  {g}: stored from {src}, close {ohlcv['close']}")
    return report, 0 if not report["failed"] else 1


if __name__ == "__main__":
    rep, code = run(dry="--dry" in sys.argv)
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write(f"filled={len(rep['filled'])}\ngaps={len(rep['gaps'])}\n")
    sys.exit(code)
