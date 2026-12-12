---
title: "Futures Contracts: Lot, Expiry, Margin and Mark-to-Market"
slug: "futures-basics"
description: "What a futures contract is, how lot sizes, expiry dates, and margins work, and why mark-to-market settles daily profit and loss in cash."
lang: "en"
---

# Futures Contracts: Lot, Expiry, Margin and Mark-to-Market

*By the end of this guide, you will know what a futures contract represents, how margins enable leverage, and how daily mark-to-market settlement works.*

Over morning chai, Dev points to his phone. "I bought Nifty futures for next month, but my broker deducted cash by evening." Tarun looks up from his tea. "If the contract expires next month, why is cash leaving your account today?"

A futures deal agrees on a price for tomorrow, but exchanges settle the difference every single afternoon. Understanding why requires unbundling four simple parts.

## A Promise with a Fixed Date

**A futures contract is a legally binding agreement to buy or sell an underlying asset at a pre-set price on an agreed future date.** The underlying asset can be a stock index, a specific equity share, or a commodity. Unlike buying regular shares in the cash market, you do not take immediate delivery of the asset when the trade happens.

Instead, you lock in a purchase or sale price today. Two market participants take opposite sides: the buyer commits to pay that price, while the seller commits to deliver at that price. When the contract reaches its expiry date, the obligation completes.

---

## The Four Building Blocks

**Every exchange-traded futures contract is standard, built with four strict rules so anyone can trade it effortlessly.**

- **Underlying:** The benchmark asset whose price the contract follows, such as an index or a company's shares.
- **Lot size:** You cannot buy a single unit. The exchange defines a minimum fixed batch, such as 50 units or 500 units, called the lot size.
- **Expiry date:** Every contract has a finite life. In India, equity index and stock futures traditionally expire on a designated Thursday of the contract month.
- **Contract value:** The total financial exposure of the trade, calculated as lot size multiplied by the futures price.

If a stock future trades at ₹2,000 and the lot size is 50 shares, the total contract value is ₹1,00,000 (*illustration only*). That full amount is the exposure running in the market.

---

## Margin and Leverage

**To enter a contract, you do not deposit the entire contract value; you deposit a safety deposit called margin.** The exchange mandates this upfront margin to protect against default. It is usually a fraction of the total contract value, such as 20%.

On a ₹1,00,000 contract value, an initial margin of 20% requires depositing ₹20,000. This creates leverage. With ₹20,000 in your account, you control an asset worth ₹1,00,000. If the underlying price shifts by 2%, the gain or loss is calculated on the entire ₹1,00,000 contract value, not just on your ₹20,000 deposit.

---

## Mark-to-Market in Action

**Exchanges calculate profits and losses at the end of every trading session through mark-to-market (MTM) settlement.** Rather than waiting until expiry day to settle the score, the clearing house resets everyone's balance sheet each evening to the official closing price.

Here is an invented two-day path for an investor holding one contract of 50 units bought at ₹2,000 (*illustration only*):

| Day | Event | Closing price | Day's price move | Daily MTM cash flow | Margin balance |
| --- | --- | --- | --- | --- | --- |
| Start | Buy 1 lot (50 units) | ₹2,000 | — | Deposit ₹20,000 | ₹20,000 |
| Day 1 | Market rises | ₹2,040 | +₹40 per unit | +₹2,000 credited | ₹22,000 |
| Day 2 | Market falls | ₹1,980 | −₹60 per unit | −₹3,000 debited | ₹19,000 |

On Day 1, the closing price rises from ₹2,000 to ₹2,040. The gain is ₹40 per unit across 50 units, yielding a credit of ₹2,000 directly into the trading account. The new margin balance becomes ₹22,000.

On Day 2, the contract closes at ₹1,980. The price moved down by ₹60 compared to the previous day's close. Across 50 units, that equals an MTM debit of ₹3,000. The broker withdraws ₹3,000 from the margin balance, leaving ₹19,000.

Every day starts fresh from yesterday's closing settlement price.

- **Daily cash friction.** Because MTM settles every day, a temporary intraday swing against your position can trigger a margin call, forcing a choice between adding more cash or having the position closed out before any future recovery.
- **Magnified losses.** Leverage amplifies both sides equally. A 5% drop on a ₹1,00,000 contract value wipes out ₹5,000, which is a 25% loss on an initial margin of ₹20,000.
- **Price gaps across expiries.** The price of a futures contract often trades slightly higher or lower than the spot price. This difference, called basis, fluctuates and narrows to zero at expiry.
- **Expiry rollover costs.** A futures contract does not run forever. Holding exposure past expiry requires closing the current contract and opening the next month's contract, incurring transaction costs and potential price differences.

Dev sips his tea. "So my contract runs until expiry, but my profit or loss is settled in cash every afternoon." Tarun nods. "The exchange won't wait until next month to see if you can pay for today's drop."

If this futures position drops by just 3% today, how much of my deposited margin gets wiped out by evening?

Daily mark-to-market settlement guarantees counterparty safety across the entire exchange, but it transforms short-term price volatility into immediate cash losses for the contract holder.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" style="width:100%;height:auto;display:block;border-radius:14px;">
<rect x="16" y="16" width="928" height="508" rx="18" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="1.5"/>
  <text x="480.0" y="58.0" fill="#1E293B" font-size="24" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="title"><tspan x="480.0" dy="0.0">The Daily Mark-to-Market Cycle</tspan></text>
  
<rect x="52.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#0F766E" stroke-width="2"/>
  <circle cx="148.5" cy="182.0" r="18" fill="#0F766E"/>
  <text x="148.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="148.5" dy="0.0">1</tspan></text>
  <text x="148.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="148.5" dy="0.0">Step 1</tspan></text>
  <text x="148.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="148.5" dy="0.0">Buyer deposits initial</tspan><tspan x="148.5" dy="17.6">margin (e.g., ₹20,000) to</tspan><tspan x="148.5" dy="17.6">control one full lot</tspan><tspan x="148.5" dy="17.6">(₹1,00,000 val…</tspan></text>
  <line x1="249.0" y1="299.0" x2="259.0" y2="299.0" stroke="#64748B" stroke-width="2.2" stroke-linecap="round"/><path d="M 259.0,293.0 L 269.0,299.0 L 259.0,305.0 Z" fill="#64748B"/>
  <rect x="273.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#C2410C" stroke-width="2"/>
  <circle cx="369.5" cy="182.0" r="18" fill="#C2410C"/>
  <text x="369.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="369.5" dy="0.0">2</tspan></text>
  <text x="369.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="369.5" dy="0.0">Step 2</tspan></text>
  <text x="369.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="369.5" dy="0.0">Exchange calculates the</tspan><tspan x="369.5" dy="17.6">day&#x27;s official closing</tspan><tspan x="369.5" dy="17.6">settlement price across</tspan><tspan x="369.5" dy="17.6">all contracts.</tspan></text>
  <line x1="470.0" y1="299.0" x2="480.0" y2="299.0" stroke="#64748B" stroke-width="2.2" stroke-linecap="round"/><path d="M 480.0,293.0 L 490.0,299.0 L 480.0,305.0 Z" fill="#64748B"/>
  <rect x="494.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#3730A3" stroke-width="2"/>
  <circle cx="590.5" cy="182.0" r="18" fill="#3730A3"/>
  <text x="590.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="590.5" dy="0.0">3</tspan></text>
  <text x="590.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="590.5" dy="0.0">Step 3</tspan></text>
  <text x="590.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="590.5" dy="0.0">Day&#x27;s gain or loss =</tspan><tspan x="590.5" dy="17.6">(Today&#x27;s close −</tspan><tspan x="590.5" dy="17.6">Yesterday&#x27;s close) × Lot</tspan><tspan x="590.5" dy="17.6">size.</tspan></text>
  <line x1="691.0" y1="299.0" x2="701.0" y2="299.0" stroke="#64748B" stroke-width="2.2" stroke-linecap="round"/><path d="M 701.0,293.0 L 711.0,299.0 L 701.0,305.0 Z" fill="#64748B"/>
  <rect x="715.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#DC2626" stroke-width="2"/>
  <circle cx="811.5" cy="182.0" r="18" fill="#DC2626"/>
  <text x="811.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="811.5" dy="0.0">4</tspan></text>
  <text x="811.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="811.5" dy="0.0">Step 4</tspan></text>
  <text x="811.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="811.5" dy="0.0">Profits are credited to</tspan><tspan x="811.5" dy="17.6">the margin account; losses</tspan><tspan x="811.5" dy="17.6">are debited immediately</tspan><tspan x="811.5" dy="17.6">before th…</tspan></text>
</svg>

*How daily mark-to-market (MTM) settlement clears price differences at the close of every session.*
