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
    for u in ("https://pib.gov.in/allRel.aspx?reg=3&lang=1", "https://pib.gov.in/allRel.aspx"):
        try:
            r = s.get(u, timeout=40)
        except Exception as e:
            print(u, type(e).__name__); continue
        h = r.text
        print("\n##", u, r.status_code, len(h))
        mins = re.findall(r'(?is)<h3[^>]*class="[^"]*font-center[^"]*"[^>]*>(.*?)</h3>', h) or re.findall(r'(?is)<h3[^>]*>(.*?)</h3>', h)
        print("headings:", [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m)).strip()[:50] for m in mins][:40])
        links = re.findall(r'(?is)<a[^>]+href="([^"]*PressReleasePage[^"]*)"[^>]*>(.*?)</a>', h)
        print("release links:", len(links))
        for l, t in links[:6]:
            print("   ", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t)).strip()[:100], l[:80])
        key = [(l, re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t)).strip()) for l, t in links if KEYS.search(t)]
        print("key matches:", [(t[:80], l[:60]) for l, t in key][:8])
        print("has date picker / viewstate:", "__VIEWSTATE" in h, "ddlday" in h.lower() or "ddlDay" in h)
    for u in ("https://mospi.gov.in/press-release", "https://mospi.gov.in/press-releases", "https://www.mospi.gov.in/press-releases", "https://mospi.gov.in/"):
        try:
            r = s.get(u, timeout=40)
        except Exception as e:
            print("\n##", u, type(e).__name__); continue
        h = r.text
        print("\n##", u, r.status_code, len(h), r.headers.get("content-type", "")[:30])
        ls = re.findall(r'(?is)<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', h)
        pr = [(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t)).strip()[:90], l[:110]) for l, t in ls if re.search(r"(?i)press|cpi|wpi|iip|gdp|inflation|price index|\.pdf", l + t)]
        print("press-ish links:", len(pr))
        for x in pr[:25]:
            print("   ", x)
    return 0


if __name__ == "__main__":
    sys.exit(main())
