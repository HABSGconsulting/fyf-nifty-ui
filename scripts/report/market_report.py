"""NIFTY 50 market report: data files in, a designed A4 report (HTML) out.

The funnel:  data/*.json, public/deep/*.json, public/futures/latest.json
          -> model (plain numbers and sentences, built here)
          -> pages (kit.py parts) -> report.html -> render_pdf.js -> PDF.
Nothing is copied from the web page; every figure is read from the data and described in words.
Wording rule: descriptive statistics of past data only. No forecast, no recommendation.
"""
import json
import os
import sys
from datetime import date, datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit as K  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
J = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding="utf-8"))
SITE = "https://markets.fundyourfreedom.in/"


def ordinal(iso):
    y, m, d = (int(p) for p in iso[:10].split("-"))
    return date(y, m, d).toordinal()


def sample(pts, n=700):
    step = max(1, len(pts) // n)
    out = pts[::step]
    if out[-1] != pts[-1]:
        out.append(pts[-1])
    return out


def pctile_word(p):
    p = int(round(p))
    suf = "th" if 10 <= p % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(p % 10, "th")
    return f"{p}{suf} percentile"


def load():
    c, l, p2, v, f = J("public", "chart-data.json"), J("public", "deep", "latest.json"), J("public", "deep", "phase2.json"), J("public", "deep", "valuation.json"), J("public", "futures", "latest.json")
    arch = J("data", "history_archive.json")
    g = J("public", "guide-graph.json")["guides"]
    return dict(c=c, l=l, p2=p2, v=v, f=f, arch=arch, g=g)


def guide(D, slug):
    x = D["g"][slug]
    return x["title"], x["url_en"]


def build(now=None):
    D = load()
    c, l, p2, v, f, arch = D["c"], D["l"], D["p2"], D["v"], D["f"], D["arch"]
    now = now or datetime.now(timezone(timedelta(hours=5, minutes=30)))
    asof_iso = l["meta"]["as_of"]
    ctx = dict(doc="NIFTY 50 Market Report", asof=K.dstr(asof_iso), generated=K.dstr(now.strftime("%Y-%m-%d")))
    T = l["today"]
    A = c["analytics"]
    R = l["range"]
    TM = l["temperament"]
    LH = c["long_history"]
    pages = []          # (title, toc_title, inner_html, more_html)

    r2 = A["card_row_2"]
    ytd = r2.get("ytd", {})
    day_pct = T["ret_pct"]
    close = T["close"]
    low52, high52 = A["rolling"]["52w_low"], A["rolling"]["52w_high"]
    low52v = low52["value"] if isinstance(low52, dict) else low52
    high52v = high52["value"] if isinstance(high52, dict) else high52
    TR = [h for h in c["history"] if h.get("pct_change") is not None and h.get("close")]

    # ---------------------------------------------------------------- 2  at a glance
    hist = TR[-252:]
    s_close = [(ordinal(h["date"]), h["close"]) for h in hist]
    s_sma = [(ordinal(h["date"]), h["sma_200"]) for h in hist if h.get("sma_200")]
    xt = [(ordinal(hist[i]["date"]), K.dstr(hist[i]["date"], "M y")) for i in range(0, len(hist), 42)]
    chart = K.line_chart([{"pts": s_close, "color": K.TEAL, "width": 1.8}, {"pts": s_sma, "color": K.AMBER, "width": 1.3, "dash": "5 3"}], h=215, xticks=xt,
                         marks=[(ordinal(hist[-1]["date"]), close, f"{close:,.0f}", K.INK)])
    pts = [
        f"<b>Position.</b> The index sits at {R['range_52w_position_pct']:.0f}% of its 52-week range ({low52v:,.0f} to {high52v:,.0f}), and {abs(R['dd_from_ath_pct']):.2f}% below its record close of {R['ath']:,.2f} ({K.dstr(R['ath_date'])}).",
        f"<b>Latest session.</b> The {K.pct(day_pct)} move is {T['fixed_z']:.2f} standard deviations on the past year’s daily variation of {T['fixed_sigma_pct']:.2f}%, which is {A['sigma']['normalcy_label'].lower()}.",
        f"<b>Trend.</b> The close is {R['dist_200dma_pct']:.2f}% above its 200-day average, a gap larger than on {R['dist_200dma_pctile_all']:.0f}% of all days since 2007.",
        f"<b>Temperament.</b> {A['card_row_5']['regime_label']}: average daily swing of {A['card_row_5']['avg_daily_swing_pts']:,.0f} points over 30 days against a one-year norm of {A['card_row_5']['norm_1y_swing_pts']:,.0f}.",
        f"<b>Valuation.</b> The index P/E of {v['current']['pe']:.1f} is at the {pctile_word(v['current']['pe_pctile_post'])} of {v['current']['n_post']:,} days since April 2021 (median {v['current']['pe_median_post']:.1f}).",
        f"<b>Futures.</b> The December contract settled at {f['headline_settle']:,.2f}, {f['headline_basis_pts']:.1f} points above the index; annualised that is {f['headline_ann_basis']:.2f}% against a repo rate of {f['repo_rate']:.2f}%.",
    ]
    inner = (f'<div class="kick">Snapshot</div><h1>NIFTY 50 at a glance</h1>'
             f'<p class="lead">The index closed at <b>{close:,.2f}</b> on {K.dstr(asof_iso)}, {"up" if day_pct >= 0 else "down"} {abs(day_pct):.2f}% on the day and {K.pct(r2["1m"]["pct"])} over one month.</p>'
             + K.kpis([("Close", f"{close:,.2f}", f"Previous close {T['prev_close']:,.2f}"),
                       ("One month", K.pct(r2["1m"]["pct"]), f"{K.num(r2['1m']['points'], 0, True)} points"),
                       ("Three months", K.pct(r2["3m"]["pct"]), f"{K.num(r2['3m']['points'], 0, True)} points"),
                       ("Six months", K.pct(r2["6m"]["pct"]), f"{K.num(r2['6m']['points'], 0, True)} points"),
                       ("One year", K.pct(r2["1y"]["pct"]), f"{K.num(r2['1y']['points'], 0, True)} points"),
                       ("Year to date", K.pct(ytd.get("pct")), "Since the last close of the previous year")], 3)
             + '<h2>The past year <small>closing level and 200-day average</small></h2>' + K.fig(chart, "Teal line: daily close. Dashed amber line: average of the last 200 closes.")
             + '<h2>What stands out today</h2>' + K.points(pts))
    pages.append(("At a glance", "NIFTY 50 at a glance", inner, K.more(*guide(D, "what-is-nifty-50"))))

    # ---------------------------------------------------------------- 3  long view
    allp = [(ordinal(d), cl) for d, cl in arch]
    yrs = [(ordinal(f"{y}-01-01"), str(y)) for y in range(2008, 2027, 3)]
    lc = K.line_chart([{"pts": sample(allp), "color": K.TEAL, "width": 1.5}], h=235, log=True, xticks=yrs, yfmt=lambda x: f"{x:,.0f}",
                      marks=[(ordinal(R["ath_date"]), R["ath"], f"Record {R['ath']:,.0f}", K.AMBER)])
    rows = []
    for k, lab in [("1w", "1 week"), ("2w", "2 weeks"), ("1m", "1 month"), ("3m", "3 months"), ("6m", "6 months"), ("1y", "1 year")]:
        x = r2[k]
        rows.append((lab, K.dstr(x["base_date"]), f"{x['base_close']:,.2f}", f"<span class='{K.cls(x['points'])}'>{K.num(x['points'], 2, True)}</span>", f"<span class='{K.cls(x['pct'])}'>{K.pct(x['pct'])}</span>", K.pct(x["max_drawdown_pct"])))
    ex = A["card_row_2"].get("3y")
    if ex:
        rows.append(("3 years (per year)", K.dstr(ex["base_date"]), f"{ex['base_close']:,.2f}", f"<span class='{K.cls(ex['points'])}'>{K.num(ex['points'], 2, True)}</span>", f"<span class='{K.cls(ex['pct'])}'>{K.pct(ex['pct'])}</span>", K.pct(ex["max_drawdown_pct"])))
    inner = (f'<div class="kick">Price in perspective</div><h1>Where the index has been</h1>'
             f'<p class="lead">Since September 2007 the index has risen from about 4,500 to {close:,.0f}. The scale below is logarithmic, so equal vertical distances are equal percentage changes.</p>'
             + K.fig(lc, f"Daily closing level, {len(arch):,} sessions from {K.dstr(arch[0][0])} to {K.dstr(arch[-1][0])}. Price index; dividends are not included.")
             + '<h2>Change over recent periods</h2>'
             + K.table(["Period", "From", "Base close", "Points", "Change", "Deepest dip inside"], rows, right=(2, 3, 4, 5))
             + '<p class="note">“Deepest dip inside” is the largest fall from a running high within that window, so a period can end higher and still have dipped along the way.</p>'
             + '<h2>Distance from the 200-day average</h2>'
             + f'<p>The close is {R["dist_200dma_pct"]:.2f}% above the average of the last 200 closes. Across {R["dist_200dma_n"]:,} days since 2007 that gap has ranged from {R["dist_200dma_p5_p95"][0]:.1f}% to {R["dist_200dma_p5_p95"][1]:.1f}% on 90% of days; today’s gap is at the {pctile_word(R["dist_200dma_pctile_all"])}.</p>')
    pages.append(("Where the index has been", "Where the index has been", inner, K.more(*guide(D, "reading-charts-axes-scales"))))

    # ---------------------------------------------------------------- 4  today's session
    last30 = TR[-30:]
    daily = [h["pct_change"] for h in last30]
    sig = A["sigma"]["std_1y_pct"]
    bchart = K.bars(daily, [K.dstr(h["date"], "d M") if i % 5 == 0 else "" for i, h in enumerate(last30)], h=170, yfmt=lambda x: f"{x:.1f}%", label_fmt=None)
    ov = T["overnight_vs_intraday"]
    inner = (f'<div class="kick">Latest session</div><h1>{K.dstr(T["date"])} in context</h1>'
             f'<p class="lead">The index moved {K.pct(T["ret_pct"])}. Measured against how much it usually moves in a day, that is {T["fixed_z"]:.2f} standard deviations; a move this size or larger happened on about 1 session in {T["one_in_n_1y"]:.1f} over the past year.</p>'
             + K.kpis([("Daily move", K.pct(T["ret_pct"]), f"Rank {T['rank_abs_1y']:.0f}% of the past year’s moves by size"),
                       ("In standard deviations", f"{T['fixed_z']:.2f}σ", f"One-year σ {T['fixed_sigma_pct']:.2f}% · recent-weighted σ {T['ewma_sigma_pct']:.2f}%"),
                       ("Day’s range", K.pct(T["range_pct"], 2, False), f"Wider than {T['range_pctile_1y']:.0f}% of days in the past year")], 3)
             + '<div class="cols"><div><h2>The session in numbers</h2>'
             + K.table(["", "Level"], [("Open", f"{T['open']:,.2f}"), ("High", f"{T['high']:,.2f}"), ("Low", f"{T['low']:,.2f}"), ("Close", f"{T['close']:,.2f}"), ("Previous close", f"{T['prev_close']:,.2f}")], right=(1,))
             + '</div><div><h2>Where the move came from</h2>'
             + K.table(["", "Value"], [("Opening gap", f"<span class='{K.cls(T['gap_pct'])}'>{K.pct(T['gap_pct'])}</span>"), ("Open to close", f"<span class='{K.cls(T['intraday_pct'])}'>{K.pct(T['intraday_pct'])}</span>"),
                                       ("Gap as share of the day’s move", f"{T['gap_share_pct']:.0f}%"), ("Close within the day’s range", f"{T['close_location'] * 100:.0f}% <span style='color:{K.MUTED}'>(0 = low, 100 = high)</span>")], right=(1,))
             + '</div></div>'
             + '<h2>The last 30 sessions <small>daily change, per cent</small></h2>' + K.fig(bchart, f"Bars show each session’s change. For scale, one standard deviation of daily moves over the past year is ±{sig:.2f}%.")
             + '<h2>Overnight against daytime <small>past year, ' + f"{ov['n']} sessions</small></h2>"
             + f'<p>Adding up only the overnight gaps gives {K.pct(ov["overnight_cum_pct"], 1)}; adding up only the open-to-close moves gives {K.pct(ov["intraday_cum_pct"], 1)}. Overnight and daytime moves each varied at about {ov["overnight_vol_ann_pct"]:.0f}% a year, and on {ov["gap_dominated_days_pct"]:.0f}% of days the opening gap was the larger part of the move.</p>')
    pages.append(("Latest session", f"{K.dstr(T['date'], 'd M')} in context", inner, K.more(*guide(D, "daily-standard-deviation-sigma"))))

    # ---------------------------------------------------------------- 5  temperament and volatility
    cr = A["card_row_5"]
    vol = p2["volatility"]
    vc = LH["vol_cone"]
    cone = K.range_bars([(x["window"], x["min"], x["p25"], x["median"], x["p75"], x["max"], x["current"]) for x in vc], fmt=lambda x: f"{x:.0f}%")
    vs = vol["vix"]["series"]
    vlines = K.line_chart([{"pts": [(ordinal(r[0]), r[1]) for r in vs], "color": K.AMBER, "width": 1.6}, {"pts": [(ordinal(r[0]), r[2]) for r in vs], "color": K.TEAL, "width": 1.6}],
                          h=190, yfmt=lambda x: f"{x:.0f}%", xticks=[(ordinal(vs[i][0]), K.dstr(vs[i][0], "M y")) for i in range(0, len(vs), max(1, len(vs) // 6))])
    reg = TM["regime"]
    inner = (f'<div class="kick">Temperament and volatility</div><h1>{cr["regime_label"]}</h1><p class="lead">{cr["regime_copy"]}</p>'
             + K.kpis([("20-day volatility", f"{vol['realised']['d20']:.1f}%", f"Annualised · {pctile_word(TM['vol20_pctile_all'])} of all history"),
                       ("India VIX", f"{vol['vix']['current']:.2f}", f"Implied volatility · realised over 20 days {vol['vix']['realised_20d']:.1f}%"),
                       ("Efficiency of the last 30 days", f"{TM['efficiency_ratio_30d']:.2f}", f"{pctile_word(TM['efficiency_pctile_all'])} (median {TM['efficiency_median_all']:.2f}); 1 = a straight line")], 3)
             + '<h2>Today’s volatility against its own history <small>annualised, per cent</small></h2>' + K.fig(cone, "Bar: full historical range. Shaded box: middle half of readings. Dark tick: median. Amber dot: current reading.")
             + '<h2>India VIX and realised volatility <small>past three years</small></h2>' + K.fig(vlines, "Amber: India VIX (what option prices imply). Teal: volatility the index actually showed over the previous 20 sessions.")
             + f'<div class="cols"><div><h2>How long a state lasts</h2><p>The index has been in the “{reg["state"]}” state for {reg["days_in_state"]} sessions. Such spells have lasted a median {reg["typical_run_median"]} sessions (middle half: {reg["typical_run_p25_p75"][0]} to {reg["typical_run_p25_p75"][1]}) across {reg["episodes"]} episodes.</p></div>'
             + f'<div><h2>A model’s view of volatility</h2><p>A standard GARCH model fitted to {vol["garch"]["n"]:,} sessions puts the long-run level at {vol["garch"]["long_run_vol_ann_pct"]:.1f}% a year, with shocks fading by half in about {vol["garch"]["half_life_days"]:.0f} sessions. It describes past behaviour; it is not a forecast.</p></div></div>')
    pages.append(("Temperament and volatility", "Temperament and volatility", inner, K.more(*guide(D, "implied-vs-realised-volatility-india-vix"))))

    # ---------------------------------------------------------------- 6  valuation
    cur = v["current"]
    pe = [(ordinal(d), x) for d, x in v["pe_series"]]
    bands = v["pe_bands"]
    pchart = K.line_chart([{"pts": pe, "color": K.TEAL, "width": 1.7}], h=235, yfmt=lambda x: f"{x:.0f}", xticks=[(pe[i][0], K.dstr(v["pe_series"][i][0], "M Y")) for i in range(0, len(pe), len(pe) // 5)],
                          hlines=[(bands[k], lab, col) for k, lab, col in [("10", "10th", K.MUTED), ("25", "25th", K.MUTED), ("50", "median", K.AMBER), ("75", "75th", K.MUTED), ("90", "90th", K.MUTED)]])
    dec = v["decomposition"]
    drows = [(f"{d['years']} year" + ("s" if d["years"] > 1 else ""), K.pct(d["price_cagr"], 1), K.pct(d["earnings_cagr"], 1), f"{K.pct(d['pe_change_cagr'], 1)} <span style='color:{K.MUTED}'>({d['pe_then']:.1f} → {d['pe_now']:.1f})</span>") for d in dec]
    inner = (f'<div class="kick">Valuation</div><h1>Where the P/E stands</h1>'
             f'<p class="lead">The index price-to-earnings ratio is {cur["pe"]:.1f}. Of {cur["n_post"]:,} days since April 2021, {cur["pe_pctile_post"]:.0f}% had a lower P/E; the median over that time is {cur["pe_median_post"]:.1f}.</p>'
             + K.kpis([("P/E", f"{cur['pe']:.2f}", f"{pctile_word(cur['pe_pctile_post'])} · median {cur['pe_median_post']:.1f}"),
                       ("P/B", f"{cur['pb']:.2f}", f"{pctile_word(cur['pb_pctile_all'])} of its history"),
                       ("Dividend yield", f"{cur['dy']:.2f}%", f"{pctile_word(cur['dy_pctile_all'])} of its history")], 3)
             + '<h2>P/E over time <small>with percentile lines</small></h2>' + K.fig(pchart, "Percentile lines are drawn from the same period, since 1 April 2021.")
             + f'<div class="box am"><p><b>A change of basis.</b> {v["meta"]["break_note"]} For that reason this page uses only the consistent period from April 2021.</p></div>'
             + K.kpis([("Earnings yield", f"{cur['earnings_yield']:.2f}%", "1 ÷ P/E"), ("Repo rate", f"{cur['repo_rate']:.2f}%", "Policy rate"), ("Gap", f"{K.num(cur['ey_minus_repo'], 2, True)} pts", f"{pctile_word(cur['ey_minus_repo_pctile'])} of {cur['ey_minus_repo_n']:,} days")], 3)
             + '<h2>What drove the index’s growth <small>per year</small></h2>' + K.table(["Period", "Index price", "Earnings", "P/E change"], drows, right=(1, 2, 3))
             + '<p class="note">Implied earnings = index level ÷ P/E. Annual rates compound: (1 + earnings growth) × (1 + P/E change) = 1 + index growth.</p>')
    pages.append(("Where the P/E stands", "Where the P/E stands", inner, K.more(*guide(D, "nifty-pe-march-2021-shift"))))

    # ---------------------------------------------------------------- 7  forward outcomes + rolling
    F = v["forward"]["3y"]
    frows = []
    hl = None
    for i, q in enumerate(F["table"]):
        if q["quintile"] == F["current_quintile"]:
            hl = i
        frows.append((f"{q['quintile']}" + (" (today)" if q["quintile"] == F["current_quintile"] else ""), f"{q['pe_range'][0]:.0f}–{q['pe_range'][1]:.0f}", K.pct(q["median_cagr"], 1), f"{K.num(q['p10_p90'][0], 0, True)} to {K.pct(q['p10_p90'][1], 0)}", f"{q['share_positive']:.0f}%"))
    sc = K.scatter([tuple(p) for p in F["scatter"]], xline=(cur["pe"], f"today {cur['pe']:.1f}"), trend=(F["intercept"], F["slope_pp_per_pe_point"]), h=215, xlabel="P/E on the starting day", yfmt=lambda x: f"{x:.0f}%")
    rr = LH["rolling_returns"]
    rrows = []
    for k, lab in [("1y", "1 year"), ("3y", "3 years"), ("5y", "5 years"), ("10y", "10 years")]:
        if k in rr:
            for typ, key in [("Lump sum", "lumpsum"), ("Monthly SIP", "sip")]:
                x = rr[k][key]
                rrows.append((lab if key == "lumpsum" else "", typ, K.pct(x["min"], 1), K.pct(x["median"], 1), K.pct(x["max"], 1), f"{x['pct_positive']:.0f}%"))
    inner = (f'<div class="kick">History as a guide to nothing more</div><h1>What followed from similar P/E levels</h1>'
             f'<p class="lead">Every day since April 2021 is placed in one of five groups by its P/E. The table shows the annual return over the next three years from each group. Today falls in group {F["current_quintile"]}.</p>'
             + K.table(["Group", "Starting P/E", "Median a year", "Middle 80% of cases", "Cases with a gain"], frows, right=(1, 2, 3, 4), hl=hl)
             + K.fig(sc, f"Each dot is one starting day. Dashed line: straight-line fit ({K.num(F['slope_pp_per_pe_point'], 2, True)} points a year per extra P/E point; R² {F['r_squared']:.2f}).")
             + f'<div class="box am"><p><b>Read with care.</b> Three-year windows overlap, so the {F["n_days"]:,} starting days hold only about {F["independent_periods"]:.1f} independent periods. This shows how things went from similar starting points. It is not a forecast.</p></div>'
             + '<h2>Rolling returns since 2007 <small>annualised, every possible start date</small></h2>'
             + K.table(["Holding", "Type", "Worst", "Median", "Best", "Positive"], rrows, right=(2, 3, 4, 5)))
    pages.append(("What followed from similar P/E levels", "What followed from similar P/E", inner, K.more(*guide(D, "rolling-returns-and-sip-xirr"))))

    # ---------------------------------------------------------------- 8  linked markets
    la = p2["linked"]["assets"]
    lrows = [(a["label"], f"{K.num(a['corr_all'], 2, True)} <span style='color:{K.MUTED}'>({K.num(a['corr_all_ci'][0], 2, True)} to {K.num(a['corr_all_ci'][1], 2, True)})</span>", K.num(a["corr_1y"], 2, True), K.num(a["corr_3y"], 2, True), f"{K.num(a['beta'], 2)} ± {2 * a['beta_se']:.2f}") for a in la]
    u = la[0]["rolling_60d"]
    rch = K.line_chart([{"pts": [(ordinal(d), x) for d, x in u], "color": K.TEAL, "width": 1.6}], h=190, yfmt=lambda x: f"{x:.1f}", zero=True, xticks=[(ordinal(u[i][0]), K.dstr(u[i][0], "M y")) for i in range(0, len(u), max(1, len(u) // 5))])
    inner = (f'<div class="kick">Linked markets</div><h1>How NIFTY has moved with other markets</h1>'
             f'<p class="lead">Correlation measures whether two markets tend to move together on the same days (+1), in opposite directions (−1), or without a pattern (0). It uses daily changes over {p2["linked"]["n_nifty_days"]:,} NIFTY sessions.</p>'
             + K.table(["Market", "Correlation, all (95% range)", "1 year", "3 years", "Beta ± 2 s.e."], lrows, right=(1, 2, 3, 4))
             + f'<h2>The 60-day correlation with {la[0]["label"]} <small>over three years</small></h2>' + K.fig(rch, "It shifts over time; the full-period figure is an average of very different spells.")
             + '<div class="box"><p><b>How to read it.</b> US markets close after India, so each US session is paired with the next NIFTY trading day. Correlation describes the past link and does not say that one market causes the other. Beta is the average same-day change in NIFTY for a 1% change in the other series, with wide scatter around that average.</p></div>')
    pages.append(("Linked markets", "Linked markets", inner, K.more(*guide(D, "correlation-is-not-cause"))))

    # ---------------------------------------------------------------- 9  shape of risk
    d1 = l["distribution"]["1y"]
    edges, counts, normal = d1["hist"]["edges"], d1["hist"]["counts"], d1["hist"]["normal"]
    mids = [(edges[i] + edges[i + 1]) / 2 for i in range(len(counts))]
    hist = K.bars(counts, [f"{m:+.0f}%" if abs(m - round(m)) < 1e-6 or i % 2 == 0 else "" for i, m in enumerate(mids)], h=190, colors=[K.TEAL] * len(counts), yfmt=lambda x: f"{x:.0f}", line=normal[:len(counts)])
    vr = d1["var_hist"]
    vn = d1["var_normal"]
    ra = LH["risk_adjusted"]["horizons"]
    rarows = [(k.upper().replace("Y", " year"), K.pct(x["cagr_pct"], 2), f"{x['vol_ann_pct']:.1f}%", K.num(x["sharpe"], 2), K.num(x["sortino"], 2), K.pct(x["max_dd_pct"], 1)) for k, x in ra.items()]
    mb = LH["missing_best_days"]["10y"]
    mrows = [("Stayed invested", K.pct(mb["stayed_invested"]["cagr_pct"], 2), f"₹{mb['stayed_invested']['lakh_value'] / 100000:,.2f} lakh"), ("Missed the 5 best days", K.pct(mb["missed_5"]["cagr_pct"], 2), f"₹{mb['missed_5']['lakh_value'] / 100000:,.2f} lakh"),
             ("Missed the 10 best days", K.pct(mb["missed_10"]["cagr_pct"], 2), f"₹{mb['missed_10']['lakh_value'] / 100000:,.2f} lakh"), ("Missed the 20 best days", K.pct(mb["missed_20"]["cagr_pct"], 2), f"₹{mb['missed_20']['lakh_value'] / 100000:,.2f} lakh")]
    tr = LH["tail_risk"]
    inner = (f'<div class="kick">The shape of risk</div><h1>How daily moves are spread</h1>'
             f'<p class="lead">Over the past year, {d1["n"]} daily moves averaged {K.pct(d1["mean_pct"], 3)} with a standard deviation of {d1["sd_pct"]:.2f}%. A bell curve would put {d1["beyond_2sd"]["normal_expects"]:.1f} days beyond two standard deviations; the index had {d1["beyond_2sd"]["actual"]}, and {d1["beyond_3sd"]["actual"]} beyond three where a bell curve expects {d1["beyond_3sd"]["normal_expects"]:.1f}.</p>'
             + K.fig(hist, "Bars: number of days in each daily-change band, past year. Dashed line: what a bell curve with the same mean and spread would give.")
             + '<div class="cols"><div><h2>Largest daily loss at a chosen level <small>past year</small></h2>'
             + K.table(["Level", "From history", "Bell curve"], [("95% of days", f"{vr['95']['var']:.2f}%", f"{vn['95']['var']:.2f}%"), ("99% of days", f"{vr['99']['var']:.2f}%", f"{vn['99']['var']:.2f}%")], right=(1, 2))
             + f'<p class="note">A day worse than this occurred on 5% (or 1%) of days. Since 2007 the best day was {K.pct(tr["best_day"]["pct"], 2)} ({K.dstr(tr["best_day"]["date"])}) and the worst {K.pct(tr["worst_day"]["pct"], 2)} ({K.dstr(tr["worst_day"]["date"])}).</p></div>'
             + '<div><h2>Cost of missing the best days <small>10 years, ₹1 lakh</small></h2>' + K.table(["Case", "Per year", "End value"], mrows, right=(1, 2)) + '</div></div>'
             + f'<h2>Return against risk <small>using a {LH["risk_adjusted"]["risk_free_rate_pct"]}% risk-free proxy</small></h2>' + K.table(["Period", "Return a year", "Volatility", "Sharpe", "Sortino", "Deepest fall"], rarows, right=(1, 2, 3, 4, 5)))
    pages.append(("The shape of risk", "How daily moves are spread", inner, K.more(*guide(D, "fat-tails-and-skew"))))

    # ---------------------------------------------------------------- 10  falls and recoveries
    uw = R["underwater_10y"]
    uchart = K.line_chart([{"pts": [(ordinal(d), x) for d, x in uw], "color": K.LOSS, "width": 1.4, "fill": "#F3D9D0"}], h=190, yfmt=lambda x: f"{x:.0f}%", area=0, zero=True, ylim=(min(x for _, x in uw) - 2, 2),
                          xticks=[(ordinal(uw[i][0]), K.dstr(uw[i][0], "M Y")) for i in range(0, len(uw), len(uw) // 4)])
    es = R["episode_summary"]
    top = LH["drawdown_tracker"]["top_drawdowns"][:8]
    trows = [(K.dstr(t["peak_date"]), K.dstr(t["trough_date"]), f"<span class='neg'>{K.pct(t['depth_pct'], 1)}</span>", f"{t['days_to_trough']:,}", (K.dstr(t["recovery_date"]) if t.get("recovery_date", "")[:2] == "20" else "Not yet"), (f"{t['days_to_recover']:,}" if t.get("days_to_recover") else "–")) for t in top]
    inner = (f'<div class="kick">Falls and recoveries</div><h1>How far the index has fallen, and how long it took to recover</h1>'
             f'<p class="lead">Today the index is {abs(R["dd_from_ath_pct"]):.2f}% below its record close, {R["sessions_since_ath"]} sessions after it. Across the record there have been {es["count_5pct"]} falls of 5% or more from a high; {es["recovered"]} had fully recovered by today.</p>'
             + '<h2>Distance below the previous high <small>weekly, past ten years</small></h2>' + K.fig(uchart, "Zero means the index is at a record. Lower means further below its previous high.")
             + K.kpis([("Typical fall", f"{K.pct(es['median_depth_pct'], 1)}", "Median depth of a fall of 5% or more"), ("Typical time to bottom", f"{es['median_to_trough']} sessions", "Median, peak to trough"), ("Typical time to recover", f"{es['median_to_recover']} sessions", f"Median; one in four took {es['p75_total']} or more in total")], 3)
             + '<h2>The largest falls since 2007</h2>' + K.table(["Peak", "Trough", "Depth", "Days to trough", "Recovered", "Days to recover"], trows, right=(2, 3, 5))
             + f'<p class="note">Days are calendar days. Drawdown is measured on closing levels of the price index, without dividends. Past recoveries do not indicate how long a future recovery will take.</p>')
    pages.append(("Falls and recoveries", "Falls and recoveries", inner, K.more(*guide(D, "underwater-curves-intra-year-drawdowns"))))

    # ---------------------------------------------------------------- 11  futures
    cons = f["contracts"]
    crow = [(x["expiry_label"], f"{x['dte']}", f"{x['settle_price']:,.2f}", f"{K.num(x['basis_pts'], 1, True)}", K.pct(x["ann_basis_pct"], 2, False), K.num(x["excess_over_repo_pp"], 2, True), f"{x['fair_value']:,.2f}", f"{x['open_interest']:,}") for x in cons[:3]]
    ch = K.bars([x["ann_basis_pct"] for x in cons[:3]], [x["month_full"] for x in cons[:3]], h=160, colors=[K.TEAL] * 3, yfmt=lambda x: f"{x:.0f}%", label_fmt=lambda x: f"{x:.2f}%", line=[f["repo_rate"]] * 3)
    cs = [(x["pair"], f"{x['days_between']}", K.num(x["spread_pts"], 1, True), K.pct(x["spread_pct"], 3, False), K.pct(x["ann_spread_pct"], 2, False)) for x in f["calendar_spreads"]]
    inner = (f'<div class="kick">Derivatives · NSE end of day · {f["trade_date_human"]}</div><h1>Futures term structure</h1>'
             f'<p class="lead">The {f["headline_month"]} Nifty future settled at {f["headline_settle"]:,.2f}, {f["headline_basis_pts"]:.1f} points above the index. Over the {f["headline_dte"]} days to expiry that is {f["headline_ann_basis"]:.2f}% a year, against a repo rate of {f["repo_rate"]:.2f}%. Gaps like this reflect interest, dividends and demand for leveraged exposure; they are not a forecast.</p>'
             + K.kpis([("Annualised premium", f"{f['headline_ann_basis']:.2f}%", f"5-day median {f['headline_5d_median']:.2f}%"), ("RBI repo rate", f"{f['repo_rate']:.2f}%", f"In force since {f['repo_effective_human']}"), ("Gap over repo", f"{K.num(f['headline_excess_over_repo_pp'], 2, True)} pp", "Premium a year minus repo"),
                       ("Where this gap sits", f"{f['pct_1y']:.0f}th", f"Percentile of {f['n_1y']} sessions in the past year")], 4)
             + '<h2>Contracts</h2>' + K.table(["Expiry", "Days", "Settle", "Basis, pts", "Premium a year", "Over repo, pp", "Cost-of-carry value", "Open interest"], crow, right=(1, 2, 3, 4, 5, 6, 7))
             + '<div class="cols"><div><h2>Premium a year by contract</h2>' + K.fig(ch, "Bars: annualised premium. Dashed line: repo rate.") + '</div>'
             + '<div><h2>Between contracts</h2>' + K.table(["Pair", "Days", "Points", "Gap", "A year"], cs, right=(1, 2, 3, 4))
             + f'<p class="note">Open interest across contracts: {f["total_oi"]:,} ({K.pct(f["oi_change_pct"], 2)} on the day). One lot is {f["lot_size"]} units, about ₹{f["one_lot_value_lakh"]:.2f} lakh.</p></div></div>'
             + f'<div class="box"><p><b>Basis in one line.</b> Basis is the futures price minus the index. With interest of about {f["repo_rate"]:.1f}% and an assumed dividend yield of {f["div_yield_used"]:.1f}%, a simple carry calculation gives the “cost-of-carry value” shown. The difference between that value and the settlement price is what the table calls the premium over fair value.</p></div>')
    pages.append(("Futures term structure", "Futures term structure", inner, K.more(*guide(D, "futures-basics"))))

    # ---------------------------------------------------------------- 12  calendar, sectors, events
    mon = A["rolling"]["monthly_returns"]
    mon = {k: x["pct"] for k, x in mon.items()}
    sec = A["sectors"]
    sch = K.bars([s["pct_change"] for s in sec], [s["name"] for s in sec], h=140, yfmt=lambda x: f"{x:.1f}%", label_fmt=lambda x: f"{x:+.2f}%")
    B = p2["events"]["tags"].get("Budget")
    ep = []
    if B:
        win = p2["events"]["window"]
        xs = list(range(win[0], win[0] + len(B["mean_path"])))
        ep = K.line_chart([{"pts": list(zip(xs, B["mean_path"])), "color": K.TEAL, "width": 1.8}], h=185, yfmt=lambda x: f"{x:.0f}%", zero=True, bands=[(K.TEAL_S, B["ci"][0], B["ci"][1])], xticks=[(x, f"{x:+d}" if x else "0") for x in xs[::3]])
        erows = [(K.dstr(x["date"]), K.pct(x["day0_pct"]), K.pct(x["plus5_pct"])) for x in B["events"][-5:][::-1]]
    gs, rs = A["card_row_4"]["longest_green_streak"], A["card_row_4"]["longest_red_streak"]
    inner = (f'<div class="kick">Calendar and context</div><h1>Months, sectors and scheduled events</h1>'
             f'<p class="lead">Calendar-month changes of the index show how gains and falls cluster. The longest run of rising sessions in the last 30 sessions was {gs["sessions"]} ({K.dstr(gs["start_date"], "d M")} to {K.dstr(gs["end_date"], "d M")}) and of falling sessions {rs["sessions"]} ({K.dstr(rs["start_date"], "d M")} to {K.dstr(rs["end_date"], "d M")}).</p>'
             + '<h2>Monthly change <small>last twelve months</small></h2>' + K.heat_months(mon)
             + f'<h2>Sector indices on {K.dstr(sec[0]["date"], "d M")} <small>change on the day</small></h2>' + K.fig(sch)
             + (f'<h2>Around the Union Budget <small>average path, {B["n"]} Budgets, sessions from the day</small></h2>' + K.fig(ep, f"Line: average cumulative move from the close before the Budget; band: 95% range across Budgets. On Budget day the median move was {K.pct(B['day0_median_pct'])}, up on {B['day0_up_share']:.0f}% of occasions, and the size of the move was {B['day0_abs_vs_typical']:.1f}× an ordinary day’s.")
                + K.table(["Budget day", "Move that day", "Five sessions on"], erows, right=(1, 2)) if B else ""))
    pages.append(("Months, sectors and events", "Months, sectors and events", inner, K.more(*guide(D, "budgets-rbi-elections-market-behaviour"))))

    # ---------------------------------------------------------------- guides + legal
    picks = ["what-is-nifty-50", "reading-historical-ranges", "daily-standard-deviation-sigma"]
    gh = ""
    for s in picks:
        t, u = guide(D, s)
        gi = D["g"][s]
        gh += (f'<div class="guide"><div class="gq">{K.qr_svg(u)}</div><div><div class="tag">{K.e(gi.get("track", "Guide"))}</div><h3>{K.e(t)}</h3><a href="{K.e(u)}">{K.e(u)}</a></div></div>')
    inner = (f'<div class="kick">Read more</div><h1>Go deeper on the website</h1>'
             f'<p class="lead">Each topic in this report has a plain-English guide on the Fund Your Freedom website, with the method behind every number. Scan a code or tap a link.</p>' + gh
             + f'<div class="box" style="margin-top:6mm"><p><b>The live terminal</b> updates after every trading day: <a href="{SITE}" style="color:{K.TEAL_D};font-weight:700">{SITE.replace("https://", "")}</a></p></div>'
             + '<h2>Terms used in this report</h2>' + K.table(["Term", "In plain words"], [("Standard deviation (σ)", "A measure of how far values usually stray from their average. A move of 1σ is a typical day."), ("Percentile", "The share of past readings that were lower. The 29th percentile means 29% of readings were below today’s."),
                                                                                            ("Annualised", "Converted to a per-year rate so periods of different length can be compared."), ("Basis point / percentage point", "0.01 of a percentage point / the plain difference between two percentages."),
                                                                                            ("Drawdown", "The fall from a previous high to a later low."), ("Correlation", "How closely two series move together, from −1 to +1; it does not show cause.")]))
    pages.append(("Read more", "Read more", inner, ""))
    legal = ('<div class="kick">Important information</div><h1>Disclosures</h1><div class="legal">'
             '<p><b>Mutual Fund investments are subject to market risks, read all scheme related documents carefully.</b></p>'
             '<p>Akhilesh Gururani is an AMFI-registered Mutual Fund Distributor, ARN-76668 (valid till 14 January 2028), EUIN E-136766. This report is strictly for investor education and historical perspective. It describes past data and is not investment advice or a recommendation of any scheme or security. Past performance may or may not be sustained in the future.</p>'
             '<p>Every figure is a descriptive statistic of past data, shown with its sample size where relevant. Nothing in it is a forecast. Percentiles, correlations and fitted lines describe what happened in the periods shown and may differ in other periods. Index figures are for the price index and exclude dividends unless stated.</p>'
             '<p>Sources: NSE index closing and valuation data, NSE end-of-day derivatives data, India VIX, RBI policy rate, and public market data for linked markets. Methods are described in the guides at fundyourfreedom.in and on the Markets terminal methodology page.</p>'
             '<p>Disclosures and disclaimer: fundyourfreedom.in/legal/disclosures/ and fundyourfreedom.in/legal/disclaimer/. Verify the ARN at amfiindia.com/locate-distributor. Investor grievances: SEBI SCORES (scores.sebi.gov.in) and SMART ODR (smartodr.in).</p></div>')
    pages.append(("Disclosures", "Disclosures", legal, ""))

    return ctx, pages


def render(out_html, now=None):
    ctx, pages = build(now)
    total = len(pages) + 1
    toc = "".join(f'<div><span>{K.e(p[1])}</span><span>{i + 2}</span></div>' for i, p in enumerate(pages))
    cover = ('<div class="cv"><div class="kick">Fund Your Freedom · Markets</div><h1>NIFTY 50<br>Market Report</h1>'
             f'<p class="lead">Price, volatility, valuation, linked markets, futures and the calendar record, explained in plain words from the latest data.</p>'
             f'<div class="meta">Data as of <b>{K.e(ctx["asof"])}</b> &nbsp;·&nbsp; Generated <b>{K.e(ctx["generated"])}</b></div>'
             f'<div class="qr"><div class="q">{K.qr_svg(SITE)}</div><div><a href="{SITE}">{SITE.replace("https://", "")}</a><p>Scan or tap for the live terminal, updated after every trading day.</p></div></div>'
             f'<div class="toch">Contents</div><div class="toc">{toc}</div></div>')
    html_pages = [K.page(cover, 1, total, "Cover", ctx, "cover")]
    for i, (title, _, inner, more) in enumerate(pages):
        html_pages.append(K.page(inner, i + 2, total, title, ctx, "", more))
    open(out_html, "w", encoding="utf-8").write(K.document(html_pages, "FYF NIFTY 50 Market Report"))
    return len(html_pages)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "public", "booklet", "report.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    print("pages:", render(out))
