#!/usr/bin/env python3
"""Merge NSE Indices P/E-P/B-Dividend-Yield exports into the repository's valuation history.

Sources (later ones win on the same date):
  data/valuation/raw/*.csv     files downloaded from niftyindices.com > Reports > Historical Data > P/E, P/B & Div Yield
  data/valuation_archive.json  rows written by engine/pipeline/fetch_valuation.py (automatic fetch, post-2021 only)
Writes:
  data/valuation/pe_history.csv      date,pe,pb,dy  (every year available)
  data/valuation_archive.json        the same rows from 2021-04-01 on, in the format the existing engine reads
Idempotent; exits 0 when there is nothing to do.
"""
import csv, glob, json, os, re, sys
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "valuation", "raw")
HIST = os.path.join(ROOT, "data", "valuation", "pe_history.csv")
ARCHIVE = os.path.join(ROOT, "data", "valuation_archive.json")
CONSOLIDATED_START = "2021-04-01"
DATE_FORMATS = ("%d %b %Y", "%d-%b-%Y", "%d-%b-%y", "%d/%m/%Y", "%Y-%m-%d", "%d %B %Y")


def parse_date(s):
    s = (s or "").strip()
    for f in DATE_FORMATS:
        try:
            return datetime.strptime(s, f).strftime("%Y-%m-%d")
        except ValueError:
            pass
    return None


def num(s):
    s = re.sub(r"[,\s]", "", str(s or ""))
    if s in ("", "-", "--", "NA", "N/A", "nan"):
        return None
    try:
        v = float(s)
    except ValueError:
        return None
    return v if v > 0 else None


def norm_header(h):
    return re.sub(r"[^a-z0-9]", "", (h or "").lower())


def read_export(path, only_index="nifty50"):
    """Parse one niftyindices export. Tolerates column order, extra columns, BOMs and an Index Name column."""
    out = {}
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    hdr_i = next((i for i, r in enumerate(rows) if any(norm_header(c) == "date" for c in r)), None)
    if hdr_i is None:
        return out
    cols = ["divyield" if norm_header(c) == "dy" else norm_header(c) for c in rows[hdr_i]]   # "dy" = our own nse_daily.csv
    idx = {k: cols.index(k) for k in ("date", "pe", "pb", "divyield") if k in cols}
    name_i = cols.index("indexname") if "indexname" in cols else None
    if "date" not in idx or "pe" not in idx:
        return out
    for r in rows[hdr_i + 1:]:
        if len(r) <= max(idx.values()):
            continue
        if name_i is not None and r[name_i] and norm_header(r[name_i]) != only_index:
            continue
        d, pe = parse_date(r[idx["date"]]), num(r[idx["pe"]])
        if not d or not pe:
            continue
        out[d] = (d, pe, num(r[idx["pb"]]) if "pb" in idx else None, num(r[idx["divyield"]]) if "divyield" in idx else None)
    return out


def load_history():
    h = {}
    if os.path.isfile(HIST):
        with open(HIST, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                h[r["date"]] = (r["date"], num(r["pe"]), num(r["pb"]), num(r["dy"]))
    return h


def main():
    hist = load_history()
    before = len(hist)
    daily = os.path.join(ROOT, "data", "valuation", "nse_daily.csv")
    if os.path.isfile(daily):                      # automatic source: NSE daily index-close file
        got = read_export(daily)
        print(f"nse_daily.csv: {len(got)} rows")
        hist.update(got)
    files = sorted(glob.glob(os.path.join(RAW, "*.csv")))   # manual exports win over the automatic file
    for p in files:
        got = read_export(p)
        print(f"{os.path.basename(p)}: {len(got)} rows")
        hist.update(got)
    if os.path.isfile(ARCHIVE):
        try:
            for r in json.load(open(ARCHIVE, encoding="utf-8")):
                if isinstance(r, list) and len(r) >= 4 and r[1]:
                    hist.setdefault(r[0], (r[0], r[1], r[2] or None, r[3] or None))
        except Exception as e:
            print("could not read valuation_archive.json:", e, file=sys.stderr)
    if not hist:
        print("no valuation data yet (the automatic NSE fetch has produced nothing yet; optional: drop niftyindices CSV exports into data/valuation/raw/)")
        return 0
    rows = [hist[k] for k in sorted(hist)]
    os.makedirs(os.path.dirname(HIST), exist_ok=True)
    with open(HIST, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", "pe", "pb", "dy"])
        for d, pe, pb, dy in rows:
            w.writerow([d, pe, pb if pb is not None else "", dy if dy is not None else ""])
    arch = [[d, pe, pb or 0, dy or 0] for d, pe, pb, dy in rows if d >= CONSOLIDATED_START]
    if arch:
        with open(ARCHIVE, "w", encoding="utf-8") as f:
            json.dump(arch, f, separators=(",", ":"))
    print(f"valuation history: {len(rows)} rows ({rows[0][0]} to {rows[-1][0]}), {len(rows) - before:+d} vs before; archive rows {len(arch)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
