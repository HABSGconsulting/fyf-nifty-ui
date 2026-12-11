---
title: "Who Is in the Market: Retail, Institutions, FPIs and DIIs"
slug: "market-participants"
description: "Who trades on Indian stock exchanges, how retail, FPIs, and DIIs differ in capital, mandate, and horizon, and how their trading shows up in exchange data."
canonical: "https://markets.fundyourfreedom.in/guides/market-participants/"
domain: "concepts"
track: "Market Structure and Valuation"
level: "foundation"
prerequisites: []
also_covers: ["FPI, DII and Retail Investors", "Institutional vs Individual Flows", "Who Trades on Indian Exchanges"]
terminal_section: "Guides Hub"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# Who Is in the Market: Retail, Institutions, FPIs and DIIs

*By the end of this guide, you will know the main groups trading on Indian exchanges, what motivates each, and how to read their footprint in data without drawing false conclusions.*

At an afternoon tea break, Tarun checks his phone. "Foreign investors dumped ₹2,000 crore of shares today," he says. "The market is going down." His sister Meera sips her chai. "If they dumped ₹2,000 crore, who bought ₹2,000 crore from them?"

Every recorded trade has a buyer and a seller. A headline about one group selling tells you who traded, but not why they traded or who took the other side.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Comparison of Market Participant Categories">
  <title>Comparison of Market Participant Categories</title>
  <desc>How the primary market participant categories compare across capital base, typical holding horizon, and operational constraints.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="market-participants-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="market-participants-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="market-participants-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="market-participants-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="market-participants-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="market-participants-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#market-participants-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#market-participants-en__blurShadow)"/>
  </g>

  <g id="market-participants-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Comparison of Market Participant Categories</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.45s;"><rect x="210" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><rect x="210" y="290" width="710" height="82" rx="24" fill="#0F766E" fill-opacity="0.14"/><text x="565" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#0F766E"></text><circle cx="258" cy="432" r="7" fill="#0F766E"/><text x="282" y="440" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Retail: Personal household savings</text><circle cx="258" cy="518" r="7" fill="#0F766E"/><text x="282" y="526" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">DII (Mutual Funds, Insurers): Pooled domesti</text><circle cx="258" cy="604" r="7" fill="#0F766E"/><text x="282" y="612" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">FPI (Global Funds): Foreign endowments, pens</text><circle cx="258" cy="690" r="7" fill="#0F766E"/><text x="282" y="698" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Proprietary &amp; HFT: Brokerage firm balance sh</text></g>
    <g class="svga-btn" style="animation-delay:0.80s;"><rect x="1000" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><rect x="1000" y="290" width="710" height="82" rx="24" fill="#C2410C" fill-opacity="0.14"/><text x="1355" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#C2410C"></text><circle cx="1048" cy="432" r="7" fill="#C2410C"/><text x="1072" y="440" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Retail: Varies widely (intraday to multi-yea</text><circle cx="1048" cy="518" r="7" fill="#C2410C"/><text x="1072" y="526" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">DII (Mutual Funds, Insurers): Multi-year inv</text><circle cx="1048" cy="604" r="7" fill="#C2410C"/><text x="1072" y="612" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">FPI (Global Funds): Medium to long-term</text><circle cx="1048" cy="690" r="7" fill="#C2410C"/><text x="1072" y="698" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Proprietary &amp; HFT: Intraday to ultra-short-t</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How the primary market participant categories compare across capital base, typical holding horizon, and operational constraints.</figcaption>
</figure>

## The Four Main Camps

**Every order that matches on an Indian stock exchange belongs to one of four broad participant groups.** Each group operates with different rules, pocket sizes, and time horizons.

- **Retail investors:** Individuals trading their own personal savings. Some trade actively within a single day, while others invest for years through systematic monthly plans.
- **Domestic Institutional Investors (DIIs):** Homegrown institutions pooling money from Indian citizens. These include domestic mutual funds, life insurance companies, pension funds, and banks.
- **Foreign Portfolio Investors (FPIs):** Entities based outside India deploying capital into Indian markets. These include global sovereign wealth funds, foreign pension schemes, mutual funds, and overseas hedge funds.
- **Proprietary desks and high-frequency traders:** Domestic brokerage houses and algorithmic trading firms trading with their own firm capital, often capturing tiny price gaps across fractions of a second.

---

## Different Money, Different Mandates

**A participant does not simply buy because they are bullish or sell because they are scared; they trade to satisfy a specific mandate.** A retail saver decides freely when to move cash. An institution operates under rigid legal rules.

Consider an Indian equity mutual fund classified as a DII. When thousands of households send in their monthly savings on the fifth of the month, the fund manager cannot simply sit on 40% idle cash if the fund's regulatory charter requires staying at least 65% invested in equities. They must buy shares, even if valuations look rich.

Similarly, an overseas fund manager running an emerging-markets portfolio might face sudden redemption requests from pension clients in Europe. To return that cash, the manager must sell Indian equities regardless of how promising the underlying Indian companies look. What looks like a negative verdict on India is often just liquidity management across continents.

---

## Reading the Footprint: Gross vs Net Flows

**Stock exchanges and depositories tally participant trading every session, but headlines usually show only the net number.** The net figure is simply total purchases minus total sales.

Suppose the exchange reports the following activity for a single session (*illustration only*):

| Participant Group | Gross Buying | Gross Selling | Net Flow |
| --- | --- | --- | --- |
| FPIs | ₹8,000 crore | ₹10,000 crore | −₹2,000 crore |
| DIIs | ₹9,500 crore | ₹7,700 crore | +₹1,800 crore |
| Retail & Others | ₹6,000 crore | ₹5,800 crore | +₹200 crore |

A news anchor will announce: "FPIs pulled out ₹2,000 crore." That phrasing makes it sound as if foreign investors packed up and walked away. In reality, FPIs bought ₹8,000 crore of Indian shares on that exact day. They also sold ₹10,000 crore. Total gross activity was ₹18,000 crore. The net flow of −₹2,000 crore was just the small residual tilt.

---

## A Buyer for Every Rupee Sold

**Shares cannot be sold into thin air; every sell order requires an exact matching buy order.** When FPIs register a net sale of ₹2,000 crore, other participants in the domestic market—such as DIIs, retail traders, and proprietary desks—collectively registered a net purchase of exactly ₹2,000 crore. The market cleared.

---

## Where Daily Participant Data Misleads

- **Net flows do not set market direction on their own.** A group can sell net ₹2,000 crore on a day the index finishes higher, because aggressive domestic buyers may have bid prices up to complete their own trades.
- **No single camp is a single brain.** When data shows "FPIs bought net ₹1,000 crore," some foreign funds were aggressive buyers while others were heavy sellers. Lumping hundreds of separate global institutions into one label conceals their internal disagreements.
- **Derivatives can offset cash moves.** An institution that sells ₹500 crore in the cash market may simultaneously purchase index futures in the derivatives market. Looking only at cash shares misses the overall balance sheet position.
- **DII buying is often retail money in disguise.** When domestic mutual funds buy consistently, that capital frequently comes from millions of household systematic investment plans. Calling it "institutional support" obscures the individual domestic savers funding it.

---

## Back to the Chai Stall

Tarun looks down at the table. "So when FPIs sold ₹10,000 crore, they also bought ₹8,000 crore on the same day." Meera nods. "And DIIs and retail picked up the remaining ₹2,000 crore. It's a trade settlement, not an evacuation."

---

## One Question to Keep

*When a headline highlights a net institutional flow, what was the gross trading volume behind it, and who took the other side?*

**Honest reflection:** Participant flow numbers show who settled trades on a past session, but they cannot tell you what any participant will do tomorrow.

---

## Check Yourself

**1. If the headline reports that Foreign Portfolio Investors (FPIs) recorded a net flow of −₹1,500 crore on a given day, what does this tell you?**

- **A.** FPIs placed only sell orders and refrained from buying any shares during the session.
- **B.** The total value of shares FPIs sold exceeded the total value of shares they bought by ₹1,500 crore.
- **C.** The broad market index must have declined during that specific trading session.
- **D.** Domestic Institutional Investors lost ₹1,500 crore of capital on that day.

<details><summary>Show answer</summary>

**B. The total value of shares FPIs sold exceeded the total value of shares they bought by ₹1,500 crore.** — Net flow is calculated as gross purchases minus gross sales. A negative net figure means total sales exceeded total purchases by that amount; it does not mean no purchases took place.

</details>

**2. Why might a Domestic Institutional Investor (DII) like an equity mutual fund continue buying shares even when market valuations appear high?**

- **A.** Fund managers are legally prohibited from monitoring stock valuations.
- **B.** DIIs are guaranteed zero downside risk by market regulators.
- **C.** Regulatory charters often require equity funds to keep a high minimum percentage of their assets invested in stocks.
- **D.** Foreign institutions instruct domestic mutual funds on which trades to execute.

<details><summary>Show answer</summary>

**C. Regulatory charters often require equity funds to keep a high minimum percentage of their assets invested in stocks.** — Institutional fund managers work under strict mandates. Many equity mutual funds are required by regulation or fund guidelines to keep most of their portfolio invested in equities as new monthly inflows arrive.

</details>

**3. What happens on an exchange whenever one group of participants registers a collective net sale of ₹3,000 crore in the cash market?**

- **A.** The exchange warehouse buys the unsold ₹3,000 crore of shares directly.
- **B.** The remaining market participants collectively bought a net ₹3,000 crore of shares.
- **C.** The market capitalization of the entire exchange immediately shrinks by ₹3,000 crore.
- **D.** The central bank absorbs the excess shares into its foreign exchange reserves.

<details><summary>Show answer</summary>

**B. The remaining market participants collectively bought a net ₹3,000 crore of shares.** — Every trade on a stock exchange is a two-sided transaction. If one segment sells net ₹3,000 crore, other participants—such as retail investors, other institutions, or proprietary desks—must have bought that exact net amount.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [Investors, Hedgers, Speculators, and Arbitrageurs: Why Futures Stay Close to Spot](/guides/futures-hedgers-speculators-arbitrageurs/) · [How to Read FII, DII, and SIP Flows Without Guessing the Cause](/guides/reading-fii-dii-sip-flows/)
- **Glossary Terms:** [Retail Investor](/glossary/#retail-investor) · [Foreign Portfolio Investor (FPI)](/glossary/#foreign-portfolio-investor) · [Domestic Institutional Investor (DII)](/glossary/#domestic-institutional-investor) · [Gross Flow](/glossary/#gross-flow) · [Net Flow](/glossary/#net-flow) · [Mandate](/glossary/#mandate)
