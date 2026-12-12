---
title: "Who Is in the Market: Retail, Institutions, FPIs and DIIs"
slug: "market-participants"
description: "Who trades on Indian stock exchanges, how retail, FPIs, and DIIs differ in capital, mandate, and horizon, and how their trading shows up in exchange data."
lang: "en"
---

# Who Is in the Market: Retail, Institutions, FPIs and DIIs

*By the end of this guide, you will know the main groups trading on Indian exchanges, what motivates each, and how to read their footprint in data without drawing false conclusions.*

At an afternoon tea break, Tarun checks his phone. "Foreign investors dumped ₹2,000 crore of shares today," he says. "The market is going down." His sister Meera sips her chai. "If they dumped ₹2,000 crore, who bought ₹2,000 crore from them?"

Every recorded trade has a buyer and a seller. A headline about one group selling tells you who traded, but not why they traded or who took the other side.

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

- **Net flows do not set market direction on their own.** A group can sell net ₹2,000 crore on a day the index finishes higher, because aggressive domestic buyers may have bid prices up to complete their own trades.
- **No single camp is a single brain.** When data shows "FPIs bought net ₹1,000 crore," some foreign funds were aggressive buyers while others were heavy sellers. Lumping hundreds of separate global institutions into one label conceals their internal disagreements.
- **Derivatives can offset cash moves.** An institution that sells ₹500 crore in the cash market may simultaneously purchase index futures in the derivatives market. Looking only at cash shares misses the overall balance sheet position.
- **DII buying is often retail money in disguise.** When domestic mutual funds buy consistently, that capital frequently comes from millions of household systematic investment plans. Calling it "institutional support" obscures the individual domestic savers funding it.

Tarun looks down at the table. "So when FPIs sold ₹10,000 crore, they also bought ₹8,000 crore on the same day." Meera nods. "And DIIs and retail picked up the remaining ₹2,000 crore. It's a trade settlement, not an evacuation."

When a headline highlights a net institutional flow, what was the gross trading volume behind it, and who took the other side?

Participant flow numbers show who settled trades on a past session, but they cannot tell you what any participant will do tomorrow.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" style="width:100%;height:auto;display:block;border-radius:14px;">
<rect x="16" y="16" width="928" height="508" rx="18" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="1.5"/>
  <text x="480.0" y="58.0" fill="#1E293B" font-size="24" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="title"><tspan x="480.0" dy="0.0">Comparison of Market Participant Categories</tspan></text>
  
<rect x="52.0" y="102.0" width="416.0" height="394.0" rx="14" fill="#FBF8F3" stroke="#0F766E" stroke-width="2"/>
  <rect x="52.0" y="102.0" width="416.0" height="52" rx="14" fill="#0F766E" fill-opacity="0.13"/>
  <text x="260.0" y="130.0" fill="#0F766E" font-size="17" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="260.0" dy="0.0">Capital Source</tspan></text>
  <circle cx="76.0" cy="179.0" r="4" fill="#0F766E"/>
  <text x="90.0" y="184.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="90.0" dy="0.0">Retail: Personal household savings</tspan></text>
  <circle cx="76.0" cy="217.0" r="4" fill="#0F766E"/>
  <text x="90.0" y="222.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="90.0" dy="0.0">DII (Mutual Funds, Insurers): Pooled</tspan><tspan x="90.0" dy="18.9">domestic savings &amp; pensions</tspan></text>
  <circle cx="76.0" cy="275.0" r="4" fill="#0F766E"/>
  <text x="90.0" y="280.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="90.0" dy="0.0">FPI (Global Funds): Foreign endowments,</tspan><tspan x="90.0" dy="18.9">pensions, funds</tspan></text>
  <circle cx="76.0" cy="333.0" r="4" fill="#0F766E"/>
  <text x="90.0" y="338.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="90.0" dy="0.0">Proprietary &amp; HFT: Brokerage firm balance</tspan><tspan x="90.0" dy="18.9">sheets</tspan></text>
  <rect x="492.0" y="102.0" width="416.0" height="394.0" rx="14" fill="#FBF8F3" stroke="#C2410C" stroke-width="2"/>
  <rect x="492.0" y="102.0" width="416.0" height="52" rx="14" fill="#C2410C" fill-opacity="0.13"/>
  <text x="700.0" y="130.0" fill="#C2410C" font-size="17" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="700.0" dy="0.0">Typical Horizon</tspan></text>
  <circle cx="516.0" cy="179.0" r="4" fill="#C2410C"/>
  <text x="530.0" y="184.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="530.0" dy="0.0">Retail: Varies widely (intraday to</tspan><tspan x="530.0" dy="18.9">multi-year)</tspan></text>
  <circle cx="516.0" cy="237.0" r="4" fill="#C2410C"/>
  <text x="530.0" y="242.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="530.0" dy="0.0">DII (Mutual Funds, Insurers): Multi-year</tspan><tspan x="530.0" dy="18.9">investment cycles</tspan></text>
  <circle cx="516.0" cy="295.0" r="4" fill="#C2410C"/>
  <text x="530.0" y="300.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="530.0" dy="0.0">FPI (Global Funds): Medium to long-term</tspan></text>
  <circle cx="516.0" cy="333.0" r="4" fill="#C2410C"/>
  <text x="530.0" y="338.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="530.0" dy="0.0">Proprietary &amp; HFT: Intraday to</tspan><tspan x="530.0" dy="18.9">ultra-short-term</tspan></text>
</svg>

*How the primary market participant categories compare across capital base, typical holding horizon, and operational constraints.*

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/market-participants.en.svg" alt="Comparison of gross buying, gross selling, and net flow for FPIs, DIIs, and Retail investors in a single market session." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Gross buying, gross selling, and net flow across participants</figcaption>
</figure>
