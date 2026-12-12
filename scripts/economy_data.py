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
STALE_DAYS = {"Daily": 6, "Weekly": 14, "Monthly": 50}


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
            "chg_kind": kind, "stale": age > STALE_DAYS["Daily"]}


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
           "chg_kind": "pp", "stale": False}
    if "verify" in last[2].lower():
        out["note"] = "Awaiting verification against the RBI press release"
        out["note_key"] = "verify"
    return out


def build(today=None):
    today = today or date.today()
    reg = json.load(open(REG, encoding="utf-8"))
    data = {}
    for k, ind in reg["indicators"].items():
        kind = ind["feed"]["kind"]
        try:
            e = macro_entry(ind, today) if kind == "macro_csv" else repo_entry(ind, today) if kind == "repo_rate" else None
        except Exception as ex:                      # one bad file must not block the rest
            print(f"{k}: skipped ({type(ex).__name__}: {ex})", file=sys.stderr)
            e = None
        if e:
            data[k] = e
    return {"generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "indicators": data}


def main():
    out = build()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print(f"economy data: {len(out['indicators'])} indicator(s): {', '.join(sorted(out['indicators']))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
