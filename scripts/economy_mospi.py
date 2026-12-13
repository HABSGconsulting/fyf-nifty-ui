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
    # 2b. every script chunk of the front end: where does it call?
    try:
        man = s.get(BASE + "/asset-manifest.json", timeout=30)
        files = sorted({v for v in (man.json().get("files") or {}).values() if v.endswith(".js")}) if man.status_code == 200 else []
    except Exception:
        files = []
    files = files or ["/static/js/main.addddd18.js"]
    print("js files:", len(files))
    for f in files:
        try:
            js = s.get(BASE + f, timeout=60).text
        except Exception as e:
            print(f, type(e).__name__); continue
        hits = sorted(set(re.findall(r'["\'`]((?:https?://[^"\'`\s]*|/)?(?:api|cpi|wpi|iip|nas|swagger)[A-Za-z0-9_/\-\.\?=&]*(?:json|Index|index|login|signup|metadata|Metadata|docs)[A-Za-z0-9_/\-\.\?=&]*)', js)))
        print(f, len(js), hits[:25])
        for m in list(re.finditer(r'(?:Series|base_year|getCPI|getItem|getWPI|getIIP|swagger\.json|openapi)', js))[:4]:
            print("    ctx:", js[max(0, m.start() - 120): m.start() + 200].replace("\n", " "))
    for path, prm in (("/api/cpi", {}), ("/api/wpi", {}), ("/api/iip", {}), ("/cpi", {}), ("/api/cpi/swagger.json", {}), ("/api/cpi/docs", {}), ("/api/cpi/getCPIIndex", {"Series": "Current_series_2012", "Year": "2024", "Month": "1", "Format": "JSON"}),
                      ("/api/cpi/getCPIIndex", {"base_year": "2024", "series": "Current", "year": "2026", "month_code": "10"})):
        r = s.get(BASE + path, params=prm, headers={"Authorization": token}, timeout=60)
        print("RAW", path, prm, "→", r.status_code, r.headers.get("content-type", "")[:25], clean(r.text)[:200].replace("\n", " "))
    # 3. CPI rows
    def get(path, params):
        for auth in (token, "Bearer " + token):
            r = s.get(BASE + path, params=params, headers={"Authorization": auth}, timeout=90)
            try:
                d = r.json().get("data", [])
            except Exception:
                d = []
            if len(d) > 10:
                return r.status_code, d, "raw" if auth == token else "Bearer"
        return r.status_code, d, "none"
    code, rows, how = get("/api/getCPIIndex", {"Series": "Current_series_2012", "Year": "2026", "Month": "10", "Format": "JSON"})
    print("getCPIIndex 2026-10:", code, len(rows), "rows; auth style:", how)
    if rows:
        print("keys:", sorted(rows[0]))
        for k in ("state", "sector", "group", "status"):
            print(" ", k, sorted({str(r.get(k)) for r in rows})[:12])
        print("  sample:", json.dumps([r for r in rows if r.get("state") == "ALL India" and r.get("sector") == "Combined"][:6], ensure_ascii=False)[:900])
    code, rows, how = get("/api/getCPIIndex", {"Series": "Current_series_2012", "Year": "2026", "Format": "JSON"})
    print("getCPIIndex all of 2026:", code, len(rows), "rows;", sorted({str(r.get("month")) for r in rows}))
    code, rows, how = get("/api/getItemIndex", {"Year": "2026", "Month": "10", "Format": "JSON"})
    print("getItemIndex 2026-10:", code, len(rows), "rows; sample:", json.dumps(rows[:2], ensure_ascii=False)[:300])
    # 4. metadata link on the home page
    try:
        h = s.get(BASE, timeout=30).text
        print("home links:", sorted(set(re.findall(r'(?i)["\'(]([^"\'()\s]*(?:meta|\.xls)[^"\'()\s]*)', h)))[:10])
    except Exception as e:
        print("home", type(e).__name__)
    return 0


if __name__ == "__main__":
    sys.exit(main())
