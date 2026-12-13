"""Read-only probe of the MoSPI API for National Accounts (GDP). Prints status and the shape of answers; never the token."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from economy_mospi_feed import Api, BASE

api = Api()
api.login()
CANDS = ["/api/nas/getNasBaseYear", "/api/nas/getNASBaseYear", "/api/nas/getNasFilterByBaseYear", "/api/nas/getNASFilter", "/api/nas/getNASData",
         "/api/nas/getNasData", "/api/nas/getNASIndicatorList", "/api/nas/getIndicators", "/api/nas/getNasIndicators",
         "/api/gdp/getGDPData", "/api/nas", "/api/nas/getNASStatement", "/api/cpi/getCpiBaseYear"]
for p in CANDS:
    for params in ({}, {"base_year": "2022-23"}, {"base_year": "2011-12"}):
        j = api.get(p, params)
        txt = json.dumps(j)[:420]
        print(p, params, "->", txt)
        if j and "not found" not in txt.lower() and "invalid" not in txt.lower():
            break
for u in ("/swagger.json", "/openapi.json", "/api-docs", "/docs", "/swagger/index.html"):
    r = api.s.get(BASE + u, timeout=30)
    print(u, r.status_code, r.headers.get("content-type", ""), r.text[:200].replace("\n", " "))
