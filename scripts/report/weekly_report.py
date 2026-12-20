"""Weekly review: the latest five sessions, linked markets and rates against a week earlier, and the latest official releases.
Same kit and rules as the other reports: descriptive, past data only, no outlook."""
import csv, json, os, sys
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from arn import VALID_EN
from datetime import date, datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit as K  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
J = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding="utf-8"))
SITE = "https://markets.fundyourfreedom.in/"
TEAL_LINE = "#0F766E"


def series(name):
    with open(os.path.join(ROOT, "data", "macro", name + ".csv"), encoding="utf-8") as f:
        return [(r["date"], float(r["close"])) for r in csv.DictReader(f) if r["close"]]


def week_change(rows, asof, days=7):
    """latest value on or before asof, and the value on or before asof - days"""
    last = [r for r in rows if r[0] <= asof][-1]
    ref_d = (date.fromisoformat(last[0]) - timedelta(days=days)).isoformat()
    ref = [r for r in rows if r[0] <= ref_d][-1]
    return last, ref


def sector_week():
    """Weekly sector changes from stored closes; empty until six sessions are saved."""
    try:
        import sector_history as sh
    except ImportError:
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import sector_history as sh
    return sh.weekly_changes(sh.load())


def flows_tiles():
    """Two tiles with five-session net FII and DII cash-market flows, once five sessions are stored; None before that."""
    try:
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import flows_feed as ff
        rows = ff.load()
    except Exception:
        return None
    f, d = ff.window_sum(rows, "FII", 5), ff.window_sum(rows, "DII", 5)
    if not f or not d:
        return None
    cr = lambda v: ("+" if v >= 0 else "−") + f"₹{abs(v):,.0f} cr"
    tiles = [("Foreign investors (FII)", cr(f[0]), "Bought more than they sold" if f[0] >= 0 else "Sold more than they bought", "" if f[0] >= 0 else "loss"),
             ("Indian institutions (DII)", cr(d[0]), "Bought more than they sold" if d[0] >= 0 else "Sold more than they bought", "" if d[0] >= 0 else "loss")]
    return tiles, f"Five days to {K.dstr(f[2], 'd M')}. NSE provisional figures, saved by this site since it began storing them; cr = crore."


def policy_state():
    """Latest RBI policy decision stored by the MPC capture (data/policy/<date>.json); None if none."""
    d = os.path.join(ROOT, "data", "policy")
    try:
        files = sorted(f for f in os.listdir(d) if f[:4].isdigit() and f.endswith(".json"))
        return json.load(open(os.path.join(d, files[-1]), encoding="utf-8")) if files else None
    except Exception:
        return None


def calendar_rows(now, days=45):
    """Agency dates in the next `days` days, plus the next RBI policy date even when it is further away."""
    try:
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import release_calendar as rc
        cal = rc.load()
    except Exception:
        return [], ""
    today = (now or datetime.now()).date()
    left = (date.fromisoformat(rc.covered_until(cal)) - today).days
    if left < 30:
        print(f"WARNING: config/release_calendar.json covers only {max(left, 0)} more day(s); refresh it from the MoSPI and RBI calendars.")
    ev = rc.upcoming(cal, today, 50)
    pick = [x for x in ev if (date.fromisoformat(x["date"]) - today).days <= days][:6]
    rbi = next((x for x in ev if x["source"] == "rbi"), None)
    if rbi and rbi not in pick:
        pick.append(rbi)
    who = lambda x: "RBI" if x["source"] == "rbi" else "MoSPI"
    rows = [(date.fromisoformat(x["date"]).strftime("%a") + ", " + K.dstr(x["date"]), K.e(x["what"]), who(x)) for x in pick]
    return rows, cal["note"]


def pick_guides(g, moves):
    """Guides that explain what moved most this week; the NIFTY basics guide fills any gap."""
    want = []
    if moves.get("sector_spread", 0) >= 4:
        want.append("direction-vs-width-market-temperament")
    if abs(moves.get("vix", 0)) >= 1:
        want.append("implied-vs-realised-volatility-india-vix")
    if moves.get("flows"):
        want.append("reading-fii-dii-sip-flows")
    if abs(moves.get("brent", 0)) >= 3:
        want.append("crude-oil-and-india")
    if abs(moves.get("us10y", 0)) >= 0.08 or abs(moves.get("dxy", 0)) >= 0.7:
        want.append("us-yields-and-the-dollar")
    want += ["nifty-pe-march-2021-shift", "percentiles-quartiles-ranges", "what-is-nifty-50"]
    out = []
    for k in want:
        if k in g and k not in out:
            out.append(k)
    return out[:4]


def build(now=None):
    now = now or datetime.now(timezone(timedelta(hours=5, minutes=30)))
    c, arch, g = J("public", "chart-data.json"), J("data", "history_archive.json"), J("public", "guide-graph.json")["guides"]
    eco = J("public", "economy", "data.json")["indicators"]
    cfg = J("config", "economy_indicators.json")["indicators"]
    tr = [h for h in c["history"] if h.get("close") and h.get("pct_change") is not None]
    wk, base, asof = tr[-5:], tr[-6], tr[-1]["date"]
    ctx = dict(doc="Weekly Market Review", asof=K.dstr(asof), generated=K.dstr(now.strftime("%Y-%m-%d")))
    close = tr[-1]["close"]
    wpct = (close / base["close"] - 1) * 100
    ytd = c["analytics"]["card_row_2"]["ytd"]["pct"]
    closes = [x[1] for x in arch]
    r5 = [(closes[i] / closes[i - 5] - 1) * 100 for i in range(5, len(closes))]
    pctile = sum(1 for x in r5 if x < wpct) / len(r5) * 100
    up = sum(1 for h in wk if h["pct_change"] > 0)
    hi, lo = max(h["high"] for h in wk), min(h["low"] for h in wk)
    big = max(wk, key=lambda h: abs(h["pct_change"]))
    word = "rose" if wpct >= 0 else "fell"

    # ---------------------------------------------------------------- page 1: the week
    ch = K.bars([h["pct_change"] for h in wk], [K.dstr(h["date"], "d M") + " · " + h.get("weekday_short", "") for h in wk], h=150, label_fmt=lambda x: f"{x:+.2f}%", yfmt=lambda x: f"{x:.1f}%")
    sp = [(date.fromisoformat(d).toordinal(), v) for d, v in c["analytics"]["hero_sparkline_3m"]]
    wk_pts = [p for p in sp if p[0] >= date.fromisoformat(base["date"]).toordinal()]
    step = max(1, len(sp) // 6)
    line = K.line_chart([{"pts": sp, "color": TEAL_LINE, "width": 1.5}, {"pts": wk_pts, "color": K.AMBER, "width": 2.6}], h=150,
                        xticks=[(sp[i][0], K.dstr(date.fromordinal(sp[i][0]).isoformat(), "d M")) for i in range(0, len(sp), step)],
                        marks=[(sp[-1][0], sp[-1][1], f"{close:,.0f}", K.INK)])
    lower_in_100 = int(round(pctile))
    p1 = (f'<div class="kick">Week ended {K.dstr(asof)}</div><h1>NIFTY 50 weekly review</h1>'
          f'<div style="display:flex;gap:6mm;align-items:center;margin:0 0 3mm"><div style="width:20mm;flex:none">{K.qr_svg(SITE)}</div><div class="lead" style="margin:0">NIFTY 50 {word} <b>{abs(wpct):.2f}%</b> this week and closed at <b>{close:,.2f}</b>. <a href="{SITE}" style="color:{K.TEAL_D};font-weight:700">{SITE.replace("https://", "")}</a> has the live numbers; scan the code or tap the link.</div></div>'
          + K.kpis([("This week", K.pct(wpct), f"From {base['close']:,.2f} on {K.dstr(base['date'], 'd M')}", "" if wpct >= 0 else "loss"),
                    ("This year so far", K.pct(ytd), "Since the last close of 2025", "" if ytd >= 0 else "loss"),
                    ("Days the index rose", f"{up} of 5", f"Lowest {lo:,.0f}, highest {hi:,.0f}")], 3)
          + '<h2>Day by day <small>change from the day before, per cent</small></h2>' + K.fig(ch)
          + '<h2>The last three months <small>closing level; this week in amber</small></h2>' + K.fig(line)
          + K.reading("Reading this week", [
              f"NIFTY 50 moved from {base['close']:,.2f} to {close:,.2f}, a change of {K.pct(wpct)}. The biggest single day was {K.dstr(big['date'], 'd M')}, at {K.pct(big['pct_change'])}.",
              f"Is a week like this unusual? Since 2007 there have been {len(r5):,} five-day stretches. About {lower_in_100} in every 100 of them did worse than this week (the {K.nth(pctile)} percentile), so this was {'an ordinary' if 20 <= pctile <= 80 else 'an unusual'} week."],
              "One week tells you what happened, not what comes next."))

    # ---------------------------------------------------------------- page 2: inside the market
    sec = sector_week()
    mk = {}
    for name in ["midcap50", "smallcap250", "sp500", "gold", "brent", "dxy", "usdinr", "us10y", "vix"]:
        try:
            mk[name] = week_change(series(name), asof)
        except Exception:
            pass
    chg = lambda n: (mk[n][0][1] / mk[n][1][1] - 1) * 100
    pts_ = lambda n: mk[n][0][1] - mk[n][1][1]
    tiles = []
    for n, lab in [("midcap50", "Midcap 50"), ("smallcap250", "Smallcap 250")]:
        if n in mk:
            tiles.append((lab, K.pct(chg(n)), f"{mk[n][0][1]:,.2f} · NIFTY 50 {K.pct(wpct)}", "" if chg(n) >= 0 else "loss"))
    if "vix" in mk:
        v1, v0 = mk["vix"][0][1], mk["vix"][1][1]
        tiles.append(("India VIX", f"{v1:.2f}", f"{'Down' if v1 < v0 else 'Up'} from {v0:.2f} a week earlier", "amber"))
    sec_html, spread, sec_txt = "", 0, ""
    if sec:
        spread = sec[0]["pct"] - sec[-1]["pct"]
        sec_html = ('<h2>Sectors over the week <small>five days, per cent; dashed line is NIFTY 50</small></h2>'
                    + K.fig(K.hbars([(x["sector"], x["pct"]) for x in sec], ref=wpct))
                    + f'<div class="cap">Closes from {K.dstr(sec[0]["from"], "d M")} to {K.dstr(sec[0]["to"], "d M")}, saved by this site.</div>')
        sec_txt = (f"{sec[0]['sector']} was the strongest sector at {K.pct(sec[0]['pct'])} and {sec[-1]['sector']} the weakest at {K.pct(sec[-1]['pct'])}. "
                   f"That gap of {spread:.1f} percentage points is far wider than NIFTY 50's own move of {K.pct(wpct)}: big moves inside the index can cancel each other out.")
    fl = flows_tiles()
    p2 = ('<div class="kick">Inside the market</div><h1>Who moved, and by how much</h1>'
          '<p class="lead">The index is an average. This page shows the parts: sectors, smaller companies, the market’s own fear gauge, and big investors’ buying and selling.</p>'
          + sec_html
          + ('<h2>Smaller companies and the fear gauge <small>against a week earlier</small></h2>' + K.kpis(tiles, len(tiles)) if tiles else "")
          + (('<h2>Big investors’ net buying <small>five days, cash market</small></h2>' + K.kpis(fl[0], 2) + f'<p class="note">{fl[1]}</p>') if fl else "")
          + K.reading("Reading this page", [x for x in [sec_txt,
              (f"India VIX, a measure of how much movement traders expect over the next month, {'eased' if mk['vix'][0][1] < mk['vix'][1][1] else 'rose'} to {mk['vix'][0][1]:.2f}. A lower number means traders expected calmer days." if "vix" in mk else "")] if x],
              "Flows and sector moves describe the week; they are not a signal to buy or sell anything."))

    # ---------------------------------------------------------------- page 3: valuation, rates and the world
    v = J("public", "deep", "valuation.json")["current"]
    pol = policy_state()
    dec = (pol or {}).get("decision") or {}
    meet = (pol or {}).get("meeting") or {}
    p3_k = K.kpis([("P/E ratio", f"{v['pe']:.2f}", f"{K.nth(v['pe_pctile_post'])} percentile since Apr 2021 · middle value {v['pe_median_post']:.1f}"),
                   ("Price to book", f"{v['pb']:.2f}", f"{K.nth(v['pb_pctile_all'])} percentile of its history"),
                   ("Dividend yield", f"{v['dy']:.2f}%", f"{K.nth(v['dy_pctile_all'])} percentile of its history")], 3)
    rates = []
    rp = eco.get("repo")
    if rp:
        moved = dec.get("change_bps")
        rates.append(("RBI repo rate", f"<b>{rp['value']:.2f}%</b>", K.dstr(meet.get("end", rp["asof"])),
                      ("Raised by " if (moved or 0) > 0 else "Cut by " if (moved or 0) < 0 else "No change") + (f"{abs(moved) / 100:.2f} percentage point" if moved else "") + " at the last policy meeting"))
    gs = eco.get("gsec10")
    if gs:
        rates.append(("10-year government bond yield", f"<b>{gs['value']:.2f}%</b>", "Week ended " + K.dstr(gs["asof"]),
                      "–" if gs.get("chg_1m") is None else f"{K.num(gs['chg_1m'], 2, True)} points over four weeks"))
    world = []
    for n, lab, kind, what in [("sp500", "S&P 500 (US shares)", "pct", "US share prices"), ("gold", "Gold, US$ an ounce", "pct", "Gold price"),
                               ("brent", "Brent crude, US$ a barrel", "pct", "India buys most of its oil abroad"), ("usdinr", "Rupees per US dollar", "pct", "Higher means a weaker rupee"),
                               ("dxy", "US dollar index", "pct", "The dollar against major currencies"), ("us10y", "US 10-year bond yield", "pp", "US borrowing cost")]:
        if n in mk:
            x = chg(n) if kind == "pct" else pts_(n)
            world.append((lab, f"{mk[n][0][1]:,.2f}", f"<span class='{K.cls(x)}'>{K.pct(x) if kind == 'pct' else K.num(x, 2, True) + ' points'}</span>", K.e(what)))
    rel = []
    for k in ["cpi_headline", "wpi", "iip", "gdp", "gst"]:
        d = eco.get(k)
        if d:
            cv = d.get("chg_1m")
            ck = d.get("chg_kind")
            ctxt = "–" if cv is None else (K.num(cv, 2, True) + " points" if ck == "pp" else K.pct(cv) if ck == "pct" else K.num(cv, 2, True))
            rel.append((K.e(cfg[k]["title"]), K.dstr(d["asof"], "M Y"), f"<b>{d['value']:,.{d.get('decimals', 2)}f}</b> <small>{K.e(cfg[k]['unit'])}</small>", ctxt))
    ey = v.get("earnings_yield")
    p3 = ('<div class="kick">Valuation, rates and the world</div><h1>Price, interest rates and other markets</h1>'
          '<p class="lead">How expensive the index is against its own past, where interest rates stand, and how other markets that affect India moved this week.</p>'
          + '<h2>How the index is priced <small>as of ' + K.dstr(v["as_of"]) + '</small></h2>' + p3_k
          + '<h2>Interest rates</h2>' + K.table(["Rate", "Latest", "As of", "Change"], rates, right=(1,))
          + '<h2>Other markets <small>against a week earlier</small></h2>' + K.table(["Market", "Latest", "Change", "Why it is here"], world, right=(1, 2))
          + '<h2>Latest official figures</h2>' + K.table(["Figure", "For", "Latest", "Change on previous"], rel, right=(3,))
          + K.reading("Reading this page", [
              f"The P/E ratio of {v['pe']:.2f} means buyers paid about ₹{v['pe']:.0f} for every ₹1 of yearly profit of NIFTY 50 companies. Since April 2021, it was lower than today on about {int(round(v['pe_pctile_post']))} days in every 100.",
              (f"The RBI’s repo rate is {rp['value']:.2f}%. The index’s earnings yield (profit ÷ price) is {ey:.2f}%, so it is {abs(v['ey_minus_repo']):.2f} points {'below' if v['ey_minus_repo'] < 0 else 'above'} the repo rate." if rp and ey else "")],
              "A low or high P/E describes the price today. It does not say what returns will be."))

    # ---------------------------------------------------------------- page 4: week ahead, guides, disclosures
    moves = {"sector_spread": spread, "vix": pts_("vix") if "vix" in mk else 0, "flows": bool(fl), "brent": chg("brent") if "brent" in mk else 0,
             "us10y": pts_("us10y") if "us10y" in mk else 0, "dxy": chg("dxy") if "dxy" in mk else 0}
    gh = ""
    for s_ in pick_guides(g, moves):
        gi = g[s_]
        gh += f'<div class="guide" style="padding:2.6mm 0"><div class="gq" style="width:18mm;height:18mm">{K.qr_svg(gi["url_en"])}</div><div><div class="tag">{K.e(gi.get("track", "Guide"))}</div><h3 style="font-size:10.5pt">{K.e(gi["title"])}</h3><a href="{K.e(gi["url_en"])}">{K.e(gi["url_en"])}</a></div></div>'
    crow, cnote = calendar_rows(now)
    cal_html = ('<h2>Dates ahead <small>from the agencies’ own published calendars</small></h2>' + K.table(["Date", "Release", "By"], crow) + f'<p class="note">{K.e(cnote)}</p>') if crow else ""
    legal = ('<h2>Disclosures</h2><div class="legal"><p><b>Mutual Fund investments are subject to market risks, read all scheme related documents carefully.</b></p>'
             '<p>Akhilesh Gururani is an AMFI-registered Mutual Fund Distributor, ARN-76668 (valid till ' + VALID_EN + '), EUIN E-136766. This review is for education and historical perspective. It describes past data and is not investment advice or a recommendation of any scheme or security. Past performance may or may not be sustained in the future. Nothing in it is a forecast.</p>'
             '<p>Sources: NSE index data, public market data for other markets, RBI weekly statistical supplement and policy statements, NSE provisional flow figures, and official releases named on the economy page. Disclosures: fundyourfreedom.in/legal/disclosures/. Verify the ARN at amfiindia.com/locate-distributor. Grievances: SEBI SCORES (scores.sebi.gov.in) and SMART ODR (smartodr.in).</p></div>')
    p4 = ('<div class="kick">Week ahead and learn more</div><h1>What comes next on the calendar</h1>'
          '<p class="lead">Official dates that are already published, and short guides that explain what moved this week.</p>'
          + cal_html + '<h2>Guides for this week <small>scan a code or tap a link</small></h2>' + gh + legal)
    gm = lambda k: (g[k]["title"], g[k]["url_en"])
    return ctx, [("The week", "The week", p1, K.more(*gm("percentiles-quartiles-ranges" if "percentiles-quartiles-ranges" in g else "daily-standard-deviation-sigma"))),
                 ("Inside the market", "Inside the market", p2, K.more(*gm("reading-fii-dii-sip-flows" if "reading-fii-dii-sip-flows" in g else "what-is-nifty-50"))),
                 ("Valuation and rates", "Valuation and rates", p3, K.more(*gm("nifty-pe-march-2021-shift" if "nifty-pe-march-2021-shift" in g else "correlation-is-not-cause"))),
                 ("Week ahead", "Week ahead", p4, "")]


def render(out_html, now=None):
    ctx, pages = build(now)
    total = len(pages)
    hp = [K.page(inner, i + 1, total, t, ctx, "", more) for i, (t, _, inner, more) in enumerate(pages)]
    open(out_html, "w", encoding="utf-8").write(K.document(hp, "FYF Weekly Market Review"))
    return len(hp)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "public", "booklet", "weekly-review.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    print("pages:", render(out))
