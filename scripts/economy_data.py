#!/usr/bin/env python3
"""Build public/economy/data.json: latest value, as-of date and changes for every indicator that has an automatic feed.

Feeds supported today
  macro_csv   data/macro/<file>.csv   (USD/INR, Brent, US 10-year yield, dollar index)
  repo_rate   config/repo_rate_history.csv  (date,rate,source,status)
Indicators with feed.kind == "pending" are left out; the page shows their guide and official release link instead.
Never invents a number: a missing or unreadable file simply leaves that indicator out.
"""
import csv, json, os, sys
from datetime import date, datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "config", "economy_indicators.json")
OUT = os.path.join(ROOT, "public", "economy", "data.json")
STALE_DAYS = {"Daily": 6, "Weekly": 14, "Monthly": 50, "Quarterly": 120}


def read_close(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            try:
                d = r["date"][:10]
                if date.fromisoformat(d).weekday() >= 5:      # weekend quotes are not trading-day closes
                    continue
                rows.append((d, float(r["close"])))
            except (KeyError, ValueError):
                pass
    rows.sort()
    return rows


def nearest_on_or_before(rows, iso):
    best = None
    for d, v in rows:
        if d <= iso:
            best = (d, v)
        else:
            break
    return best


def shift_days(iso, days):
    return date.fromordinal(date.fromisoformat(iso).toordinal() - days).isoformat()


def change(rows, last, days, kind):
    ref = nearest_on_or_before(rows, shift_days(last[0], days))
    if not ref or not ref[1]:
        return None
    return round((last[1] - ref[1]) if kind == "pp" else (last[1] / ref[1] - 1) * 100, 2)


def macro_entry(ind, today):
    f = ind["feed"]
    path = os.path.join(ROOT, "data", "macro", f["file"])
    if not os.path.isfile(path):
        return None
    rows = [r for r in read_close(path) if r[1] > 0]
    if not rows:
        return None
    last = rows[-1]
    kind = f.get("change", "pct")
    age = (today - date.fromisoformat(last[0])).days
    return {"value": round(last[1], f.get("decimals", 2)), "asof": last[0], "unit": ind["unit"],
            "chg_1m": change(rows, last, 30, kind), "chg_1y": change(rows, last, 365, kind),
            "chg_kind": kind, "stale": age > STALE_DAYS["Daily"], "decimals": f.get("decimals", 2),
            "spark": [round(v, 4) for _, v in rows[-63:]]}


def repo_entry(ind, today):
    path = os.path.join(ROOT, "config", "repo_rate_history.csv")
    if not os.path.isfile(path):
        return None
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            try:
                rows.append((r["effective_date"], float(r["repo_rate_pct"]), (r.get("status") or "").strip()))
            except (KeyError, ValueError):
                pass
    rows.sort()
    if not rows:
        return None
    last = rows[-1]
    prev = rows[-2][1] if len(rows) > 1 else None
    out = {"value": last[1], "asof": last[0], "unit": ind["unit"], "last_move_pp": round(last[1] - prev, 2) if prev is not None else None,
           "chg_kind": "pp", "stale": False, "decimals": 2}
    if "verify" in last[2].lower():
        out["note"] = "Awaiting verification against the RBI press release"
        out["note_key"] = "verify"
    return out


def month_end(key):
    y, m = int(key[:4]), int(key[5:7])
    nxt = date(y + (m == 12), m % 12 + 1, 1)
    return date.fromordinal(nxt.toordinal() - 1).isoformat()


def amfi_field(rec, field):
    t, g = rec["total"], rec["groups"]
    if field == "aum":
        return t["aum_cr"] / 1e5
    if field == "folios":
        return t["folios"] / 1e7
    if field == "equity_net":
        return g["equity"]["net_cr"] if "equity" in g else None
    return None


def amfi_entry(ind, today):
    path = os.path.join(ROOT, "data", "economy", "amfi_monthly.json")
    if not os.path.isfile(path):
        return None
    store = json.load(open(path, encoding="utf-8"))
    f = ind["feed"]
    series = [(k, amfi_field(v, f["field"])) for k, v in sorted(store.items())]
    series = [(k, v) for k, v in series if v is not None]
    if not series:
        return None
    key, val = series[-1]
    prev = series[-2][1] if len(series) > 1 else None
    yago_key = f"{int(key[:4]) - 1}-{key[5:]}"
    yago = dict(series).get(yago_key)
    kind = f.get("change", "pct")

    def delta(a, b):
        if a is None or b is None or (kind == "pct" and not b):
            return None
        return round(a - b, 2) if kind == "abs" else round((a / b - 1) * 100, 2)
    out = {"value": round(val, f.get("decimals", 2)), "asof": month_end(key), "chg_1m": delta(val, prev), "chg_1y": delta(val, yago),
           "chg_kind": kind, "decimals": f.get("decimals", 2), "spark": [round(v, 4) for _, v in series[-24:]],
           "stale": (today - date.fromisoformat(month_end(key))).days > STALE_DAYS["Monthly"] + 20}
    if f["field"] == "equity_net":
        g = store[key]["groups"]
        out["breakdown"] = {"equity": g.get("equity", {}).get("net_cr"), "debt": g.get("debt", {}).get("net_cr"),
                            "hybrid": g.get("hybrid", {}).get("net_cr"),
                            "other": sum((g.get(x, {}).get("net_cr") or 0) for x in ("solution", "other"))}
        out["breakdown"] = {k: v for k, v in out["breakdown"].items() if v is not None}
    return out


def liquidity_entry(ind, today):
    path = os.path.join(ROOT, "data", "economy", "liquidity.csv")
    if not os.path.isfile(path):
        return None
    rows = []
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            try:
                rows.append((r["date"], -float(r["net_injection_cr"]) / 1e5))      # surplus (+) = cash absorbed by the RBI
            except (KeyError, ValueError):
                pass
    rows.sort()
    if not rows:
        return None
    last = rows[-1]
    out = {"value": round(last[1], 2), "asof": last[0], "decimals": 2, "chg_kind": "abs", "chg_1m": None, "chg_1y": None,
           "stale": (today - date.fromisoformat(last[0])).days > STALE_DAYS["Daily"]}
    ref = nearest_on_or_before(rows, shift_days(last[0], 30))
    if ref and ref[0] != last[0]:
        out["chg_1m"] = round(last[1] - ref[1], 2)
    if len(rows) >= 3:
        out["spark"] = [round(v, 3) for _, v in rows[-63:]]
    return out


def extracted_rows(ind_id):
    """Verified figures from data/economy/extracted.csv: {YYYY-MM: (value, source_url)}; the latest fetch of a period wins."""
    path = os.path.join(ROOT, "data", "economy", "extracted.csv")
    out = {}
    if os.path.isfile(path):
        for r in sorted(csv.DictReader(open(path, encoding="utf-8")), key=lambda r: r.get("fetched_at", "")):
            if r["indicator"] == ind_id:
                try:
                    out[r["period"]] = (float(r["value"]), r["source_url"])
                except ValueError:
                    pass
    return out


def extracted_entry(ind, today):
    rows = extracted_rows(ind.get("_id", ""))
    if not rows:
        return None
    e = monthly_entry(sorted((k, v[0]) for k, v in rows.items()), ind, today, decimals=ind["feed"].get("decimals", 1), kind=ind["feed"].get("change", "pp"))
    if e:
        e["source_url"] = rows[max(rows)][1]
    return e


def _chg(a, b, kind):
    return round((a / b - 1) * 100, 2) if kind == "pct" and b else round(a - b, 2)


def core_entry(ind, today):
    import csv
    path = os.path.join(ROOT, "data", "economy", "cpi2024_allindia.csv")
    if not os.path.exists(path):
        return None
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import cpi_core
    rows = [dict(r, ym=f"{r['year']}-{r['month']}") for r in csv.DictReader(open(path, encoding="utf-8"))]
    series, info = cpi_core.core_series(rows)
    if not series:
        print(f"cpi_core: not published ({info})", file=sys.stderr)
        return None
    e = monthly_entry(series, ind, today, decimals=ind["feed"].get("decimals", 1))
    if e:
        e["source_url"] = "https://esankhyiki.mospi.gov.in/macroindicators?product=cpi"
    return e


def weekly_series(item):
    path = os.path.join(ROOT, "data", "economy", "rbi_weekly.csv")
    if not os.path.exists(path):
        return []
    return sorted((r["week_end"], float(r["value"])) for r in csv.DictReader(open(path, encoding="utf-8")) if r["item"] == item)


def weekly_entry(series, decimals=2):
    """series: sorted [(YYYY-MM-DD, value)], weekly. 1M = four weeks earlier, 1Y = the same week a year earlier (within 3 days)."""
    if not series:
        return None
    d0, v0 = series[-1]
    ord_ = lambda s_: date.fromisoformat(s_).toordinal()

    def near(days):
        c = [(abs(ord_(d) - (ord_(d0) - days)), v) for d, v in series[:-1]]
        c = [x for x in c if x[0] <= 3]
        return min(c)[1] if c else None
    p1, p12 = near(28), near(364)
    return {"value": round(v0, decimals), "asof": d0, "chg_1m": None if p1 is None else round(v0 - p1, 2), "chg_1y": None if p12 is None else round(v0 - p12, 2),
            "chg_kind": "pp", "decimals": decimals, "spark": [round(v, 2) for _, v in series[-24:]], "stale": (date.today() - date.fromisoformat(d0)).days > 14}


def macro_closes(fname):
    path = os.path.join(ROOT, "data", "macro", fname)
    if not os.path.exists(path):
        return []
    out = []
    for r in csv.DictReader(open(path, encoding="utf-8")):
        try:
            out.append((r["date"], float(r["close"])))
        except (KeyError, ValueError):
            pass
    return sorted(out)


def us_on(series, day, within=4):
    """Last close on or before `day`, no more than `within` days earlier; None otherwise (never filled from further back)."""
    best = None
    for d, v in series:
        if d <= day:
            best = (d, v)
        else:
            break
    if best and (date.fromisoformat(day) - date.fromisoformat(best[0])).days <= within:
        return best[1]
    return None


def flows_entry(ind, today):
    """Latest day's net flow for one category from data/flows/fii_dii.csv, with the stored daily nets as the sparkline."""
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import flows_feed as ff
    rows = sorted((r["date"], r["net"]) for r in ff.load() if r["category"] == ind["feed"]["category"])
    if not rows:
        return None
    d, v = rows[-1]
    return {"value": round(v, 0), "asof": d, "unit": ind["unit"], "chg_1m": None, "chg_1y": None, "chg_kind": "abs", "decimals": 0,
            "spark": [round(x, 0) for _, x in rows[-63:]], "stale": (today - date.fromisoformat(d)).days > STALE_DAYS["Daily"],
            "source_url": "https://www.nseindia.com/reports/fii-dii"}


def nas_entry(ind, today):
    """Quarterly national-accounts growth from data/economy/nas_quarterly.csv (MoSPI API). Growth is computed inside one base year."""
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import economy_nas_feed as nf
    rows = nf.load()
    if not rows:
        return None
    e = monthly_entry(nf.combined_yoy(rows, ind["feed"]["indicator"]), ind, today, "pp", ind["feed"].get("decimals", 1))
    if e:
        e["source_url"] = "https://www.mospi.gov.in/"
    return e


def rbi_weekly_entry(ind, today):
    f = ind["feed"]
    if f["kind"] == "rbi_weekly":
        e = weekly_entry(weekly_series(f["item"]), f.get("decimals", 2))
    elif f["kind"] == "rbi_weekly_minus_macro":
        us = macro_closes(f["file"])
        e = weekly_entry(sorted((d, round(v - us_on(us, d), 6)) for d, v in weekly_series(f["item"]) if us_on(us, d) is not None), f.get("decimals", 2))
    else:
        a, b = dict(weekly_series(f["a"])), dict(weekly_series(f["b"]))
        e = weekly_entry(sorted((d, a[d] - b[d]) for d in a if d in b), f.get("decimals", 2))
    if e:
        e["source_url"] = "https://www.rbi.org.in/Scripts/BS_NSDPDisplay.aspx?param=4"
    return e


def monthly_entry(series, ind, today, kind="pp", decimals=1):
    """series: sorted [(YYYY-MM, value)] of year-on-year % values."""
    series = [(k, v) for k, v in series if v is not None]
    if not series:
        return None
    key, val = series[-1]
    d = dict(series)
    prev = d.get(f"{int(key[:4]) - (key[5:] == '01')}-{(int(key[5:]) - 2) % 12 + 1:02d}")
    yago = d.get(f"{int(key[:4]) - 1}-{key[5:]}")
    asof = month_end(key)
    return {"value": round(val, decimals), "asof": asof, "chg_1m": None if prev is None else _chg(val, prev, kind),
            "chg_1y": None if yago is None else _chg(val, yago, kind), "chg_kind": kind, "decimals": decimals,
            "spark": [round(v, 2) for _, v in series[-24:]],
            "stale": (today - date.fromisoformat(asof)).days > STALE_DAYS["Quarterly" if str(ind.get("freq", "")).startswith("Quarter") else "Monthly"] + 20}


def cpi_series(ind):
    path = os.path.join(ROOT, "data", "economy", "cpi_allindia.csv")
    if not os.path.isfile(path):
        return {}
    f = ind["feed"]
    series = {}
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["group"] != f["group"] or (f.get("subgroup_ends") and not r["subgroup"].endswith(f["subgroup_ends"])):
                continue
            try:
                series[f"{r['year']}-{r['month']}"] = float(r["inflation"])
            except ValueError:
                pass
    series.update(cpi2024_months(f))                           # base-2024 series from the MoSPI API, January 2026 onward
    ex = extracted_rows(ind.get("_id", ""))
    series.update({k: v[0] for k, v in ex.items()})            # press-release figures win where both exist (same numbers, release rounding)
    return series


def cpi2024_months(feed):
    """Year-on-year % from data/economy/cpi2024_allindia.csv (official MoSPI API, base 2024) for the months the headline
    series has used this base, i.e. January 2026 onward. Without this the card depended only on the AI reader."""
    want = feed.get("cpi2024")
    path = os.path.join(ROOT, "data", "economy", "cpi2024_allindia.csv")
    if not want or not os.path.isfile(path):
        return {}
    out = {}
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["division"] != want.get("division") or r["group"] != want.get("group", ""):
                continue
            k = f"{r['year']}-{r['month']}"
            if k < "2026-01":
                continue
            try:
                out[k] = float(r["inflation"])
            except (TypeError, ValueError):
                pass
    return out


def cpi_entry(ind, today):
    series = cpi_series(ind)
    if not series:
        return None
    ex = extracted_rows(ind.get("_id", ""))
    e = monthly_entry(sorted(series.items()), ind, today)
    if e and ex and max(ex) >= max(series):
        e["source_url"] = ex[max(ex)][1]
    elif e:
        e["source_url"] = "https://esankhyiki.mospi.gov.in/macroindicators?product=cpi"
    return e


def repo_on(rows, month_end_iso):
    """Repo rate in force at a date: the last change effective on or before it."""
    cur = None
    for d, v in rows:
        if d <= month_end_iso:
            cur = v
    return cur


def real_repo_entry(ind, today, reg):
    """Repo rate in force at the end of each month minus that month's year-on-year headline CPI."""
    path = os.path.join(ROOT, "config", "repo_rate_history.csv")
    cpi_ind = dict(reg["indicators"]["cpi_headline"]); cpi_ind["_id"] = "cpi_headline"
    if not os.path.isfile(path):
        return None
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            try:
                rows.append((r["effective_date"], float(r["repo_rate_pct"])))
            except (KeyError, ValueError):
                pass
    rows.sort()
    cpi = cpi_entry(cpi_ind, today)
    if not rows or not cpi:
        return None
    series = cpi_series(cpi_ind)
    out = []
    for k, v in sorted(series.items()):
        r = repo_on(rows, month_end(k))
        if r is not None:
            out.append((k, r - v))
    e = monthly_entry(out, ind, today, decimals=2)
    if e:
        e["source_url"] = cpi.get("source_url")
    return e


def wpi2022_yoy():
    """Year-on-year % of the all-commodities WPI on base 2022-23 (data/economy/wpi2022_headline.csv, MoSPI API).
    Both months of each pair come from the same base, so the two series are never mixed."""
    path = os.path.join(ROOT, "data", "economy", "wpi2022_headline.csv")
    if not os.path.isfile(path):
        return {}
    idx = {}
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["group"] or r["majorgroup"].strip().lower() not in ("wholesale price index", "all commodities", "wpi"):
                continue
            try:
                idx[f"{r['year']}-{r['month']}"] = float(r["index"])
            except ValueError:
                pass
    out = {}
    for k, v in idx.items():
        base = idx.get(f"{int(k[:4]) - 1}-{k[5:]}")
        if base:
            out[k] = (v / base - 1) * 100
    return out


def wpi_entry(ind, today):
    path = os.path.join(ROOT, "data", "economy", "wpi_headline.csv")
    if not os.path.isfile(path):
        return None
    idx = {}
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["majorgroup"] == "Wholesale price index" and not r["group"]:
                try:
                    idx[f"{r['year']}-{r['month']}"] = float(r["index"])
                except ValueError:
                    pass
    yoy = []
    for k, v in sorted(idx.items()):
        base = idx.get(f"{int(k[:4]) - 1}-{k[5:]}")
        if base:
            yoy.append((k, (v / base - 1) * 100))
    ex = extracted_rows(ind.get("_id", ""))
    series = dict(yoy)
    for k, v in wpi2022_yoy().items():                           # new base 2022-23: only for months the old base does not cover
        series.setdefault(k, v)
    series.update({k: v[0] for k, v in ex.items()})
    e = monthly_entry(sorted(series.items()), ind, today)
    if e and ex and max(ex) >= max(series):
        e["source_url"] = ex[max(ex)][1]
    return e


def build(today=None):
    today = today or date.today()
    reg = json.load(open(REG, encoding="utf-8"))
    data = {}
    for k, ind in reg["indicators"].items():
        ind["_id"] = k
        kind = ind["feed"]["kind"]
        try:
            if kind == "derived_real_repo":
                e = real_repo_entry(ind, today, reg)
                if e:
                    data[k] = e
                continue
            e = (macro_entry(ind, today) if kind == "macro_csv" else repo_entry(ind, today) if kind == "repo_rate"
                 else cpi_entry(ind, today) if kind == "mospi_cpi" else wpi_entry(ind, today) if kind == "mospi_wpi" else extracted_entry(ind, today) if kind == "extracted" else rbi_weekly_entry(ind, today) if kind in ("rbi_weekly", "rbi_weekly_spread", "rbi_weekly_minus_macro") else core_entry(ind, today) if kind == "cpi2024_core" else nas_entry(ind, today) if kind == "mospi_nas" else flows_entry(ind, today) if kind == "flows_csv" else amfi_entry(ind, today) if kind == "amfi" else liquidity_entry(ind, today) if kind == "rbi_mmo" else None)
        except Exception as ex:                      # one bad file must not block the rest
            print(f"{k}: skipped ({type(ex).__name__}: {ex})", file=sys.stderr)
            e = None
        if e:
            data[k] = e
    return {"generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "indicators": data}


MISSING_TXT = os.path.join(ROOT, "data", "economy", "MISSING_DATA.txt")
WHY = {   # what is needed for each indicator that has no live figure; the page hides it until the figure exists
    "sip": "Monthly SIP inflow: needs the AMFI monthly report read by the free-key reader (Data Backfill, official_history).",
    "demat": "Demat accounts: needs the CDSL/NSDL monthly statistics read by the free-key reader (Data Backfill, official_history).",
    "ca": "Current account balance: needs the RBI balance-of-payments release (Data Backfill, or the daily release-number scan).",
    "credit": "Corporate-bond (AAA) spread: no free, verifiable public source found yet.",
}


def missing_report(reg, out):
    """Plain-text list of every indicator the page wants but has no live figure for. Rewritten on every run, so it
    shrinks by itself as feeds arrive. The page hides these blocks and shows them again on its own."""
    want = reg["indicators"]
    gone = [k for k in want if k not in out["indicators"]]
    stale = [k for k, v in out["indicators"].items() if v.get("stale")]
    lines = ["FYF ECONOMY PAGE: DATA STATUS (written by scripts/economy_data.py on every run; do not edit by hand)",
             f"Generated: {out['generated']}",
             f"Wanted: {len(want)}   Showing: {len(out['indicators'])}   Not available yet: {len(gone)}   Showing but stale: {len(stale)}", ""]
    lines.append("NOT AVAILABLE YET (hidden on the page; each appears automatically once its figure is stored):")
    for k in gone:
        ind = want[k]
        lines.append(f"- {k}: {ind.get('title', k)} [feed: {ind['feed']['kind']}]")
        lines.append(f"    {WHY.get(k, 'Feed returned nothing in the last run; check the source and the run log.')}")
        if ind.get("source"):
            src = ind["source"]
            lines.append(f"    Source: {src.get('name', '')} {src.get('url', '')}".rstrip() if isinstance(src, dict) else f"    Source: {src}")
    if not gone:
        lines.append("- none")
    lines += ["", "SHOWING BUT STALE (the newest figure is older than expected):"]
    lines += [f"- {k}: as of {out['indicators'][k].get('asof')}" for k in stale] or ["- none"]
    return "\n".join(lines) + "\n"


def main():
    out = build()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    try:
        os.makedirs(os.path.dirname(MISSING_TXT), exist_ok=True)
        open(MISSING_TXT, "w", encoding="utf-8").write(missing_report(json.load(open(REG, encoding="utf-8")), out))
    except OSError as ex:
        print("missing-data note not written:", ex, file=sys.stderr)
    print(f"economy data: {len(out['indicators'])} indicator(s): {', '.join(sorted(out['indicators']))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
