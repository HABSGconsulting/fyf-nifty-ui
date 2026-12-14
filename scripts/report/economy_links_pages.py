"""PDF pages for 'How the pieces connect': one page per connection chart (chart, the numbers in plain words, how to read it,
other drivers, sources and guide links) plus the correlation table. Reads public/economy/links.json and the English text in
config/economy_links.json, the same files the website uses. Descriptive only; no forecasts."""
import json, os
import kit as K

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
J = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding="utf-8"))
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
HOME = {"rates": "Policy rate", "growth": "Growth", "rupee": "Currency", "oil": "Currency", "gold": "Currency", "global": "Global", "vix": "Global"}


def sg(v, d=2):
    return ("+" if v > 0 else "−" if v < 0 else "") + f"{abs(v):.{d}f}"


def mlabel(m):
    return f"{MONTHS[int(m[5:]) - 1]} {m[:4]}"


def fill(t, **kw):
    for k, v in kw.items():
        t = t.replace("{" + k + "}", str(v))
    return t


def xs_of(P):
    return [int(m[:4]) + (int(m[5:]) - 1) / 12 for m in P["months"]]


def chart(P, T, L):
    xs = xs_of(P); n = len(xs)
    col = [K.TEAL, K.AMBER, "#475569"]
    yrs = max(1, round(n / 12 / 6))
    ticks = [(x, m[:4]) for x, m in zip(xs, P["months"]) if m[5:] == ("03" if P.get("quarterly") else "01") and int(m[:4]) % yrs == 0]
    lab = L["labels"]

    def ser(sr, c):
        return {"pts": [(x, v) for x, v in zip(xs, sr["values"]) if v is not None], "color": c, "width": 1.7}
    if P.get("dual"):
        a = K.fig(K.line_chart([ser(P["series"][0], col[0])], h=84, xticks=ticks), lab[P["series"][0]["key"]] + " (start = 100)")
        b = K.fig(K.line_chart([ser(P["series"][1], col[1])], h=84, xticks=ticks, yfmt=lambda v: f"{v:.0f}"), lab[P["series"][1]["key"]].replace(" (right axis)", ""))
        return a + b
    hl = [(4, "#6b7280", "4% target")] if P["id"] == "rates" else []
    series = [ser(s, col[i]) for i, s in enumerate(P["series"])]
    cap = "; ".join(f"{['Teal', 'Amber', 'Slate'][i]}: {lab[s['key']]}" for i, s in enumerate(P["series"]))
    return K.fig(K.line_chart(series, h=118, xticks=ticks, zero=P["id"] in ("rates", "growth"), yfmt=lambda v: f"{v:,.0f}"), cap)


def bullets(P, T, L):
    S, x = P["stat"], L["ex"]
    q = bool(P.get("quarterly"))
    unit = x["unit_q"] if q else x["unit_m"]
    out = []
    if P["id"] == "rates":
        real, cpi = P["series"][2]["values"], P["series"][1]["values"]
        rn = S["repo_now"]["value"] if S.get("repo_now") else S["latest"]["repo"]
        n = len(real); avg = sum(real) / n
        hi = sum(1 for v in cpi if v > 6); lo = sum(1 for v in cpi if v < 2)
        m = dict(real=sg(S["latest"]["real"]), repo=f"{S['latest']['repo']:.2f}", cpi=f"{S['latest']['cpi']:.2f}", **{"from": mlabel(S["from"])},
                 avg=sg(avg), below=S["below_zero_months"], months=n, share=int(S["below_zero_months"] / n * 100 + .5), hi=hi, lo=lo, mid=n - hi - lo, r2=sg(rn - 2), r6=sg(rn - 6), repo_now=f"{rn:.2f}", since=mlabel(S["repo_now"]["since"][:7]) if S.get("repo_now") else "", to=mlabel(S["to"]))
        for k in ("rates_b1", "rates_b2", "rates_b3", "rates_b4"):
            out.append(fill(x[k], **m))
        return out, x["rates_cav"]
    r = S.get("r")
    if r is None:
        return out, ""
    a = abs(r); si = 0 if a < .2 else 1 if a < .4 else 2 if a < .7 else 3
    out.append(fill(x["scale"], r=sg(r), s=x["s"][si], sign=x["pos"] if r >= 0 else x["neg"]) + (" " + T["meaning"] if T.get("meaning") else ""))
    if P["kind"] == "rebased" or P.get("dual"):
        out.append(fill(x["levels"], cf=mlabel(P["months"][0]), **{"from": mlabel(S["from"]), "to": mlabel(S["to"])}))
    if "r2" in S:
        p = int(S["r2"] * 100 + .5); out.append(fill(x["r2"], p=p, q=100 - p))
    if S.get("ci"):
        zero = S["ci"][0] <= 0 <= S["ci"][1]
        t = fill(x["ci"], n=S["n_eff"], unit=unit, lo=sg(S["ci"][0]), hi=sg(S["ci"][1])) + " " + (x["ci0"] if zero else x["ci1"])
        if S["n_eff"] < S["n"] * .6:
            t += " " + fill(x["overlap"], neff=S["n_eff"], n=S["n"])
        out.append(t)
    if S.get("ex"):
        out.append(fill(x["ex_a"], d=S["ex"]["dropped"], r=sg(S["ex"]["r"])) + " " + (x["ex_big"] if a - abs(S["ex"]["r"]) > .15 else x["ex_ok"]))
    if S.get("roll"):
        R = S["roll"]
        t = fill(x["roll"], w=R["w"], unit=(x["step_q"] if q else x["step_m"])[0], min=sg(R["min"]), max=sg(R["max"]), last=sg(R["last"]))
        if .05 < R["neg_share"] < .95:
            t += " " + fill(x["roll_neg"], pct=int(R["neg_share"] * 100 + .5))
        out.append(t + " " + x["roll_end"])
    if S.get("rho") is not None:
        out.append(fill(x["rho"], rho=sg(S["rho"])) + " " + (fill(x["rho_gap"], r=sg(r)) if abs(S["rho"] - r) > .2 else fill(x["rho_ok"], r=sg(r))))
    lg = S.get("lag")
    if lg and lg["k"] != 0 and abs(lg["r"]) - a > .1:
        lead = T["lead"][0] if lg["k"] > 0 else T["lead"][1]; other = T["lead"][1] if lg["k"] > 0 else T["lead"][0]
        w = (x["step_q"] if q else x["step_m"])
        out.append(fill(x["lag"], lead=lead, other=other, k=abs(lg["k"]), u=w[0] if abs(lg["k"]) == 1 else w[1], rl=sg(lg["r"]), r=sg(r)))
    return out, ""


def scatter_html(P, T, L):
    S = P["stat"]; pts = S.get("pts")
    if not pts or len(pts) < 8:
        return ""
    n = len(pts); mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n
    sxx = sum((p[0] - mx) ** 2 for p in pts); b = sum((p[0] - mx) * (p[1] - my) for p in pts) / sxx if sxx else 0
    svg = K.scatter([tuple(p) for p in pts], xline=(0, ""), trend=(my - b * mx, b), w=330, h=150, xlabel=T["xlab"])
    return f'<div class="fig">{svg}</div><div class="cap">{K.e(L["ex"]["sc_h"].replace("{period}", L["ex"]["per_q"] if P.get("quarterly") else L["ex"]["per_m"]))}. {K.e(T["ylab"])} up.</div>'


def panel_page(P, T, L, g, en):
    x = L["ex"]; S = P["stat"]
    bl, cav = bullets(P, T, L)
    r = S.get("r")
    head = ""
    if r is not None:
        a = abs(r); si = 0 if a < .2 else 1 if a < .4 else 2 if a < .7 else 3
        head = f'<p class="et"><b>{sg(r)}</b> &nbsp;{K.e(x["s"][si])}, {K.e(x["pos"] if r >= 0 else x["neg"])} link &nbsp;·&nbsp; 95% range {sg(S["ci"][0])} to {sg(S["ci"][1])} &nbsp;·&nbsp; {S["n"]} observations</p>' if S.get("ci") else ""
    body = f'<div class="dn"><div class="kick">{K.e(HOME[P["id"]])} · How the pieces connect</div><h1>{K.e(T["title"])}</h1>' + chart(P, T, L) + head
    body += '<div class="box"><p><b>The idea.</b> ' + K.e(T["idea"]) + "</p><p><b>How to read it.</b> " + K.e(T["read"]) + "</p></div>"
    body += '<h2>What the number means</h2>' + K.points([K.e(t) for t in bl])
    if cav:
        body += f'<p class="note">{K.e(cav)}</p>'
    sc = scatter_html(P, T, L)
    if sc:
        tab = K.table(["Correlation", "Strength"], [(K.e(a), K.e(b)) for a, b in x["tab"]])
        body += f'<div class="g2"><div>{sc}</div><div>{tab}<p class="note">{K.e(x["tab_n"])}</p></div></div>'
    body += '<p class="et"><b>' + K.e(x["drivers_h"]) + ".</b> " + K.e(T["drivers"]) + "</p>"
    if T.get("cites"):
        body += '<p class="et"><b>' + K.e(x["cites_h"]) + ".</b> " + " ".join(f'{K.e(c["t"])} <i>({K.e(c["src"])}, {K.e(c["url"].replace("https://", ""))})</i>' for c in T["cites"]) + "</p>"
    gl = [s for s in en["panels"][P["id"]].get("guides", []) if s in g]
    if gl:
        body += '<p class="et"><b>Guides.</b> ' + " &nbsp;·&nbsp; ".join(f'{K.e(g[s]["title"])} ({K.e(g[s]["url_en"].replace("https://", ""))})' for s in gl[:3]) + "</p>"
    body += f'<p class="note">{K.e(x["foot"])}</p></div>'
    first = g[gl[0]] if gl else None
    return (T["title"], T["title"], body, K.more(first["title"], first["url_en"]) if first else "")


def matrix_page(M, L, g, en):
    keys = M["keys"]
    rows = []
    for i, k in enumerate(keys):
        cells = []
        for j, v in enumerate(M["cells"][i]):
            cells.append("·" if i == j else "–" if v is None else sg(v))
        rows.append((f"<b>{K.e(L['keys'][k])}</b>",) + tuple(cells))
    hdr = [""] + [L["keys"][k].replace("India VIX", "VIX").replace("US 10-yr yield", "US10Y") for k in keys]
    body = ('<div class="kick">How the pieces connect</div><h1>' + K.e(L["matrix"].get("title", L["ui"]["table_h"])) + "</h1>"
            f'<p class="lead">{K.e(L["ui"]["table_unit"].replace("{from}", mlabel(M["from"])).replace("{to}", mlabel(M["to"])))}</p>'
            + K.table(hdr, rows, right=tuple(range(1, len(hdr)))) + f'<div class="box"><p><b>The idea.</b> {K.e(L["matrix"]["idea"])}</p><p>{K.e(L["matrix"]["caution"])}</p></div>'
            + K.insight("How each pair of series moved month to month over five years; values run from −1 to +1.", "Pairs close to 0 moved independently; pairs near +1 or −1 moved together or in opposite directions in this sample.", "A five-year sample is not a rule, and correlation does not show that one causes the other.")
            + f'<p class="note">{K.e(L["ui"]["note"])}</p>')
    gl = [s for s in en["matrix"].get("guides", []) if s in g]
    return ("Who moves with whom", "Who moves with whom", body, K.more(g[gl[0]]["title"], g[gl[0]]["url_en"]) if gl else "")


def pages(g):
    lk = J("public", "economy", "links.json")
    if not lk.get("panels"):
        return []
    cfg = J("config", "economy_links.json"); L = cfg["en"]
    out = []
    for P in lk["panels"]:
        T = L["panels"].get(P["id"])
        if T and P["id"] in HOME:
            out.append(panel_page(P, T, L, g, L))
    if lk.get("matrix"):
        out.append(matrix_page(lk["matrix"], L, g, L))
    return out
