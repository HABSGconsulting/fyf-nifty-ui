---
title: "Who Is in the Market: Retail, Institutions, FPIs and DIIs"
slug: "market-participants"
description: "Who trades on Indian stock exchanges, how retail, FPIs, and DIIs differ in capital, mandate, and horizon, and how their trading shows up in exchange data."
lang: "en"
track: "Market Structure and Valuation"
domain: "concepts"
level: "foundation"
last_reviewed: "2026-12-10"
also_covers: ["FPI, DII and Retail Investors", "Institutional vs Individual Flows", "Who Trades on Indian Exchanges"]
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

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/market-participants.en.svg" alt="Comparison of gross buying, gross selling, and net flow for FPIs, DIIs, and Retail investors in a single market session." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Gross buying, gross selling, and net flow across participants</figcaption>
</figure>

- **Net flows do not set market direction on their own.** A group can sell net ₹2,000 crore on a day the index finishes higher, because aggressive domestic buyers may have bid prices up to complete their own trades.
- **No single camp is a single brain.** When data shows "FPIs bought net ₹1,000 crore," some foreign funds were aggressive buyers while others were heavy sellers. Lumping hundreds of separate global institutions into one label conceals their internal disagreements.
- **Derivatives can offset cash moves.** An institution that sells ₹500 crore in the cash market may simultaneously purchase index futures in the derivatives market. Looking only at cash shares misses the overall balance sheet position.
- **DII buying is often retail money in disguise.** When domestic mutual funds buy consistently, that capital frequently comes from millions of household systematic investment plans. Calling it "institutional support" obscures the individual domestic savers funding it.

Tarun looks down at the table. "So when FPIs sold ₹10,000 crore, they also bought ₹8,000 crore on the same day." Meera nods. "And DIIs and retail picked up the remaining ₹2,000 crore. It's a trade settlement, not an evacuation."

When a headline highlights a net institutional flow, what was the gross trading volume behind it, and who took the other side?

Participant flow numbers show who settled trades on a past session, but they cannot tell you what any participant will do tomorrow.
