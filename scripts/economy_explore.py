#!/usr/bin/env python3
"""Read-only explorer: shows the STRUCTURE of candidate official data pages so a parser can be written against facts.
Prints short excerpts only. Run from the 'Economy feed probe' workflow (mode: explore)."""
import json, re, sys
import requests

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
S = requests.Session(); S.headers.update({"User-Agent": UA, "Accept": "*/*", "Accept-Language": "en-US,en;q=0.9"})


def get(url, **kw):
    try:
        return S.get(url, timeout=30, **kw)
    except Exception as e:
        print(f"  ERR {type(e).__name__}: {str(e)[:120]}")
        return None


def text_of(html):
    html = re.sub(r"(?is)<(script|style).*?</\1>", " ", html)
    return re.sub(r"\s+", " ", re.sub(r"(?s)<[^>]+>", " ", html)).strip()


def outline(o, depth=0, maxd=5, pre=""):
    if depth > maxd:
        return
    if isinstance(o, dict):
        for k, v in list(o.items())[:25]:
            t = type(v).__name__ + (f"[{len(v)}]" if isinstance(v, (list, dict, str)) else "")
            print(f"  {pre}{k}: {t}" + (f" = {str(v)[:70]!r}" if isinstance(v, (str, int, float)) else ""))
            outline(v, depth + 1, maxd, pre + "  ")
    elif isinstance(o, list) and o:
        outline(o[0], depth + 1, maxd, pre + "  [0].")


def section(t):
    print("\n" + "=" * 8, t)


def amfi():
    section("AMFI monthly page")
    r = get("https://www.amfiindia.com/research-information/amfi-monthly")
    if not r:
        return
    h = r.text
    print("status", r.status_code, "bytes", len(h))
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', h, re.S)
    if m:
        try:
            d = json.loads(m.group(1)); print("NEXT_DATA keys"); outline(d, maxd=6)
        except Exception as e:
            print("NEXT_DATA parse failed", e)
    else:
        print("no __NEXT_DATA__; script srcs:", re.findall(r'<script[^>]+src="([^"]+)"', h)[:8])
    links = sorted(set(re.findall(r'(?:href|src)="([^"]+\.(?:xlsx?|csv|pdf|json)[^"]*)"', h, re.I)))
    print("data-like links:", links[:25])
    for kw in ("SIP", "Monthly Report", "AUM", "api"):
        for mm in list(re.finditer(kw, text_of(h)))[:2]:
            t = text_of(h); print(f"  ~{kw}:", t[max(0, mm.start() - 80): mm.start() + 160])
    for u in ("https://www.amfiindia.com/modules/MonthlyReportData", "https://www.amfiindia.com/api/amfi-monthly",
              "https://portal.amfiindia.com/spages/amfiindia-monthly.xlsx"):
        x = get(u); print("  try", u, "->", x.status_code if x else None, (x.headers.get("content-type", "") if x else ""), len(x.content) if x else 0)


def rbi():
    section("RBI pages")
    for name, u in (("Money market ops (liquidity)", "https://www.rbi.org.in/Scripts/BS_ViewMMO.aspx"),
                    ("Weekly statistical supplement", "https://www.rbi.org.in/Scripts/WSSView.aspx"),
                    ("Reference rates", "https://www.rbi.org.in/scripts/ReferenceRateArchive.aspx"),
                    ("Current statistics", "https://www.rbi.org.in/Scripts/BS_ViewMasCirculardetails.aspx")):
        r = get(u)
        print("\n--", name, u)
        if not r:
            continue
        print("  status", r.status_code, "bytes", len(r.content), "tables", len(re.findall(r"<table", r.text, re.I)))
        t = text_of(r.text); print("  text:", t[:700])


def ccil_fbil():
    section("CCIL / FBIL")
    r = get("https://www.ccilindia.com/")
    if r:
        links = re.findall(r'href="([^"]+)"[^>]*>([^<]{0,60})<', r.text)
        keep = [(a, b.strip()) for a, b in links if re.search(r"yield|g-?sec|rate|benchmark|f-?trac|zcyc|market-data", a + b, re.I)]
        print("CCIL relevant links:", keep[:25])
    r = get("https://www.fbil.org.in/")
    if r:
        js = re.findall(r'<script[^>]+src="([^"]+)"', r.text); print("FBIL scripts:", js)
        for s in js[:3]:
            u = s if s.startswith("http") else "https://www.fbil.org.in/" + s.lstrip("/")
            x = get(u)
            if x:
                apis = sorted(set(re.findall(r'["\'](/?(?:wasdm|api|FBIL)[A-Za-z0-9_/\-\.]{3,80})["\']', x.text)))[:30]
                print("  ", u, len(x.text), "api-like:", apis)


def mospi():
    section("MoSPI")
    for u in ("https://api.mospi.gov.in/", "https://api.mospi.gov.in/swagger", "https://api.mospi.gov.in/openapi.json",
              "https://api.mospi.gov.in/docs", "https://www.mospi.gov.in/esankhyiki",
              "https://api.mospi.gov.in/api/cpi/getCPIIndex?base_year=2012&series=Current&year=2025&month_code=1&state_code=99&sector_code=3&group_code=0&subgroup_code=0"):
        r = get(u)
        print("--", u, "->", r.status_code if r else None, (r.headers.get("content-type", "") if r else ""))
        if r:
            print("  ", text_of(r.text)[:400])


def main():
    for fn in (amfi, rbi, ccil_fbil, mospi):
        try:
            fn()
        except Exception as e:
            print("explorer step failed:", fn.__name__, type(e).__name__, e)
    return 0


if __name__ == "__main__":
    sys.exit(main())
