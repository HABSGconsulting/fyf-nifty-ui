---
title: "How to Read an AMFI Monthly Release"
slug: "how-to-read-amfi-monthly-release"
description: "How to navigate the monthly AMFI data tables, decode gross versus net flows, track SIP trends, and map raw release tables to tracking tiles."
canonical: "https://markets.fundyourfreedom.in/guides/how-to-read-amfi-monthly-release/"
domain: "data"
track: "Calendar, Sources and Reading Reports"
level: "applied"
prerequisites: []
also_covers: ["AMFI Monthly Industry Summary Tables", "Reading Category Net Flows & SIP Data", "Mapping AMFI PDFs to Dashboard Tiles"]
terminal_section: "Library, SIP and AUM"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# How to Read an AMFI Monthly Release

*By the end of this guide, you will know how to navigate an AMFI monthly bulletin, separate long-term retail flows from corporate cash, and spot what headline numbers leave out.*

Dev glances at his phone over morning chai. "Industry inflows hit a fresh high last month," he says. His colleague Meera tilts her screen. "Does that mean households bought shares, or did companies park treasury cash for a weekend?"

A single headline number often mashes long-term household savings together with fleeting corporate treasury balances. The monthly release untangles them, but only if you read past the first page.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Gross Inflow vs Redemption vs Net Inflow">
  <title>Gross Inflow vs Redemption vs Net Inflow</title>
  <desc>Comparing gross receipts against redemptions reveals why headline sales figures overstate true net asset expansion (illustration only).</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="how-to-read-amfi-monthly-release-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="how-to-read-amfi-monthly-release-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="how-to-read-amfi-monthly-release-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="how-to-read-amfi-monthly-release-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="how-to-read-amfi-monthly-release-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="how-to-read-amfi-monthly-release-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#how-to-read-amfi-monthly-release-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#how-to-read-amfi-monthly-release-en__blurShadow)"/>
  </g>

  <g id="how-to-read-amfi-monthly-release-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Gross Inflow vs Redemption vs Net Inflow</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="540" y="370" width="220" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="650" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">60</text><text x="650" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Metric A</text></g><g><rect x="1160" y="510" width="220" height="280" rx="18" fill="#C2410C" class="svga-candle" style="animation-delay:0.90s;"/><text x="1270" y="490" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#C2410C" class="svga-late" style="animation-delay:1.15s;">40</text><text x="1270" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Metric B</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Comparing gross receipts against redemptions reveals why headline sales figures overstate true net asset expansion (illustration only).</figcaption>
</figure>

## How the Number Is Made

**The Association of Mutual Funds in India (AMFI) compiles and publishes monthly industry data, typically within the first ten days of each month.** Every asset management company submits its operational numbers at month-end. These aggregate figures cover total sales, repurchases, net flows, and month-end assets across all open-ended and closed-ended schemes. The data is largely final upon release, though AMFI occasionally reconciles minor operational adjustments in subsequent monthly bulletins.

---

## The Three Essential Columns

**Every AMFI summary table is built around three core moving parts: inflows, outflows, and net movement.** Looking at just one gives an incomplete picture of investor behaviour.

- **Gross Inflows (Sales):** Total new money entering schemes during the month, including fresh purchases, switches in, and systematic investments.
- **Gross Outflows (Redemptions):** Total money leaving schemes through sales, repurchases, and switches out.
- **Net Inflow:** Gross inflows minus gross outflows. This is the actual new money that stays invested.

Consider an illustrative month for an equity category (*illustration only*):

| Measure | Amount (₹ crore) |
| --- | --- |
| Gross Inflows | 45,000 |
| Gross Outflows (Redemptions) | 35,000 |
| **Net Inflow** | **10,000** |

If you only hear the headline "₹45,000 crore invested", you miss the ₹35,000 crore that walked out the door. The true net expansion was ₹10,000 crore. Watching both sides reveals whether a surging category reflects genuine net interest or heavy churning where money simply swaps schemes.

---

## Separating the Buckets: Liquid vs Core Equity

**The headline "industry net inflow" is routinely skewed by liquid and overnight funds.** Businesses and institutional treasuries use debt and liquid funds to manage short-term working capital. At quarter-ends, companies withdraw vast sums to meet advance tax obligations, creating massive negative flows. The following month, those exact funds return as massive positive inflows.

To see genuine household sentiment, ignore the total industry number and look at open-ended equity-oriented and hybrid schemes. If liquid funds show a net inflow of ₹80,000 crore and equity shows ₹12,000 crore, total industry flows read as an impressive ₹92,000 crore (*illustration only*). Yet almost 90% of that total is corporate working capital that may leave in weeks. Filtering out institutional parking buckets lets you read the real pace of retail participation.

---

## The SIP Metric: Inflow vs Retention

**AMFI highlights two primary monthly systematic investment plan (SIP) metrics: total SIP contribution and active SIP accounts (folios).** 

Total SIP contribution records the gross rupees collected through automated standing instructions during the month. However, it does not reveal how many investors stopped existing mandates or redeemed accumulated units. A rising monthly contribution alongside flat or falling active folios suggests older participants are exiting even as new money begins.

*For the curious:* Folio counts track registered accounts, not individual people. One investor might own three SIP folios across different funds, meaning a rise of three folios does not necessarily mean three fresh families entered the market.

---

## What the AMFI Release Cannot Tell You

- **AUM growth conflates markets with fresh savings.** Assets Under Management (AUM) can climb simply because underlying stock prices appreciated, even during a month of net client withdrawals.
- **Calendar quarter distortion.** Month-end balance sheet management by institutional treasuries regularly causes wild swings in debt fund numbers that have nothing to do with retail sentiment.
- **Folio counts double-count investors.** One individual holding four separate schemes appears as four distinct folios in the release, meaning folio growth overstates the number of new unique investors.
- **Gross SIP numbers hide pauses.** The headline SIP contribution figure represents gross receipts, concealing cancelled mandates or immediate subsequent redemptions.

---

## Back to the Desk

Meera opens the category table on her laptop. "Look at debt funds: ₹60,000 crore came back after the quarter ended. Equity net inflows were ₹12,000 crore." Dev nods. "So the headline 'all-time high' was mostly corporate treasury cash returning to work."

---

## One Question to Keep

*When a headline highlights a record mutual fund number, is it gross receipts, net retail flow, or corporate treasury float?*

**Honest reflection:** AMFI monthly releases capture past industry transactions across fund categories, but they cannot indicate future market direction or the ongoing suitability of any investment.

**See it on the terminal:** [Library, SIP and AUM](/economy/)

---

## Check Yourself

**1. Why can an asset class's AUM increase during a month when net flows were negative?**

- **A.** AMFI automatically inflates reporting numbers by a regulatory safety margin.
- **B.** Existing assets in the portfolio gained market value faster than money was redeemed.
- **C.** Fund houses are required to count uncollected pledges toward monthly AUM totals.
- **D.** Negative net flows only measure corporate accounts, excluding retail folios.

<details><summary>Show answer</summary>

**B. Existing assets in the portfolio gained market value faster than money was redeemed.** — AUM reflects the total current market value of holdings. If underlying security prices rise enough, that capital appreciation can easily outweigh net client withdrawals.

</details>

**2. What primarily causes extreme month-to-month swings in AMFI liquid fund numbers around quarter-ends?**

- **A.** Retail investors moving money into equity SIPs to capture festival discounts.
- **B.** New regulatory taxes that force mutual funds to close non-performing schemes.
- **C.** Corporate treasuries withdrawing cash for advance tax payments and re-depositing it later.
- **D.** Foreign portfolio investors converting overseas currency balances into rupee debt.

<details><summary>Show answer</summary>

**C. Corporate treasuries withdrawing cash for advance tax payments and re-depositing it later.** — Institutional treasuries frequently withdraw billions from liquid schemes to satisfy statutory obligations like quarterly advance tax, redepositing cash once payments settle.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Gross Inflows](/glossary/#gross-inflows) · [Net Inflow](/glossary/#net-inflow) · [Assets Under Management (AUM)](/glossary/#assets-under-management) · [Folio](/glossary/#folio) · [Liquid Fund](/glossary/#liquid-fund) · [Systematic Investment Plan (SIP)](/glossary/#systematic-investment-plan)
