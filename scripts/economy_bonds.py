#!/usr/bin/env python3
"""RBI Weekly Statistical Supplement 'Cash Reserve Ratio and Interest Rates' table -> data/economy/rbi_weekly.csv.
Rows used: 10-Year G-Sec Par Yield (FBIL) and the 364-Day Treasury Bill (Primary) Yield. The table shows five recent Fridays and the
same week a year earlier; each run adds what is new, so history builds up and the one-year change works from day one.
Usage: python scripts/economy_bonds.py [--dry]"""
import csv, os, re, sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "data", "economy", "rbi_weekly.csv")
URL = "https://www.rbi.org.in/Scripts/BS_NSDPDisplay.aspx?param=4"
ITEMS = ("10-Year G-Sec Par Yield (FBIL)", "364-Day Treasury Bill (Primary) Yield", "91-Day Treasury Bill (Primary) Yield")
MON = {m: i + 1 for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"])}


def cells(tr):
    return [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", c)).replace("&nbsp;", " ").strip() for c in re.findall(r"(?is)<t[dh].*?</t[dh]>", tr)]


def parse(html):
    """-> {item: [(YYYY-MM-DD, value)]} for the weekly block; raises ValueError if the layout is not recognised."""
    m = re.search(r"Date\s*:\s*([A-Za-z]{3})[a-z]*\s+(\d{1,2}),\s*(\d{4})", re.sub(r"<[^>]+>", " ", html))
    if not m:
        raise ValueError("page date not found")
    page = date(int(m.group(3)), MON[m.group(1).lower()], int(m.group(2)))
    rows = [c for c in (cells(t) for t in re.findall(r"(?is)<tr.*?</tr>", html)) if c]
    hi = next((i for i, r in enumerate(rows) if r[0].lower().startswith("item/week ended")), None)
    if hi is None:
        raise ValueError("weekly header not found")
    labels = [c for c in rows[hi + 1] if re.match(r"^[A-Za-z]{3}\.? ?\d{1,2}$", c)]
    if len(labels) < 3:
        raise ValueError("week labels not found")
    ds, y = [], page.year
    for lab in reversed(labels):                                       # right to left, stepping the year back when the date jumps up
        mo, d = MON[lab[:3].lower()], int(re.sub(r"\D", "", lab[3:]))
        if ds and (mo, d) > (ds[-1].month, ds[-1].day):
            y -= 1
        elif not ds and date(y, mo, d) > page:
            y -= 1
        ds.append(date(y, mo, d))
    ds.reverse()
    out = {}
    for r in rows[hi + 2:]:
        if r[0] in ITEMS and len(r) == len(ds) + 1:
            vals = []
            for dt, v in zip(ds, r[1:]):
                try:
                    vals.append((dt.isoformat(), float(v)))
                except ValueError:
                    pass                                              # '..' = not available that week
            out[r[0]] = vals
    return out


def load():
    if not os.path.exists(PATH):
        return {}
    return {(r["week_end"], r["item"]): float(r["value"]) for r in csv.DictReader(open(PATH, encoding="utf-8"))}


def main():
    import requests
    s = requests.Session(); s.headers.update({"User-Agent": "Mozilla/5.0 FYF-data"})
    parsed = parse(s.get(URL, timeout=40).text)
    if not parsed.get(ITEMS[0]):
        print("bonds: 10-year row missing; nothing written"); return 1
    store = load(); new = 0
    for item, pts in parsed.items():
        for d, v in pts:
            if store.get((d, item)) != v:
                new += (d, item) not in store
                store[(d, item)] = v
    print(f"RBI weekly rates: {sum(len(v) for v in parsed.values())} values read, {new} new, {len(store)} stored")
    if "--dry" not in sys.argv:
        os.makedirs(os.path.dirname(PATH), exist_ok=True)
        with open(PATH, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow(["week_end", "item", "value"])
            for (d, item), v in sorted(store.items()):
                w.writerow([d, item, v])
    return 0


if __name__ == "__main__":
    sys.exit(main())
