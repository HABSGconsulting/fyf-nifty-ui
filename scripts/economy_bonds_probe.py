#!/usr/bin/env python3
"""Read-only reachability probe for bond-yield sources from a GitHub runner: FBIL, RBI, CCIL, Nifty indices."""
import re, requests
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) FYF-data-check"}
URLS = ["https://www.fbil.org.in/", "https://www.fbil.org.in/#/home", "https://fbil.org.in/wp-content/uploads/", "https://www.fbil.org.in/securities",
        "https://www.rbi.org.in/Scripts/BS_NSDPDisplay.aspx?param=4", "https://m.rbi.org.in/Scripts/BS_NSDPDisplay.aspx?param=4",
        "https://www.ccilindia.com/", "https://www.ccilindia.com/web/ccil/rates-and-trading-yields", "https://www.niftyindices.com/", "https://www.fimmda.org/"]
s = requests.Session(); s.headers.update(UA)
for u in URLS:
    try:
        r = s.get(u, timeout=30, allow_redirects=True)
        t = r.text if "text" in r.headers.get("content-type", "") or "json" in r.headers.get("content-type", "") else ""
        links = sorted(set(re.findall(r'(?i)["\'(]([^"\'()\s]*(?:yield|par|g-?sec|curve|\.csv|\.xls|\.xlsx|\.pdf)[^"\'()\s]*)', t)))[:8]
        print(f"{r.status_code} {len(r.content):>8} {r.headers.get('content-type', '')[:28]:28} {u} -> {r.url[:70]} | links: {links}")
        m = re.findall(r"(?i)(10[- ]?year[^<]{0,80}\d+\.\d+)", t)[:3]
        if m:
            print("     10y mentions:", m)
    except Exception as e:
        print("ERR", type(e).__name__, str(e)[:80], u)
