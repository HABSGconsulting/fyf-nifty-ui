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


def main():
    u = "https://pib.gov.in/allRel.aspx?reg=3&lang=1"
    r = s.get(u, timeout=40); h = r.text
    d, sel = fields(h)
    print("hidden/inputs:", sorted(k for k in d)[:20])
    for k, v in sel.items():
        print("select", k, len(v), "options; selected:", [x[1] for x in v if x[2]][:2], "| sample:", [x[1][:30] for x in v[:4]])
    ls = listing(h)
    print("today's blocks:", [(hd[:40], len(it)) for hd, it in ls])
    if ls and ls[0][1]:
        print("sample link:", ls[0][1][0])
    # ministry options of interest
    for k, v in sel.items():
        for val, txt, _ in v:
            if re.search(r"(?i)statistics|finance|reserve|commerce", txt):
                print("   option", k, repr(val), txt[:60])
    # postback: pick 12 Dec 2026, ministry of statistics
    post = dict(d)
    for k, v in sel.items():                                  # keep every dropdown at its current value first
        cur = next((val for val, txt, on in v if on), v[0][0] if v else "")
        post[k] = cur
    print("buttons:", re.findall(r'(?is)<input[^>]+type="(?:submit|button|image)"[^>]*name="([^"]+)"', h)[:6])
    for k, v in sel.items():
        lk = k.lower()
        if "ministry" in lk:
            pick = next((val for val, txt, _ in v if re.search(r"(?i)statistics", txt)), None)
            if pick is not None: post[k] = pick
        elif "day" in lk:
            post[k] = "12"
        elif "month" in lk:
            post[k] = "12"
        elif "year" in lk:
            post[k] = "2026"
    print("posting fields:", {k: v[:20] for k, v in post.items() if k in sel})
    post["__EVENTTARGET"] = "ctl00$ContentPlaceHolder1$ddlday"
    post["__EVENTARGUMENT"] = ""
    try:
        r2 = s.post(u, data=post, timeout=60)
        ls2 = listing(r2.text)
        print("after postback:", r2.status_code, [(hd[:50], len(it)) for hd, it in ls2])
        for hd, it in ls2:
            for l, t in it[:6]:
                print("   ", hd[:30], "|", t[:110], l[:70])
    except Exception as e:
        print("postback failed", type(e).__name__)
    return 0


if __name__ == "__main__":
    sys.exit(main())
