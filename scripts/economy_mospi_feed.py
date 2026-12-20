#!/usr/bin/env python3
"""MoSPI API history feed: All-India CPI (combined sector) and WPI headline/major groups, to data/economy/*.csv.
Needs secrets MOSPI_USERNAME / MOSPI_PASS. Never prints them or the token. Incremental where it can be.
Usage: python scripts/economy_mospi_feed.py cpi|wpi [--dry]"""
import csv, json, os, sys, time
from datetime import date

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "economy")
BASE = "https://api.mospi.gov.in"
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
PARSER = "mospi-1"


class Api:
    def __init__(self):
        self.s = requests.Session(); self.s.headers.update({"User-Agent": "Mozilla/5.0 FYF-data"})
        self.token = None; self.t0 = 0; self.calls = 0

    def login(self):
        u, p = os.environ.get("MOSPI_USERNAME", ""), os.environ.get("MOSPI_PASS", "")
        if not u or not p:
            raise RuntimeError("MOSPI secrets are not set")
        r = self.s.post(BASE + "/api/users/login", json={"username": u, "password": p}, timeout=40)
        j = r.json() if r.headers.get("content-type", "").startswith("application/json") else {}
        resp = j.get("response")
        self.token = resp if isinstance(resp, str) else (resp or {}).get("token")
        if not self.token:
            raise RuntimeError(f"MoSPI login failed (HTTP {r.status_code})")
        self.t0 = time.time()

    def get(self, path, params):
        if not self.token or time.time() - self.t0 > 10 * 60:            # tokens last 15 minutes
            self.login()
        for attempt in range(3):
            self.calls += 1
            try:
                r = self.s.get(BASE + path, params={"limit": "200", **params}, headers={"Authorization": self.token}, timeout=120)
                if r.status_code == 401:
                    self.login(); continue
                return r.json()
            except Exception:
                time.sleep(2 * (attempt + 1))
        return {}

    def pages(self, path, params):
        pg, rows = 1, []
        while True:
            j = self.get(path, {**params, "page": str(pg)})
            d = j.get("data") or []
            rows += d
            total = (j.get("meta_data") or {}).get("totalPages") or 1
            if not d or pg >= total or pg > 400:
                return rows
            pg += 1


def mnum(name):
    try:
        return MONTHS.index(str(name).strip().lower()) + 1
    except ValueError:
        return None


def load(path, key):
    out = {}
    if os.path.isfile(path):
        for r in csv.DictReader(open(path, encoding="utf-8")):
            out[key(r)] = r
    return out


def write(path, fields, rows):
    os.makedirs(OUT, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
        for k in sorted(rows):
            w.writerow(rows[k])


def run_cpi(api, dry):
    path = os.path.join(OUT, "cpi_allindia.csv")
    store = load(path, lambda r: (r["year"], r["month"], r["group"], r["subgroup"]))
    new = 0
    for series in ("Current", "Back"):
        rows = api.pages("/api/cpi/getCPIIndex", {"base_year": "2012", "series": series, "state_code": "99", "sector_code": "3"})
        for x in rows:
            m = mnum(x.get("month"))
            if not m:
                continue
            k = (str(x["year"]), f"{m:02d}", x.get("group") or "", x.get("subgroup") or "")
            if k not in store:
                new += 1
            store[k] = {"year": k[0], "month": k[1], "group": k[2], "subgroup": k[3], "index": x.get("index") or "",
                        "inflation": x.get("inflation") if x.get("inflation") is not None else "", "status": x.get("status") or "", "series": series}
        print(f"CPI {series}: {len(rows)} rows read")
    ym = sorted({(v["year"], v["month"]) for v in store.values()})
    print(f"CPI all-India combined: {len(store)} rows, {len(ym)} months, {ym[0] if ym else ''} → {ym[-1] if ym else ''}; new {new}; calls {api.calls}")
    if not dry and store:
        write(path, ["year", "month", "group", "subgroup", "index", "inflation", "status", "series"], store)


def run_wpi(api, dry):
    path = os.path.join(OUT, "wpi_headline.csv")
    store = load(path, lambda r: (r["year"], r["month"], r["majorgroup"], r["group"]))
    this = date.today().year
    years = range(2012, this + 1) if len(store) < 500 else range(this - 2, this + 1)       # first run: everything; later: recent years
    new = 0
    for y in years:
        rows = api.pages("/api/wpi/getWpiRecords", {"year": str(y)})
        keep = 0
        for x in rows:
            if x.get("subgroup") or x.get("sub_subgroup") or x.get("item"):
                continue                                              # headline, major groups and groups only
            m = mnum(x.get("month"))
            if not m:
                continue
            k = (str(x["year"]), f"{m:02d}", x.get("majorgroup") or "", x.get("group") or "")
            if k not in store:
                new += 1
            store[k] = {"year": k[0], "month": k[1], "majorgroup": k[2], "group": k[3], "index": x.get("index_value") or "", "base_year": x.get("base_year") or ""}
            keep += 1
        print(f"WPI {y}: {len(rows)} rows read, {keep} kept")
    ym = sorted({(v["year"], v["month"]) for v in store.values()})
    print(f"WPI: {len(store)} rows, {ym[0] if ym else ''} → {ym[-1] if ym else ''}; new {new}; calls {api.calls}")
    if not dry and store:
        write(path, ["year", "month", "majorgroup", "group", "index", "base_year"], store)


def run_wpi2022(api, dry):
    """WPI on the new base 2022-23 (the series the Office of the Economic Adviser publishes from May 2026; the API's default
    call still returns the old 2011-12 base, which stops at April 2026). Headline, major groups and groups only, last two years."""
    path = os.path.join(OUT, "wpi2022_headline.csv")
    store = load(path, lambda r: (r["year"], r["month"], r["majorgroup"], r["group"]))
    this = date.today().year
    new, names = 0, set()
    for y in range(this - 1, this + 1):
        rows = api.pages("/api/wpi/getWpiRecords", {"year": str(y), "base_year": "2022-23"})
        keep = 0
        for x in rows:
            if x.get("sub_group") or x.get("sub_sub_group") or x.get("item") or x.get("subgroup") or x.get("sub_subgroup"):
                continue
            m = mnum(x.get("month"))
            if not m:
                continue
            mg = x.get("major_group") or x.get("majorgroup") or ""
            names.add(mg)
            k = (str(x["year"]), f"{m:02d}", mg, x.get("group") or "")
            if k not in store:
                new += 1
            store[k] = {"year": k[0], "month": k[1], "majorgroup": k[2], "group": k[3], "index": x.get("index_value") or "", "base_year": x.get("base_year") or "2022-23"}
            keep += 1
        print(f"WPI 2022-23 base, {y}: {len(rows)} rows read, {keep} kept")
    ym = sorted({(v["year"], v["month"]) for v in store.values()})
    print(f"WPI 2022-23 base: {len(store)} rows, {ym[0] if ym else ''} → {ym[-1] if ym else ''}; new {new}; calls {api.calls}; major groups {sorted(names)[:8]}")
    if not dry and store:
        write(path, ["year", "month", "majorgroup", "group", "index", "base_year"], store)


def main(argv=None):
    a = [x for x in (argv or sys.argv[1:])]
    dry = "--dry" in a
    feed = next((x for x in a if x in ("cpi", "wpi")), None)
    if not feed:
        print("usage: economy_mospi_feed.py cpi|wpi [--dry]"); return 2
    try:
        api = Api()
    except Exception as e:
        print(f"MoSPI {feed}: skipped, {type(e).__name__}: {str(e)[:120]}"); return 1
    bad = 0
    for fn in ((run_cpi,) if feed == "cpi" else (run_wpi, run_wpi2022)):
        try:
            fn(api, dry)
        except Exception as e:
            bad += 1
            print(f"::warning::MoSPI {fn.__name__}: failed, {type(e).__name__}: {str(e)[:120]}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
