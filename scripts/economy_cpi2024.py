#!/usr/bin/env python3
"""Read-only probe of the MoSPI CPI base-2024 series (All-India, combined). Prints the shape, the divisions available and
whether weights come with the rows, so the core-CPI calculation is written against facts. Never prints credentials."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from economy_mospi_feed import Api, BASE as BASE_URL


def main():
    api = Api()
    for path, prm in (("/api/cpi/getCpiBaseYear", {}), ("/api/cpi/getCpiFilterByLevelAndBaseYear", {"base_year": "2024", "level": "Division", "series_code": "Current"}),
                      ("/api/cpi/getCpiFilterByLevelAndBaseYear", {"base_year": "2024", "level": "Group", "series_code": "Current"})):
        j = api.get(path, prm)
        print("meta", path, prm.get("level", ""), "->", json.dumps(j, ensure_ascii=False)[:1500])
    import requests
    api.login()
    U = "/api/cpi/getCPIData"
    for prm in ({"base_year": "2024", "level": "Group", "series": "Current", "year": "2026", "state_code": "1", "sector_code": "3"},
                {"base_year": "2024", "level": "Group", "series_code": "Current", "year": "2026", "state_code": "1"},
                {"base_year": "2024", "level": "Group", "series": "Current", "year": "2026", "state_code": "1", "sector_code": "3", "month_code": "10"},
                {"base_year": "2024", "level": "Item", "series": "Current", "year": "2026", "state_code": "1", "sector_code": "3"},
                {"base_year": "2024", "level": "Division", "series": "Current", "year": "2026", "state_code": "1", "sector_code": "3"}):
        r = api.s.get(BASE_URL + U, params={**prm, "page": "1", "limit": "200"}, headers={"Authorization": api.token}, timeout=120)
        print("raw", prm.get("level"), {k: v for k, v in prm.items() if k in ("series", "series_code", "month_code")}, "->", r.status_code, r.text[:500].replace(chr(10), " "))
        try:
            d = r.json().get("data") or []
        except Exception:
            d = []
        if d:
            print("   rows:", len(d), "keys:", sorted(d[0]), "| sample:", json.dumps(d[:3], ensure_ascii=False)[:700])
            for k in ("month", "division", "group", "class", "level", "state", "sector", "subgroup"):
                v = sorted({str(x.get(k)) for x in d if k in x})
                if v:
                    print(f"   {k} ({len(v)}):", v[:40])
            print("   weight-like keys:", [k for k in d[0] if "weight" in k.lower()])
    for prm in ({"base_year": "2024"}, {"base_year": "2024", "year": "2026"}, {"base_year": "2024", "series": "Current", "year": "2026", "state_code": "99", "sector_code": "3"},
                {"base_year": "2024", "year": "2026", "state_code": "99", "sector_code": "3", "level": "Division"}):
        j = api.get(U, {**prm, "page": "1"})
        d = j.get("data") or []
        print("unified", prm, "->", len(d), "| total", (j.get("meta_data") or {}).get("totalRecords"), "| msg", str(j.get("msg") or j.get("message"))[:80])
        if d:
            print("   keys:", sorted(d[0]), "| sample:", json.dumps(d[:3], ensure_ascii=False)[:800])
            for k in ("month", "division", "group", "class", "level", "state", "sector"):
                v = sorted({str(x.get(k)) for x in d if k in x})
                if v:
                    print(f"   {k} ({len(v)}):", v[:30])
            print("   weight-like keys:", [k for k in d[0] if "weight" in k.lower()])
    P = "/api/cpi/getCPIIndex"
    for label, prm in (("2024 / 2026 / state 99 / sector 3", {"base_year": "2024", "series": "Current", "year": "2026", "state_code": "99", "sector_code": "3"}),
                       ("2024 / 2026 / no state", {"base_year": "2024", "series": "Current", "year": "2026"})):
        rows = api.pages(P, prm)
        print(f"== {label}: {len(rows)} rows")
        if not rows:
            continue
        print("keys:", sorted(rows[0]))
        print("first rows:", json.dumps(rows[:3], ensure_ascii=False)[:900])
        for k in ("month", "state", "sector", "division", "group", "class", "subclass", "sub_class", "subgroup", "imputation"):
            vals = sorted({str(x.get(k)) for x in rows if k in x})
            if vals:
                print(f"  {k} ({len(vals)}):", vals[:40])
        print("  weight-like keys:", [k for k in rows[0] if "weight" in k.lower() or k.lower() in ("wt", "w")])
        gen = [x for x in rows if "general" in json.dumps(x).lower()][:6]
        print("  general rows:", json.dumps(gen, ensure_ascii=False)[:700])
    combos = [{"base_year": "2024"}, {"base_year": "2024", "year": "2026"}, {"base_year": "2024", "series": "Current"}, {"base_year": "2024", "series": "Back"},
              {"base_year": "2024", "year": "2026", "month_code": "1"}, {"base_year": "2024", "year": "2026", "month_code": "10"}, {"base_year": "2024", "year": "2025"},
              {"base_year": "2012", "series": "Current", "year": "2026", "state_code": "99", "sector_code": "3"}, {"base_year": "2012", "series": "Current", "year": "2025", "month_code": "12", "state_code": "99", "sector_code": "3"}]
    for prm in combos:
        j = api.get(P, {**prm, "page": "1"})
        d = j.get("data") or []
        print("combo", prm, "->", len(d), "| total", (j.get("meta_data") or {}).get("totalRecords"), "| msg", str(j.get("msg") or j.get("message"))[:80], "| keys", sorted(d[0])[:14] if d else "-",
              "| months", sorted({(str(x.get("year")), str(x.get("month"))[:3]) for x in d})[:4])
    try:
        print("filters:", json.dumps(api.get("/api/cpi/getCPIFilterByBaseYear", {"base_year": "2024"}) if False else {})[:10])
    except Exception:
        pass
    for yr in ("2025",):
        rows = api.pages(P, {"base_year": "2024", "series": "Current", "year": yr, "state_code": "99", "sector_code": "3"})
        print(f"== 2024-base for {yr}: {len(rows)} rows; months:", sorted({str(x.get('month')) for x in rows}))
    print("api calls:", api.calls)


if __name__ == "__main__":
    main()
