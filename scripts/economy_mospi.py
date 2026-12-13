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
    q = {"Series": "Current_series_2012", "Year": "2025", "Month": "12", "Format": "JSON"}
    j = s.get(BASE + P, params=q, headers=H, timeout=120).json()
    print("top-level keys:", sorted(j), "| non-data fields:", {k: (v if not isinstance(v, (list, dict)) else type(v).__name__) for k, v in j.items() if k != "data"})
    first = [(x.get("state"), x.get("sector"), x.get("group"), x.get("subgroup")) for x in j.get("data", [])]
    print("first rows:", first[:3])
    for extra in ({"page": "2"}, {"Page": "2"}, {"page": "1", "limit": "5000"}, {"limit": "5000"}, {"Limit": "5000"}, {"pageSize": "5000"},
                  {"per_page": "5000"}, {"size": "5000"}, {"offset": "10"}):
        d = {**q, **extra}
        r = s.get(BASE + P, params=d, headers=H, timeout=120).json()
        rows = r.get("data") or []
        print("extra", extra, "→", len(rows), "rows", [k for k in r if k != "data"], "| first row differs:", [(x.get("state"), x.get("sector"), x.get("subgroup")) for x in rows[:1]] != first[:1])
    # csv format: does it also stop at 10?
    r = s.get(BASE + P, params={**q, "Format": "CSV"}, headers=H, timeout=120)
    print("CSV:", r.status_code, r.headers.get("content-type", "")[:30], len(r.text.splitlines()), "lines")
    # POST variant with token in body
    for body in ({**q, "token": token}, q):
        r = s.post(BASE + P, json=body, headers=H, timeout=120)
        print("POST", r.status_code, clean(r.text)[:100].replace("\n", " "))
    # 4. metadata link on the home page
    try:
        h = s.get(BASE, timeout=30).text
        print("home links:", sorted(set(re.findall(r'(?i)["\'(]([^"\'()\s]*(?:meta|\.xls)[^"\'()\s]*)', h)))[:10])
    except Exception as e:
        print("home", type(e).__name__)
    return 0


if __name__ == "__main__":
    sys.exit(main())
