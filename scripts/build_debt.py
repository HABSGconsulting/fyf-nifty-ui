#!/usr/bin/env python3
"""Render the debt fund lab, for private use only, from config/debt_categories.json and data/debt/yields.json.

Writes internal/debt/index.html. It shows indicative yields, which a distributor may not publish (AMFI code 4(g)), so it must
never be written under public/ (tests/test_compliance.py checks this). The yield snapshot is embedded as JSON (#debtData); debt.js does the arithmetic in the browser.
Run after build_guides.py (the shell comes from there). Education only: descriptive wording, no forecasts, no scheme names.
"""
import html, json, os, sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
CAT = os.path.join(ROOT, "config", "debt_categories.json")
YLD = os.path.join(ROOT, "data", "debt", "yields.json")
OUT = os.path.join(ROOT, "internal", "debt", "index.html")
GUIDES = os.path.join(ROOT, "content", "guides")
e = html.escape

LINK_SLUGS = [
    ("duration-in-plain-words", "Duration in plain words"),
    ("bond-prices-and-yields", "Bond prices and yields"),
    ("credit-spreads-explained", "Credit spreads"),
    ("rates-and-debt-funds", "Rates and debt funds"),
    ("yield-curve-explained", "The yield curve"),
    ("sequence-of-returns-risk", "Sequence of returns"),
]


def load():
    return json.load(open(CAT, encoding="utf-8")), json.load(open(YLD, encoding="utf-8"))


def nice_date(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%b %Y')}"


def check(cats, ylds):
    ids = [c["id"] for c in cats["categories"]]
    assert len(ids) == 16 and len(set(ids)) == 16, "need 16 unique categories"
    for k in ylds["categories"]:
        assert k in ids, f"yield for unknown category {k}"
    for s, _ in LINK_SLUGS:
        assert os.path.exists(os.path.join(GUIDES, s + ".md")), f"missing guide {s}"


def target_table(y):
    rows = "".join(
        f"<tr><td>{e(t['kind'])}</td><td>{e(t['maturity'])}</td><td>{t['ytm']:.2f}%</td><td>{t['md']:.2f}</td></tr>"
        for t in y.get("target_maturity", []))
    return ('<div class="tw"><table><thead><tr><th>Index type</th><th>Maturity</th><th>Yield to maturity</th><th>Modified duration</th></tr></thead><tbody>'
            + rows + "</tbody></table></div>")


def main_html(cats, y):
    band = y["band_bp"]
    asof = nice_date(y["as_of"])
    links = "".join(f'<a href="https://guides.fundyourfreedom.in/{s}/">{e(t)}</a>' for s, t in LINK_SLUGS)
    data = json.dumps({"categories": cats["categories"], "yields": {"band_bp": band, "categories": y["categories"]}, "notes": cats["notes"]},
                      ensure_ascii=False).replace("</", "<\\/")
    return f"""
<link rel="stylesheet" href="debt.css">
<div class="dl">
  <h1>Debt funds: sixteen categories, and what moves them</h1>
  <p class="lead">Debt funds are not one thing. SEBI sets sixteen open-ended categories, from one-day money to ten-year government bonds. Move the levers below to see how a change in yields or credit spreads <em>could</em> affect each one, and how long the income might take to make it up.</p>
  <span class="dl-chip">Yields dated {e(asof)} · shown with a ±{band} bp band · indicative</span><span class="dl-edu">Education, not advice</span>

  <h2>Try a move</h2>
  <p class="dl-key">Pick a starting point, then adjust. These are illustrations of arithmetic, not forecasts of where yields may go.</p>
  <div class="dl-pre">
    <button type="button" data-preset="100,0">Yields up 1%</button>
    <button type="button" data-preset="-100,0">Yields down 1%</button>
    <button type="button" data-preset="0,150">Credit spreads widen 1.5%</button>
    <button type="button" data-preset="100,150">Both together</button>
    <button type="button" data-preset="0,0">Reset</button>
  </div>
  <div class="dl-lev">
    <div><label for="lDy">Change in market yields <b id="lDyv"></b></label><input id="lDy" type="range" min="-200" max="200" step="10" value="100"></div>
    <div><label for="lDs">Change in credit spreads <b id="lDsv"></b></label><input id="lDs" type="range" min="-50" max="300" step="10" value="50"></div>
    <div><label for="lMo">Time held after the move <b id="lMov"></b></label><input id="lMo" type="range" min="3" max="36" step="3" value="12"></div>
  </div>

  <div class="dl-head"><span>Category</span><span>Yield</span><span>Duration</span><span>Price effect (bar) and after holding (tick)</span><span>Result</span></div>
  <div id="dlRows"></div>
  <p class="dl-key">Yield is the figure in one large fund house's table dated {e(asof)} (one representative scheme per category, not an industry average), with a ±{band} bp band. Duration is modified duration from the same table; * marks a category where the table has no figure, so the middle of SEBI's range is used. Price effect = −duration × yield change + a convexity term; the spread acts only on the share of the portfolio assumed to carry credit risk (our assumption, listed per category in the data file). Income is earned at the new yield. Real portfolios differ: they hold different bonds, roll down the curve and change over time. Tap a row for SEBI's rule and the risk classes.</p>

  <h2>Why “hold to maturity” is not the whole story</h2>
  <p class="lead">A single bond and a fund behave differently after yields move. Change the numbers and compare.</p>
  <div class="dl-in">
    <div><label for="hN">Years left on the bond <b id="hNv"></b></label><input id="hN" type="range" min="1" max="12" step="1" value="5"></div>
    <div><label for="hDy">Change in its yield <b id="hDyv"></b></label><input id="hDy" type="range" min="-200" max="300" step="10" value="150"></div>
  </div>
  <div class="dl-two">
    <div class="dl-card"><h3>One bond, held until it matures</h3><div id="hChartA"></div><p id="hTextA"></p></div>
    <div class="dl-card"><h3>A fund that keeps its duration</h3><div id="hChartB"></div><p id="hTextB"></p></div>
  </div>
  <p class="dl-key">Axis: years from the move. The bond's price returns to 100 at maturity only if the issuer pays in full and on time. A fund has no maturity date, so its path depends on its duration, its yield and the bonds it holds. Illustration with a 7.5% coupon and rounded numbers.</p>

  <h2>When the risk is the borrower</h2>
  <p class="lead">Credit risk is about one issuer's ability to pay. Two things matter: how much of a portfolio sits with it, and how far the market reprices it.</p>
  <div class="dl-in">
    <div><label for="cShare">Share of the portfolio in one issuer <b id="cSharev"></b></label><input id="cShare" type="range" min="0" max="25" step="1" value="8"></div>
    <div><label for="cLoss">Loss if that issuer defaults <b id="cLossv"></b></label><input id="cLoss" type="range" min="0" max="100" step="5" value="50"></div>
    <div><label for="cDown">Share of the portfolio in paper that is downgraded <b id="cDownv"></b></label><input id="cDown" type="range" min="0" max="50" step="1" value="15"></div>
    <div><label for="cJump">Spread jump on that paper <b id="cJumpv"></b></label><input id="cJump" type="range" min="0" max="500" step="25" value="150"></div>
    <div><label for="cMd">Portfolio duration <b id="cMdv"></b></label><input id="cMd" type="range" min="0.2" max="8" step="0.2" value="2.8"></div>
    <div><label for="cYield">Portfolio yield <b id="cYieldv"></b></label><input id="cYield" type="range" min="5" max="11" step="0.1" value="8.4"></div>
  </div>
  <div class="dl-out" id="cOut"></div>

  <h2>All sixteen, side by side</h2>
  <p class="lead">Each category has a rule on how long its bonds may run. The rule, not the name, tells you where it sits on the road.</p>
  <div class="tw"><table><thead><tr><th>Category</th><th>SEBI rule</th><th>Duration</th><th>Rate risk</th><th>Credit risk</th><th>Risk class</th><th>Riskometer</th><th>Road</th></tr></thead><tbody>
  {''.join(f"<tr><td><b>{e(c['name'])}</b></td><td>{e(c['rule'])}</td><td>{e(c['md_text'])}</td><td>{e(c['irisk'])}</td><td>{e(c['crisk'])}</td><td>{e(c['prc'])}</td><td>{e(c['riskometer'])}</td><td>{e(c['road'])}</td></tr>" for c in cats['categories'])}
  </tbody></table></div>
  <p class="dl-key">Risk class (potential risk class matrix) and riskometer levels are the common ones for the category; a scheme's own documents state its actual class and riskometer. Target maturity funds are passive index funds, not a seventeenth category.</p>

  <h2>Target maturity funds (indicative)</h2>
  {target_table(y)}
  <p class="dl-key">From the same dated table ({e(asof)}). Passive funds that hold bonds to a set date; the yield shown is a snapshot, not a promise of what an investor would earn.</p>

  <h2>Read more</h2>
  <div class="dl-links">{links}</div>

  <div class="dl-disc"><b>Education, not advice.</b> This page illustrates arithmetic and general ideas about debt funds. It is not a forecast, an offer or a view on any scheme, and no figure here is a promise of any return. Yields are indicative and dated; actual portfolios, yields and durations change daily and differ by scheme. Mutual Fund investments are subject to market risks, read all scheme related documents carefully. Akhilesh Gururani, AMFI-registered Mutual Fund Distributor, ARN-76668, EUIN E-136766. Speak to a qualified professional about your own situation.</div>
</div>
<script id="debtData" type="application/json">{data}</script>
<script src="debt.js" defer></script>
"""


def main():
    import build_guides as bg
    cats, y = load()
    check(cats, y)
    page = bg.blog_page_shell(
        "Debt funds: the sixteen SEBI categories and what moves them | Fund Your Freedom",
        "Sixteen SEBI debt fund categories with duration, risk classes and a lever to see how yield and credit spread moves could affect each. Education, not advice.",
        "https://markets.fundyourfreedom.in/", main_html(cats, y), is_hi=False,
        en_url="/", hi_url="/", active_nav="")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    page = page.replace("<head>", '<head>\n  <meta name="robots" content="noindex,nofollow">', 1)
    open(OUT, "w", encoding="utf-8").write(page)
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
