#!/usr/bin/env python3
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT_GUIDES = ROOT / "content" / "guides"
PUBLIC_DIR = ROOT / "public"
RELATED_JSON = ROOT / "data" / "guide_related_posts.json"

GUIDES_META = [
    {
        "num": 1,
        "slug": "what-is-nifty-50",
        "title": "What the NIFTY 50 Actually Is",
        "track": "Foundations",
        "brief": "How companies enter the NIFTY 50, how free-float weighting works, and why a few large stocks can drive much of its movement.",
        "terminal_section": "Closing level",
        "terminal_anchor": "/#hero-quote"
    },
    {
        "num": 2,
        "slug": "absolute-cagr-xirr",
        "title": "How to Read a Return: Absolute, CAGR and XIRR",
        "track": "Foundations",
        "brief": "Why the same rupee outcome can be quoted as Absolute Return, CAGR, or XIRR, and how to match the right return measure to the way your money went in.",
        "terminal_section": "Trailing returns",
        "terminal_anchor": "/#returnsGrid"
    },
    {
        "num": 3,
        "slug": "daily-standard-deviation-sigma",
        "title": "Routine Noise vs Real Moves: Reading Daily Standard Deviation",
        "track": "Foundations",
        "brief": "How to use daily standard deviation to judge whether a market move is routine or unusual, and why the answer depends on recent volatility.",
        "terminal_section": "Closing level",
        "terminal_anchor": "/#hero-quote"
    },
    {
        "num": 4,
        "slug": "direction-vs-width-market-temperament",
        "title": "Direction vs Width: Why 'Elevated Swings' Doesn't Mean a Falling Market",
        "track": "Volatility & Risk",
        "brief": "How direction (which way the market moved) and width (how wide its swings were) are two separate questions, and how the terminal's market temperament matrix shows both together.",
        "terminal_section": "Market temperament",
        "terminal_anchor": "/#regimePanel"
    },
    {
        "num": 5,
        "slug": "implied-vs-realised-volatility-india-vix",
        "title": "Implied vs Realised Volatility: What India VIX Actually Measures",
        "track": "Volatility & Risk",
        "brief": "What India VIX prices, how to turn it into plain daily and monthly numbers, and how implied volatility differs from the volatility that actually happens.",
        "terminal_section": "Volatility and risk",
        "terminal_anchor": "/#volRiskSection"
    },
    {
        "num": 6,
        "slug": "futures-hedgers-speculators-arbitrageurs",
        "title": "Investors, Hedgers, Speculators and Arbitrageurs: Why Futures Track the Cash Market",
        "track": "Volatility & Risk",
        "brief": "What each kind of market participant wants, how arbitrageurs keep futures prices close to the Nifty, and how the arbitrage fund category is built on that structure.",
        "terminal_section": "Volatility and Risk",
        "terminal_anchor": "/#volRiskSection"
    },
    {
        "num": 7,
        "slug": "bogle-return-decomposition",
        "title": "Bogle's Return Decomposition: Earnings, Dividends and Multiple Shifts",
        "track": "Returns & Compounding",
        "brief": "How an index's return splits into earnings growth, dividends and changes in the P/E multiple, and how to read which one drove a past gain.",
        "terminal_section": "Trailing returns",
        "terminal_anchor": "/#returnsGrid"
    },
    {
        "num": 8,
        "slug": "price-index-vs-tri-dividend-yield",
        "title": "Price Index vs Total Return (TRI) and Dividend Yield Traps",
        "track": "Returns & Compounding",
        "brief": "Why two charts of the same index can show different results, how reinvested dividends compound, and why a rising dividend yield can simply mean the price fell.",
        "terminal_section": "Trailing returns",
        "terminal_anchor": "/#returnsGrid"
    },
    {
        "num": 9,
        "slug": "real-returns-inflation",
        "title": "Real Returns: What Inflation Does to ₹1 Lakh",
        "track": "Returns & Compounding",
        "brief": "The difference between money growing and money buying more, how Indian CPI inflation compounds over a decade, and how to work out a real return.",
        "terminal_section": "Trailing Returns",
        "terminal_anchor": "/#returnsGrid"
    },
    {
        "num": 10,
        "slug": "rolling-returns-and-sip-xirr",
        "title": "Why Rolling Returns and SIP XIRR Give a Fuller Picture",
        "track": "Returns & Compounding",
        "brief": "How one start date can mislead, how rolling returns show the full range of outcomes, and how lump sums and monthly investing respond differently to the same market path.",
        "terminal_section": "Rolling returns",
        "terminal_anchor": "/#rollingSection"
    },
    {
        "num": 11,
        "slug": "underwater-curves-intra-year-drawdowns",
        "title": "Underwater Curves and Intra-Year Dips: The Admission Price of Equity",
        "track": "Volatility & Risk",
        "brief": "Why a year can end up and still contain a deep fall, how an underwater curve shows depth and duration, and how to read recovery time as a range.",
        "terminal_section": "ATH & Drawdown Tracker",
        "terminal_anchor": "/#drawdownTrackerSection"
    },
    {
        "num": 12,
        "slug": "cost-of-missing-best-days",
        "title": "Why the Best and Worst Market Days Often Cluster Together",
        "track": "Volatility & Risk",
        "brief": "Why big up days and big down days tend to arrive in the same weeks, and what past data shows about how a handful of days can shape long-run returns.",
        "terminal_section": "Missing Best Days",
        "terminal_anchor": "/#missingBestGrid"
    },
    {
        "num": 13,
        "slug": "nifty-pe-march-2021-shift",
        "title": "The March 2021 Shift: Why Apples-to-Apples NIFTY P/E Starts Here (Part 1 of 2)",
        "track": "Valuation",
        "brief": "Why NIFTY P/E charts can disagree about the past, what NSE changed on 31 March 2021, and how to check where a chart switches from standalone to consolidated earnings.",
        "terminal_section": "Valuation Context",
        "terminal_anchor": "/#valuationPanel"
    },
    {
        "num": 14,
        "slug": "pe-denominator-trap",
        "title": "The Denominator Trap: What the FTSE 100 Teaches About Trailing P/E (Part 2 of 2)",
        "track": "Valuation",
        "brief": "Why a P/E can shoot up without prices rising, how falling earnings create that, and why P/B and dividend yield belong beside it, using the FTSE 100 in 2020.",
        "terminal_section": "Valuation Context",
        "terminal_anchor": "/#valuationPanel"
    },
    {
        "num": 15,
        "slug": "reading-historical-ranges",
        "title": "Reading Historical Ranges Without Turning Them Into Forecasts",
        "track": "Returns & Compounding",
        "brief": "What a claim like 'the Nifty gives 12–15% a year' can and cannot tell you, and how to read a range of past returns with its sample size in view.",
        "terminal_section": "Past Ranges After Comparable Regimes",
        "terminal_anchor": "/#implicationsRow"
    },
    {
        "num": 16,
        "slug": "flat-index-active-market",
        "title": "A Flat Index, an Active Market",
        "track": "Market Structure",
        "brief": "How a flat NIFTY can hide opposite sector moves underneath, and what 'breadth' means when you read a market summary.",
        "terminal_section": "Sector Pulse",
        "terminal_anchor": "/#sectorPanel"
    },
    {
        "num": 17,
        "slug": "reading-fii-dii-sip-flows",
        "title": "Reading FII, DII and SIP Flows Without Guessing Why",
        "track": "Market Structure",
        "brief": "What daily FII and DII flow data shows, what it cannot show, and how to quote a flow number without turning it into a story.",
        "terminal_section": "Trailing Returns",
        "terminal_anchor": "/#returnsGrid"
    },
    {
        "num": 18,
        "slug": "budgets-rbi-elections-market-behaviour",
        "title": "Budgets, RBI Meetings and Elections: How the Market Behaved Around Them",
        "track": "Market Structure",
        "brief": "How wide the Nifty's moves have been on past Budget days, RBI policy days and election result days compared with ordinary days, shown as ranges with the sample size.",
        "terminal_section": "Waterfall Calendar",
        "terminal_anchor": "/#waterfallWrap"
    },
    {
        "num": 19,
        "slug": "waterfall-calendar-bridges-moving-averages",
        "title": "How to Read the Waterfall Calendar, Bridges and Moving Averages",
        "track": "Charts",
        "brief": "How to read a waterfall calendar and its bridges, why the step after a weekend can look big, and why a 200-day moving average looks almost flat inside a 30-day window.",
        "terminal_section": "Waterfall Calendar",
        "terminal_anchor": "/#waterfallWrap"
    },
    {
        "num": 20,
        "slug": "rsi-tail-days-streaks-weekdays",
        "title": "RSI, Tail Days, Streaks and Weekday Claims",
        "track": "Charts",
        "brief": "How to test a claim like 'Mondays are bad for the market,' and what RSI, streaks and 2% days do and do not tell you, with the sample size shown each time.",
        "terminal_section": "Streaks & Dispersion",
        "terminal_anchor": "/#streaksGrid"
    }
]

TRACKS_HI = {
    "Foundations": "आधारभूत बातें",
    "Volatility & Risk": "अस्थिरता और जोखिम",
    "Returns & Compounding": "प्रतिफल और चक्रवृद्धि",
    "Valuation": "मूल्यांकन",
    "Market Structure": "बाज़ार संरचना",
    "Charts": "चार्ट समझना",
}

GLOSSARY_TERMS = [
    ("free-float", "Free-Float Market Cap", "मुक्त-प्रवाह बाजार पूंजीकरण", "Total value of a company's shares readily available for public trading, excluding promoter and insider holdings.", "what-is-nifty-50"),
    ("index-rebalancing", "Index Rebalancing", "सूचकांक पुनर्संतुलन", "Periodic review in which index constituents and weights are updated based on liquidity and free-float criteria.", "what-is-nifty-50"),
    ("index-weight", "Index Weight", "सूचकांक भार", "The percentage share a company holds in an index, determining how much its move affects the headline level.", "flat-index-active-market"),
    ("absolute-return", "Absolute Return", "पूर्ण प्रतिफल", "Total percentage gain or loss from start to end without adjusting for the time period held.", "absolute-cagr-xirr"),
    ("cagr", "CAGR", "चक्रवृद्धि वार्षिक वृद्धि दर", "Compound Annual Growth Rate: the steady annualised rate that connects a starting lump sum to its ending value.", "absolute-cagr-xirr"),
    ("xirr", "XIRR", "विस्तारित आंतरिक प्रतिफल दर", "Extended Internal Rate of Return: the annualised return rate accounting for exact dates of multiple cash inflows or outflows.", "absolute-cagr-xirr"),
    ("standard-deviation", "Standard Deviation", "मानक विचलन", "A measure of how far daily returns typically spread around their average over a chosen window.", "daily-standard-deviation-sigma"),
    ("fat-tails", "Fat Tails", "भारी पूँछ (असामान्य बड़े झटके)", "The tendency of real financial markets to experience more extreme daily moves than a tidy bell curve predicts.", "daily-standard-deviation-sigma"),
    ("daily-range", "Daily Range", "दिन के भीतर विस्तार", "The gap between a session's intraday high and intraday low.", "direction-vs-width-market-temperament"),
    ("market-temperament", "Market Temperament", "बाज़ार स्वभाव", "A 2-axis view combining 30-day direction (Rising, Sideways, Falling) with intraday swing width (Calm, Elevated, High).", "direction-vs-width-market-temperament"),
    ("options", "Options", "ऑप्शन", "Contracts giving the buyer the right, but not the obligation, to buy or sell an underlying asset at a set price.", "implied-vs-realised-volatility-india-vix"),
    ("implied-volatility", "Implied Volatility", "इंप्लाइड वोलैटिलिटी", "Expected future price swing implied by current option prices.", "implied-vs-realised-volatility-india-vix"),
    ("realised-volatility", "Realised Volatility", "रियलाइज़्ड वोलैटिलिटी", "Actual historical price dispersion recorded over a past window.", "implied-vs-realised-volatility-india-vix"),
    ("india-vix", "India VIX", "इंडिया VIX", "An annualised index derived from NIFTY option prices reflecting expected volatility over the next 30 calendar days.", "implied-vs-realised-volatility-india-vix"),
    ("futures", "Futures", "फ्यूचर्स", "Standardised exchange contracts to buy or sell an underlying asset at a predetermined price on a future expiry date.", "futures-hedgers-speculators-arbitrageurs"),
    ("cost-of-carry", "Cost of Carry", "वहन लागत", "The net financing cost of holding an underlying position until futures expiry, adjusted for expected dividends.", "futures-hedgers-speculators-arbitrageurs"),
    ("basis", "Basis", "वायदा-नकद अंतर", "The price difference between a futures contract and the underlying cash market level.", "futures-hedgers-speculators-arbitrageurs"),
    ("arbitrage", "Arbitrage", "आर्बिट्रेज", "Simultaneously taking offsetting positions in cash and futures markets to capture pricing gaps.", "futures-hedgers-speculators-arbitrageurs"),
    ("margin", "Margin", "मार्जिन", "Collateral deposit required to hold a derivatives position, with daily mark-to-market cash settlement.", "futures-hedgers-speculators-arbitrageurs"),
    ("pe-ratio", "P/E Ratio", "P/E अनुपात", "Price-to-Earnings ratio: market value divided by trailing or forward earnings.", "bogle-return-decomposition"),
    ("pb-ratio", "P/B Ratio", "P/B अनुपात", "Price-to-Book ratio: market price divided by net book value per share.", "pe-denominator-trap"),
    ("dividend-yield", "Dividend Yield", "डिविडेंड यील्ड", "Annual dividend per share divided by current share price.", "price-index-vs-tri-dividend-yield"),
    ("total-return", "Total Return", "कुल प्रतिफल", "Combined return from both price changes and reinvested dividends.", "bogle-return-decomposition"),
    ("tri", "Total Return Index (TRI)", "टोटल रिटर्न इंडेक्स (TRI)", "An index variant that assumes all constituent dividends are reinvested back into the index.", "price-index-vs-tri-dividend-yield"),
    ("compounding", "Compounding", "चक्रवृद्धि", "Earning returns on previously earned returns or reinvested dividends over time.", "price-index-vs-tri-dividend-yield"),
    ("inflation", "Inflation", "महँगाई", "The sustained rise in the general price level of goods and services over time.", "real-returns-inflation"),
    ("cpi", "CPI", "उपभोक्ता मूल्य सूचकांक (CPI)", "Consumer Price Index: the benchmark measure of retail inflation across a basket of household goods and services.", "real-returns-inflation"),
    ("real-return", "Real Return", "वास्तविक प्रतिफल", "Investment return adjusted for inflation to reflect true change in purchasing power.", "real-returns-inflation"),
    ("rolling-returns", "Rolling Returns", "रोलिंग रिटर्न", "Returns calculated across every overlapping window of a fixed length to show start-date sensitivity.", "rolling-returns-and-sip-xirr"),
    ("sip", "SIP", "व्यवस्थित निवेश योजना (SIP)", "Systematic Investment Plan: investing a fixed amount at regular intervals.", "rolling-returns-and-sip-xirr"),
    ("drawdown", "Drawdown", "शिखर से गिरावट", "Percentage decline from a prior peak to a subsequent trough before a new high is reached.", "underwater-curves-intra-year-drawdowns"),
    ("underwater-curve", "Underwater Curve", "शिखर से नीचे का वक्र", "A chart tracking how far below its previous peak an index sits on every trading day.", "underwater-curves-intra-year-drawdowns"),
    ("volatility-clustering", "Volatility Clustering", "अस्थिरता का गुच्छा", "The observed market pattern where large moves tend to be followed by more large moves, and calm by calm.", "cost-of-missing-best-days"),
    ("standalone-consolidated", "Standalone vs Consolidated", "पृथक बनाम समेकित", "Standalone accounts count only the parent company's profits; consolidated accounts include subsidiaries as well.", "nifty-pe-march-2021-shift"),
    ("median", "Median", "मध्यिका", "The middle value in a sorted dataset, less distorted by extreme outliers than a simple average.", "nifty-pe-march-2021-shift"),
    ("quartile", "Quartile", "चतुर्थक", "Values dividing a sorted dataset into four equal quarters (25th, 50th, and 75th percentiles).", "reading-historical-ranges"),
    ("market-breadth", "Market Breadth", "बाजार व्यापकता", "The proportion of constituent stocks advancing versus declining beneath a headline index move.", "flat-index-active-market"),
    ("fii", "FII / FPI", "विदेशी पोर्टफोलियो निवेशक (FII/FPI)", "Foreign Institutional / Portfolio Investors participating in Indian securities markets.", "reading-fii-dii-sip-flows"),
    ("dii", "DII", "घरेलू संस्थागत निवेशक (DII)", "Domestic Institutional Investors such as Indian mutual funds, insurers, banks, and pension funds.", "reading-fii-dii-sip-flows"),
    ("sample-size", "Sample Size", "नमूने का आकार", "The number of independent observations behind a statistic or historical range.", "budgets-rbi-elections-market-behaviour"),
    ("close-to-close", "Close-to-Close Step", "बंद-से-बंद कदम", "The change from one trading session's closing level to the next session's closing level.", "waterfall-calendar-bridges-moving-averages"),
    ("sma", "Simple Moving Average (SMA)", "सरल चलता औसत (SMA)", "The arithmetic average of closing levels over a fixed number of recent trading sessions.", "waterfall-calendar-bridges-moving-averages"),
    ("bridge", "Weekend / Holiday Bridge", "सप्ताहांत / अवकाश सेतु", "Calendar non-trading days spanning between two consecutive trading-session bars.", "waterfall-calendar-bridges-moving-averages"),
    ("rsi", "RSI", "रिलेटिव स्ट्रेंथ इंडेक्स (RSI)", "A momentum oscillator comparing average recent up-session gains against average down-session losses over 14 sessions.", "rsi-tail-days-streaks-weekdays"),
    ("tail-day", "Tail Day", "बड़े चाल वाला दिन", "A trading session with an unusually large percentage move (such as beyond ±2%).", "rsi-tail-days-streaks-weekdays"),
]


def check_symbol_hygiene(root_dir):
    """Fail build if forbidden ASCII substitutes ('Rs.' or '+/-') appear in guide Markdown files."""
    forbidden = ["Rs.", "+/-"]
    violations = []
    guides_root = Path(root_dir) / "content" / "guides"
    if guides_root.is_dir():
        for fp in sorted(guides_root.glob("*.md")):
            txt = fp.read_text(encoding="utf-8")
            for bad in forbidden:
                if bad in txt:
                    violations.append(f"{fp.name}: found forbidden token '{bad}'")
    if violations:
        raise RuntimeError("Symbol hygiene check failed:\n" + "\n".join(violations))


def parse_frontmatter(raw: str):
    raw = raw.replace("\r\n", "\n")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, flags=re.S)
    if not m:
        return {}, raw
    fm_block, body = m.group(1), m.group(2)
    meta = {}
    for line in fm_block.splitlines():
        kv = re.match(r'^([A-Za-z0-9_]+):\s*"(.*)"\s*$', line.strip())
        if kv:
            meta[kv.group(1)] = kv.group(2)
    return meta, body.strip()


def inline_md(text: str) -> str:
    s = html.escape(text, quote=False)
    s = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: f'<a href="{html.escape(m.group(2), quote=True)}"'
        + (' target="_blank" rel="noopener"' if m.group(2).startswith("http") else "")
        + f">{m.group(1)}</a>",
        s,
    )
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    return s


def md_to_html(body: str) -> str:
    lines = body.splitlines()
    out = []
    in_ul = False
    in_ol = False
    in_table = False
    table_rows = []
    para_buf = []
    skipped_h1 = False

    def flush_para():
        if para_buf:
            joined = " ".join(x.strip() for x in para_buf if x.strip())
            if joined:
                out.append("<p>" + inline_md(joined) + "</p>")
            para_buf.clear()

    def flush_lists():
        nonlocal in_ul, in_ol
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_ol:
            out.append("</ol>")
            in_ol = False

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
            out.append('<div class="gd-table-wrap"><table>' + thead + "<tbody>" + "".join(tbody_html) + "</tbody></table></div>")
        in_table = False
        table_rows = []

    i = 0
    while i < len(lines):
        ln = lines[i]
        st = ln.strip()
        if st.startswith("<figure"):
            flush_para(); flush_lists(); flush_table()
            fig_lines = [ln]
            while i + 1 < len(lines) and "</figure>" not in lines[i]:
                i += 1
                fig_lines.append(lines[i])
            out.append("\n".join(fig_lines))
            i += 1
            continue
        if st.startswith("|"):
            flush_para(); flush_lists()
            in_table = True
            table_rows.append(st)
            i += 1
            continue
        elif in_table:
            flush_table()
        if not st:
            flush_para(); flush_lists()
            i += 1
            continue
        if st == "---":
            flush_para(); flush_lists()
            out.append("<hr />")
            i += 1
            continue
        if st.startswith("# ") and not skipped_h1:
            skipped_h1 = True
            i += 1
            continue
        if st.startswith("### "):
            flush_para(); flush_lists()
            out.append("<h3>" + inline_md(st[4:]) + "</h3>")
        elif st.startswith("## "):
            flush_para(); flush_lists()
            out.append("<h2>" + inline_md(st[3:]) + "</h2>")
        elif st.startswith("# "):
            flush_para(); flush_lists()
            out.append("<h2>" + inline_md(st[2:]) + "</h2>")
        elif st.startswith("- "):
            flush_para()
            if in_ol:
                out.append("</ol>"); in_ol = False
            if not in_ul:
                out.append("<ul>"); in_ul = True
            out.append("<li>" + inline_md(st[2:]) + "</li>")
        elif re.match(r"^\d+\.\s+", st):
            flush_para()
            if in_ul:
                out.append("</ul>"); in_ul = False
            if not in_ol:
                out.append("<ol>"); in_ol = True
            item_txt = re.sub(r"^\d+\.\s+", "", st)
            out.append("<li>" + inline_md(item_txt) + "</li>")
        else:
            flush_lists()
            para_buf.append(st)
        i += 1

    flush_para(); flush_lists(); flush_table()
    return "\n".join(out)


def blog_page_shell(title, description, canonical, main_html, is_hi=False, en_url="/guides/", hi_url="/hi/guides/", active_nav="guides"):
    lang_attr = "hi" if is_hi else "en"
    legal_base = "https://fundyourfreedom.in/hi/legal" if is_hi else "https://fundyourfreedom.in/legal"
    contact_url = "https://fundyourfreedom.in/hi/contact/" if is_hi else "https://fundyourfreedom.in/contact/"
    home_url = "https://fundyourfreedom.in/hi/" if is_hi else "https://fundyourfreedom.in/"
    arn_line = (
        "<b>अखिलेश गुरुरानी</b> · AMFI-पंजीकृत म्यूचुअल फंड वितरक · ARN-76668 · EUIN E-136766"
        if is_hi else
        "<b>Akhilesh Gururani</b> · AMFI-registered Mutual Fund Distributor · ARN-76668 · EUIN E-136766"
    )
    verify_lbl = "AMFI पर ARN सत्यापित करें ↗" if is_hi else "Verify ARN on AMFI ↗"
    site_title = "बाजार मार्गदर्शिका" if is_hi else "Markets Guides"
    site_sub = "फ़ंड योर फ़्रीडम द्वारा" if is_hi else "by Fund Your Freedom"
    n_term = "टर्मिनल" if is_hi else "Terminal"
    n_guides = "मार्गदर्शिकाएँ" if is_hi else "Guides"
    n_meth = "कार्यप्रणाली" if is_hi else "Methodology"
    n_gloss = "शब्दकोश" if is_hi else "Glossary"
    guides_href = "/hi/guides/" if is_hi else "/guides/"
    meth_href = "/hi/methodology/" if is_hi else "/methodology/"
    gloss_href = "/hi/glossary/" if is_hi else "/glossary/"
    wa_lbl = "WhatsApp करें" if is_hi else "WhatsApp me"
    wa_sub = "स्कैन या क्लिक" if is_hi else "Scan or tap"
    en_cur = ' aria-current="false"' if is_hi else ' aria-current="true"'
    hi_cur = ' aria-current="true"' if is_hi else ' aria-current="false"'

    footer_body = (
        """<p><strong>म्यूचुअल फंड निवेश बाज़ार के जोखिमों के अधीन हैं, योजना से जुड़े सभी दस्तावेज़ों को ध्यान से पढ़ें।</strong></p>
        <p>अखिलेश गुरुरानी एक AMFI-पंजीकृत म्यूचुअल फंड वितरक हैं, ARN-76668 (14 जनवरी 2028 तक वैध), EUIN E-136766। इस पृष्ठ की सामग्री केवल निवेशक जागरूकता और शिक्षा के लिए है; यह निवेश परामर्श या प्रतिफल का आश्वासन नहीं हैं।</p>
        <p>निवेशक शिकायत निवारण: <a href="https://scores.sebi.gov.in/" target="_blank" rel="noopener">SEBI SCORES</a> · <a href="https://smartodr.in/" target="_blank" rel="noopener">SEBI SMART ODR</a> · <a href="https://www.amfiindia.com/locate-distributor" target="_blank" rel="noopener">AMFI पर ARN सत्यापित करें ↗</a> · <a href="https://www.linkedin.com/in/akhilesh-gururani-a955ba367/" target="_blank" rel="noopener">LinkedIn</a> · <a href="https://www.youtube.com/@MutualFundsGuide" target="_blank" rel="noopener">YouTube</a> · <a href="https://x.com/_Mutual_Funds_" target="_blank" rel="noopener">X</a></p>
        <p>© 2026 फंड योर फ्रीडम। सर्वाधिकार सुरक्षित।</p>"""
        if is_hi else
        """<p><strong>Mutual Fund investments are subject to market risks, read all scheme related documents carefully.</strong></p>
        <p>Akhilesh Gururani is an AMFI-registered Mutual Fund Distributor, ARN-76668 (valid till 14 January 2028), EUIN E-136766. Guides on this site are for investor education and awareness only and do not constitute investment advice or an assurance of returns.</p>
        <p>Investor grievances: <a href="https://scores.sebi.gov.in/" target="_blank" rel="noopener">SEBI SCORES</a> · <a href="https://smartodr.in/" target="_blank" rel="noopener">SEBI SMART ODR</a> · <a href="https://www.amfiindia.com/locate-distributor" target="_blank" rel="noopener">Verify ARN on AMFI ↗</a> · <a href="https://www.linkedin.com/in/akhilesh-gururani-a955ba367/" target="_blank" rel="noopener">LinkedIn</a> · <a href="https://www.youtube.com/@MutualFundsGuide" target="_blank" rel="noopener">YouTube</a> · <a href="https://x.com/_Mutual_Funds_" target="_blank" rel="noopener">X</a></p>
        <p>© 2026 Fund Your Freedom. All rights reserved.</p>"""
    )

    return f"""<!DOCTYPE html>
<html lang="{lang_attr}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <link rel="canonical" href="{html.escape(canonical)}">
  <link rel="icon" type="image/png" href="/fyf-ui/assets/favicon.png">
  <link rel="apple-touch-icon" href="/fyf-ui/assets/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Noto+Sans:wght@400;500;600;700&family=Noto+Sans+Devanagari:wght@400;500;600;700&family=Noto+Serif+Devanagari:wght@600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/fyf-ui/tokens.css">
  <link rel="stylesheet" href="/fyf-ui/components.css">
  <link rel="stylesheet" href="/css/blog.css">
</head>
<body class="fyf-body">
  <div class="blog-progress" id="blogProgress" aria-hidden="true"></div>
  <div class="fyf-strip" style="background:#122B25;color:#D9E6E2">
    <div class="fyf-wrap">
      <span>{arn_line}</span>
      <span><a href="https://www.amfiindia.com/locate-distributor" target="_blank" rel="noopener" style="color:#9EE6DA">{verify_lbl}</a></span>
    </div>
  </div>
  <header class="fyf-header">
    <div class="fyf-wrap fyf-bar" style="flex-wrap:nowrap;gap:12px">
      <a class="fyf-brand" href="{guides_href}">
        <img src="/fyf-ui/assets/markets-logo.svg" alt="{html.escape(site_title)} logo" width="42" height="42">
        <span>
          {html.escape(site_title)}
          <span class="fyf-brand-sub">{html.escape(site_sub)}</span>
        </span>
      </a>
      <div style="display:flex;align-items:center;gap:10px;flex-wrap:nowrap">
        <nav aria-label="Main Navigation">
          <ul class="fyf-nav" style="flex-wrap:nowrap">
            <li><a href="/"{' aria-current="page"' if active_nav == "terminal" else ""}>{n_term}</a></li>
            <li><a href="{guides_href}"{' aria-current="page"' if active_nav == "guides" else ""}>{n_guides}</a></li>
            <li><a href="{meth_href}"{' aria-current="page"' if active_nav == "methodology" else ""}>{n_meth}</a></li>
            <li><a href="{gloss_href}"{' aria-current="page"' if active_nav == "glossary" else ""}>{n_gloss}</a></li>
          </ul>
        </nav>
        <div class="fyf-lang-toggle" aria-label="Language">
          <a href="{html.escape(en_url)}" lang="en"{en_cur}>EN</a>
          <a href="{html.escape(hi_url)}" lang="hi"{hi_cur}>हिंदी</a>
        </div>
        <a class="fyf-wa-qr" href="https://wa.me/918881851022" target="_blank" rel="noopener" title="{html.escape(wa_lbl)}">
          <img src="/fyf-ui/qr/whatsapp.svg" alt="WhatsApp QR code" width="34" height="34">
          <span class="fyf-wa-qr-text">
            <span class="fyf-wa-qr-title">{html.escape(wa_lbl)}</span>
            <span class="fyf-wa-qr-sub">{html.escape(wa_sub)}</span>
          </span>
        </a>
      </div>
    </div>
  </header>
  <main>
    {main_html}
  </main>
  <footer class="fyf-footer" style="background:#122B25;color:#C8DBD5">
    <div class="fyf-wrap">
      <div class="fyf-footer-top">
        <a class="fyf-brand" href="{home_url}" style="color:#FFFFFF">
          <img src="/fyf-ui/assets/logo-light.webp" alt="Fund Your Freedom logo" style="height:48px;width:auto">
          <span>
            Fund Your Freedom
            <span class="fyf-brand-sub" style="color:#9EE6DA">Win Back Your Tomorrows.</span>
          </span>
        </a>
        <div class="fyf-footer-nav">
          <a href="{legal_base}/disclosures/" target="_blank" rel="noopener">Disclosures</a>
          <a href="{legal_base}/disclaimer/" target="_blank" rel="noopener">Disclaimer</a>
          <a href="{legal_base}/privacy/" target="_blank" rel="noopener">Privacy</a>
          <a href="{legal_base}/terms/" target="_blank" rel="noopener">Terms</a>
          <a href="{legal_base}/grievance/" target="_blank" rel="noopener">Grievance Redressal</a>
          <a href="{contact_url}" target="_blank" rel="noopener">Contact</a>
        </div>
      </div>
      <div class="fyf-footer-legal">
        {footer_body}
      </div>
    </div>
  </footer>
  <script>
    (function () {{
      var bar = document.getElementById("blogProgress");
      if (bar) {{
        window.addEventListener("scroll", function () {{
          var h = document.documentElement;
          var sc = h.scrollTop || document.body.scrollTop;
          var tot = (h.scrollHeight || 1) - h.clientHeight;
          bar.style.width = (tot > 0 ? Math.min(100, Math.max(0, (sc / tot) * 100)) : 0) + "%";
        }}, {{ passive: true }});
      }}
    }})();
  </script>
</body>
</html>
"""


def write_page(rel_html_path: str, content_str: str):
    out = PUBLIC_DIR / rel_html_path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content_str, encoding="utf-8", newline="\n")


def main():
    check_symbol_hygiene(ROOT)

    related_data = {}
    if RELATED_JSON.is_file():
        try:
            related_data = json.loads(RELATED_JSON.read_text(encoding="utf-8"))
        except Exception:
            related_data = {}

    cards_en, cards_hi = [], []
    tracks_order = ["Foundations", "Volatility & Risk", "Returns & Compounding", "Valuation", "Market Structure", "Charts"]

    for g in GUIDES_META:
        slug = g["slug"]
        track_en = g["track"]
        track_hi = TRACKS_HI.get(track_en, track_en)
        en_md_path = CONTENT_GUIDES / f"{slug}.md"
        if not en_md_path.is_file():
            continue
        meta_en, body_en = parse_frontmatter(en_md_path.read_text(encoding="utf-8"))
        html_body_en = md_to_html(body_en)

        hi_md_path = CONTENT_GUIDES / f"{slug}.hi.md"
        has_hi = hi_md_path.is_file()
        hi_target = f"/hi/guides/{slug}/" if has_hi else "/hi/guides/"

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
                    lis.append(f'<li><a href="{html.escape(u_reader)}">{html.escape(it.get("title", "Read Companion Post"))}</a> ({tr})</li>')
            if lis:
                study_en_html = f'<aside class="practice-bridge"><h3>Go Deeper in The Study</h3><ul>{"".join(lis)}</ul></aside>'

        art_en = f"""<article class="article-wrap">
          <header class="article-head">
            <span class="blog-kicker">{html.escape(track_en)}</span>
            <h1>{html.escape(meta_en.get("title", g["title"]))}</h1>
            <div class="article-meta">
              <span>Terminal: <a href="{html.escape(meta_en.get("terminal_anchor", "/"))}">{html.escape(meta_en.get("terminal_section", "Live View"))}</a></span>
              <span>·</span>
              <span>Reviewed {html.escape(meta_en.get("last_reviewed", "2026-12-09"))}</span>
            </div>
          </header>
          <div class="article-body">
            {html_body_en}
          </div>
          {study_en_html}
        </article>"""
        write_page(f"guides/{slug}/index.html", blog_page_shell(
            title=f'{meta_en.get("title", g["title"])} | Markets Guides',
            description=meta_en.get("description", g["brief"]),
            canonical=meta_en.get("canonical", f"https://markets.fundyourfreedom.in/guides/{slug}/"),
            main_html=art_en,
            is_hi=False,
            en_url=f"/guides/{slug}/",
            hi_url=hi_target,
        ))

        cards_en.append(
            f'<div class="gd-hub-card" data-track="{html.escape(track_en)}">'
            f'<div><span class="gd-badge">{html.escape(track_en)}</span></div>'
            f'<h3><a href="/guides/{slug}/" style="color:inherit;text-decoration:none">{html.escape(meta_en.get("title", g["title"]))}</a></h3>'
            f'<p>{html.escape(meta_en.get("description", g["brief"]))}</p>'
            f'</div>'
        )

        if has_hi:
            meta_hi, body_hi = parse_frontmatter(hi_md_path.read_text(encoding="utf-8"))
            html_body_hi = md_to_html(body_hi)
            art_hi = f"""<article class="article-wrap">
              <header class="article-head">
                <span class="blog-kicker">{html.escape(track_hi)}</span>
                <h1>{html.escape(meta_hi.get("title", g["title"]))}</h1>
                <div class="article-meta">
                  <span>टर्मिनल: <a href="{html.escape(meta_hi.get("terminal_anchor", "/"))}">{html.escape(meta_hi.get("terminal_section", "टर्मिनल"))}</a></span>
                  <span>·</span>
                  <span>समीक्षा {html.escape(meta_hi.get("last_reviewed", "2026-12-09"))}</span>
                </div>
              </header>
              <div class="article-body">
                {html_body_hi}
              </div>
            </article>"""
            write_page(f"hi/guides/{slug}/index.html", blog_page_shell(
                title=f'{meta_hi.get("title", g["title"])} | बाजार मार्गदर्शिका',
                description=meta_hi.get("description", g["brief"]),
                canonical=meta_hi.get("canonical", f"https://markets.fundyourfreedom.in/hi/guides/{slug}/"),
                main_html=art_hi,
                is_hi=True,
                en_url=f"/guides/{slug}/",
                hi_url=f"/hi/guides/{slug}/",
            ))

            cards_hi.append(
                f'<div class="gd-hub-card" data-track="{html.escape(track_en)}">'
                f'<div><span class="gd-badge">{html.escape(track_hi)}</span></div>'
                f'<h3><a href="/hi/guides/{slug}/" style="color:inherit;text-decoration:none">{html.escape(meta_hi.get("title", g["title"]))}</a></h3>'
                f'<p>{html.escape(meta_hi.get("description", g["brief"]))}</p>'
                f'</div>'
            )

    filter_btns_en = ['<button type="button" class="gd-filter-btn is-active" data-filter="all">All</button>']
    filter_btns_hi = ['<button type="button" class="gd-filter-btn is-active" data-filter="all">सभी</button>']
    for tr in tracks_order:
        filter_btns_en.append(f'<button type="button" class="gd-filter-btn" data-filter="{html.escape(tr)}">{html.escape(tr)}</button>')
        filter_btns_hi.append(f'<button type="button" class="gd-filter-btn" data-filter="{html.escape(tr)}">{html.escape(TRACKS_HI.get(tr, tr))}</button>')

    filter_script = """<script>
      (function () {
        var btns = document.querySelectorAll(".gd-filter-btn");
        var cards = document.querySelectorAll(".gd-hub-card[data-track]");
        btns.forEach(function (btn) {
          btn.addEventListener("click", function () {
            btns.forEach(function (b) { b.classList.remove("is-active"); });
            btn.classList.add("is-active");
            var target = btn.getAttribute("data-filter");
            cards.forEach(function (c) {
              c.hidden = (target !== "all" && c.getAttribute("data-track") !== target);
            });
          });
        });
      })();
    </script>"""

    hub_en = f"""<div class="fyf-wrap" style="padding-top:36px;padding-bottom:44px">
      <section class="blog-hero" style="padding-top:12px;padding-bottom:18px">
        <span class="blog-kicker">Plain-English Market Guides</span>
        <h1>Markets Knowledge Guides</h1>
        <p>Clear, non-advisory guides on reading NIFTY 50 returns, volatility, drawdowns, valuation ratios, and market structure alongside the live terminal.</p>
      </section>
      <div class="gd-filter-bar" role="tablist" aria-label="Filter guides by topic">{"".join(filter_btns_en)}</div>
      <div class="gd-hub-grid">{"".join(cards_en)}</div>
      {filter_script}
    </div>"""
    write_page("guides/index.html", blog_page_shell("Markets Guides | Fund Your Freedom", "Plain-English guides explaining NIFTY 50 returns, volatility, drawdowns, valuation, and market mechanics.", "https://markets.fundyourfreedom.in/guides/", hub_en, False, "/guides/", "/hi/guides/"))

    hub_hi = f"""<div class="fyf-wrap" style="padding-top:36px;padding-bottom:44px">
      <section class="blog-hero" style="padding-top:12px;padding-bottom:18px">
        <span class="blog-kicker">सरल बाज़ार मार्गदर्शिकाएँ · शुद्ध हिन्दी</span>
        <h1>बाजार ज्ञान मार्गदर्शिकाएँ</h1>
        <p>निफ्टी 50 प्रतिफल, अस्थिरता, शिखर से गिरावट, मूल्यांकन और बाज़ार संरचना को सरल भाषा में समझने के लिए स्वतंत्र शैक्षिक मार्गदर्शिकाएँ।</p>
      </section>
      <div class="gd-filter-bar" role="tablist" aria-label="विषय के अनुसार छाँटें">{"".join(filter_btns_hi)}</div>
      <div class="gd-hub-grid">{"".join(cards_hi)}</div>
      {filter_script}
    </div>"""
    write_page("hi/guides/index.html", blog_page_shell("बाजार ज्ञान मार्गदर्शिकाएँ | फंड योर फ़्रीडम", "निफ्टी 50 आँकड़ों और बाजार कार्यप्रणाली पर सरल हिन्दी मार्गदर्शिकाएँ।", "https://markets.fundyourfreedom.in/hi/guides/", hub_hi, True, "/guides/", "/hi/guides/"))

    meth_en = """<article class="article-wrap">
      <header class="article-head">
        <span class="blog-kicker">Methodology &amp; Audit Trail</span>
        <h1>Methodology, Data Sources &amp; Guardrails</h1>
        <div class="article-meta"><span>Reviewed 2026-12-09</span></div>
      </header>
      <div class="article-body">
        <p>Every figure on <code>markets.fundyourfreedom.in</code> is computed deterministically in Python from daily snapshots and historical archives rather than typed by hand.</p>
        <hr />
        <h2>Key Formulas &amp; Windows</h2>
        <ul>
          <li><strong>Sigma Normalcy Band:</strong> Compares today's daily percentage return against the 1-year (252-session) sample standard deviation of daily returns.</li>
          <li><strong>2-Axis Market Temperament:</strong> Pairs 30-session net percentage direction (Rising ≥ +0.5%, Sideways between −0.5% and +0.5%, Falling ≤ −0.5%) with 30-session average intraday range relative to the 252-session average (Calm &lt; 0.75×, Elevated 0.75× to &lt; 1.5×, High ≥ 1.5×).</li>
          <li><strong>Drawdown &amp; Missing Best Days Archive:</strong> Intra-year drawdowns measure peak-to-trough declines within each calendar year; ATH recovery measures calendar days from prior peak to a new high.</li>
          <li><strong>Valuation Context (Post-March 2021):</strong> Evaluates P/E, P/B, and Dividend Yield from April 2021 onward to avoid blending standalone and consolidated earnings baselines.</li>
          <li><strong>Volatility Cone &amp; Risk-Adjusted Ratios:</strong> Realised volatility across 21-, 63-, 126-, and 252-session windows; 1Y/3Y/5Y Sharpe and Sortino computed against an explicit 6.5% annualised risk-free proxy on price-index closes.</li>
        </ul>
        <hr />
        <h2>Non-Advisory Boundary</h2>
        <p>All tools and guides are strictly educational and descriptive. Nothing on this site is personalised investment, tax, or legal advice, nor a recommendation to buy, sell, or hold any security or scheme.</p>
      </div>
    </article>"""
    write_page("methodology/index.html", blog_page_shell("Methodology | Markets Guides", "Data sources, formulas, windows, and non-advisory boundaries for Markets Terminal.", "https://markets.fundyourfreedom.in/methodology/", meth_en, False, "/methodology/", "/hi/methodology/", "methodology"))

    meth_hi = """<article class="article-wrap">
      <header class="article-head">
        <span class="blog-kicker">कार्यप्रणाली और विवरण</span>
        <h1>कार्यप्रणाली, आँकड़ा स्रोत और सीमाएँ</h1>
        <div class="article-meta"><span>समीक्षा 2026-12-09</span></div>
      </header>
      <div class="article-body">
        <p><code>markets.fundyourfreedom.in</code> पर प्रदर्शित प्रत्येक आँकड़ा दैनिक अभिलेखों और ऐतिहासिक आँकड़ों से निश्चित नियमों के अनुसार तैयार किया जाता है।</p>
        <hr />
        <h2>प्रमुख माप और अवधियाँ</h2>
        <ul>
          <li><strong>सिग्मा नॉर्मलसी बैंड:</strong> आज के दैनिक प्रतिशत बदलाव की तुलना 1-वर्षीय (252 सत्रों के) दैनिक मानक विचलन से करता है।</li>
          <li><strong>2-अक्षीय बाज़ार स्वभाव:</strong> 30-सत्रीय दिशा को 252-सत्रीय औसत की तुलना में 30-सत्रीय दैनिक विस्तार के साथ जोड़ता है।</li>
          <li><strong>मूल्यांकन संदर्भ (अप्रैल 2021 के बाद):</strong> पृथक और समेकित आय के अंतर से बचने के लिए अप्रैल 2021 के बाद के आँकड़ों का संदर्भ रखता है।</li>
        </ul>
        <hr />
        <p>यह सामग्री केवल सामान्य शैक्षिक उद्देश्य के लिए है; यह व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।</p>
      </div>
    </article>"""
    write_page("hi/methodology/index.html", blog_page_shell("कार्यप्रणाली | बाजार मार्गदर्शिका", "बाजार टर्मिनल की गणना विधि और सीमाएँ।", "https://markets.fundyourfreedom.in/hi/methodology/", meth_hi, True, "/methodology/", "/hi/methodology/", "methodology"))

    g_items_en, g_items_hi = [], []
    for anchor, term_en, term_hi, def_en, g_slug in GLOSSARY_TERMS:
        g_items_en.append(f'<div class="gd-hub-card" id="{anchor}"><h3>{html.escape(term_en)}</h3><p>{html.escape(def_en)}</p><a href="/guides/{g_slug}/" class="fyf-cta-link">Related guide →</a></div>')
        g_items_hi.append(f'<div class="gd-hub-card" id="{anchor}"><h3>{html.escape(term_hi)} <span style="font-size:13px;color:var(--fyf-muted);font-weight:500">({html.escape(term_en)})</span></h3><p>{html.escape(def_en)}</p><a href="/hi/guides/{g_slug}/" class="fyf-cta-link">संबंधित मार्गदर्शिका →</a></div>')

    write_page("glossary/index.html", blog_page_shell("Glossary | Markets Guides", "Plain definitions of statistical and market terms used across Markets Terminal guides.", "https://markets.fundyourfreedom.in/glossary/", f'<div class="fyf-wrap" style="padding-top:36px;padding-bottom:44px"><section class="blog-hero" style="padding-top:12px;padding-bottom:20px"><span class="blog-kicker">{len(GLOSSARY_TERMS)} Terms</span><h1>Markets Glossary</h1><p>Plain definitions of statistical and market terms used across the guides.</p></section><div class="gd-hub-grid">{"".join(g_items_en)}</div></div>', False, "/glossary/", "/hi/glossary/", "glossary"))
    write_page("hi/glossary/index.html", blog_page_shell("शब्दकोश | बाजार मार्गदर्शिका", "बाजार टर्मिनल मार्गदर्शिकाओं में प्रयुक्त प्रमुख पदों के सरल अर्थ।", "https://markets.fundyourfreedom.in/hi/glossary/", f'<div class="fyf-wrap" style="padding-top:36px;padding-bottom:44px"><section class="blog-hero" style="padding-top:12px;padding-bottom:20px"><span class="blog-kicker">{len(GLOSSARY_TERMS)} पद</span><h1>बाजार शब्दकोश</h1><p>मार्गदर्शिकाओं में प्रयुक्त प्रमुख सांख्यिकीय और बाजार पदों के सरल अर्थ।</p></section><div class="gd-hub-grid">{"".join(g_items_hi)}</div></div>', True, "/glossary/", "/hi/glossary/", "glossary"))

    print(f"Compiled {len(cards_en)} EN guides, {len(cards_hi)} HI guides, clean filterable hubs, methodology, and {len(GLOSSARY_TERMS)} glossary terms.")


if __name__ == "__main__":
    main()
