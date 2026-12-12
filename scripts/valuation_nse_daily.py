#!/usr/bin/env python3
"""Fetch NIFTY 50 P/E, P/B and dividend yield from NSE's daily index-close file.

NSE publishes one file per trading day with a row for every index:
    ind_close_all_{DDMMYYYY}.csv
    columns: Index Name, Index Date, Open, High, Low, Closing Index Value, Points Change,
             Change(%), Volume, Turnover (Rs. Cr.), P/E, P/B, Div Yield
It is served from the same archive hosts as the futures Bhavcopy, which the runner already reaches.

Usage
  python scripts/valuation_nse_daily.py                       # last 10 calendar days (daily run)
  python scripts/valuation_nse_daily.py --start 2021-04-01 --end 2026-12-11 --max-days 400   # backfill, resumable
Writes data/valuation/nse_daily.csv (date,pe,pb,dy). Dates already stored are skipped; files that do not
exist (holidays, weekends) are noted in data/valuation/nse_daily_missing.txt so a backfill never repeats them.
Never raises on network trouble: prints what happened and exits 0 so the runner continues.
"""
import argparse, csv, io, os, re, sys, time
from datetime import date, datetime, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "valuation", "nse_daily.csv")
MISSING = os.path.join(ROOT, "data", "valuation", "nse_daily_missing.txt")
URLS = (
    "https://nsearchives.nseindia.com/content/indices/ind_close_all_{d}.csv",
    "https://archives.nseindia.com/content/indices/ind_close_all_{d}.csv",
)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"


def _norm(h):
    return re.sub(r"[^a-z0-9]", "", (h or "").lower())


def _num(s):
    s = re.sub(r"[,\s]", "", str(s or ""))
    if s in ("", "-", "--", "NA", "nan"):
        return None
    try:
        v = float(s)
    except ValueError:
        return None
    return v if v > 0 else None


def parse_daily(text, want="nifty50"):
    """Return (iso_date, pe, pb, dy) for the NIFTY 50 row, or None."""
    rows = list(csv.reader(io.StringIO(text.lstrip("﻿"))))
    if not rows:
        return None
    hdr = [_norm(c) for c in rows[0]]
    try:
        i_name, i_pe = hdr.index("indexname"), hdr.index("pe")
    except ValueError:
        return None
    i_pb = hdr.index("pb") if "pb" in hdr else None
    i_dy = hdr.index("divyield") if "divyield" in hdr else None
    i_dt = hdr.index("indexdate") if "indexdate" in hdr else None
    for r in rows[1:]:
        if len(r) > i_pe and _norm(r[i_name]) == want:
            pe = _num(r[i_pe])
            if not pe:
                return None
            d = None
            if i_dt is not None and len(r) > i_dt:
                for f in ("%d-%m-%Y", "%d-%b-%Y", "%d/%m/%Y", "%Y-%m-%d", "%d %b %Y"):
                    try:
                        d = datetime.strptime(r[i_dt].strip(), f).strftime("%Y-%m-%d")
                        break
                    except ValueError:
                        pass
            return (d, pe, _num(r[i_pb]) if i_pb is not None and len(r) > i_pb else None,
                    _num(r[i_dy]) if i_dy is not None and len(r) > i_dy else None)
    return None


def load_stored():
    got = {}
    if os.path.isfile(OUT):
        with open(OUT, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                got[r["date"]] = (r["date"], r["pe"], r["pb"], r["dy"])
    return got


def save(got):
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", "pe", "pb", "dy"])
        for k in sorted(got):
            w.writerow(got[k])


def load_missing():
    if os.path.isfile(MISSING):
        return set(open(MISSING, encoding="utf-8").read().split())
    return set()


def make_session():
    import requests
    s = requests.Session()
    s.headers.update({"User-Agent": UA, "Accept": "text/csv,text/plain,*/*;q=0.8",
                      "Accept-Language": "en-US,en;q=0.9", "Referer": "https://www.nseindia.com/all-reports"})
    try:
        s.get("https://www.nseindia.com/", timeout=15)
    except Exception:
        pass
    return s


def fetch_day(sess, d, retries=2):
    """Return ('ok', text) | ('absent', None) | ('error', reason)."""
    tag, last = d.strftime("%d%m%Y"), "no response"
    for tpl in URLS:
        for attempt in range(retries + 1):
            try:
                r = sess.get(tpl.format(d=tag), timeout=25)
            except Exception as e:
                last = f"{type(e).__name__}"
                time.sleep(1.5 * (attempt + 1))
                continue
            if r.status_code == 200 and r.text.lstrip("﻿").lower().startswith("index name"):
                return "ok", r.text
            if r.status_code == 404:
                last = "404"
                break
            last = f"HTTP {r.status_code}"
            time.sleep(1.5 * (attempt + 1))
    return ("absent", None) if last == "404" else ("error", last)


def run(start, end, max_days, pause=0.4, session=None):
    got, missing = load_stored(), load_missing()
    sess = session or make_session()
    todo = [start + timedelta(n) for n in range((end - start).days + 1)]
    todo = [d for d in todo if d.weekday() < 5 and d.isoformat() not in got and d.isoformat() not in missing]
    todo = todo[-max_days:] if max_days and len(todo) > max_days else todo
    new = errs = absent = 0
    err_seen = {}
    for d in reversed(todo):                      # newest first, so a capped run keeps the most useful days
        kind, payload = fetch_day(sess, d)
        if kind == "ok":
            row = parse_daily(payload)
            if row:
                day = row[0] or d.isoformat()
                got[day] = (day, row[1], row[2] if row[2] is not None else "", row[3] if row[3] is not None else "")
                new += 1
        elif kind == "absent":
            absent += 1
            if (date.today() - d).days > 4:       # a very recent 404 may just mean "not uploaded yet"
                missing.add(d.isoformat())
        else:
            errs += 1; err_seen[payload] = err_seen.get(payload, 0) + 1
            if errs >= 12 and new == 0:
                print("Stopping early: 12 failures and no success. Reasons:", err_seen)
                break
        time.sleep(pause)
    save(got)
    if absent:
        os.makedirs(os.path.dirname(MISSING), exist_ok=True)
        open(MISSING, "w", encoding="utf-8").write("\n".join(sorted(missing)) + "\n")
    print(f"NSE daily index file: {new} new day(s), {absent} not published (holiday), {errs} error(s) {err_seen or ''}; stored {len(got)} days")
    return new, errs


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--start"); ap.add_argument("--end")
    ap.add_argument("--max-days", type=int, default=0)
    a = ap.parse_args(argv)
    end = date.fromisoformat(a.end) if a.end else date.today()
    start = date.fromisoformat(a.start) if a.start else end - timedelta(days=10)
    try:
        run(start, end, a.max_days)
    except Exception as e:
        print("NSE daily index file: skipped,", type(e).__name__, e)
    return 0


if __name__ == "__main__":
    sys.exit(main())
