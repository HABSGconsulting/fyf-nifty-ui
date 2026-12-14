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


def dates_block(now=None):
    """Next published release dates, from the agencies' own calendars (config/release_calendar.json). Empty if none are left."""
    try:
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import release_calendar as rc
        cal = rc.load()
        today = (now or datetime.now()).date()
        ev = rc.upcoming(cal, today, 5)
    except Exception:
        return ""
    left = (date.fromisoformat(rc.covered_until(cal)) - today).days
    if left < 30:
        print(f"WARNING: config/release_calendar.json covers only {max(left, 0)} more day(s); refresh it from the MoSPI and RBI calendars.")
    if not ev:
        return ""
    rows = [(date.fromisoformat(e["date"]).strftime("%a") + ", " + K.dstr(e["date"]), K.e(e["what"]), K.e(cal["sources"][e["source"]]["name"].split(" (")[0].split(":")[0])) for e in ev]
    return ('<h2>Dates the agencies have published</h2>' + K.table(["Date", "Release", "Calendar"], rows)
            + f'<p class="note">{K.e(cal["note"])}</p>')


def flows_line():
    """One sentence on five-session net FII and DII flows, once five sessions are stored; empty before that."""
    try:
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import flows_feed as ff
        rows = ff.load()
    except Exception:
        return ""
    f, d = ff.window_sum(rows, "FII", 5), ff.window_sum(rows, "DII", 5)
    if not f or not d:
        return ""
    cr = lambda v: ("+" if v >= 0 else "−") + f"₹{abs(v):,.0f} crore"
    return (f'<p>Over the five sessions to {K.dstr(f[2], "d M")}, foreign portfolio investors’ net cash-market flow was <b>{cr(f[0])}</b> and domestic institutions’ was <b>{cr(d[0])}</b> '
            '(NSE provisional figures; saved by this site since it began storing them).</p>')


def build(now=None):
    now = now or datetime.now(timezone(timedelta(hours=5, minutes=30)))
    c, arch, g = J("public", "chart-data.json"), J("data", "history_archive.json"), J("public", "guide-graph.json")["guides"]
    eco = J("public", "economy", "data.json")["indicators"]
    tr = [h for h in c["history"] if h.get("close") and h.get("pct_change") is not None]
    wk = tr[-5:]
    base = tr[-6]
    asof = tr[-1]["date"]
    ctx = dict(doc="Weekly Market Review", asof=K.dstr(asof), generated=K.dstr(now.strftime("%Y-%m-%d")))
    close = tr[-1]["close"]
    wpct = (close / base["close"] - 1) * 100
    ytd = c["analytics"]["card_row_2"]["ytd"]["pct"]
    closes = [x[1] for x in arch]
    r5 = [(closes[i] / closes[i - 5] - 1) * 100 for i in range(5, len(closes))]
    pctile = sum(1 for x in r5 if x < wpct) / len(r5) * 100
    up = sum(1 for h in wk if h["pct_change"] > 0)
    hi, lo = max(h["high"] for h in wk), min(h["low"] for h in wk)
    ch = K.bars([h["pct_change"] for h in wk], [K.dstr(h["date"], "d M") for h in wk], h=(95 if sector_week() else 150), label_fmt=lambda x: f"{x:+.2f}%", yfmt=lambda x: f"{x:.1f}%")

    # linked markets and rates
    rows = []
    for name, lab, kind in [("midcap50", "NIFTY Midcap 50", "pct"), ("smallcap250", "NIFTY Smallcap 250", "pct"), ("sp500", "S&P 500", "pct"), ("gold", "Gold (USD)", "pct"), ("brent", "Brent crude (USD)", "pct"), ("dxy", "US dollar index", "pct"), ("usdinr", "USD/INR", "pct"), ("us10y", "US 10-year yield", "pp"), ("vix", "India VIX", "lvl")]:
        try:
            (d1, v1), (d0, v0) = week_change(series(name), asof)
        except Exception:
            continue
        chg = (v1 / v0 - 1) * 100 if kind == "pct" else v1 - v0
        rows.append((lab, K.dstr(d1), f"{v1:,.2f}", f"{v0:,.2f}", f"<span class='{K.cls(chg)}'>{K.pct(chg) if kind == 'pct' else K.num(chg, 2, True) + (' pp' if kind == 'pp' else '')}</span>"))
    rates = []
    for k, lab in [("repo", "RBI repo rate"), ("gsec10", "10-year G-Sec yield (FBIL)"), ("curve", "Yield-curve slope (10-year minus 364-day bill)")]:
        d = eco.get(k)
        if d:
            prev = None if d.get("chg_1m") is None else d["value"] - d["chg_1m"]
            rates.append((lab, K.dstr(d["asof"]), f"{d['value']:.2f}%" if k != "curve" else f"{d['value']:.2f} pp", "–" if prev is None else (f"{prev:.2f}" + ("%" if k != "curve" else " pp")), "–" if d.get("chg_1m") is None else K.num(d["chg_1m"], 2, True) + " pp (4 weeks)"))
    rel = []
    for k in ["cpi_headline", "wpi", "iip", "gdp", "gst"]:
        d = eco.get(k)
        if d:
            rel.append((k, d))
    cfg = J("config", "economy_indicators.json")["indicators"]
    rrows = [(K.e(cfg[k]["title"]), K.dstr(d["asof"], "M Y") if d["asof"][-2:] != "04" or True else "", f"<b>{d['value']:,.{d.get('decimals', 2)}f}</b>", K.e(cfg[k]["unit"]), "–" if d.get("chg_1m") is None else (K.num(d["chg_1m"], 2, True) + (" pp" if d.get("chg_kind") == "pp" else "%" if d.get("chg_kind") == "pct" else ""))) for k, d in rel]

    sec = sector_week()
    sec_html = ""
    if sec:
        sec_html = ('<h2>Sectors over the week <small>five sessions, per cent</small></h2>'
                    + K.table(["Sector", "Change"], [(K.e(x["sector"]), K.pct(x["pct"])) for x in sec], right=(1,))
                    + f'<p class="note">Closes from {K.dstr(sec[0]["from"], "d M")} to {K.dstr(sec[0]["to"], "d M")}, stored by this site since it began saving them.</p>')
    p1 = (f'<div class="kick">Week ended {K.dstr(asof)}</div><h1>NIFTY 50 weekly review</h1>'
          f'<div style="display:flex;gap:6mm;align-items:center;margin:0 0 3mm"><div style="width:20mm;flex:none">{K.qr_svg(SITE)}</div><div class="lead" style="margin:0">The index closed at <b>{close:,.2f}</b>, {"up" if wpct >= 0 else "down"} {abs(wpct):.2f}% on the week. <a href="{SITE}" style="color:{K.TEAL_D};font-weight:700">{SITE.replace("https://", "")}</a> has the live terminal; scan the code or tap the link.</div></div>'
          + K.kpis([("Week", K.pct(wpct), f"From {base['close']:,.2f} on {K.dstr(base['date'], 'd M')}"), ("Year to date", K.pct(ytd), "Since the last close of 2025"), ("Sessions rising", f"{up} of 5", f"Range {lo:,.0f} to {hi:,.0f}")], 3)
          + '<h2>The five sessions <small>daily change, per cent</small></h2>' + K.fig(ch, "Each bar is one session’s change from the previous close.")
          + f'<p>A five-session change of {K.pct(wpct)} sits at the {int(round(pctile))}th percentile of all {len(r5):,} five-session windows since 2007: {pctile:.0f}% of them were lower.</p>'
          + sec_html
          + K.insight("The index’s last five sessions, and how unusual a week of this size has been over the record.", "A weekly view is quieter than a daily one but still moves a lot by chance.", "Five sessions is a short window; it tells you what happened, not what comes next."))
    p2 = ('<div class="kick">Markets and rates</div><h1>Against a week earlier</h1>'
          '<p class="lead">Linked markets are compared with the close one week before their latest reading. Rates come from the RBI weekly statistical supplement.</p>'
          + K.table(["Market", "As of", "Latest", "A week earlier", "Change"], rows, right=(2, 3, 4))
          + '<h2>Interest rates</h2>' + K.table(["Rate", "Week ended", "Latest", "Four weeks earlier", "Change"], rates, right=(2, 3, 4))
          + '<h2>Latest official releases</h2>' + K.table(["Indicator", "For", "Latest", "Unit", "Change on previous"], rrows, right=(2, 4))
          + flows_line()
          + '<p class="note">US markets close after India, so a US reading is the latest before this report. Releases are the most recent available; some arrive weekly or monthly and may be older than the week.</p>'
          + K.insight("How the markets that move alongside NIFTY, and the key interest rates, stand against a week earlier, plus the latest official data releases.", "India’s market moves with the dollar, oil and US yields as well as with its own news.", "A one-week change is a snapshot; it does not show whether a trend has begun."))
    gh = ""
    for s_ in ["daily-standard-deviation-sigma", "what-is-nifty-50"]:
        gi = g[s_]
        gh += f'<div class="guide"><div class="gq">{K.qr_svg(gi["url_en"])}</div><div><div class="tag">{K.e(gi.get("track", "Guide"))}</div><h3>{K.e(gi["title"])}</h3><a href="{K.e(gi["url_en"])}">{K.e(gi["url_en"])}</a></div></div>'
    legal = ('<h2>Disclosures</h2><div class="legal"><p><b>Mutual Fund investments are subject to market risks, read all scheme related documents carefully.</b></p>'
             '<p>Akhilesh Gururani is an AMFI-registered Mutual Fund Distributor, ARN-76668 (valid till ' + VALID_EN + '), EUIN E-136766. This review is for education and historical perspective. It describes past data and is not investment advice or a recommendation of any scheme or security. Past performance may or may not be sustained in the future. Nothing in it is a forecast.</p>'
             '<p>Sources: NSE index data, public market data for linked markets, RBI weekly statistical supplement, and official releases named on the economy page. Disclosures: fundyourfreedom.in/legal/disclosures/. Verify the ARN at amfiindia.com/locate-distributor. Grievances: SEBI SCORES (scores.sebi.gov.in) and SMART ODR (smartodr.in).</p></div>')
    p3 = ('<div class="kick">Read more</div><h1>Go deeper on the website</h1><p class="lead">The guides explain how each number here is measured. Scan a code or tap a link.</p>' + gh + dates_block(now) + legal)
    return ctx, [("The week", "The week", p1, K.more(*[(g["daily-standard-deviation-sigma"]["title"], g["daily-standard-deviation-sigma"]["url_en"])][0])),
                 ("Markets and rates", "Markets and rates", p2, K.more(g["correlation-is-not-cause"]["title"], g["correlation-is-not-cause"]["url_en"])), ("Read more", "Read more", p3, "")]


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
