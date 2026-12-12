---
title: "Futures Contracts: Lot, Expiry, Margin and Mark-to-Market"
slug: "futures-basics"
description: "What a futures contract is, how lot sizes, expiry dates, and margins work, and why mark-to-market settles daily profit and loss in cash."
lang: "en"
track: "Derivatives Basics"
domain: "concepts"
level: "foundation"
last_reviewed: "2026-12-10"
also_covers: ["Stock & Index Futures Explained", "Lot Size, Expiry and MTM Settlement", "Futures Margin Basics"]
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

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/futures-basics.en.svg" alt="Anatomy of a futures contract highlighting underlying asset, lot size, expiry date, and total contract value." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Standardized components defining every exchange-traded contract</figcaption>
</figure>

- **Daily cash friction.** Because MTM settles every day, a temporary intraday swing against your position can trigger a margin call, forcing a choice between adding more cash or having the position closed out before any future recovery.
- **Magnified losses.** Leverage amplifies both sides equally. A 5% drop on a ₹1,00,000 contract value wipes out ₹5,000, which is a 25% loss on an initial margin of ₹20,000.
- **Price gaps across expiries.** The price of a futures contract often trades slightly higher or lower than the spot price. This difference, called basis, fluctuates and narrows to zero at expiry.
- **Expiry rollover costs.** A futures contract does not run forever. Holding exposure past expiry requires closing the current contract and opening the next month's contract, incurring transaction costs and potential price differences.

Dev sips his tea. "So my contract runs until expiry, but my profit or loss is settled in cash every afternoon." Tarun nods. "The exchange won't wait until next month to see if you can pay for today's drop."

If this futures position drops by just 3% today, how much of my deposited margin gets wiped out by evening?

Daily mark-to-market settlement guarantees counterparty safety across the entire exchange, but it transforms short-term price volatility into immediate cash losses for the contract holder.
