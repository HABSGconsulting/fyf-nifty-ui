#!/usr/bin/env python3
"""Read-only MoSPI API check. Logs in with secrets MOSPI_USERNAME / MOSPI_PASS, never prints the token or password,
then prints the shape of a few CPI rows so the real feed can be written against facts."""
import json, os, re, sys
import requests

BASE = "https://api.mospi.gov.in"
UA = {"User-Agent": "Mozilla/5.0 FYF-data-check"}
USER, PW = os.environ.get("MOSPI_USERNAME", ""), os.environ.get("MOSPI_PASS", "")


def clean(t):
    t = str(t)
    for s in (USER, PW):
        if s:
            t = t.replace(s, "***")
    return t[:300]


def main():
    if not USER or not PW:
        print("secrets missing"); return 1
    print("secret lengths: username", len(USER), "password", len(PW), "| username has @:", "@" in USER, "has dot:", "." in USER)
    s = requests.Session(); s.headers.update(UA)
    # 1. what does the live API say about login and the CPI parameters?
    for path in ():
        try:
            r = s.get(BASE + path, timeout=30)
        except Exception as e:
            print(path, type(e).__name__); continue
        ct = r.headers.get("content-type", "")
        print(path, r.status_code, ct[:30], len(r.content))
        if r.status_code == 200 and "json" in ct:
            d = r.json()
            for p, ops in (d.get("paths") or {}).items():
                for m, op in ops.items():
                    body = (((op.get("requestBody") or {}).get("content") or {}).get("application/json") or {}).get("schema") or {}
                    params = [x.get("name") for x in op.get("parameters", [])]
                    print("  ", m.upper(), p, "body:", json.dumps(body)[:300], "params:", params)
            break
    # 1b. the Swagger page the manual points to
    for path in ():
        try:
            r = s.get(BASE + path, timeout=30)
        except Exception as e:
            print(path, type(e).__name__); continue
        t = r.text
        print(path, r.status_code, r.headers.get("content-type", "")[:30], len(t))
        if "login" in t.lower() or '"paths"' in t:
            for m in re.finditer(r'(?i)"(/[^"]*login[^"]*|/[^"]*signup[^"]*)"', t):
                print("   endpoint:", m.group(1))
        print("   srcs:", re.findall(r'(?i)(?:src|href)="([^"]+)"', t)[:8])
    # 2. login
    token = None
    paths = ["/api/users/login"]
    combos = [(pp, body) for pp in paths for body in ({"username": USER, "password": PW}, {"email": USER, "password": PW})]
    for pp, body in combos:
        try:
            r = s.post(BASE + pp, json=body, timeout=30)
        except Exception as e:
            print("login", type(e).__name__); continue
        if r.status_code == 404:
            print(pp, "404"); continue
        try:
            j = r.json()
        except Exception:
            j = {}
        print("login", pp, "with", list(body)[0], "→ HTTP", r.status_code, "| msg:", clean(j.get("msg")), "| statusCode:", j.get("statusCode"))
        resp = j.get("response") if isinstance(j, dict) else None
        tok = resp if isinstance(resp, str) else (resp or {}).get("token") if isinstance(resp, dict) else None
        if not tok and isinstance(j, dict):
            print("   reply keys:", sorted(j), "| response type:", type(resp).__name__, "| inner keys:", sorted(resp) if isinstance(resp, dict) else "-")
        if tok:
            token = tok; print("token received, length", len(tok)); break
    if not token:
        print("NO TOKEN: login did not work with either field name"); return 0
    P = "/api/cpi/getCPIIndex"
    H = {"Authorization": token}

    def probe(label, prm, path=P):
        r = s.get(BASE + path, params={**prm, "page": "1", "limit": "200"}, headers=H, timeout=120).json()
        d = r.get("data") or []
        md = r.get("meta_data") or {}
        print(f"{label:58} total={md.get('totalRecords')} got={len(d)} msg={clean(r.get('msg') or r.get('message'))[:40]} |",
              sorted({(str(x.get('baseyear')), str(x.get('year')), str(x.get('month'))[:3]) for x in d})[:5],
              sorted({str(x.get('state')) for x in d})[:2], sorted({str(x.get('sector')) for x in d}))
        return d, md
    W = "/api/wpi/getWpiRecords"
    d, md = probe("WPI none", {}, W)
    print("   keys:", sorted(d[0]) if d else None, "| first:", json.dumps(d[:2], ensure_ascii=False)[:600])
    print("   majorgroups:", sorted({str(x.get("majorgroup")) for x in d}), "| groups:", sorted({str(x.get("group")) for x in d})[:6])
    for label, prm in (("year=2026", {"year": "2026"}), ("year=2026 month_code=9", {"year": "2026", "month_code": "9"}),
                       ("year=2026 month_code=10", {"year": "2026", "month_code": "10"}), ("year=2026 month_code=11", {"year": "2026", "month_code": "11"}),
                       ("base_year=2011-12 year=2026", {"base_year": "2011-12", "year": "2026"}),
                       ("year=2025 month_code=12", {"year": "2025", "month_code": "12"}), ("year=2013", {"year": "2013"}), ("year=2012", {"year": "2012"})):
        probe("WPI " + label, prm, W)
    d, md = probe("WPI 2026 majorgroup filter?", {"year": "2026", "majorgroup_code": "1"}, W)
    big = []
    for pg in range(1, 4):
        r = s.get(BASE + W, params={"year": "2026", "page": str(pg), "limit": "200"}, headers=H, timeout=120).json()
        big += r.get("data") or []
    print("WPI 2026 sample rows:", len(big), sorted({(str(x.get("year")), str(x.get("month"))) for x in big}))
    top = [x for x in big if str(x.get("majorgroup")).lower().startswith("wholesale price index")][:6]
    print("   headline rows:", json.dumps(top, ensure_ascii=False)[:900])
    print("   majorgroups seen:", sorted({str(x.get("majorgroup")) for x in big}))
    # 4. metadata link on the home page
    try:
        h = s.get(BASE, timeout=30).text
        print("home links:", sorted(set(re.findall(r'(?i)["\'(]([^"\'()\s]*(?:meta|\.xls)[^"\'()\s]*)', h)))[:10])
    except Exception as e:
        print("home", type(e).__name__)
    return 0


if __name__ == "__main__":
    sys.exit(main())
