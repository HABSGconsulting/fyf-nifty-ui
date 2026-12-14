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
    ("cpi-inflation", "CPI Inflation", "उपभोक्ता मूल्य सूचकांक (CPI)", "Measures retail price changes for a representative Indian household basket; published monthly by MoSPI.", "cpi-vs-wpi"),
    ("wpi-inflation", "WPI Inflation", "थोक मूल्य सूचकांक (WPI)", "Tracks wholesale goods prices before retail markups; excludes services.", "cpi-vs-wpi"),
    ("base-effect", "Base Effect", "आधार प्रभाव", "When an unusually high or low reading a year ago shifts today's year-on-year growth rate even if current prices barely moved.", "base-effects"),
    ("repo-rate", "Repo Rate", "रेपो दर", "The policy interest rate at which the RBI lends short-term funds to banks against government securities.", "repo-rate-explained"),
    ("real-interest-rate", "Real Interest Rate", "वास्तविक ब्याज दर", "Nominal interest rate minus inflation, showing the actual return after accounting for price rise.", "real-interest-rates"),
    ("yield-curve", "Yield Curve", "प्रतिफल वक्र (Yield Curve)", "A plot of government bond yields across maturities (1Y, 3Y, 5Y, 10Y) showing how borrowing costs vary with time.", "yield-curve-explained"),
    ("bond-duration", "Duration", "अवधि (Duration)", "Measures how sensitive a bond's price is to a change in interest rates; longer-duration bonds move more.", "duration-in-plain-words"),
    ("forex-reserves", "Forex Reserves", "विदेशी मुद्रा भंडार", "Foreign currency assets, gold, and SDRs held by the RBI to cushion external shocks and currency volatility.", "forex-reserves-explained"),
    ("mf-aum", "Assets Under Management (AUM)", "प्रबंधनाधीन परिसंपत्ति (AUM)", "Total market value of assets managed by mutual funds; rises from both fresh inflows and market gains.", "aum-growth-flows-vs-markets"),
    ("folios-vs-investors", "Folios vs Unique Investors", "फोलियो बनाम निवेशक", "One person can hold multiple folios across schemes, so folio counts are always higher than unique investors.", "folios-vs-investors"),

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
        s = line.strip()
        kv = re.match(r'^([A-Za-z0-9_]+):\s*"(.*)"\s*$', s)
        if kv:
            meta[kv.group(1)] = kv.group(2)
            continue
        kl = re.match(r'^([A-Za-z0-9_]+):\s*(\[.*\])\s*$', s)
        if kl:
            try:
                parsed_list = json.loads(kl.group(2))
                meta[kl.group(1)] = [str(x).strip() for x in parsed_list if str(x).strip()] if isinstance(parsed_list, list) else []
            except Exception:
                inner = kl.group(2).strip("[]").strip()
                meta[kl.group(1)] = [x.strip().strip('"').strip("'") for x in inner.split(",") if x.strip()] if inner else []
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


EXPLORE_EN = '<li class="fyf-explore"><details class="fyf-explore-dd"><summary>Explore ▾</summary><ul><li class="fyf-dd-grp">Learning Ecosystem</li><li><a href="https://learn.fundyourfreedom.in/" target="_blank" rel="noopener">The Study <span>↗</span></a></li><li><a href="https://storybooks.fundyourfreedom.in/" target="_blank" rel="noopener">Storybooks <span>↗</span></a></li><li><a href="https://math.fundyourfreedom.in/" target="_blank" rel="noopener">Math &amp; Tools <span>↗</span></a></li><li><a href="https://books.fundyourfreedom.in/" target="_blank" rel="noopener">Books <span>↗</span></a></li><li><a href="https://blog.fundyourfreedom.in/" target="_blank" rel="noopener">The Reading Room <span>↗</span></a></li><li><a href="https://library.fundyourfreedom.in/" target="_blank" rel="noopener">Deep Dive <span>↗</span></a></li><li class="fyf-dd-grp fyf-dd-grp-sep">Live Markets &amp; Data</li><li><a href="https://news.fundyourfreedom.in/" target="_blank" rel="noopener">News <span>↗</span></a></li><li><a href="https://markets.fundyourfreedom.in/" target="_blank" rel="noopener">Markets <span>↗</span></a></li><li><a href="https://markets.fundyourfreedom.in/economy/" target="_blank" rel="noopener">Economy <span>↗</span></a></li><li><a href="https://markets.fundyourfreedom.in/guides/" target="_blank" rel="noopener">Guides <span>↗</span></a></li></ul></details></li>'
EXPLORE_HI = '<li class="fyf-explore"><details class="fyf-explore-dd"><summary>अन्य मंच ▾</summary><ul><li class="fyf-dd-grp">शिक्षा मंच</li><li><a href="https://learn.fundyourfreedom.in/" target="_blank" rel="noopener">अध्ययन (The Study) <span>↗</span></a></li><li><a href="https://storybooks.fundyourfreedom.in/" target="_blank" rel="noopener">कहानियाँ (Storybooks) <span>↗</span></a></li><li><a href="https://math.fundyourfreedom.in/" target="_blank" rel="noopener">गणित (Math &amp; Tools) <span>↗</span></a></li><li><a href="https://books.fundyourfreedom.in/" target="_blank" rel="noopener">पुस्तकें (Books) <span>↗</span></a></li><li><a href="https://blog.fundyourfreedom.in/" target="_blank" rel="noopener">पठन कक्ष (The Reading Room) <span>↗</span></a></li><li><a href="https://library.fundyourfreedom.in/" target="_blank" rel="noopener">गहन अध्ययन (Deep Dive) <span>↗</span></a></li><li class="fyf-dd-grp fyf-dd-grp-sep">लाइव बाज़ार और डेटा</li><li><a href="https://news.fundyourfreedom.in/" target="_blank" rel="noopener">समाचार (News) <span>↗</span></a></li><li><a href="https://markets.fundyourfreedom.in/" target="_blank" rel="noopener">बाज़ार (Markets) <span>↗</span></a></li><li><a href="https://markets.fundyourfreedom.in/economy/" target="_blank" rel="noopener">अर्थव्यवस्था (Economy) <span>↗</span></a></li><li><a href="https://markets.fundyourfreedom.in/guides/" target="_blank" rel="noopener">मार्गदर्शिकाएँ (Guides) <span>↗</span></a></li></ul></details></li>'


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
    site_title = "बाज़ार और अर्थव्यवस्था" if is_hi else "Markets & Economy"
    site_sub = "फ़ंड योर फ़्रीडम द्वारा" if is_hi else "by Fund Your Freedom"
    n_term = "टर्मिनल" if is_hi else "Terminal"
    n_econ = "अर्थव्यवस्था" if is_hi else "Economy"
    n_guides = "मार्गदर्शिकाएँ" if is_hi else "Guides"
    n_meth = "कार्यप्रणाली" if is_hi else "Methodology"
    n_gloss = "शब्दकोश" if is_hi else "Glossary"
    econ_href = "/hi/economy/" if is_hi else "/economy/"
    guides_href = "/hi/guides/" if is_hi else "/guides/"
    meth_href = "/hi/methodology/" if is_hi else "/methodology/"
    gloss_href = "/hi/glossary/" if is_hi else "/glossary/"
    wa_lbl = "WhatsApp करें" if is_hi else "WhatsApp me"
    home_li = '<li><a href="' + home_url + '">' + ("मुखपृष्ठ" if is_hi else "Home") + '</a></li>'
    explore_li = EXPLORE_HI if is_hi else EXPLORE_EN
    wa_sub = "स्कैन या क्लिक" if is_hi else "Scan or tap"
    en_cur = ' aria-current="false"' if is_hi else ' aria-current="true"'
    hi_cur = ' aria-current="true"' if is_hi else ' aria-current="false"'

    footer_body = (
        """<p><strong>म्यूचुअल फंड निवेश बाज़ार के जोखिमों के अधीन हैं, योजना से जुड़े सभी दस्तावेज़ों को ध्यान से पढ़ें।</strong></p>
        <p>अखिलेश गुरुरानी एक AMFI-पंजीकृत म्यूचुअल फंड वितरक हैं, ARN-76668 (14 जनवरी 2028 तक वैध), EUIN E-136766। इस पृष्ठ की सामग्री केवल निवेशक जागरूकता और शिक्षा के लिए है; यह निवेश परामर्श या प्रतिफल का आश्वासन नहीं है।</p>
        <p>निवेशक शिकायत निवारण: <a href="https://scores.sebi.gov.in/" target="_blank" rel="noopener">SEBI SCORES</a> · <a href="https://smartodr.in/" target="_blank" rel="noopener">SEBI SMART ODR</a> · <a href="https://www.amfiindia.com/locate-distributor" target="_blank" rel="noopener">AMFI पर ARN सत्यापित करें ↗</a> · <a href="https://www.linkedin.com/in/akhilesh-gururani-a955ba367/" target="_blank" rel="noopener">LinkedIn</a> · <a href="https://www.youtube.com/@MutualFundsGuide" target="_blank" rel="noopener">YouTube</a> · <a href="https://x.com/_Mutual_Funds_" target="_blank" rel="noopener">X</a></p>
        <p>© 2026 फंड योर फ्रीडम। सर्वाधिकार सुरक्षित।</p>"""
        if is_hi else
        """<p><strong>Mutual Fund investments are subject to market risks, read all scheme related documents carefully.</strong></p>
        <p>Akhilesh Gururani is an AMFI-registered Mutual Fund Distributor, ARN-76668 (valid till 14 January 2028), EUIN E-136766. Guides and indicators on this site are for investor education and awareness only and do not constitute investment advice or an assurance of returns.</p>
        <p>Investor grievances: <a href="https://scores.sebi.gov.in/" target="_blank" rel="noopener">SEBI SCORES</a> · <a href="https://smartodr.in/" target="_blank" rel="noopener">SEBI SMART ODR</a> · <a href="https://www.amfiindia.com/locate-distributor" target="_blank" rel="noopener">Verify ARN on AMFI ↗</a> · <a href="https://www.linkedin.com/in/akhilesh-gururani-a955ba367/" target="_blank" rel="noopener">LinkedIn</a> · <a href="https://www.youtube.com/@MutualFundsGuide" target="_blank" rel="noopener">YouTube</a> · <a href="https://x.com/_Mutual_Funds_" target="_blank" rel="noopener">X</a></p>
        <p>© 2026 Fund Your Freedom. All rights reserved.</p>"""
    )

    return f"""<!DOCTYPE html>
<html lang="{lang_attr}" data-theme="cream">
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
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans:wght@400;500;600;700&family=Noto+Sans+Devanagari:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/fyf-ui/tokens.css">
  <link rel="stylesheet" href="/fyf-ui/components.css">
  <link rel="stylesheet" href="/css/blog.css">
  <link rel="stylesheet" href="/assets/duck-editorial-tokens.css">
  <link rel="stylesheet" href="/assets/duck-editorial.css">
  <style>
    body.fyf-body {{ background: #FAF7F2; }}
    .gd-prereq-box {{ background:#F3EEE5; border:1px solid rgba(0,0,0,0.10); border-radius:8px; padding:12px 16px; margin:16px 0 22px; font-size:14px; }}
    .gd-prereq-title {{ font-weight:600; color:#122B25; margin-bottom:8px; font-size:13px; text-transform:uppercase; letter-spacing:0.04em; }}
    .gd-pill-row {{ display:flex; flex-wrap:wrap; gap:8px; }}
    .gd-pill {{ display:inline-block; background:#FFFFFF; border:1px solid rgba(11,79,74,0.22); color:#0B4F4A; padding:4px 11px; border-radius:999px; font-size:13px; font-weight:500; text-decoration:none; }}
    .gd-pill:hover {{ background:#0B4F4A; color:#FFFFFF; text-decoration:none; }}
    .gd-also-covers {{ font-size:13.5px; color:rgba(0,0,0,0.62); margin:-4px 0 12px; }}
    .gd-search-input {{ width:100%; max-width:420px; padding:9px 14px; border:1px solid rgba(0,0,0,0.16); border-radius:8px; background:#FFFFFF; font-size:14px; margin-bottom:14px; }}
    .gd-path-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(260px,1fr)); gap:12px; margin:14px 0 26px; }}
    .gd-path-card {{ background:#F3EEE5; border:1px solid rgba(0,0,0,0.10); border-radius:8px; padding:14px 16px; }}
    .gd-path-card h4 {{ margin:0 0 6px; font-size:15px; color:#122B25; }}
    .gd-path-card p {{ margin:0; font-size:13px; color:rgba(0,0,0,0.68); line-height:1.5; }}
    .econ-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:14px; margin:22px 0; }}
    .econ-tile {{ background:#FFFFFF; border:1px solid rgba(0,0,0,0.10); border-radius:10px; padding:16px 18px; }}
    .econ-tile .kicker {{ font-size:11.5px; font-weight:700; text-transform:uppercase; letter-spacing:0.05em; color:#0B4F4A; }}
    .econ-tile h3 {{ margin:6px 0; font-size:17px; color:#122B25; }}
    .econ-tile p {{ margin:0 0 10px; font-size:13.5px; color:rgba(0,0,0,0.68); line-height:1.5; }}
  </style>
</head>
<body class="fyf-body">
  <div class="duck-progress" aria-hidden="true"></div>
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
            {home_li}
            <li><a href="/"{' aria-current="page"' if active_nav == "terminal" else ""}>{n_term}</a></li>
            <li><a href="{econ_href}"{' aria-current="page"' if active_nav == "economy" else ""}>{n_econ}</a></li>
            <li><a href="{guides_href}"{' aria-current="page"' if active_nav == "guides" else ""}>{n_guides}</a></li>
            <li><a href="{meth_href}"{' aria-current="page"' if active_nav == "methodology" else ""}>{n_meth}</a></li>
            <li><a href="{gloss_href}"{' aria-current="page"' if active_nav == "glossary" else ""}>{n_gloss}</a></li>
            {explore_li}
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
  <script src="/assets/duck-editorial.js" defer></script>
</body>
</html>
"""


def write_page(rel_html_path: str, content_str: str):
    out = PUBLIC_DIR / rel_html_path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content_str, encoding="utf-8", newline="\n")


def detect_cycles(prereq_map: dict):
    state = {}
    def dfs(node, path):
        state[node] = 1
        for nxt in prereq_map.get(node, []):
            if nxt not in prereq_map:
                continue
            if state.get(nxt) == 1:
                raise RuntimeError(f"Circular prerequisite detected: {' -> '.join(path + [nxt])}")
            if state.get(nxt, 0) == 0:
                dfs(nxt, path + [nxt])
        state[node] = 2
    for n in prereq_map:
        if state.get(n, 0) == 0:
            dfs(n, [n])


def main():
    check_symbol_hygiene(ROOT)

    related_data = {}
    if RELATED_JSON.is_file():
        try:
            related_data = json.loads(RELATED_JSON.read_text(encoding="utf-8"))
        except Exception:
            related_data = {}

    # Discover all guides: start with GUIDES_META order, then append any new .md files in content/guides/
    meta_by_slug = {g["slug"]: dict(g) for g in GUIDES_META}
    ordered_slugs = [g["slug"] for g in GUIDES_META]
    for fp in sorted(CONTENT_GUIDES.glob("*.md")):
        if fp.name.endswith(".hi.md"):
            continue
        sl = fp.stem
        if sl not in meta_by_slug:
            meta_by_slug[sl] = {"slug": sl, "title": sl, "track": "Foundations", "brief": ""}
            ordered_slugs.append(sl)

    # First pass: parse all existing EN/HI guides to build the prerequisite graph
    parsed_en = {}
    parsed_hi = {}
    prereq_map = {}
    reverse_map = {}
    pending_prereqs = set()

    for slug in ordered_slugs:
        en_md = CONTENT_GUIDES / f"{slug}.md"
        if not en_md.is_file():
            continue
        m_en, b_en = parse_frontmatter(en_md.read_text(encoding="utf-8"))
        base = meta_by_slug[slug]
        dom = m_en.get("domain") or ("markets" if slug in {g["slug"] for g in GUIDES_META} else "data")
        lvl = m_en.get("level") or "core"
        prereqs = m_en.get("prerequisites") if isinstance(m_en.get("prerequisites"), list) else []
        aliases = m_en.get("also_covers") if isinstance(m_en.get("also_covers"), list) else []
        if len(prereqs) > 4:
            print(f"  [WARN] {slug} has {len(prereqs)} direct prerequisites (recommended max 4).")
        parsed_en[slug] = {
            "slug": slug,
            "title": m_en.get("title", base["title"]),
            "description": m_en.get("description", base.get("brief", "")),
            "canonical": m_en.get("canonical", f"https://markets.fundyourfreedom.in/guides/{slug}/"),
            "domain": dom,
            "track": m_en.get("track", base.get("track", "Foundations")),
            "level": lvl,
            "prerequisites": prereqs,
            "also_covers": aliases,
            "terminal_section": m_en.get("terminal_section", "Live View"),
            "terminal_anchor": m_en.get("terminal_anchor", "/"),
            "last_reviewed": m_en.get("last_reviewed", "2026-12-10"),
            "body_html": md_to_html(b_en),
        }
        prereq_map[slug] = prereqs

        hi_md = CONTENT_GUIDES / f"{slug}.hi.md"
        if hi_md.is_file():
            m_hi, b_hi = parse_frontmatter(hi_md.read_text(encoding="utf-8"))
            parsed_hi[slug] = {
                "slug": slug,
                "title": m_hi.get("title", parsed_en[slug]["title"]),
                "description": m_hi.get("description", parsed_en[slug]["description"]),
                "canonical": m_hi.get("canonical", f"https://markets.fundyourfreedom.in/hi/guides/{slug}/"),
                "domain": dom,
                "track": m_hi.get("track", parsed_en[slug]["track"]),
                "level": lvl,
                "prerequisites": prereqs,
                "also_covers": (m_hi.get("also_covers") if isinstance(m_hi.get("also_covers"), list) and m_hi.get("also_covers") else aliases),
                "terminal_section": m_hi.get("terminal_section", "टर्मिनल"),
                "terminal_anchor": m_hi.get("terminal_anchor", parsed_en[slug]["terminal_anchor"]),
                "last_reviewed": m_hi.get("last_reviewed", parsed_en[slug]["last_reviewed"]),
                "body_html": md_to_html(b_hi),
            }

    detect_cycles(prereq_map)
    for slug, plist in prereq_map.items():
        for p in plist:
            if p in parsed_en:
                reverse_map.setdefault(p, []).append(slug)
            else:
                pending_prereqs.add(p)

    if pending_prereqs:
        print(f"  [INFO] {len(pending_prereqs)} prerequisite slug(s) pending creation (links auto-wired once built).")

    cards_en, cards_hi = [], []

    for slug in ordered_slugs:
        if slug not in parsed_en:
            continue
        g_en = parsed_en[slug]
        has_hi = slug in parsed_hi
        hi_target = f"/hi/guides/{slug}/" if has_hi else "/hi/guides/"
        track_en = g_en["track"]
        track_hi = TRACKS_HI.get(track_en, track_en)
        dom_label_en = {"markets": "Markets", "data": "Economy", "concepts": "Concepts"}.get(g_en["domain"], "Guides")
        dom_label_hi = {"markets": "बाज़ार", "data": "अर्थव्यवस्था", "concepts": "मूल अवधारणा"}.get(g_en["domain"], "मार्गदर्शिका")

        # Prerequisite pills (EN)
        p_pills_en = [
            f'<a class="gd-pill" href="/guides/{p}/">{html.escape(parsed_en[p]["title"])}</a>'
            for p in g_en["prerequisites"] if p in parsed_en
        ]
        prereq_html_en = (
            f'<div class="gd-prereq-box"><div class="gd-prereq-title">Before you read this</div><div class="gd-pill-row">{"".join(p_pills_en)}</div></div>'
            if p_pills_en else ""
        )
        also_html_en = (
            f'<p class="gd-also-covers"><strong>Also covers:</strong> {html.escape(" · ".join(g_en["also_covers"]))}</p>'
            if g_en["also_covers"] else ""
        )
        rev_pills_en = [
            f'<a class="gd-pill" href="/guides/{r}/">{html.escape(parsed_en[r]["title"])}</a>'
            for r in reverse_map.get(slug, []) if r in parsed_en
        ]
        leads_html_en = (
            f'<div class="gd-prereq-box" style="margin-top:26px"><div class="gd-prereq-title">Where this is used</div><div class="gd-pill-row">{"".join(rev_pills_en)}</div></div>'
            if rev_pills_en else ""
        )

        rel_items = related_data.get(slug, [])
        study_en_html = ""
        if rel_items:
            lis = []
            for it in rel_items[:5]:
                u = it.get("url", "")
                if u:
                    sep = "&" if "?" in u else "?"
                    u_reader = f"{u}{sep}mode=reader"
                    tr = html.escape(str(it.get("track_label", "The Study")))
                    lis.append(f'<li><a href="{html.escape(u_reader)}">{html.escape(it.get("title", "Read Companion Post"))}</a> ({tr})</li>')
            if lis:
                study_en_html = f'<aside class="practice-bridge"><h3>Go Deeper Across Fund Your Freedom</h3><ul>{"".join(lis)}</ul></aside>'

        art_en = f"""<article class="duck-prose">
          <span class="duck-kicker">{html.escape(dom_label_en)} · {html.escape(track_en)}</span>
          <h1>{html.escape(g_en["title"])}</h1>
          {also_html_en}
          <div class="duck-meta">
            <span>View live: <a href="{html.escape(g_en["terminal_anchor"])}">{html.escape(g_en["terminal_section"])}</a></span>
            <span>·</span>
            <span>Reviewed {html.escape(g_en["last_reviewed"])}</span>
          </div>
          {prereq_html_en}
          {g_en["body_html"]}
          {leads_html_en}
          {study_en_html}
        </article>"""
        write_page(f"guides/{slug}/index.html", blog_page_shell(
            title=f'{g_en["title"]} | Guides · Fund Your Freedom',
            description=g_en["description"],
            canonical=g_en["canonical"],
            main_html=art_en,
            is_hi=False,
            en_url=f"/guides/{slug}/",
            hi_url=hi_target,
        ))

        search_blob_en = f'{g_en["title"]} {track_en} {" ".join(g_en["also_covers"])}'.lower()
        cards_en.append(
            f'<div class="gd-hub-card" data-domain="{html.escape(g_en["domain"])}" data-level="{html.escape(g_en["level"])}" data-search="{html.escape(search_blob_en)}">'
            f'<div><span class="gd-badge">{html.escape(dom_label_en)} · {html.escape(track_en)}</span></div>'
            f'<h3><a href="/guides/{slug}/" style="color:inherit;text-decoration:none">{html.escape(g_en["title"])}</a></h3>'
            f'<p>{html.escape(g_en["description"])}</p>'
            f'</div>'
        )

        if has_hi:
            g_hi = parsed_hi[slug]
            p_pills_hi = [
                f'<a class="gd-pill" href="/hi/guides/{p}/">{html.escape(parsed_hi[p]["title"])}</a>'
                for p in g_hi["prerequisites"] if p in parsed_hi
            ]
            prereq_html_hi = (
                f'<div class="gd-prereq-box"><div class="gd-prereq-title">इसे पढ़ने से पहले</div><div class="gd-pill-row">{"".join(p_pills_hi)}</div></div>'
                if p_pills_hi else ""
            )
            rev_pills_hi = [
                f'<a class="gd-pill" href="/hi/guides/{r}/">{html.escape(parsed_hi[r]["title"])}</a>'
                for r in reverse_map.get(slug, []) if r in parsed_hi
            ]
            leads_html_hi = (
                f'<div class="gd-prereq-box" style="margin-top:26px"><div class="gd-prereq-title">आगे किन मार्गदर्शिकाओं में उपयोगी</div><div class="gd-pill-row">{"".join(rev_pills_hi)}</div></div>'
                if rev_pills_hi else ""
            )
            rel_hi = related_data.get(f"{slug}:hi", [])
            study_hi_html = ""
            if rel_hi:
                lis_h = [
                    f'<li><a href="{html.escape(it.get("url", ""))}">{html.escape(it.get("title", ""))}</a></li>'
                    for it in rel_hi[:5] if it.get("url")
                ]
                if lis_h:
                    study_hi_html = f'<aside class="practice-bridge"><h3>आगे विस्तार से पढ़ें</h3><ul>{"".join(lis_h)}</ul></aside>'

            also_html_hi = (
                f'<p class="gd-also-covers"><strong>इसमें यह भी शामिल है:</strong> {html.escape(" · ".join(g_hi["also_covers"]))}</p>'
                if g_hi.get("also_covers") else ""
            )
            art_hi = f"""<article class="duck-prose" lang="hi">
              <span class="duck-kicker">{html.escape(dom_label_hi)} · {html.escape(track_hi)}</span>
              <h1>{html.escape(g_hi["title"])}</h1>
              {also_html_hi}
              <div class="duck-meta">
                <span>लाइव देखें: <a href="{html.escape(g_hi["terminal_anchor"])}">{html.escape(g_hi["terminal_section"])}</a></span>
                <span>·</span>
                <span>समीक्षा {html.escape(g_hi["last_reviewed"])}</span>
              </div>
              {prereq_html_hi}
              {g_hi["body_html"]}
              {leads_html_hi}
              {study_hi_html}
            </article>"""
            write_page(f"hi/guides/{slug}/index.html", blog_page_shell(
                title=f'{g_hi["title"]} | मार्गदर्शिकाएँ · फंड योर फ़्रीडम',
                description=g_hi["description"],
                canonical=g_hi["canonical"],
                main_html=art_hi,
                is_hi=True,
                en_url=f"/guides/{slug}/",
                hi_url=f"/hi/guides/{slug}/",
            ))

            search_blob_hi = f'{g_hi["title"]} {g_en["title"]} {track_hi} {" ".join(g_hi.get("also_covers", []))} {" ".join(g_en.get("also_covers", []))}'.lower()
            cards_hi.append(
                f'<div class="gd-hub-card" data-domain="{html.escape(g_hi["domain"])}" data-level="{html.escape(g_hi["level"])}" data-search="{html.escape(search_blob_hi)}">'
                f'<div><span class="gd-badge">{html.escape(dom_label_hi)} · {html.escape(track_hi)}</span></div>'
                f'<h3><a href="/hi/guides/{slug}/" style="color:inherit;text-decoration:none">{html.escape(g_hi["title"])}</a></h3>'
                f'<p>{html.escape(g_hi["description"])}</p>'
                f'</div>'
            )

    hub_filter_js = """<script>
      (function () {
        var dom = "all", q = "";
        var btns = document.querySelectorAll(".gd-filter-btn");
        var cards = document.querySelectorAll(".gd-hub-card[data-domain]");
        var inp = document.getElementById("gdSearchInput");
        function apply() {
          cards.forEach(function (c) {
            var okDom = (dom === "all" || c.getAttribute("data-domain") === dom);
            var okQ = (!q || (c.getAttribute("data-search") || "").indexOf(q) !== -1);
            c.hidden = !(okDom && okQ);
          });
        }
        btns.forEach(function (btn) {
          btn.addEventListener("click", function () {
            btns.forEach(function (b) { b.classList.remove("is-active"); });
            btn.classList.add("is-active");
            dom = btn.getAttribute("data-filter");
            apply();
          });
        });
        if (inp) {
          inp.addEventListener("input", function () { q = (inp.value || "").trim().toLowerCase(); apply(); });
        }
      })();
    </script>"""

    hub_en = f"""<div class="fyf-wrap" style="padding-top:36px;padding-bottom:44px">
      <section class="blog-hero" style="padding-top:12px;padding-bottom:14px">
        <span class="blog-kicker">Plain-English Knowledge Library</span>
        <h1>Guides: Markets, Economy &amp; Foundations</h1>
        <p>Clear, non-advisory guides on reading NIFTY 50 behaviour, Indian economic indicators, RBI rates, mutual fund industry data, and the core concepts behind them.</p>
      </section>
      <input id="gdSearchInput" class="gd-search-input" type="search" placeholder="Search guides by topic or concept (e.g. VIX, inflation, free float)..." aria-label="Search guides">
      <div class="gd-filter-bar" role="tablist" aria-label="Filter guides by category">
        <button type="button" class="gd-filter-btn is-active" data-filter="all">All ({len(cards_en)})</button>
        <button type="button" class="gd-filter-btn" data-filter="concepts">Concepts</button>
        <button type="button" class="gd-filter-btn" data-filter="markets">Markets</button>
        <button type="button" class="gd-filter-btn" data-filter="data">Economy</button>
      </div>
      <div class="gd-hub-grid">{"".join(cards_en)}</div>
      {hub_filter_js}
    </div>"""
    write_page("guides/index.html", blog_page_shell("Guides | Markets & Economy · Fund Your Freedom", "Plain-English guides explaining NIFTY 50 behaviour, Indian economic data, mutual fund industry trends, and foundational concepts.", "https://markets.fundyourfreedom.in/guides/", hub_en, False, "/guides/", "/hi/guides/", "guides"))

    hub_hi = f"""<div class="fyf-wrap" style="padding-top:36px;padding-bottom:44px">
      <section class="blog-hero" style="padding-top:12px;padding-bottom:14px">
        <span class="blog-kicker">सरल ज्ञान पुस्तकालय · शुद्ध हिन्दी</span>
        <h1>मार्गदर्शिकाएँ: बाज़ार, अर्थव्यवस्था और मूल अवधारणाएँ</h1>
        <p>निफ्टी 50, भारतीय आर्थिक संकेतक, आरबीआई दरें, म्यूचुअल फंड उद्योग के आँकड़े और उनके मूल आधार को सरल हिन्दी में समझने के लिए स्वतंत्र शैक्षिक मार्गदर्शिकाएँ।</p>
      </section>
      <input id="gdSearchInput" class="gd-search-input" type="search" placeholder="विषय या अवधारणा खोजें..." aria-label="मार्गदर्शिकाएँ खोजें">
      <div class="gd-filter-bar" role="tablist" aria-label="श्रेणी के अनुसार छाँटें">
        <button type="button" class="gd-filter-btn is-active" data-filter="all">सभी ({len(cards_hi)})</button>
        <button type="button" class="gd-filter-btn" data-filter="concepts">मूल अवधारणा</button>
        <button type="button" class="gd-filter-btn" data-filter="markets">बाज़ार</button>
        <button type="button" class="gd-filter-btn" data-filter="data">अर्थव्यवस्था</button>
      </div>
      <div class="gd-hub-grid">{"".join(cards_hi)}</div>
      {hub_filter_js}
    </div>"""
    write_page("hi/guides/index.html", blog_page_shell("मार्गदर्शिकाएँ | बाज़ार और अर्थव्यवस्था · फंड योर फ़्रीडम", "बाज़ार, अर्थव्यवस्था और निवेश की मूल अवधारणाओं पर सरल हिन्दी मार्गदर्शिकाएँ।", "https://markets.fundyourfreedom.in/hi/guides/", hub_hi, True, "/guides/", "/hi/guides/", "guides"))

    # Economy & Industry Indicators landing pages (EN + HI)
    econ_en = """<article class="duck-prose">
      <span class="duck-kicker">India Macro &amp; Mutual Fund Industry</span>
      <h1>Economy &amp; Industry Indicators</h1>
      <p><em>Inflation, growth, RBI policy rates, currency, yield curve, and AMFI mutual fund industry flows — presented from official primary sources with plain-English context.</em></p>
      <div class="econ-grid">
        <div class="econ-tile"><span class="kicker">Inflation</span><h3>CPI, Core &amp; WPI</h3><p>Monthly retail and wholesale price trends (MoSPI / DPIIT) with 10-year context and 2026 base-year notes.</p><a href="/guides/">Explore guides →</a></div>
        <div class="econ-tile"><span class="kicker">Growth &amp; Activity</span><h3>GDP, IIP &amp; GST</h3><p>Quarterly GDP/GVA, monthly factory output, and GST collections separated into nominal vs real context.</p><a href="/guides/">Explore guides →</a></div>
        <div class="econ-tile"><span class="kicker">Rates &amp; Bonds</span><h3>Repo Rate, Liquidity &amp; Yield Curve</h3><p>RBI MPC policy decisions, real repo rate, banking liquidity, and 1Y–10Y G-sec yield curve slope.</p><a href="/guides/">Explore guides →</a></div>
        <div class="econ-tile"><span class="kicker">Mutual Fund Industry</span><h3>SIP, AUM &amp; Category Flows</h3><p>Monthly AMFI SIP contributions, net category flows, folios, and NSDL/CDSL demat participation.</p><a href="/guides/">Explore guides →</a></div>
      </div>
      <hr>
      <p><strong>Automated feeds in progress:</strong> Live scheduled tiles from MoSPI, RBI, FBIL, and AMFI are being wired into this page alongside the evergreen Economy guides.</p>
    </article>"""
    write_page("economy/index.html", blog_page_shell("Economy & Industry Indicators | Fund Your Freedom", "Indian inflation, GDP, RBI rates, currency, and AMFI mutual fund industry indicators with plain-English guides.", "https://markets.fundyourfreedom.in/economy/", econ_en, False, "/economy/", "/hi/economy/", "economy"))

    econ_hi = """<article class="duck-prose" lang="hi">
      <span class="duck-kicker">भारतीय अर्थव्यवस्था और म्यूचुअल फंड उद्योग</span>
      <h1>अर्थव्यवस्था और उद्योग संकेतक</h1>
      <p><em>महँगाई, आर्थिक वृद्धि, आरबीआई नीतिगत दरें, रुपया, प्रतिफल वक्र और AMFI म्यूचुअल फंड उद्योग के आँकड़े — आधिकारिक प्राथमिक स्रोतों और सरल संदर्भ के साथ।</em></p>
      <div class="econ-grid">
        <div class="econ-tile"><span class="kicker">महँगाई</span><h3>CPI, कोर और WPI</h3><p>मासिक खुदरा और थोक मूल्य प्रवृत्तियाँ (MoSPI / DPIIT) और आधार वर्ष का संदर्भ।</p><a href="/hi/guides/">मार्गदर्शिकाएँ देखें →</a></div>
        <div class="econ-tile"><span class="kicker">वृद्धि और गतिविधि</span><h3>GDP, IIP और GST</h3><p>तिमाही GDP/GVA, मासिक औद्योगिक उत्पादन और GST संग्रह का वास्तविक बनाम अंकित संदर्भ।</p><a href="/hi/guides/">मार्गदर्शिकाएँ देखें →</a></div>
        <div class="econ-tile"><span class="kicker">दरें और बॉन्ड</span><h3>रेपो दर, तरलता और प्रतिफल वक्र</h3><p>आरबीआई नीति निर्णय, वास्तविक रेपो दर और सरकारी बॉन्ड प्रतिफल वक्र।</p><a href="/hi/guides/">मार्गदर्शिकाएँ देखें →</a></div>
        <div class="econ-tile"><span class="kicker">म्यूचुअल फंड उद्योग</span><h3>SIP, AUM और श्रेणी प्रवाह</h3><p>मासिक AMFI SIP योगदान, श्रेणी-वार प्रवाह, फोलियो और डीमैट सहभागिता।</p><a href="/hi/guides/">मार्गदर्शिकाएँ देखें →</a></div>
      </div>
    </article>"""
    write_page("hi/economy/index.html", blog_page_shell("अर्थव्यवस्था और उद्योग संकेतक | फंड योर फ़्रीडम", "भारतीय महँगाई, जीडीपी, आरबीआई दरें और म्यूचुअल फंड उद्योग के प्रमुख संकेतक।", "https://markets.fundyourfreedom.in/hi/economy/", econ_hi, True, "/economy/", "/hi/economy/", "economy"))

    # Methodology pages (Duck.ai prose + Economy sources)
    meth_en = """<article class="duck-prose">
      <span class="duck-kicker">Methodology &amp; Audit Trail</span>
      <h1>Methodology, Data Sources &amp; Guardrails</h1>
      <div class="duck-meta"><span>Reviewed 2026-12-10</span></div>
      <p>Every figure on <code>markets.fundyourfreedom.in</code> is computed deterministically in Python from official snapshots and historical archives rather than typed by hand.</p>
      <hr>
      <h2>Markets Terminal Formulas &amp; Windows</h2>
      <ul>
        <li><strong>Sigma Normalcy Band:</strong> Compares today's daily percentage return against the 1-year (252-session) sample standard deviation of daily returns.</li>
        <li><strong>2-Axis Market Temperament:</strong> Pairs 30-session net percentage direction with 30-session average intraday range relative to the 252-session average.</li>
        <li><strong>Valuation Context (Post-March 2021):</strong> Evaluates P/E, P/B, and Dividend Yield from April 2021 onward to avoid blending standalone and consolidated earnings baselines.</li>
      </ul>
      <hr>
      <h2>Economy &amp; Industry Data Standards</h2>
      <ul>
        <li><strong>Primary Sources First:</strong> Official releases from MoSPI, RBI, Office of the Economic Adviser (DPIIT), Ministry of Finance / PIB, FBIL, AMFI, SEBI, NSDL, and CDSL.</li>
        <li><strong>2026 Series Resets:</strong> India reset key macro series in 2026 (CPI base 2024; GDP, IIP, and WPI base 2022–23). Historical comparisons note series breaks explicitly.</li>
        <li><strong>Fail-Soft Policy:</strong> If an upstream release is delayed or unavailable, the site retains the last verified value with its exact date stamp rather than showing partial data.</li>
      </ul>
      <hr>
      <h2>Non-Advisory Boundary</h2>
      <p>All tools, indicators, and guides are strictly educational and descriptive. Nothing on this site is personalised investment, tax, or legal advice, nor a recommendation to buy, sell, or hold any security or scheme.</p>
    </article>"""
    write_page("methodology/index.html", blog_page_shell("Methodology | Markets & Economy · Fund Your Freedom", "Data sources, formulas, 2026 series-break policy, and non-advisory boundaries.", "https://markets.fundyourfreedom.in/methodology/", meth_en, False, "/methodology/", "/hi/methodology/", "methodology"))

    meth_hi = """<article class="duck-prose" lang="hi">
      <span class="duck-kicker">कार्यप्रणाली और विवरण</span>
      <h1>कार्यप्रणाली, आँकड़ा स्रोत और सीमाएँ</h1>
      <div class="duck-meta"><span>समीक्षा 2026-12-10</span></div>
      <p><code>markets.fundyourfreedom.in</code> पर प्रदर्शित प्रत्येक आँकड़ा आधिकारिक अभिलेखों और ऐतिहासिक आँकड़ों से निश्चित नियमों के अनुसार तैयार किया जाता है।</p>
      <hr>
      <h2>आधिकारिक स्रोत और 2026 आधार-वर्ष बदलाव</h2>
      <ul>
        <li><strong>प्राथमिक स्रोत:</strong> MoSPI, RBI, DPIIT, वित्त मंत्रालय / PIB, FBIL, AMFI, SEBI, NSDL और CDSL के आधिकारिक प्रकाशन।</li>
        <li><strong>2026 श्रृंखला परिवर्तन:</strong> CPI (आधार 2024) तथा GDP, IIP और WPI (आधार 2022–23) के नए आधार वर्षों का स्पष्ट उल्लेख किया जाता है।</li>
      </ul>
      <hr>
      <p>यह सामग्री केवल सामान्य शैक्षिक उद्देश्य के लिए है; यह व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।</p>
    </article>"""
    write_page("hi/methodology/index.html", blog_page_shell("कार्यप्रणाली | बाज़ार और अर्थव्यवस्था", "बाज़ार और अर्थव्यवस्था टर्मिनल की गणना विधि, स्रोत और सीमाएँ।", "https://markets.fundyourfreedom.in/hi/methodology/", meth_hi, True, "/methodology/", "/hi/methodology/", "methodology"))

    # Unified Glossary (EN + HI) + JSON exports
    g_items_en, g_items_hi, glossary_export = [], [], []
    for anchor, term_en, term_hi, def_en, g_slug in GLOSSARY_TERMS:
        guide_link_en = f'/guides/{g_slug}/' if g_slug in parsed_en else '/guides/'
        guide_link_hi = f'/hi/guides/{g_slug}/' if g_slug in parsed_hi else '/hi/guides/'
        g_items_en.append(f'<div class="gd-hub-card" id="{anchor}"><h3>{html.escape(term_en)}</h3><p>{html.escape(def_en)}</p><a href="{guide_link_en}" class="fyf-cta-link">Related guide →</a></div>')
        g_items_hi.append(f'<div class="gd-hub-card" id="{anchor}"><h3>{html.escape(term_hi)} <span style="font-size:13px;color:var(--fyf-muted);font-weight:500">({html.escape(term_en)})</span></h3><p>{html.escape(def_en)}</p><a href="{guide_link_hi}" class="fyf-cta-link">संबंधित मार्गदर्शिका →</a></div>')
        glossary_export.append({"id": anchor, "term_en": term_en, "term_hi": term_hi, "definition_en": def_en, "guide_slug": g_slug, "url_en": f"https://markets.fundyourfreedom.in/glossary/#{anchor}"})

    write_page("glossary/index.html", blog_page_shell("Glossary | Markets & Economy · Fund Your Freedom", "Plain definitions of market, economic, and mutual fund terms used across the guides.", "https://markets.fundyourfreedom.in/glossary/", f'<div class="fyf-wrap" style="padding-top:36px;padding-bottom:44px"><section class="blog-hero" style="padding-top:12px;padding-bottom:20px"><span class="blog-kicker">{len(GLOSSARY_TERMS)} Terms</span><h1>Glossary</h1><p>Plain definitions of market, economic, and mutual fund industry terms used across the guides.</p></section><div class="gd-hub-grid">{"".join(g_items_en)}</div></div>', False, "/glossary/", "/hi/glossary/", "glossary"))
    write_page("hi/glossary/index.html", blog_page_shell("शब्दकोश | बाज़ार और अर्थव्यवस्था", "बाज़ार और अर्थव्यवस्था मार्गदर्शिकाओं में प्रयुक्त प्रमुख पदों के सरल अर्थ।", "https://markets.fundyourfreedom.in/hi/glossary/", f'<div class="fyf-wrap" style="padding-top:36px;padding-bottom:44px"><section class="blog-hero" style="padding-top:12px;padding-bottom:20px"><span class="blog-kicker">{len(GLOSSARY_TERMS)} पद</span><h1>शब्दकोश</h1><p>मार्गदर्शिकाओं में प्रयुक्त प्रमुख बाज़ार, आर्थिक और सांख्यिकीय पदों के सरल अर्थ।</p></section><div class="gd-hub-grid">{"".join(g_items_hi)}</div></div>', True, "/glossary/", "/hi/glossary/", "glossary"))

    # Export public/glossary.json and public/guide-graph.json for cross-site syndication
    (PUBLIC_DIR / "glossary.json").write_text(json.dumps({"count": len(glossary_export), "terms": glossary_export}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    graph_export = {
        sl: {
            "title": g["title"],
            "domain": g["domain"],
            "track": g["track"],
            "level": g["level"],
            "prerequisites": g["prerequisites"],
            "also_covers": g["also_covers"],
            "leads_to": reverse_map.get(sl, []),
            "url_en": f"https://markets.fundyourfreedom.in/guides/{sl}/",
        }
        for sl, g in parsed_en.items()
    }
    (PUBLIC_DIR / "guide-graph.json").write_text(json.dumps({"count": len(graph_export), "guides": graph_export}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"Compiled {len(cards_en)} EN guides, {len(cards_hi)} HI guides, Economy pages, Methodology, {len(GLOSSARY_TERMS)} glossary terms, and JSON exports.")


if __name__ == "__main__":
    main()
