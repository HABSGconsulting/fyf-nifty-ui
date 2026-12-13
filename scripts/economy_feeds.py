#!/usr/bin/env python3
"""Automatic feeds for the Economy page, so no number has to be typed or downloaded by hand.

  amfi   AMFI monthly report PDF  https://portal.amfiindia.com/spages/am<mon><year>repo.pdf
         -> data/economy/amfi_monthly.json  {YYYY-MM: {aum_cr, folios, net_cr, groups{...}}}
  rbi    RBI Money Market Operations page (one day, accumulated daily)
         -> data/economy/liquidity.csv      date,net_injection_cr,call_rate

Usage:  python scripts/economy_feeds.py amfi [--months 26]     python scripts/economy_feeds.py rbi     [--dry]
Never raises on network trouble; a failing source is reported and skipped so the runner continues.
Parsers are strict: a row that does not match is ignored and a month with no recognisable totals is not stored.
"""
import argparse, csv, io, json, os, re, sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "data", "economy")
AMFI_JSON = os.path.join(OUT_DIR, "amfi_monthly.json")
LIQ_CSV = os.path.join(OUT_DIR, "liquidity.csv")
PARSER_VERSION = "amfi-2"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
MON = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]

NUM = r"-?[\d,]+(?:\.\d+)?"
# name, schemes, folios, mobilised, redeemed, net, aum, average aum
ROW = re.compile(rf"^(?P<name>.*?)\s+(?P<n>\d[\d,]*)\s+(?P<folios>[\d,]+)\s+(?P<mob>{NUM})\s+(?P<red>{NUM})\s+(?P<net>{NUM})\s+(?P<aum>{NUM})\s+(?P<avg>{NUM})")


def num(s):
    s = (s or "").replace(",", "").strip()
    return None if s in ("", "-") else float(s)


def parse_amfi_text(text):
    """Return {'rows': [(name, folios, net, aum)], 'groups': {...}, 'total': {...}} or None."""
    rows = []
    evidence = []
    for line in text.splitlines():
        m = ROW.match(line.strip())
        if m:
            if re.match(r"(?i)\s*(sub|grand)\s*total", m["name"].strip()):
                evidence.append(re.sub(r"\s+", " ", line.strip()))     # the few source lines the numbers came from
            rows.append((re.sub(r"^[ivxlc]+\s+", "", m["name"].strip(), flags=re.I), num(m["folios"]), num(m["net"]), num(m["aum"])))
    if not rows:
        return None
    subs = [r for r in rows if re.match(r"(?i)sub\s*total", r[0])]
    total = next((r for r in reversed(rows) if re.match(r"(?i)grand\s*total", r[0])), None)
    if total is None:
        return None
    groups = {}
    names = ["debt", "equity", "hybrid", "solution", "other"]            # AMFI's order inside open-ended schemes
    for nm, r in zip(names[:4], subs[:4]):                        # debt, equity, hybrid, solution oriented
        groups[nm] = {"net_cr": r[2], "aum_cr": r[3], "folios": r[1]}
    rest = subs[4:]                                              # close-ended, index funds, ETFs, fund of funds, interval...
    if rest:
        groups["other"] = {"net_cr": round(sum(x[2] or 0 for x in rest), 2), "aum_cr": round(sum(x[3] or 0 for x in rest), 2),
                           "folios": sum(x[1] or 0 for x in rest)}
    return {"groups": groups, "total": {"net_cr": total[2], "aum_cr": total[3], "folios": total[1]}, "rows": len(rows), "evidence": evidence}


def fetch_amfi_month(year, month, session=None):
    import requests
    s = session or requests.Session()
    s.headers.update({"User-Agent": UA})
    url = f"https://portal.amfiindia.com/spages/am{MON[month - 1]}{year}repo.pdf"
    try:
        r = s.get(url, timeout=40)
    except Exception as e:
        return None, f"{type(e).__name__}"
    if r.status_code != 200 or r.content[:4] != b"%PDF":
        return None, f"HTTP {r.status_code}"
    from pypdf import PdfReader
    text = "\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(r.content)).pages)
    res = parse_amfi_text(text)
    if res:
        import hashlib
        from datetime import datetime, timezone
        res["src"] = {"source": f"AMFI monthly report, {MON[month - 1].capitalize()} {year} edition", "url": url,
                      "sha256": hashlib.sha256(r.content).hexdigest(), "bytes": len(r.content),
                      "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "parser": PARSER_VERSION,
                      "file_kept": False}           # the PDF itself is never stored; this record is the proof
    return res, None


def run_amfi(months=26, dry=False):
    store = json.load(open(AMFI_JSON, encoding="utf-8")) if os.path.isfile(AMFI_JSON) else {}
    today = date.today()
    y, m = today.year, today.month
    got = miss = 0
    for _ in range(months):
        m -= 1
        if m == 0:
            y, m = y - 1, 12
        key = f"{y}-{m:02d}"
        stale_parser = (store.get(key, {}).get("src") or {}).get("parser") != PARSER_VERSION
        if key in store and _ > 1 and not stale_parser:   # re-read the latest two months (AMFI can revise) and any month parsed by an older parser
            continue
        res, err = fetch_amfi_month(y, m)
        if res:
            store[key] = res; got += 1
            print(f"AMFI {key}: AUM {res['total']['aum_cr']:,.0f} cr, folios {res['total']['folios']:,.0f}, net {res['total']['net_cr']:,.0f}; groups {sorted(res['groups'])}")
        else:
            miss += 1; print(f"AMFI {key}: not stored ({err or 'could not read totals'})")
    if not dry:
        os.makedirs(OUT_DIR, exist_ok=True)
        json.dump(dict(sorted(store.items())), open(AMFI_JSON, "w", encoding="utf-8"), separators=(",", ":"))
    print(f"AMFI monthly: {got} month(s) read, {miss} not available; stored {len(store)}")


def parse_rbi_mmo(html):
    """Return {'date': ISO, 'net_injection_cr': float, 'call_rate': float|None} from the MMO page, or None."""
    text = re.sub(r"\s+", " ", re.sub(r"(?s)<[^>]+>", " ", html))
    d = re.search(r"Money Market Operations as on ([A-Za-z]+) (\d{1,2}), (\d{4})", text)
    net = re.search(r"Net liquidity injected from today'?s operations.{0,90}?\]\*?\s+(-?[\d,]+(?:\.\d+)?)", text)
    if not d or not net:
        return None
    mon = MON.index(d.group(1)[:3].lower()) + 1
    call = re.search(r"I\. Call Money\s+([\d,]+(?:\.\d+)?)\s+(\d+\.\d+)", text)
    return {"date": f"{int(d.group(3)):04d}-{mon:02d}-{int(d.group(2)):02d}", "net_injection_cr": num(net.group(1)),
            "call_rate": float(call.group(2)) if call else None}


def run_rbi(dry=False):
    import requests
    s = requests.Session(); s.headers.update({"User-Agent": UA})
    try:
        r = s.get("https://www.rbi.org.in/Scripts/BS_ViewMMO.aspx", timeout=40)
    except Exception as e:
        print("RBI MMO: skipped,", type(e).__name__); return
    res = parse_rbi_mmo(r.text) if r.status_code == 200 else None
    if not res:
        print(f"RBI MMO: could not read the page (HTTP {r.status_code})"); return
    rows = {}
    if os.path.isfile(LIQ_CSV):
        for x in csv.DictReader(open(LIQ_CSV, encoding="utf-8")):
            rows[x["date"]] = x
    rows[res["date"]] = {"date": res["date"], "net_injection_cr": res["net_injection_cr"], "call_rate": res["call_rate"] if res["call_rate"] is not None else "",
                         "fetched_at": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).strftime("%Y-%m-%dT%H:%MZ")}
    print(f"RBI MMO {res['date']}: net injection(+)/absorption(-) {res['net_injection_cr']:,.0f} cr, call rate {res['call_rate']}")
    if not dry:
        os.makedirs(OUT_DIR, exist_ok=True)
        with open(LIQ_CSV, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["date", "net_injection_cr", "call_rate", "fetched_at"], restval=""); w.writeheader()
            for k in sorted(rows):
                w.writerow(rows[k])


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument("feed", choices=["amfi", "rbi"]); ap.add_argument("--months", type=int, default=26); ap.add_argument("--dry", action="store_true")
    a = ap.parse_args(argv)
    try:
        run_amfi(a.months, a.dry) if a.feed == "amfi" else run_rbi(a.dry)
    except Exception as e:
        print(f"{a.feed}: skipped,", type(e).__name__, e)
    return 0


if __name__ == "__main__":
    sys.exit(main())
