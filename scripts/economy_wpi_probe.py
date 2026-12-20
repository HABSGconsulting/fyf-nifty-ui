#!/usr/bin/env python3
"""Read-only probe: which months and base years does the MoSPI WPI API return now, and is November CPI (base 2024) out?"""
import collections, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from economy_mospi_feed import Api
api = Api()
for params in ({"year": "2026"}, {"year": "2026", "base_year": "2022-23"}, {"year": "2026", "base_year": "2022-2023"}, {"year": "2026", "base_year": "2022"}):
    j = api.get("/api/wpi/getWpiRecords", {**params, "page": "1"})
    d = j.get("data") or []
    c = collections.Counter((x.get("base_year"), x.get("month")) for x in d)
    print("WPI", params, "rows", len(d), "meta", j.get("meta_data"), "| keys", sorted(d[0].keys()) if d else None, "| base/month", dict(c), "| msg", str(j)[:200] if not d else "")
    heads = [x for x in d if not x.get("group") and not x.get("subgroup") and not x.get("item")][:6]
    for h in heads:
        print("   ", {k: h.get(k) for k in ("base_year", "year", "month", "majorgroup", "index_value", "inflation")})
for path in ("/api/wpi/getWpiFilters", "/api/wpi/filters", "/api/wpi/getBaseYear"):
    j = api.get(path, {})
    print(path, str(j)[:400])
j = api.get("/api/cpi/getCPIData", {"base_year": "2024", "level": "Group", "series": "Current", "year": "2026", "state_code": "1", "sector_code": "3", "limit": "100", "page": "1"})
print("CPI2024 months:", sorted({(x.get("month"), x.get("division") == "General" or x.get("division")) for x in (j.get("data") or []) if x.get("month")})[:40], "pages", j.get("meta_data"))
