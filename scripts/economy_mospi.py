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
    probe("none", {})
    probe("Series only", {"Series": "Current_series_2012"})
    probe("base_year=2012 series=Current", {"base_year": "2012", "series": "Current"})
    probe("2012 Current 2025", {"base_year": "2012", "series": "Current", "year": "2025"})
    probe("2012 Current 2025 12", {"base_year": "2012", "series": "Current", "year": "2025", "month": "12"})
    probe("2012 Current 2025 12 state 99?", {"base_year": "2012", "series": "Current", "year": "2025", "month": "12", "state_code": "99"})
    probe("2012 Current 2025 12 sector 3", {"base_year": "2012", "series": "Current", "year": "2025", "month": "12", "sector_code": "3"})
    probe("2012 Current 2025 12 sector 3 (Sector)", {"base_year": "2012", "series": "Current", "year": "2025", "month": "12", "Sector": "3"})
    probe("2024 Current", {"base_year": "2024", "series": "Current"})
    probe("2024 Back", {"base_year": "2024", "series": "Back"})
    probe("2024 Current 2026", {"base_year": "2024", "series": "Current", "year": "2026"})
    probe("2024 current lowercase", {"base_year": "2024", "series": "current", "year": "2026", "month": "1"})
    probe("2012 Back", {"base_year": "2012", "series": "Back"})
    probe("2010 Back", {"base_year": "2010", "series": "Back"})
    probe("2012 Current 2026", {"base_year": "2012", "series": "Current", "year": "2026"})
    for pth in ("/api/cpi/getItemIndex",):
        probe("items 2012 Current 2025 12", {"base_year": "2012", "series": "Current", "year": "2025", "month": "12"}, pth)
        probe("items 2024 Current", {"base_year": "2024", "series": "Current"}, pth)
    # 4. metadata link on the home page
    try:
        h = s.get(BASE, timeout=30).text
        print("home links:", sorted(set(re.findall(r'(?i)["\'(]([^"\'()\s]*(?:meta|\.xls)[^"\'()\s]*)', h)))[:10])
    except Exception as e:
        print("home", type(e).__name__)
    return 0


if __name__ == "__main__":
    sys.exit(main())
