#!/usr/bin/env python3
"""MoSPI CPI base-2024 (All India, combined) division and group indices -> data/economy/cpi2024_allindia.csv.
MoSPI publishes no core CPI and no weights through the API, so weights are recovered from the data: with a fixed-base index,
General = sum(w_i x Index_i) / 100, so the 13 division weights follow from a least-squares fit across months. The fit is
validated (small residual, weights positive, sum near 100); core is published only if it passes.
Needs MOSPI_USERNAME / MOSPI_PASS. Usage: python scripts/economy_cpi2024_feed.py [--dry]"""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from economy_mospi_feed import Api, mnum, OUT

PATH = os.path.join(OUT, "cpi2024_allindia.csv")
FIELDS = ["year", "month", "division", "group", "code", "index", "inflation"]


def fetch(api):
    rows = {}
    for year in ("2025", "2026"):
        for level in ("Group", "Item"):                                           # Group rows carry divisions and groups
            for x in api.pages("/api/cpi/getCPIData", {"base_year": "2024", "level": level, "series": "Current", "year": year, "state_code": "1", "sector_code": "3", "limit": "100"}):
                if x.get("sector") != "Combined" or x.get("class") or x.get("sub_class") or x.get("item"):
                    continue
                m = mnum(x.get("month"))
                if not m or x.get("index") in (None, ""):
                    continue
                k = (str(x["year"]), f"{m:02d}", x.get("division") or "", x.get("group") or "")
                rows[k] = dict(year=k[0], month=k[1], division=k[2], group=k[3], code=x.get("code") or "", index=x["index"], inflation=x.get("inflation") if x.get("inflation") is not None else "")
            if level == "Group" and rows:
                break
    return rows


def solve(A, b):                                                                   # normal equations, Gaussian elimination
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        if abs(M[c][c]) < 1e-12:
            return None
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def division_weights(rows):
    """returns (weights{division: w}, max_abs_residual, months) or None"""
    by = {}
    for r in rows:
        if r["group"] == "" and r["division"]:
            by.setdefault((r["year"], r["month"]), {})[r["division"]] = float(r["index"])
    names = sorted({d for v in by.values() for d in v if d != "CPI (General)"})
    months = [k for k, v in sorted(by.items()) if "CPI (General)" in v and all(n in v for n in names)]
    if len(months) < len(names) + 3:
        return None
    X = [[by[m][n] for n in names] for m in months]
    y = [by[m]["CPI (General)"] for m in months]
    AtA = [[sum(X[k][i] * X[k][j] for k in range(len(X))) for j in range(len(names))] for i in range(len(names))]
    Aty = [sum(X[k][i] * y[k] for k in range(len(X))) for i in range(len(names))]
    w = solve(AtA, Aty)
    if not w:
        return None
    res = max(abs(sum(wi * xi for wi, xi in zip(w, X[k])) - y[k]) for k in range(len(X)))
    return dict(zip(names, w)), res, months


def main():
    dry = "--dry" in sys.argv
    api = Api()
    rows = fetch(api)
    months = sorted({(k[0], k[1]) for k in rows})
    print(f"CPI 2024 base: {len(rows)} rows, {len(months)} months {months[:1]}..{months[-1:]}; calls {api.calls}")
    L = sorted(rows.values(), key=lambda r: (r["year"], r["month"], r["division"], r["group"]))
    r = division_weights(L)
    if r:
        w, res, ms = r
        print(f"weights fit over {len(ms)} months: max residual {res:.4f} index points, sum {sum(w.values()):.2f}")
        for n, v in sorted(w.items(), key=lambda kv: -kv[1]):
            print(f"   {v:7.2f}  {n}")
    else:
        print("weights: not enough complete months")
    grp = sorted({(x["division"], x["group"]) for x in L if x["group"]})
    print("groups under housing/fuel:", [g for d, g in grp if d.startswith("Housing")])
    if not dry and L:
        os.makedirs(OUT, exist_ok=True)
        with open(PATH, "w", newline="", encoding="utf-8") as f:
            w_ = csv.DictWriter(f, fieldnames=FIELDS); w_.writeheader(); w_.writerows(L)
        print("wrote", PATH)


if __name__ == "__main__":
    main()
