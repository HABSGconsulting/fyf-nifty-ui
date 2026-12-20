#!/usr/bin/env python3
"""Read-only probe: where does the CCIL home page get its G-sec table (#tableBodyGsec) from? Prints script context and tries
the data URLs it names, so a daily 10-year yield feed can be built on facts."""
import re, requests
s = requests.Session(); s.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"})
h = s.get("https://www.ccilindia.com/", timeout=40).text
print("home bytes", len(h))
for key in ("tableBodyGsec", "timestampGsec"):
    for m in list(re.finditer(key, h))[:4]:
        print(f"--- {key} @ {m.start()}\n", re.sub(r"\s+", " ", h[max(0, m.start() - 1500): m.end() + 1500])[:3000])
urls = sorted(set(re.findall(r"""["'](https?://www\.ccilindia\.com[^"'\s]*(?:p_p_resource_id|resource|Gsec|gsec|json|api)[^"'\s]*|/[^"'\s]*(?:p_p_resource_id|Gsec|gsec|/api/)[^"'\s]*)["']""", h)))
print("candidate urls:", len(urls))
for u in urls[:20]:
    full = u if u.startswith("http") else "https://www.ccilindia.com" + u
    full = full.replace("&amp;", "&")
    for meth in ("GET", "POST"):
        try:
            r = s.request(meth, full, timeout=30)
            print(meth, r.status_code, len(r.content), r.headers.get("content-type", "")[:30], full[:200], "|", re.sub(r"\s+", " ", r.text[:400]))
        except Exception as e:
            print(meth, "ERR", type(e).__name__, full[:200])
