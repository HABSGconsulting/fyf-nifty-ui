#!/usr/bin/env python3
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT_GUIDES = ROOT / "content" / "guides"
PUBLIC_DIR = ROOT / "public"
RELATED_JSON = ROOT / "data" / "guide_related_posts.json"

GUIDES_META = [
    {"num": 1, "slug": "what-is-nifty-50", "title": "What the NIFTY 50 Actually Is", "track": "Foundations", "brief": "How companies enter the index, free-float weighting, and why a few large stocks can drive much of its movement."},
    {"num": 2, "slug": "absolute-cagr-xirr", "title": "How to Read a Return: Absolute, CAGR and XIRR", "track": "Foundations", "brief": "The same investment measured three ways, and when each one can mislead."},
    {"num": 3, "slug": "daily-standard-deviation-sigma", "title": "Routine Noise vs Real Moves: Reading Daily Standard Deviation", "track": "Foundations", "brief": "Why most daily moves sit inside ±1σ and represent ordinary background motion."},
    {"num": 4, "slug": "direction-vs-width-market-temperament", "title": "Direction vs Width: Why 'Elevated Swings' Doesn't Mean a Falling Market", "track": "Volatility & Risk", "brief": "Elevated volatility describes how wide intraday moves are, not which way the market is heading."},
    {"num": 5, "slug": "implied-vs-realised-volatility-india-vix", "title": "Implied vs Realised Volatility: What India VIX Actually Measures", "track": "Volatility & Risk", "brief": "How options-implied expectations compare with the last 30 days of actual movement."},
    {"num": 6, "slug": "futures-hedgers-speculators-arbitrageurs", "title": "Investors, Hedgers, Speculators and Arbitrageurs: Why Futures Track the Cash Market", "track": "Volatility & Risk", "brief": "How four market participants interact, how direction-hedged spreads keep cash and futures aligned, and why basis is not risk-free."},
    {"num": 7, "slug": "bogle-return-decomposition", "title": "Bogle's Return Decomposition: Earnings, Dividends and Multiple Shifts", "track": "Returns & Compounding", "brief": "Splitting index returns into corporate profit growth, dividends, and changes in the P/E multiple."},
    {"num": 8, "slug": "price-index-vs-tri-dividend-yield", "title": "Price Index vs Total Return (TRI) and Dividend Yield Traps", "track": "Returns & Compounding", "brief": "Why price-only charts understate long-term compounding, and when a rising dividend yield reflects falling prices."},
    {"num": 9, "slug": "real-returns-inflation", "title": "Real Returns: What Inflation Does to ₹1 Lakh", "track": "Returns & Compounding", "brief": "Nominal and inflation-adjusted growth compared over long periods."},
    {"num": 10, "slug": "rolling-returns-and-sip-xirr", "title": "Why Rolling Distributions and SIP XIRR Beat Point-to-Point Charts", "track": "Returns & Compounding", "brief": "Replacing start-date luck with the full historical distribution of lump-sum and monthly SIP outcomes."},
    {"num": 11, "slug": "underwater-curves-intra-year-drawdowns", "title": "Underwater Curves and Intra-Year Dips: The Admission Price of Equity", "track": "Volatility & Risk", "brief": "Why temporary pullbacks inside positive calendar years are routine terrain rather than anomalies."},
    {"num": 12, "slug": "cost-of-missing-best-days", "title": "Why the Best and Worst Market Days Cluster Together", "track": "Returns & Compounding", "brief": "The behavioural cost of stepping out during turbulent weeks when large up-days and down-days occur close together."},
    {"num": 13, "slug": "march-2021-nifty-pe-shift", "title": "The March 2021 Shift: Why Apples-to-Apples NIFTY P/E Starts Here (Part 1 of 2)", "track": "Valuation", "brief": "Standalone vs consolidated earnings, why medians beat means when reading P/E history, and what to check on long-horizon P/E charts."},
    {"num": 14, "slug": "denominator-trap-ftse-100-pe", "title": "The Denominator Trap: What the FTSE 100 Teaches About Trailing P/E (Part 2 of 2)", "track": "Valuation", "brief": "Why trailing P/E spikes during earnings collapses, and why P/B and dividend yield belong beside it."},
    {"num": 15, "slug": "reading-conditional-historical-ranges", "title": "Reading Historical Ranges Without Turning Them Into Forecasts", "track": "Valuation", "brief": "Why quartiles, ranges, and effective independent periods matter when reading conditional history."},
    {"num": 16, "slug": "sector-rotation-and-market-breadth", "title": "Why a Flat Index Is Rarely a Flat Market", "track": "Internals & Calendar", "brief": "How opposing sectors cancel out inside the headline index on Sector Pulse."},
    {"num": 17, "slug": "fii-dii-and-sip-flows", "title": "Reading FII, DII and SIP Flows Without Guessing Why", "track": "Internals & Calendar", "brief": "What flow data shows and cannot show, and why one daily number often attracts opposite explanations."},
    {"num": 18, "slug": "market-behaviour-around-macro-events", "title": "Budgets, RBI Meetings and Elections: How the Market Behaved Around Them", "track": "Internals & Calendar", "brief": "Past index behaviour around scheduled policy and fiscal events shown as historical ranges, not predictions."},
    {"num": 19, "slug": "waterfall-calendar-bridges-moving-averages", "title": "How to Read the Waterfall Calendar, Bridges and Moving Averages", "track": "Internals & Calendar", "brief": "Reading daily close-to-close steps, weekend bridges, and why SMA 200 looks nearly flat inside a 30-day window."},
    {"num": 20, "slug": "rsi-tail-days-streaks-weekday-patterns", "title": "RSI, Tail Days, Streaks and the Illusion of Weekday Timing", "track": "Internals & Calendar", "brief": "Putting momentum speed, >2% tail days, multi-day streaks, and weekday win-rates in proportion."},
]

GLOSSARY_TERMS = [
    ("standard-deviation", "Standard Deviation", "मानक विचलन", "How far daily percentage changes typically spread around their average over a chosen window (252 sessions on the terminal).", "daily-standard-deviation-sigma"),
    ("sigma", "Sigma (σ)", "सिग्मा (σ)", "Standard-deviation units used to gauge whether a daily move is routine (±1σ), notable (1σ–2σ), or an outlier (>2σ).", "daily-standard-deviation-sigma"),
    ("fat-tails", "Fat Tails", "भारी पूँछ", "When extreme market moves occur more often than a textbook bell curve predicts.", "daily-standard-deviation-sigma"),
    ("market-cap-weighting", "Market-Cap Weighting", "बाजार पूंजीकरण भार", "Assigning index weights in proportion to constituent market value rather than equal shares.", "what-is-nifty-50"),
    ("free-float", "Free-Float Market Cap", "मुक्त-प्रवाह बाजार पूंजीकरण", "Index weighting based only on shares readily available to public investors, excluding locked-in holdings.", "what-is-nifty-50"),
    ("breadth", "Market Breadth", "बाजार व्यापकता", "Comparing how many stocks or sectors advance versus decline rather than relying on the headline index alone.", "what-is-nifty-50"),
    ("absolute-return", "Absolute Return", "कुल प्रतिशत प्रतिफल", "Total percentage change from start to end without annualising for holding duration.", "absolute-cagr-xirr"),
    ("cagr", "CAGR", "चक्रवृद्धि वार्षिक वृद्धि दर", "Compound Annual Growth Rate: the steady annual rate that links a starting lump sum to an ending value over N years.", "absolute-cagr-xirr"),
    ("xirr", "XIRR", "विस्तारित आंतरिक प्रतिफल दर", "Extended Internal Rate of Return: annualised return accounting for exact dates of multiple cash inflows and outflows.", "absolute-cagr-xirr"),
    ("intraday-range", "Intraday Range", "दिन के भीतर विस्तार", "The difference between a session's high and low, used on the terminal's 2-Axis Temperament card.", "direction-vs-width-market-temperament"),
    ("volatility", "Volatility", "अस्थिरता", "Dispersion or swing size of prices or returns over time; width is not the same as direction.", "direction-vs-width-market-temperament"),
    ("drawdown", "Drawdown", "शिखर से गिरावट", "Percentage decline from a prior peak close to a subsequent trough close.", "underwater-curves-intra-year-drawdowns"),
    ("underwater-curve", "Underwater Curve", "शिखर से नीचे का वक्र", "A time series showing how far the index sits below its running all-time high at each point.", "underwater-curves-intra-year-drawdowns"),
    ("all-time-high", "All-Time High (ATH)", "सर्वकालिक उच्च स्तर", "The highest recorded closing level in the available historical series.", "underwater-curves-intra-year-drawdowns"),
    ("basis", "Basis", "वायदा-नकद अंतर", "The price difference between a futures contract and the underlying cash (spot) price.", "futures-hedgers-speculators-arbitrageurs"),
    ("cost-of-carry", "Cost of Carry", "वहन लागत", "Financing cost minus expected dividends before expiry that tethers futures prices to spot.", "futures-hedgers-speculators-arbitrageurs"),
    ("sma", "Simple Moving Average (SMA)", "सरल चलता औसत", "Unweighted arithmetic mean of the last N closing prices, rolling forward one session at a time.", "waterfall-calendar-bridges-moving-averages"),
    ("moving-average", "Moving Average", "चलता औसत", "A rolling price average that smooths daily noise and lags turning points.", "waterfall-calendar-bridges-moving-averages"),
    ("close-to-close", "Close-to-Close", "बंद-से-बंद", "Measuring each trading day's step from the previous session's closing price to today's closing price.", "waterfall-calendar-bridges-moving-averages"),
    ("trading-day", "Trading Day", "कारोबारी दिन", "A session when the exchange is open for regular trading (excluding weekends and exchange holidays).", "waterfall-calendar-bridges-moving-averages"),
]


def parse_frontmatter(raw: str):
    meta = {}
    body = raw
    if raw.startswith("---"):
        parts = raw.split("---", 2)
        if len(parts) == 3:
            for line in parts[1].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip().strip('"')
            body = parts[2].strip()
    return meta, body


def inline_md(text: str) -> str:
    tokens = []
    def _tok(m):
        tokens.append(m.group(0))
        return "@@T" + str(len(tokens) - 1) + "@@"
    s = re.sub(r"`[^`]+`", _tok, text)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", '<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", "<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", "<em>\1</em>", s)
    for i, t in enumerate(tokens):
        rep = "<code>" + html.escape(t[1:-1]) + "</code>" if t.startswith("`") and t.endswith("`") else t
        s = s.replace("@@T" + str(i) + "@@", rep)
    return s


def md_to_html(body: str) -> str:
    lines = body.splitlines()
    out = []
    in_ul = False
    in_table = False
    table_rows = []
    para_buf = []

    def flush_para():
        if para_buf:
            joined = " ".join(x.strip() for x in para_buf if x.strip())
            if joined:
                out.append("<p>" + inline_md(joined) + "</p>")
            para_buf.clear()

    def flush_ul():
        nonlocal in_ul
        if in_ul:
            out.append("</ul>")
            in_ul = False

    def flush_table():
        nonlocal in_table, table_rows
        if in_table and table_rows:
            th_cells = [c.strip() for c in table_rows[0].strip("|").split("|")]
            body_rows = table_rows[2:] if len(table_rows) >= 2 and "---" in table_rows[1] else table_rows[1:]
            thead = "<thead><tr>" + "".join("<th>" + inline_md(c) + "</th>" for c in th_cells) + "</tr></thead>"
            tbody_html = []
            for r in body_rows:
                cells = [c.strip() for c in r.strip("|").split("|")]
                tbody_html.append("<tr>" + "".join("<td>" + inline_md(c) + "</td>" for c in cells) + "</tr>")
            out.append('<div class="tm-table-wrap"><table class="tm-data-table">' + thead + "<tbody>" + "".join(tbody_html) + "</tbody></table></div>")
        in_table = False
        table_rows = []

    i = 0
    while i < len(lines):
        ln = lines[i]
        st = ln.strip()
        if st.startswith("<figure"):
            flush_para(); flush_ul(); flush_table()
            fig_lines = [ln]
            while i + 1 < len(lines) and "</figure>" not in lines[i]:
                i += 1
                fig_lines.append(lines[i])
            out.append("\n".join(fig_lines))
            i += 1
            continue
        if st.startswith("|"):
            flush_para(); flush_ul()
            in_table = True
            table_rows.append(st)
            i += 1
            continue
        elif in_table:
            flush_table()
        if not st:
            flush_para(); flush_ul()
            i += 1
            continue
        if st == "---":
            flush_para(); flush_ul()
            out.append('<hr class="gd-hr"/>')
            i += 1
            continue
        if st.startswith("### "):
            flush_para(); flush_ul()
            out.append("<h3>" + inline_md(st[4:]) + "</h3>")
        elif st.startswith("## "):
            flush_para(); flush_ul()
            out.append("<h2>" + inline_md(st[3:]) + "</h2>")
        elif st.startswith("# "):
            flush_para(); flush_ul()
            out.append("<h1>" + inline_md(st[2:]) + "</h1>")
        elif st.startswith("- "):
            flush_para()
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append("<li>" + inline_md(st[2:]) + "</li>")
        else:
            flush_ul()
            para_buf.append(st)
        i += 1

    flush_para(); flush_ul(); flush_table()
    return "\n".join(out)


def page_shell(title, description, canonical, body_inner, is_hi=False, alt_url="/"):
    lang_attr = "hi" if is_hi else "en"
    brand_sub = "फ़ंड योर फ़्रीडम द्वारा" if is_hi else "By Fund Your Freedom"
    hub_lbl = "सभी मार्गदर्शिकाएँ" if is_hi else "All Guides"
    meth_lbl = "कार्यप्रणाली" if is_hi else "Methodology"
    gloss_lbl = "शब्दकोश" if is_hi else "Glossary"
    hub_href = "/hi/guides/" if is_hi else "/guides/"
    meth_href = "/hi/methodology/" if is_hi else "/methodology/"
    gloss_href = "/hi/glossary/" if is_hi else "/glossary/"
    switch_lbl = "English" if is_hi else "हिंदी"
    disc = (
        "यह सामग्री केवल सामान्य शैक्षिक उद्देश्य के लिए है। पिछला प्रदर्शन भविष्य में भी बना रहे, यह आवश्यक नहीं है। यह व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।"
        if is_hi else
        "For general educational purposes only. Past performance may or may not be sustained in the future. Not personalised financial, investment, or tax advice."
    )
    return f"""<!DOCTYPE html>
<html lang="{lang_attr}" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}" />
  <link rel="canonical" href="{html.escape(canonical)}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400..700;1,6..72,400..600&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/style.css?v=7" />
  <link rel="stylesheet" href="/guides/guides.css?v=1" />
</head>
<body class="tm-body gd-page">
  <div class="tm-strip">
    <div class="tm-strip-inner">
      <span><strong>Markets Knowledge Library</strong> · Independent Educational Guides for NIFTY 50 &amp; Market Data</span>
      <span><a href="/">← Back to Live Terminal</a></span>
    </div>
  </div>
  <header class="tm-header">
    <div class="tm-header-inner">
      <a class="tm-brand" href="/">
        <span class="tm-brand-mark" aria-hidden="true">
          <svg viewBox="0 0 32 32" width="22" height="22" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="4" y="19" width="5" height="9" rx="1.5" fill="#9EE6DA"/>
            <rect x="12.5" y="13" width="5" height="15" rx="1.5" fill="#FAF7F2"/>
            <rect x="21" y="6" width="5" height="22" rx="1.5" fill="#F59E0B"/>
            <path d="M5 14L15 8.5L24.5 4" stroke="#9EE6DA" stroke-width="1.8" stroke-linecap="round"/>
          </svg>
        </span>
        <span>
          <strong>Markets</strong>
          <small>{html.escape(brand_sub)}</small>
        </span>
      </a>
      <nav class="gd-nav" aria-label="Library navigation">
        <a href="{hub_href}">{hub_lbl}</a>
        <a href="{meth_href}">{meth_lbl}</a>
        <a href="{gloss_href}">{gloss_lbl}</a>
        <a class="gd-lang-pill" href="{html.escape(alt_url)}">{switch_lbl}</a>
      </nav>
    </div>
  </header>
  <main class="gd-main">
    {body_inner}
  </main>
  <footer class="tm-footer">
    <div class="tm-footer-inner">
      <p class="tm-disc">{html.escape(disc)}</p>
      <p class="tm-sub"><strong>Akhilesh Gururani</strong> · AMFI-Registered Mutual Fund Distributor (ARN-76668 · EUIN E-136766) · <code>markets.fundyourfreedom.in</code></p>
    </div>
  </footer>
  <script>
    (function () {{
      var t = localStorage.getItem("fyf_tm_theme");
      if (t === "dark" || t === "light") document.documentElement.setAttribute("data-theme", t);
    }})();
  </script>
</body>
</html>
"""


def write_page(rel_html_path: str, content_str: str):
    full = PUBLIC_DIR / rel_html_path
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(content_str, encoding="utf-8")


def main():
    guides_css = """
.gd-nav { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; }
.gd-nav a { color: var(--body); text-decoration: none; font-size: 13px; font-weight: 600; }
.gd-nav a:hover { color: var(--teal); }
.gd-lang-pill { padding: 4px 10px; border-radius: 999px; border: 1px solid var(--border-hi); background: var(--surface-2); font-size: 12px !important; }
.gd-main { max-width: 820px; margin: 26px auto 52px; padding: 0 18px; }
.gd-article { background: var(--surface); border: 1px solid var(--border); border-radius: 16px; padding: 30px 34px; box-shadow: var(--shadow-sm); }
.gd-meta-bar { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; font-size: 11.5px; color: var(--muted); margin-bottom: 14px; }
.gd-badge { padding: 2px 9px; border-radius: 999px; background: var(--surface-2); border: 1px solid var(--border); font-weight: 700; color: var(--teal); }
.gd-article h1 { font-family: var(--font-serif); font-size: clamp(26px, 3.6vw, 35px); line-height: 1.2; margin: 0 0 12px; color: var(--ink); }
.gd-article h2 { font-family: var(--font-serif); font-size: 22px; line-height: 1.3; margin: 28px 0 10px; color: var(--ink); }
.gd-article h3 { font-size: 16px; font-weight: 700; margin: 20px 0 8px; color: var(--ink); }
.gd-article p { font-size: 16px; line-height: 1.72; color: var(--body); margin: 0 0 14px; }
.gd-article ul { margin: 0 0 16px 22px; color: var(--body); }
.gd-article li { font-size: 15.5px; line-height: 1.65; margin-bottom: 6px; }
.gd-hr { border: 0; border-top: 1px solid var(--border); margin: 24px 0; }
.gd-chart-box { margin: 18px 0; background: var(--surface-2); border: 1px solid var(--border); border-radius: 12px; padding: 12px; }
.gd-svg { width: 100%; height: auto; display: block; color: var(--ink); }
.gd-chart-box figcaption { font-size: 12px; color: var(--muted); margin-top: 8px; line-height: 1.45; }
.gd-study-box { margin-top: 24px; padding: 18px 20px; border-radius: 12px; background: var(--surface-2); border: 1px solid var(--border-hi); }
.gd-study-box h3 { margin: 0 0 8px; font-size: 15px; }
.gd-study-list { list-style: none; margin: 8px 0 0; padding: 0; display: grid; gap: 8px; }
.gd-study-list a { font-weight: 600; color: var(--teal); text-decoration: none; }
.gd-study-list a:hover { text-decoration: underline; }
.gd-study-track { font-size: 11px; color: var(--muted); margin-left: 6px; }
.gd-hub-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 14px; margin-top: 16px; }
.gd-hub-card { background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 16px; }
.gd-hub-card h3 { margin: 6px 0 6px; font-size: 16px; }
.gd-hub-card p { font-size: 13.5px; color: var(--body); line-height: 1.5; margin: 0 0 10px; }
.gd-tag-live { font-size: 10.5px; font-weight: 700; padding: 2px 7px; border-radius: 999px; background: var(--gain-soft); color: var(--gain); }
.gd-tag-plan { font-size: 10.5px; font-weight: 700; padding: 2px 7px; border-radius: 999px; background: var(--surface-2); color: var(--muted); border: 1px solid var(--border); }
@media (max-width: 680px) { .gd-article { padding: 20px 18px; } }
"""
    write_page("guides/guides.css", guides_css.lstrip())

    related_data = {}
    if RELATED_JSON.is_file():
        try:
            related_data = json.loads(RELATED_JSON.read_text(encoding="utf-8"))
        except Exception:
            related_data = {}

    for g in GUIDES_META:
        slug = g["slug"]
        en_md_path = CONTENT_GUIDES / f"{slug}.md"
        if not en_md_path.is_file():
            continue
        meta_en, body_en = parse_frontmatter(en_md_path.read_text(encoding="utf-8"))
        html_body_en = md_to_html(body_en)

        hi_md_path = CONTENT_GUIDES / f"{slug}.hi.md"
        has_hi = hi_md_path.is_file()
        alt_en_to_hi = f"/hi/guides/{slug}/" if has_hi else "/hi/guides/"

        rel_items = related_data.get(slug, [])
        study_en_html = ""
        if rel_items:
            lis = []
            for it in rel_items[:5]:
                u = it.get("url", "")
                if u:
                    sep = "&" if "?" in u else "?"
                    u_reader = f"{u}{sep}mode=reader"
                    tr = html.escape(str(it.get("track_label", "Study Note")))
                    lis.append(f'<li><a href="{html.escape(u_reader)}">{html.escape(it.get("title", "Read Companion Post"))} →</a><span class="gd-study-track">({tr})</span></li>')
            if lis:
                study_en_html = f'<section class="gd-study-box"><h3>Go Deeper in The Study</h3><ul class="gd-study-list">{"".join(lis)}</ul></section>'

        meta_bar_en = f'<div class="gd-meta-bar"><span class="gd-badge">{html.escape(g["track"])}</span><span>Terminal: <a href="{html.escape(meta_en.get("terminal_anchor", "/"))}">{html.escape(meta_en.get("terminal_section", "Live View"))}</a></span><span>· Reviewed {html.escape(meta_en.get("last_reviewed", "2026-12-09"))}</span></div>'
        page_en = page_shell(
            title=f'{meta_en.get("title", g["title"])} — Markets by Fund Your Freedom',
            description=meta_en.get("description", g["brief"]),
            canonical=meta_en.get("canonical", f"https://markets.fundyourfreedom.in/guides/{slug}/"),
            body_inner=f'<article class="gd-article">{meta_bar_en}{html_body_en}{study_en_html}</article>',
            is_hi=False,
            alt_url=alt_en_to_hi,
        )
        write_page(f"guides/{slug}/index.html", page_en)

        if has_hi:
            meta_hi, body_hi = parse_frontmatter(hi_md_path.read_text(encoding="utf-8"))
            html_body_hi = md_to_html(body_hi)
            meta_bar_hi = f'<div class="gd-meta-bar"><span class="gd-badge">{html.escape(g["track"])}</span><span>टर्मिनल: <a href="{html.escape(meta_hi.get("terminal_anchor", "/"))}">{html.escape(meta_hi.get("terminal_section", "Live View"))}</a></span><span>· समीक्षा {html.escape(meta_hi.get("last_reviewed", "2026-12-09"))}</span></div>'
            page_hi = page_shell(
                title=f'{meta_hi.get("title", g["title"])} — Markets by Fund Your Freedom',
                description=meta_hi.get("description", g["brief"]),
                canonical=meta_hi.get("canonical", f"https://markets.fundyourfreedom.in/hi/guides/{slug}/"),
                body_inner=f'<article class="gd-article">{meta_bar_hi}{html_body_hi}</article>',
                is_hi=True,
                alt_url=f"/guides/{slug}/",
            )
            write_page(f"hi/guides/{slug}/index.html", page_hi)

    cards_en, cards_hi = [], []
    for g in GUIDES_META:
        s = g["slug"]
        live_en = (CONTENT_GUIDES / f"{s}.md").is_file()
        live_hi = (CONTENT_GUIDES / f"{s}.hi.md").is_file()
        tag_en = '<span class="gd-tag-live">Live</span>' if live_en else '<span class="gd-tag-plan">Roadmap</span>'
        href_en = f"/guides/{s}/" if live_en else "/guides/"
        cards_en.append(f'<div class="gd-hub-card"><div><span class="gd-badge">Guide {g["num"]} · {html.escape(g["track"])}</span> {tag_en}</div><h3><a href="{href_en}" style="color:inherit;text-decoration:none">{html.escape(g["title"])}</a></h3><p>{html.escape(g["brief"])}</p></div>')

        tag_hi = '<span class="gd-tag-live">उपलब्ध (हिन्दी)</span>' if live_hi else ('<span class="gd-tag-live">अंग्रेज़ी में उपलब्ध</span>' if live_en else '<span class="gd-tag-plan">आगामी</span>')
        href_hi = f"/hi/guides/{s}/" if live_hi else (f"/guides/{s}/" if live_en else "/hi/guides/")
        cards_hi.append(f'<div class="gd-hub-card"><div><span class="gd-badge">मार्गदर्शिका {g["num"]}</span> {tag_hi}</div><h3><a href="{href_hi}" style="color:inherit;text-decoration:none">{html.escape(g["title"])}</a></h3><p>{html.escape(g["brief"])}</p></div>')

    hub_en_inner = f'<article class="gd-article"><div class="gd-meta-bar"><span class="gd-badge">20-Guide Curriculum</span><span>Wave A (8 Guides) Live</span></div><h1>Markets Knowledge Guides</h1><p>Evergreen, non-advisory guides showing how to read NIFTY 50 price action, volatility, drawdowns, valuation context, and market mechanics alongside the live terminal.</p><div class="gd-hub-grid">{"".join(cards_en)}</div></article>'
    write_page("guides/index.html", page_shell("Markets Guides — By Fund Your Freedom", "20-guide curriculum explaining NIFTY 50 data, volatility, drawdowns, and valuation mechanics.", "https://markets.fundyourfreedom.in/guides/", hub_en_inner, False, "/hi/guides/"))

    hub_hi_inner = f'<article class="gd-article"><div class="gd-meta-bar"><span class="gd-badge">20-मार्गदर्शिका पाठ्यक्रम</span><span>शुद्ध हिन्दी</span></div><h1>बाजार ज्ञान मार्गदर्शिकाएँ</h1><p>निफ्टी 50 आँकड़ों, अस्थिरता, शिखर से गिरावट और मूल्यांकन संदर्भ को समझने के लिए स्वतंत्र शैक्षिक मार्गदर्शिकाएँ।</p><div class="gd-hub-grid">{"".join(cards_hi)}</div></article>'
    write_page("hi/guides/index.html", page_shell("बाजार ज्ञान मार्गदर्शिकाएँ — By Fund Your Freedom", "निफ्टी 50 आँकड़ों और बाजार कार्यप्रणाली पर मार्गदर्शिकाएँ।", "https://markets.fundyourfreedom.in/hi/guides/", hub_hi_inner, True, "/guides/"))

    meth_en = """<article class="gd-article">
      <div class="gd-meta-bar"><span class="gd-badge">Methodology &amp; Audit Trail</span><span>Reviewed 2026-12-09</span></div>
      <h1>Methodology, Data Sources &amp; Guardrails</h1>
      <p>Every figure on <code>markets.fundyourfreedom.in</code> is computed deterministically in Python from daily snapshots and historical archives rather than typed by hand.</p>
      <h2>Key Formulas &amp; Windows</h2>
      <ul>
        <li><strong>Sigma Normalcy Band:</strong> Compares today's daily percentage return against the 1-year (252-session) sample standard deviation of daily returns.</li>
        <li><strong>2-Axis Market Temperament:</strong> Pairs 30-session net percentage direction (Rising ≥ +0.5%, Sideways between −0.5% and +0.5%, Falling ≤ −0.5%) with 30-session average intraday range relative to the 252-session average (Calm &lt; 0.75×, Elevated 0.75×–&lt;1.5×, High ≥ 1.5×).</li>
        <li><strong>Drawdown &amp; Missing Best Days Archive (17 September 2007 to 7 December 2026):</strong> Intra-year drawdowns measure peak-to-trough declines within each calendar year (2008–2025: 15/18 positive years, 14/15 with ≥5% dips, −12.7% median); ATH recovery measures calendar days from prior peak to a new high. Missing Best Days evaluates 2,520-session (~10Y at 252 sessions/year) and 3,780-session (~15Y) price-index windows and counts top-10 gain days within 14 calendar days of top-10 loss days.</li>
        <li><strong>Valuation Context (Post-March 2021):</strong> Evaluates P/E, P/B, and Dividend Yield from April 2021 onward to avoid blending standalone and consolidated earnings baselines, using four neutral percentile bands (Compressed &lt;25th, Near Median 25–60th, Above Median 60–85th, Historically Stretched &gt;85th).</li>
        <li><strong>Volatility Cone &amp; Risk-Adjusted Ratios:</strong> Realized volatility across 21-, 63-, 126-, and 252-session windows; 1Y/3Y/5Y Sharpe and Sortino computed against an explicit 6.5% annualized risk-free proxy on price-index closes.</li>
      </ul>
      <h2>Non-Advisory Boundary</h2>
      <p>All tools and guides are strictly educational and descriptive. Nothing on this site is personalised investment, tax, or legal advice, nor a recommendation to buy, sell, or hold any security or scheme.</p>
    </article>"""
    write_page("methodology/index.html", page_shell("Methodology — Markets by Fund Your Freedom", "Data sources, formulas, windows, and non-advisory boundaries for Markets Terminal.", "https://markets.fundyourfreedom.in/methodology/", meth_en, False, "/hi/methodology/"))

    meth_hi = """<article class="gd-article">
      <div class="gd-meta-bar"><span class="gd-badge">कार्यप्रणाली और विवरण</span><span>समीक्षा 2026-12-09</span></div>
      <h1>कार्यप्रणाली, आँकड़ा स्रोत और सीमाएँ</h1>
      <p><code>markets.fundyourfreedom.in</code> पर प्रदर्शित प्रत्येक आँकड़ा दैनिक अभिलेखों और ऐतिहासिक आँकड़ों से तय नियमों के अनुसार तैयार किया जाता है।</p>
      <h2>प्रमुख माप और अवधियाँ</h2>
      <ul>
        <li><strong>सिग्मा नॉर्मलसी बैंड:</strong> आज के दैनिक प्रतिशत बदलाव की तुलना 1-वर्षीय (252 सत्रों के) दैनिक मानक विचलन से करता है।</li>
        <li><strong>2-अक्षीय बाजार स्वभाव:</strong> 30-सत्रीय दिशा (बढ़त ≥ +0.5%, समतल −0.5% से +0.5% के बीच, गिरावट ≤ −0.5%) को 252-सत्रीय औसत की तुलना में 30-सत्रीय दैनिक विस्तार (शांत &lt;0.75×, उच्च विस्तार 0.75×–&lt;1.5×, अत्यधिक विस्तार ≥1.5×) के साथ जोड़ता है।</li>
        <li><strong>मूल्यांकन संदर्भ (अप्रैल 2021 के बाद):</strong> पृथक और समेकित आय के अंतर से बचने के लिए अप्रैल 2021 के बाद के आँकड़ों का संदर्भ रखता है।</li>
      </ul>
      <p>यह सामग्री केवल सामान्य शैक्षिक उद्देश्य के लिए है; यह व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।</p>
    </article>"""
    write_page("hi/methodology/index.html", page_shell("कार्यप्रणाली — Markets by Fund Your Freedom", "बाजार टर्मिनल की गणना विधि और सीमाएँ।", "https://markets.fundyourfreedom.in/hi/methodology/", meth_hi, True, "/methodology/"))

    g_items_en, g_items_hi = [], []
    for anchor, term_en, term_hi, def_en, g_slug in GLOSSARY_TERMS:
        g_items_en.append(f'<div class="gd-hub-card" id="{anchor}"><h3>{html.escape(term_en)}</h3><p>{html.escape(def_en)}</p><a href="/guides/{g_slug}/" style="font-size:12.5px;font-weight:700;color:var(--teal);text-decoration:none">Related guide →</a></div>')
        g_items_hi.append(f'<div class="gd-hub-card" id="{anchor}"><h3>{html.escape(term_hi)} <span style="font-size:12px;color:var(--muted);font-weight:500">({html.escape(term_en)})</span></h3><p>{html.escape(def_en)}</p><a href="/hi/guides/{g_slug}/" style="font-size:12.5px;font-weight:700;color:var(--teal);text-decoration:none">संबंधित मार्गदर्शिका →</a></div>')

    write_page("glossary/index.html", page_shell("Glossary — Markets by Fund Your Freedom", "Plain definitions of statistical and market terms used across Markets Terminal guides.", "https://markets.fundyourfreedom.in/glossary/", f'<article class="gd-article"><div class="gd-meta-bar"><span class="gd-badge">Starter Glossary</span><span>{len(GLOSSARY_TERMS)} Terms</span></div><h1>Markets Glossary</h1><div class="gd-hub-grid">{"".join(g_items_en)}</div></article>', False, "/hi/glossary/"))
    write_page("hi/glossary/index.html", page_shell("शब्दकोश — Markets by Fund Your Freedom", "बाजार टर्मिनल मार्गदर्शिकाओं में प्रयुक्त प्रमुख पदों के सरल अर्थ।", "https://markets.fundyourfreedom.in/hi/glossary/", f'<article class="gd-article"><div class="gd-meta-bar"><span class="gd-badge">शब्दकोश</span><span>{len(GLOSSARY_TERMS)} पद</span></div><h1>बाजार शब्दकोश</h1><div class="gd-hub-grid">{"".join(g_items_hi)}</div></article>', True, "/glossary/"))

    print("Compiled all guides, hub, methodology, and glossary successfully.")


if __name__ == "__main__":
    main()
