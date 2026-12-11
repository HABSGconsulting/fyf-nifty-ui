---
title: "Futures Contracts: Lot, Expiry, Margin and Mark-to-Market"
slug: "futures-basics"
description: "What a futures contract is, how lot sizes, expiry dates, and margins work, and why mark-to-market settles daily profit and loss in cash."
canonical: "https://markets.fundyourfreedom.in/guides/futures-basics/"
domain: "concepts"
track: "Derivatives Basics"
level: "foundation"
prerequisites: []
also_covers: ["Stock & Index Futures Explained", "Lot Size, Expiry and MTM Settlement", "Futures Margin Basics"]
terminal_section: "Guides Hub"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# Futures Contracts: Lot, Expiry, Margin and Mark-to-Market

*By the end of this guide, you will know what a futures contract represents, how margins enable leverage, and how daily mark-to-market settlement works.*

Over morning chai, Dev points to his phone. "I bought Nifty futures for next month, but my broker deducted cash by evening." Tarun looks up from his tea. "If the contract expires next month, why is cash leaving your account today?"

A futures deal agrees on a price for tomorrow, but exchanges settle the difference every single afternoon. Understanding why requires unbundling four simple parts.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="The Daily Mark-to-Market Cycle">
  <title>The Daily Mark-to-Market Cycle</title>
  <desc>How daily mark-to-market (MTM) settlement clears price differences at the close of every session.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="futures-basics-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="futures-basics-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="futures-basics-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="futures-basics-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="futures-basics-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="futures-basics-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#futures-basics-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#futures-basics-en__blurShadow)"/>
  </g>

  <g id="futures-basics-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">The Daily Mark-to-Market Cycle</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Position Entry</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Buyer deposits initial</text><text x="375" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">margin (e.g., ₹20,000) to</text><text x="375" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">control one full lot</text><text x="375" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">(₹1,00,000 value).</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Session Close</text><text x="765" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Exchange calculates the</text><text x="765" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">day&#x27;s official closing</text><text x="765" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">settlement price across</text><text x="765" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">all contracts.</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">MTM Calculation</text><text x="1155" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Day&#x27;s gain or loss =</text><text x="1155" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">(Today&#x27;s close −</text><text x="1155" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Yesterday&#x27;s close) × Lot</text><text x="1155" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">size.</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Cash Flow</text><text x="1545" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Settlement</text><text x="1545" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">Profits are credited to</text><text x="1545" y="573" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">the margin account;</text><text x="1545" y="603" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">losses are debited</text><text x="1545" y="633" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">immediately before the</text><text x="1545" y="663" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">next open.</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How daily mark-to-market (MTM) settlement clears price differences at the close of every session.</figcaption>
</figure>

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

---

## What Futures Cannot Protect You From

- **Daily cash friction.** Because MTM settles every day, a temporary intraday swing against your position can trigger a margin call, forcing a choice between adding more cash or having the position closed out before any future recovery.
- **Magnified losses.** Leverage amplifies both sides equally. A 5% drop on a ₹1,00,000 contract value wipes out ₹5,000, which is a 25% loss on an initial margin of ₹20,000.
- **Price gaps across expiries.** The price of a futures contract often trades slightly higher or lower than the spot price. This difference, called basis, fluctuates and narrows to zero at expiry.
- **Expiry rollover costs.** A futures contract does not run forever. Holding exposure past expiry requires closing the current contract and opening the next month's contract, incurring transaction costs and potential price differences.

---

## Back to the Chai Stall

Dev sips his tea. "So my contract runs until expiry, but my profit or loss is settled in cash every afternoon." Tarun nods. "The exchange won't wait until next month to see if you can pay for today's drop."

---

## One Question to Keep

*If this futures position drops by just 3% today, how much of my deposited margin gets wiped out by evening?*

**Honest reflection:** Daily mark-to-market settlement guarantees counterparty safety across the entire exchange, but it transforms short-term price volatility into immediate cash losses for the contract holder.

---

## Check Yourself

**1. What happens during daily mark-to-market (MTM) settlement for a futures contract?**

- **A.** The exchange waits until contract expiry before crediting or debiting any money.
- **B.** Daily price gains or losses are added to or deducted from the trader's account in cash each evening.
- **C.** The buyer pays the full contract value in cash to the seller every day.
- **D.** The lot size of the contract shrinks automatically if the market falls.

<details><summary>Show answer</summary>

**B. Daily price gains or losses are added to or deducted from the trader's account in cash each evening.** — MTM resets the contract daily to the closing price, transferring cash between buyers and sellers so counterparty risk does not build up over the month.

</details>

**2. If a contract has a lot size of 100 shares and trades at ₹1,500, what is the total contract value?**

- **A.** ₹15,000
- **B.** ₹15,00,000
- **C.** ₹1,50,000
- **D.** ₹150

<details><summary>Show answer</summary>

**C. ₹1,50,000** — Contract value equals lot size multiplied by the futures price: 100 × ₹1,500 = ₹1,50,000.

</details>

**3. Why does a 2% drop in the underlying index reduce a futures trader's deposit by more than 2%?**

- **A.** Futures contracts charge a compound fine whenever market prices decline.
- **B.** Because of leverage: the initial margin deposit is only a small fraction of the total contract value.
- **C.** The exchange doubles the lot size whenever prices move downward.
- **D.** Trading halts prevent the broker from calculating the actual index price.

<details><summary>Show answer</summary>

**B. Because of leverage: the initial margin deposit is only a small fraction of the total contract value.** — Because the trader only posts a fraction of the contract value as margin, a percentage move on the entire exposure translates into a much larger percentage move on the deposited capital.

</details>

**4. What must happen if a trader's margin balance falls below the exchange's minimum maintenance requirement due to MTM losses?**

- **A.** The contract automatically rolls over to the following year.
- **B.** The seller must reimburse the buyer's broker for the difference.
- **C.** The contract converts into an option without any cash flow.
- **D.** The trader receives a margin call to deposit additional cash or faces position liquidation.

<details><summary>Show answer</summary>

**D. The trader receives a margin call to deposit additional cash or faces position liquidation.** — When losses deplete the margin cushion below required thresholds, the broker issues a margin call requiring immediate funds to maintain the position.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [Investors, Hedgers, Speculators, and Arbitrageurs: Why Futures Stay Close to Spot](/guides/futures-hedgers-speculators-arbitrageurs/)
- **Glossary Terms:** [Futures Contract](/glossary/#futures-contract) · [Lot Size](/glossary/#lot-size) · [Expiry Date](/glossary/#expiry-date) · [Mark-to-Market](/glossary/#mark-to-market) · [Initial Margin](/glossary/#initial-margin) · [Leverage](/glossary/#leverage)
