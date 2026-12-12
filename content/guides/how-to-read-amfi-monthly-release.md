---
title: "How to Read an AMFI Monthly Release"
slug: "how-to-read-amfi-monthly-release"
description: "How to navigate the monthly AMFI data tables, decode gross versus net flows, track SIP trends, and map raw release tables to tracking tiles."
lang: "en"
---

# How to Read an AMFI Monthly Release

*By the end of this guide, you will know how to navigate an AMFI monthly bulletin, separate long-term retail flows from corporate cash, and spot what headline numbers leave out.*

Dev glances at his phone over morning chai. "Industry inflows hit a fresh high last month," he says. His colleague Meera tilts her screen. "Does that mean households bought shares, or did companies park treasury cash for a weekend?"

A single headline number often mashes long-term household savings together with fleeting corporate treasury balances. The monthly release untangles them, but only if you read past the first page.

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

- **AUM growth conflates markets with fresh savings.** Assets Under Management (AUM) can climb simply because underlying stock prices appreciated, even during a month of net client withdrawals.
- **Calendar quarter distortion.** Month-end balance sheet management by institutional treasuries regularly causes wild swings in debt fund numbers that have nothing to do with retail sentiment.
- **Folio counts double-count investors.** One individual holding four separate schemes appears as four distinct folios in the release, meaning folio growth overstates the number of new unique investors.
- **Gross SIP numbers hide pauses.** The headline SIP contribution figure represents gross receipts, concealing cancelled mandates or immediate subsequent redemptions.

Meera opens the category table on her laptop. "Look at debt funds: ₹60,000 crore came back after the quarter ended. Equity net inflows were ₹12,000 crore." Dev nods. "So the headline 'all-time high' was mostly corporate treasury cash returning to work."

When a headline highlights a record mutual fund number, is it gross receipts, net retail flow, or corporate treasury float?

AMFI monthly releases capture past industry transactions across fund categories, but they cannot indicate future market direction or the ongoing suitability of any investment.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" style="width:100%;height:auto;display:block;border-radius:14px;">
<rect x="16" y="16" width="928" height="508" rx="18" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="1.5"/>
  <text x="480.0" y="58.0" fill="#1E293B" font-size="24" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="title"><tspan x="480.0" dy="0.0">Gross Inflow vs Redemption vs Net Inflow</tspan></text>
  
<line x1="52.0" y1="432.0" x2="908.0" y2="432.0" stroke="#D6CBB8" stroke-width="1.5"/>
  <rect x="211.0" y="138.0" width="110.0" height="294.0" rx="10" fill="#0F766E"/>
  <text x="266.0" y="126.0" fill="#0F766E" font-size="18" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="266.0" dy="0.0">60</tspan></text>
  <text x="266.0" y="454.0" fill="#1E293B" font-size="14" font-weight="700" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="266.0" dy="0.0">Metric A</tspan></text>
  <rect x="639.0" y="236.0" width="110.0" height="196.0" rx="10" fill="#C2410C"/>
  <text x="694.0" y="224.0" fill="#C2410C" font-size="18" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="694.0" dy="0.0">40</tspan></text>
  <text x="694.0" y="454.0" fill="#1E293B" font-size="14" font-weight="700" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="694.0" dy="0.0">Metric B</tspan></text>
</svg>

*Comparing gross receipts against redemptions reveals why headline sales figures overstate true net asset expansion (illustration only).*

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/how-to-read-amfi-monthly-release.en.svg" alt="Waterfall chart showing gross inflows of 45,000 crore reduced by 35,000 crore in redemptions to yield 10,000 crore in net inflows." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>How redemptions reduce headline inflows to true net investment</figcaption>
</figure>
