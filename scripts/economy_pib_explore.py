#!/usr/bin/env python3
"""Read-only: which PIB RSS feeds carry the monthly releases we need (CPI, GST, IIP, GDP, exports), and what do the bodies look like?"""
import re, sys
import requests
import xml.etree.ElementTree as ET

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"}
KEYS = re.compile(r"(?i)consumer price|\bCPI\b|inflation|GST|goods and services tax|industrial production|\bIIP\b|gross domestic|\bGDP\b|merchandise|exports|wholesale price|forex|foreign exchange reserves|current account")
s = requests.Session(); s.headers.update(UA)


def feed(mod, reg=3):
    try:
        r = s.get(f"https://pib.gov.in/RssMain.aspx?ModId={mod}&Lang=1&Regid={reg}", timeout=30)
    except Exception as e:
        print(f"ModId={mod:<3} FAILED {type(e).__name__}"); return None, []
    try:
        root = ET.fromstring(r.content)
    except Exception as e:
        print(f"ModId={mod:<3} HTTP {r.status_code} {r.headers.get('content-type','')[:25]} not XML: {r.text[:80]!r}"); return None, []
    ch = root.find("channel")
    title = (ch.findtext("title") if ch is not None else "") or ""
    items = [(i.findtext("title") or "", i.findtext("link") or "", i.findtext("pubDate") or "") for i in root.iter("item")]
    return title.strip(), items


def main():
    hits = []
    for mod in list(range(1, 60)) + [86]:
        title, items = feed(mod)
        if title is None:
            continue
        match = [i for i in items if KEYS.search(i[0])]
        print(f"ModId={mod:<3} first='{(items[0][0] if items else '')[:70]}' items={len(items):<3} matching={len(match)}")
        for t, l, d in match[:4]:
            print(f"      {d[:22]:<22} {t[:110]}  {l}")
            hits.append((mod, t, l))
    print("\n--- bodies of the first few matches ---")
    seen = set()
    for mod, t, l in hits:
        if l in seen or len(seen) >= 6:
            continue
        seen.add(l)
        try:
            h = s.get(l, timeout=40).text
        except Exception as e:
            print(l, type(e).__name__); continue
        txt = re.sub(r"\s+", " ", re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>|<[^>]+>", " ", h))
        i = max(txt.lower().find("posted on"), 0)
        print(f"\n## {t[:100]}\n{l}\n{txt[i:i+1400]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
