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
    H = {"Authorization": token}

    def call(path, prm):
        r = s.get(BASE + path, params=prm, headers=H, timeout=120)
        try:
            j = r.json()
        except Exception:
            return r.status_code, [], clean(r.text)[:120]
        return r.status_code, j.get("data") or [], clean(j.get("msg"))

    P = "/api/cpi/getCPIIndex"
    code, rows, msg = call(P, {"Series": "Current_series_2012", "Year": "2025", "Month": "12", "Format": "JSON"})
    print("2012 series, Dec 2025:", code, len(rows), msg)
    if rows:
        print("keys:", sorted(rows[0]))
        for k in ("baseyear", "state", "sector", "status"):
            print(" ", k, sorted({str(r.get(k)) for r in rows})[:10])
        print("  groups:", sorted({str(r.get("group")) for r in rows})[:30])
        print("  all-india combined:", json.dumps([r for r in rows if str(r.get("state")).lower() == "all india" and r.get("sector") == "Combined"][:5], ensure_ascii=False)[:700])
    variants = [
        {"Series": "Current_series_2024", "Year": "2026", "Format": "JSON"},
        {"Series": "Current_series_2024", "Year": "2026", "Month": "10", "Format": "JSON"},
        {"Series": "Current", "Year": "2026", "Format": "JSON"},
        {"Series": "Current_series_2012", "Year": "2026", "Format": "JSON"},
        {"base_year": "2024", "series": "Current", "year": "2026", "month": "10"},
        {"base_year": "2024", "series": "Current", "year": "2026"},
        {"base_year": "2024", "series": "Current"},
        {"base_year": "2012", "series": "Current", "year": "2025", "month": "12"},
        {"Year": "2026", "Month": "10", "Format": "JSON"},
        {"Series": "Back_series_2012", "Year": "2013", "Month": "1", "Format": "JSON"},
    ]
    for v in variants:
        code, rows, msg = call(P, v)
        print("VARIANT", v, "→", code, len(rows), msg, "|", sorted({(str(r.get('baseyear')), str(r.get('year')), str(r.get('month'))) for r in rows})[:4])
    for path in ("/api/cpi/getItemIndex", "/api/cpi/getMetaData", "/api/cpi/metadata", "/api/cpi/getMetadata"):
        code, rows, msg = call(path, {"Series": "Current_series_2012", "Year": "2025", "Month": "12", "Format": "JSON"})
        print(path, code, len(rows), msg, json.dumps(rows[:1], ensure_ascii=False)[:250])
    # 4. metadata link on the home page
    try:
        h = s.get(BASE, timeout=30).text
        print("home links:", sorted(set(re.findall(r'(?i)["\'(]([^"\'()\s]*(?:meta|\.xls)[^"\'()\s]*)', h)))[:10])
    except Exception as e:
        print("home", type(e).__name__)
    return 0


if __name__ == "__main__":
    sys.exit(main())
