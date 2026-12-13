"""Core CPI from MoSPI's base-2024 division/group indices (pure Python, no network).
MoSPI publishes neither core CPI nor weights through its API. For a fixed-base index, parent = sum(w_i x child_i), so weights
are recovered by least squares across months and checked: small residual, positive, summing to about 1. If a check fails
nothing is published. Core here = General excluding Food and beverages and Electricity, gas and other fuels (a stated definition,
not an official MoSPI series)."""
GEN = "CPI (General)"
FOOD = "Food and beverages"
HOUSING = "Housing, water, electricity, gas and other fuels"
FUEL = "Electricity, gas and other fuels"


def solve(A, b):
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


def fit(parent, children):
    """parent: {month: value}; children: {name: {month: value}} -> (weights{name: w}, max_residual) or None"""
    names = sorted(children)
    months = sorted(m for m in parent if all(m in children[n] for n in names))
    if len(months) < len(names) + 3:
        return None
    X = [[children[n][m] for n in names] for m in months]
    y = [parent[m] for m in months]
    AtA = [[sum(X[k][i] * X[k][j] for k in range(len(X))) for j in range(len(names))] for i in range(len(names))]
    Aty = [sum(X[k][i] * y[k] for k in range(len(X))) for i in range(len(names))]
    w = solve(AtA, Aty)
    if not w:
        return None
    # parent is on a 100 base, children too; weights sum to 1 when parent = sum(w x child)
    res = max(abs(sum(wi * xi for wi, xi in zip(w, X[k])) - y[k]) for k in range(len(X)))
    return dict(zip(names, w)), res


def ok(w, res, tol=0.05):
    return res <= tol and all(0 < v < 1 for v in w.values()) and 0.985 <= sum(w.values()) <= 1.015


def core_series(rows):
    """rows: list of dicts (division, group, month key 'ym', index). Returns ([(ym, core_yoy)], info) or (None, reason)."""
    div, grp = {}, {}
    for r in rows:
        v = float(r["index"])
        if r["group"] == "" and r["division"]:
            div.setdefault(r["division"], {})[r["ym"]] = v
        elif r["division"] == HOUSING and r["group"]:
            grp.setdefault(r["group"], {})[r["ym"]] = v
    if GEN not in div or FOOD not in div or FUEL not in grp or HOUSING not in div:
        return None, "missing series"
    kids = {k: v for k, v in div.items() if k != GEN}
    a = fit(div[GEN], kids)
    b = fit(div[HOUSING], grp)
    if not a or not b or not ok(*a) or not ok(*b):
        return None, f"weight fit failed (residuals {a[1] if a else None}, {b[1] if b else None})"
    wF = a[0][FOOD] / sum(a[0].values())
    wE = a[0][HOUSING] / sum(a[0].values()) * b[0][FUEL] / sum(b[0].values())
    idx = {m: (div[GEN][m] - wF * div[FOOD][m] - wE * grp[FUEL][m]) / (1 - wF - wE) for m in div[GEN] if m in div[FOOD] and m in grp[FUEL]}
    out = []
    for m in sorted(idx):
        y, mo = int(m[:4]), m[5:]
        prev = f"{y - 1}-{mo}"
        if prev in idx:
            out.append((m, round((idx[m] / idx[prev] - 1) * 100, 2)))
    if not out:
        return None, "no month has a twelve-month comparison yet"
    return out, dict(w_food=round(wF, 4), w_fuel=round(wE, 4), res_div=round(a[1], 4), res_housing=round(b[1], 4))
