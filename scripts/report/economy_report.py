"""Indian economy report from public/economy/data.json + config/economy_indicators.json (same kit as the market report).
Descriptive only: levels, changes, and where the latest reading sits among the readings shown. No forecasts."""
import json, os, sys
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from arn import VALID_EN
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit as K  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
J = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding="utf-8"))
SITE = "https://markets.fundyourfreedom.in/economy/"
INSIGHTS = {
    "Inflation: what the basket costs": ("How retail, food and wholesale prices compare with a year earlier, month by month.", "Food swings with weather and drives much of the headline; wholesale prices show what businesses pay before it reaches shops.", "A year-on-year rate also carries last year’s base, so the same price move reads differently in different months."),
    "Growth and activity": ("Quarterly GDP growth, monthly factory output and monthly GST collections.", "Together they show whether output, industry and tax-paying activity are moving the same way.", "Early estimates are revised, monthly series are noisy, and GST is a nominal rupee amount that rises with prices."),
    "Policy rate and liquidity": ("The RBI’s policy rate, what remains after subtracting retail inflation, and cash in the banking system.", "The rate after inflation is what borrowers and savers actually experience; liquidity shows how easy cash is for banks.", "Real rates depend on which inflation figure is used; this report uses the latest monthly headline."),
    "Currency, crude oil and global rates": ("The rupee, Brent crude, the US 10-year yield and the dollar index over about three months.", "India imports most of its oil and draws on global capital, so these move through its prices and flows.", "Each reading is a market price for one day; three months is a short window and says nothing about the next."),
    "The mutual fund industry": ("Industry assets, equity net flows and folios from the monthly AMFI data.", "Assets rise with new money and with market values; flows show only the new money.", "A folio is an account, not an investor, and one month’s net flow can reflect a few large redemptions."),
    "More indicators": ("Further series now published on the economy page.", "Each adds one more angle on the same picture.", "Each series has its own release timing and definition; read the note under each figure."),
}

GROUPS = [  # (kicker, title, lead, [keys], columns)
    ("Prices", "Inflation: what the basket costs", "Retail and wholesale price changes compared with the same month a year earlier.", ["cpi_headline", "cpi_food", "wpi"], 1),
    ("Output and tax", "Growth and activity", "Output, factory activity and tax collections.", ["gdp", "iip", "gst"], 1),
    ("Interest rates", "Policy rate and liquidity", "What the RBI sets, what it means after inflation, and cash in the banking system.", ["repo", "real_repo", "liquidity"], 1),
    ("Rupee and the world", "Currency, crude oil and global rates", "Daily series over about three months.", ["usdinr", "brent", "us10y", "dxy"], 2),
    ("Investors", "The mutual fund industry", "Monthly AMFI figures.", ["aum", "category", "folios"], 1),
]


def fmt_chg(v, kind, dec=2):
    if v is None:
        return "–"
    return {"pp": K.num(v, 2, True) + " pp", "pct": K.pct(v, 2)}.get(kind) or K.num(v, 0 if abs(v) >= 100 else 2, True)


def labels(asof, n, step_days):
    y, m = int(asof[:4]), int(asof[5:7])
    out = []
    for i in range(n):
        back = (n - 1 - i) * step_days
        mm = m - round(back / 30.4)
        yy = y + (mm - 1) // 12
        mm = (mm - 1) % 12 + 1
        out.append(K.dstr(f"{yy}-{mm:02d}-01", "M y"))
    return out


def block(key, ind, cfg, h):
    d = ind[key]
    c = cfg[key]
    dec = d.get("decimals", 2)
    val = f"{d['value']:,.{dec}f}"
    sp = d.get("spark") or []
    n = len(sp)
    chart = ""
    rank = ""
    if n >= 6:
        daily = n > 30
        lab = labels(d["asof"], n, 1.45 if daily else 91.3 if c["freq"].lower().startswith("quarter") else 30.4)
        step = max(1, n // (4 if h < 130 else 6))
        xt = [(i, lab[i]) for i in range(0, n, step)]
        chart = K.fig(K.line_chart([{"pts": list(enumerate(sp)), "color": K.TEAL, "width": 1.8}], h=h, yfmt=lambda v: f"{v:,.{0 if abs(sp[-1]) >= 100 else 1}f}", xticks=xt, zero=min(sp) < 0 < max(sp),
                                   marks=[(n - 1, sp[-1], val, K.AMBER)]))
        below = sum(1 for x in sp if x < sp[-1])
        rank = f" Among the {n} {'daily' if daily else 'monthly'} readings shown, {below} were lower; the range is {min(sp):,.{dec}f} to {max(sp):,.{dec}f}."
    chips = f"1 month: <b>{fmt_chg(d.get('chg_1m'), d.get('chg_kind'))}</b> &nbsp;·&nbsp; 1 year: <b>{fmt_chg(d.get('chg_1y'), d.get('chg_kind'))}</b>"
    head = (f'<div class="eh"><div><div class="en">{K.e(c["title"])}</div><div class="eu">{K.e(c["unit"])} · {K.e(c["freq"])} · as of {K.dstr(d["asof"])}</div></div>'
            f'<div class="ev">{val}</div></div>')
    txt = f'<p class="et"><b>What it is.</b> {K.e(c["what"])}{rank}</p><p class="et warn"><b>Read with care.</b> {K.e(c["caution"])}</p>'
    src = f'<div class="es">{chips} &nbsp;·&nbsp; Source: {K.e(c["source"]["name"])}</div>'
    return f'<div class="eb">{head}{chart}{txt}{src}</div>'


EXTRA_CSS = """
.eb{border-top:.4mm solid #DDD5C6;padding:3mm 0 2.6mm}.eb:first-of-type{border-top:0;padding-top:0}
.eh{display:flex;justify-content:space-between;align-items:flex-end}.en{font:600 12.5pt Fraunces,serif;color:#122B25}.eu{font-size:7.8pt;color:#5B6E68;margin-top:.6mm}
.ev{font:600 22pt Fraunces,serif;color:#0B4F4A}.et{margin:1mm 0 0;font-size:8.6pt;line-height:1.42;color:#3D524C}.et.warn{color:#6b5a3a}
.dn ul.pts li{font-size:8.1pt;line-height:1.36;padding-bottom:.9mm}.dn ul.pts li:before{top:1.6mm;width:1.6mm;height:1.6mm}.dn .et,.dn .box p{font-size:8.1pt;line-height:1.38;margin:0 0 1mm}.dn .box{padding:2mm 3mm;margin:0 0 2mm}.dn h2{font-size:10pt;margin:2mm 0 1mm}.dn .note{font-size:7.3pt;margin:1mm 0 0}.dn .fig{margin:0}.dn .cap{font-size:7.2pt}.dn table{font-size:8pt}
table.apx{font-size:8pt}table.apx td{vertical-align:top;padding:1.6mm 2mm;line-height:1.35}table.apx td:first-child{width:24%}table.apx td:last-child{width:22%;color:#5B6E68}
.es{font-size:7.8pt;color:#5B6E68;margin-top:1.2mm}.g2{display:grid;grid-template-columns:1fr 1fr;gap:5mm}.g2 .eb{border-top:0}.g2 .ev{font-size:17pt}
"""


def growth_history_page(g):
    """Long history of real GDP growth, investment and consumption beside the repo rate in force at each quarter end.
    Built from data/economy/nas_quarterly.csv (MoSPI API); returns None until at least eight quarters are stored."""
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import economy_nas_feed as nf
    import economy_data as ed
    rows = nf.load()
    gdp = nf.combined_yoy(rows, "Gross Domestic Product") if rows else []
    if len(gdp) < 8:
        return None
    gf = dict(nf.combined_yoy(rows, "Gross Fixed Capital Formation"))
    pf = dict(nf.combined_yoy(rows, "Private Final Consumption Expenditure"))
    repo = []
    path = os.path.join(ROOT, "config", "repo_rate_history.csv")
    if os.path.isfile(path):
        import csv
        repo = [(r["effective_date"], float(r["repo_rate_pct"])) for r in csv.DictReader(open(path, encoding="utf-8"))]
    xs = [int(p[:4]) + (int(p[5:]) - 1) / 12 for p, _ in gdp]
    gv = [v for _, v in gdp]
    rv = [ed.repo_on(repo, p + "-28") for p, _ in gdp] if repo else []
    first, last = gdp[0][0], gdp[-1][0]
    ticks = [(x, p[:4]) for x, (p, _) in zip(xs, gdp) if p[5:] == "03" and int(p[:4]) % 2 == 0]
    c1 = [{"pts": list(zip(xs, gv)), "color": K.TEAL, "width": 1.8}]
    if rv and None not in rv:
        c1.append({"pts": list(zip(xs, rv)), "color": K.AMBER, "width": 1.6, "dash": "4 3"})
    fig1 = K.fig(K.line_chart(c1, h=150, yfmt=lambda v: f"{v:.0f}%", xticks=ticks, zero=True), "Teal: real GDP growth over the same quarter a year earlier. Amber dashes: repo rate in force at the quarter end.")
    common = [p for p, _ in gdp if p in gf and p in pf]
    c2 = [{"pts": [(int(p[:4]) + (int(p[5:]) - 1) / 12, v) for p, v in gdp], "color": K.TEAL, "width": 1.8},
          {"pts": [(int(p[:4]) + (int(p[5:]) - 1) / 12, gf[p]) for p in common], "color": K.AMBER, "width": 1.5},
          {"pts": [(int(p[:4]) + (int(p[5:]) - 1) / 12, pf[p]) for p in common], "color": "#6B7F78", "width": 1.5, "dash": "2 2"}]
    fig2 = K.fig(K.line_chart(c2, h=150, yfmt=lambda v: f"{v:.0f}%", xticks=ticks, zero=True), "Teal: GDP. Amber: investment (gross fixed capital formation). Grey dots: household consumption. All real, year on year.")
    last4 = [p for p, _ in gdp][-4:]
    tr = [(K.dstr(p + "-28", "M y"), f"{dict(gdp)[p]:.1f}%", f"{gf[p]:.1f}%" if p in gf else "–", f"{pf[p]:.1f}%" if p in pf else "–",
           f"{ed.repo_on(repo, p + '-28'):.2f}%" if repo and ed.repo_on(repo, p + "-28") is not None else "–") for p in last4]
    lo = min(gdp, key=lambda t: t[1]); hi = max(gdp, key=lambda t: t[1])
    inner = ('<div class="kick">Growth over time</div><h1>Growth and the policy rate</h1>'
             f'<p class="lead">Real GDP growth for {len(gdp)} quarters, {K.dstr(first + "-28", "M y")} to {K.dstr(last + "-28", "M y")}, beside the repo rate in force at each quarter end.</p>'
             + fig1 + fig2 + '<h2>The latest four quarters</h2>'
             + K.table(["Quarter ended", "GDP", "Investment", "Consumption", "Repo rate"], tr, right=(1, 2, 3, 4))
             + f'<p class="note">Lowest quarter: {K.dstr(lo[0] + "-28", "M y")} at {lo[1]:.1f}%; highest: {K.dstr(hi[0] + "-28", "M y")} at {hi[1]:.1f}%. Growth is computed inside one base year (2011-12 up to 2022-23, then the new 2022-23 base), never across the two, so a break in method can sit at the join. Early estimates are revised.</p>'
             + K.insight("How fast the economy, investment and household spending grew each quarter, set beside the repo rate at the time.", "Growth and interest rates move together and apart at different times; looking across many years shows how often each has happened.", "Two lines side by side show what occurred, not that one caused the other."))
    return ("Growth and the policy rate", "Growth and the policy rate", inner, K.more(g["reading-gdp-growth"]["title"], g["reading-gdp-growth"]["url_en"]))


def build(now=None):
    ind = J("public", "economy", "data.json")["indicators"]
    cfg = J("config", "economy_indicators.json")["indicators"]
    g = J("public", "guide-graph.json")["guides"]
    now = now or datetime.now(timezone(timedelta(hours=5, minutes=30)))
    asof = max(v["asof"] for v in ind.values())
    ctx = dict(doc="Indian Economy Report", asof=K.dstr(asof), generated=K.dstr(now.strftime("%Y-%m-%d")))
    pages = []

    # at a glance: one table of everything live
    rows = []
    for k, c in cfg.items():
        if k in ind:
            d = ind[k]
            dec = d.get("decimals", 2)
            rows.append((K.e(c["title"]), K.e(c["unit"]), f"<b>{d['value']:,.{dec}f}</b>", fmt_chg(d.get("chg_1m"), d.get("chg_kind")), fmt_chg(d.get("chg_1y"), d.get("chg_kind")), K.dstr(d["asof"], "M y")))
    cp, rp = ind["cpi_headline"], ind["real_repo"]
    pts = [f"<b>Prices.</b> Retail inflation was {cp['value']}% in {K.dstr(cp['asof'], 'M y')}; food inflation {ind['cpi_food']['value']}% and wholesale inflation {ind['wpi']['value']}%.",
           f"<b>Rates.</b> The repo rate is {ind['repo']['value']}%. Subtracting the latest retail inflation gives {K.num(rp['value'], 2, True)} percentage points after inflation.",
           f"<b>Output.</b> GDP grew {ind['gdp']['value']}% year on year in the latest quarter; factory output rose {ind['iip']['value']}%.",
           f"<b>Rupee.</b> USD/INR is {ind['usdinr']['value']}, {fmt_chg(ind['usdinr']['chg_1y'], 'pct')} over a year; Brent crude is US${ind['brent']['value']} a barrel.",
           f"<b>Investors.</b> Mutual fund assets stand at ₹{ind['aum']['value']} lakh crore across {ind['folios']['value']} crore folios."]
    inner = ('<div class="kick">Snapshot</div><h1>The economy at a glance</h1>'
             '<p class="lead">The official and market series now live,, each shown with its latest reading and its change over one month and one year.</p>'
             + K.table(["Indicator", "Unit", "Latest", "1 month", "1 year", "As of"], rows[:15], right=(2, 3, 4))
             + '<p class="note">Changes are in percentage points (pp) for rates and growth figures, and per cent for levels. Where a monthly release is the latest, “as of” is the month it covers.</p>')
    pages.append(("At a glance", "The economy at a glance", inner, ""))
    inner2 = ('<div class="kick">Snapshot</div><h1>The economy at a glance (continued)</h1>'
              + K.table(["Indicator", "Unit", "Latest", "1 month", "1 year", "As of"], rows[15:], right=(2, 3, 4)) + '<h2>In brief</h2>' + K.points(pts)
              + '<p class="note">Changes are in percentage points (pp) for rates and growth figures, and per cent for levels.</p>')
    pages.append(("At a glance (continued)", "At a glance (continued)", inner2, K.more(g["inflation-rates-growth-dials"]["title"], g["inflation-rates-growth-dials"]["url_en"])))

    # any live indicator not placed in a group above still reaches the report (new feeds appear automatically)
    placed = {k for g_ in GROUPS for k in g_[3]}
    extra = [k for k in cfg if k in ind and k not in placed]
    groups = list(GROUPS)
    for i in range(0, len(extra), 3):
        groups.append(("More indicators", "More indicators", "Additional series now live on the economy page.", extra[i:i + 3], 1))
    for kick, title, lead, keys, cols in groups:
        keys = [k for k in keys if k in ind]
        if not keys:
            continue
        if cols == 2:
            body = '<div class="g2">' + "".join(block(k, ind, cfg, 120) for k in keys) + "</div>"
        else:
            body = "".join(block(k, ind, cfg, 100 if len(keys) == 3 else 130) for k in keys)
        first_guide = next(s for s in cfg[keys[0]]["guides"] if s in g)
        ins = K.insight(*INSIGHTS[title]) if title in INSIGHTS else ""
        pages.append((title, title, f'<div class="kick">{K.e(kick)}</div><h1>{K.e(title)}</h1><p class="lead">{K.e(lead)}</p>' + body + ins, K.more(g[first_guide]["title"], g[first_guide]["url_en"])))

    gp = growth_history_page(g)
    if gp:
        pages.append(gp)

    app = ["<tr><td><b>" + K.e(cfg[k]["title"]) + "</b></td><td>" + K.e(cfg[k]["mechanism"]) + "</td><td>" + ", ".join(K.e(g[x]["title"]) for x in cfg[k]["guides"][:1] if x in g) + "</td></tr>" for k in cfg if k in ind]
    per = 9
    for i in range(0, len(app), per):
        n_ = i // per + 1
        pages.append(("How to read each indicator", "How to read each indicator" + (f" ({n_})" if len(app) > per else ""),
                      '<div class="kick">Appendix</div><h1>How to read each indicator</h1><p class="lead">How each series is built and where to read more on the website.</p><table class="apx"><thead><tr><th>Indicator</th><th>How it works</th><th>Guide</th></tr></thead><tbody>' + "".join(app[i:i + per]) + "</tbody></table>", ""))
    import economy_links_pages as ELP
    pages += ELP.pages(g)

    picks = ["inflation-rates-growth-dials", "macro-data-and-long-term-plans", "base-effects"]
    gh = ""
    for s in picks:
        gi = g[s]
        gh += f'<div class="guide"><div class="gq">{K.qr_svg(gi["url_en"])}</div><div><div class="tag">{K.e(gi.get("track", "Guide"))}</div><h3>{K.e(gi["title"])}</h3><a href="{K.e(gi["url_en"])}">{K.e(gi["url_en"])}</a></div></div>'
    pages.append(("Read more", "Read more", '<div class="kick">Read more</div><h1>Go deeper on the website</h1><p class="lead">Each indicator has a plain-English explanation on the website: what it measures, where it comes from and how to read it. Scan a code or tap a link.</p>' + gh
                  + f'<div class="box" style="margin-top:6mm"><p><b>The live economy page</b> is updated as each release arrives: <a href="{SITE}" style="color:{K.TEAL_D};font-weight:700">{SITE.replace("https://", "")}</a></p></div>', ""))
    legal = ('<div class="kick">Important information</div><h1>Disclosures</h1><div class="legal">'
             '<p><b>Mutual Fund investments are subject to market risks, read all scheme related documents carefully.</b></p>'
             '<p>Akhilesh Gururani is an AMFI-registered Mutual Fund Distributor, ARN-76668 (valid till ' + VALID_EN + '), EUIN E-136766. This report is strictly for education and historical perspective. It describes published data and is not investment advice or a recommendation of any scheme or security. Past performance may or may not be sustained in future and is not a guarantee of any future returns.</p>'
             '<p>Every figure is a published statistic with the date it covers. Nothing here is a forecast. Official figures are revised by their publishers; the latest release prevails. Real repo rate is the repo rate in force at month end minus that month’s headline retail inflation, calculated by Fund Your Freedom.</p>'
             '<p>Sources: Ministry of Statistics and Programme Implementation (CPI, IIP, GDP), Office of the Economic Adviser (WPI), GST Council and PIB (GST), Reserve Bank of India (repo rate, liquidity), AMFI (mutual fund data), and public market data (USD/INR, Brent crude, US 10-year yield, US dollar index). Each indicator names its source on its page.</p>'
             '<p>Disclosures and disclaimer: fundyourfreedom.in/legal/disclosures/ and fundyourfreedom.in/legal/disclaimer/. Verify the ARN at amfiindia.com/locate-distributor. Investor grievances: SEBI SCORES (scores.sebi.gov.in) and SMART ODR (smartodr.in).</p></div>')
    pages.append(("Disclosures", "Disclosures", legal, ""))
    return ctx, pages


def render(out_html, now=None):
    ctx, pages = build(now)
    total = len(pages) + 1
    toc = "".join(f'<div><span>{K.e(p[1])}</span><span>{i + 2}</span></div>' for i, p in enumerate(pages))
    cover = ('<div class="cv"><div class="kick">Fund Your Freedom · Markets</div><h1>Indian Economy<br>Report</h1>'
             '<p class="lead">Inflation, growth, interest rates, the rupee and the mutual fund industry, explained in plain words from the latest published data.</p>'
             f'<div class="meta">Latest data <b>{K.e(ctx["asof"])}</b> &nbsp;·&nbsp; Generated <b>{K.e(ctx["generated"])}</b></div>'
             f'<div class="qr"><div class="q">{K.qr_svg(SITE)}</div><div><a href="{SITE}">{SITE.replace("https://", "")}</a><p>Scan or tap for the live economy page.</p></div></div>'
             f'<div class="toch">Contents</div><div class="toc">{toc}</div></div>')
    hp = [K.page(cover, 1, total, "Cover", ctx, "cover")] + [K.page(inner, i + 2, total, t, ctx, "", more) for i, (t, _, inner, more) in enumerate(pages)]
    doc = K.document(hp, "FYF Indian Economy Report").replace("</style>", EXTRA_CSS + "</style>", 1)
    open(out_html, "w", encoding="utf-8").write(doc)
    return len(hp)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "public", "booklet", "economy-report.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    print("pages:", render(out))
