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


def fields(h):
    d = {m[0]: m[1] for m in re.findall(r'(?is)<input[^>]+name="([^"]+)"[^>]*value="([^"]*)"', h)}
    sel = {}
    for name, body in re.findall(r'(?is)<select[^>]+name="([^"]+)"[^>]*>(.*?)</select>', h):
        opts = re.findall(r'(?is)<option([^>]*)>(.*?)</option>', body)
        sel[name] = [(re.search(r'value="([^"]*)"', a_).group(1) if re.search(r'value="([^"]*)"', a_) else "", re.sub(r"\s+", " ", t).strip(), "selected" in a_) for a_, t in opts]
    return d, sel


def listing(h):
    out = []
    for blk in re.split(r'(?is)<h3[^>]*>', h)[1:]:
        head = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", blk.split("</h3>")[0])).strip()
        items = re.findall(r'(?is)<a[^>]+href=[\'"]([^\'"]*PRID=\d+[^\'"]*)[\'"][^>]*>(.*?)</a>', blk)
        out.append((head, [(l, re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t)).strip()) for l, t in items]))
    return out


from concurrent.futures import ThreadPoolExecutor


def fetch(prid):
    try:
        r = s.get(f"https://pib.gov.in/PressReleasePage.aspx?PRID={prid}", timeout=30)
    except Exception:
        return prid, None
    if r.status_code != 200:
        return prid, None
    h = r.text
    t = re.search(r'(?is)<title>(.*?)</title>', h)
    ttl = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t.group(1))).strip() if t else ""
    mn = re.search(r'(?is)<h3[^>]*>(.*?)</h3>', h)
    ministry = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", mn.group(1))).strip() if mn else ""
    h1 = re.search(r'(?is)<h2[^>]*>(.*?)</h2>', h)
    title = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h1.group(1))).strip() if h1 else ttl
    body = re.sub(r"\s+", " ", re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>|<[^>]+>", " ", h))
    return prid, (ministry, title, body)


def main():
    top = 2348958
    ids = list(range(top - 900, top + 1))
    got = []
    with ThreadPoolExecutor(8) as ex:
        for prid, res in ex.map(fetch, ids):
            if res:
                got.append((prid, *res))
    print("fetched", len(got), "of", len(ids), "pages")
    by = {}
    for prid, mn, t, b in got:
        by[mn] = by.get(mn, 0) + 1
    print("ministries:", sorted(by.items(), key=lambda x: -x[1])[:25])
    hits = [g for g in got if KEYS.search(g[2]) and re.search(r"(?i)statistics|finance|commerce|reserve", g[1] + " " + g[2][:200])]
    print("key-word matches:", len(hits))
    for prid, mn, t, b in hits[:25]:
        print(f"  {prid} | {mn[:40]} | {t[:120]}")
    shown = 0
    for prid, mn, t, b in hits:
        if re.search(r"(?i)consumer price|GST|goods and services tax|industrial production|merchandise", t) and shown < 4:
            shown += 1
            i = b.lower().find("posted on")
            print(f"\n## {prid} {t[:100]}\n{b[max(i,0):max(i,0)+1500]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
