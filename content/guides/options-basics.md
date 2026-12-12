---
title: "Options Basics: Calls, Puts, Premium and Strike"
slug: "options-basics"
description: "Understand rights without obligations, how strike prices and premiums interact, and the fundamental mechanics of call and put options."
lang: "en"
---

# Options Basics: Calls, Puts, Premium and Strike

*By the end of this guide, you will understand the structural mechanics of call and put options, how strike prices and premiums interact, and why options create asymmetric rights rather than obligations.*

At the office pantry, Vikram sets down his chai. "A colleague told me I can pay ₹20 today to lock in the right to buy a stock at ₹500 next month."

Meera looks skeptical. "What if the price crashes to ₹400? Are you forced to pay ₹500?"

Options can sound like magical insurance or reckless gambles. At their core lies a simple mechanical structure: one party buys a choice, while the other sells a commitment.

## A Right Without an Obligation

**An option is a financial contract that gives the buyer the right, but never the obligation, to buy or sell an asset at an agreed price within a set timeframe.**

The agreed transaction price is the **strike price**. The final date when the contract can be used is the **expiry date**. To own this right, the buyer pays an upfront, non-refundable cash amount to the seller, known as the **premium**.

Because the buyer has a choice rather than a duty, their downside is strictly defined. If the market moves in an unfavorable direction, the buyer does nothing. The option simply lapses at expiry, and the buyer loses only the premium paid.

The seller (often called the writer) takes the opposite side. By collecting the cash premium upfront, the seller agrees to fulfill the contract if the buyer chooses to exercise it. The seller takes on a firm obligation in exchange for a fixed fee.

---

## Calls and Puts: The Two Directions

**Every option comes in one of two basic flavours: a call option to buy, or a put option to sell.**

- **Call Option:** Gives the buyer the right to purchase the underlying asset at the strike price. Buyers use calls when they want exposure to potential price increases without risking more than the premium.
- **Put Option:** Gives the buyer the right to sell the underlying asset at the strike price. Buyers use puts to protect against price drops, effectively locking in an exit floor.

Here is how the arithmetic works at expiry for an option on a stock trading around ₹500 (*illustration only*):

| Option Type | Strike Price | Premium Paid | Stock at Expiry | Buyer Action | Gross Payoff | Net Outcome |
| --- | --- | --- | --- | --- | --- | --- |
| Call (Right to buy) | ₹500 | ₹20 | ₹560 | Exercise at ₹500 | ₹60 | +₹40 profit |
| Call (Right to buy) | ₹500 | ₹20 | ₹420 | Let expire | ₹0 | −₹20 loss |
| Put (Right to sell) | ₹500 | ₹20 | ₹420 | Exercise at ₹500 | ₹80 | +₹60 profit |
| Put (Right to sell) | ₹500 | ₹20 | ₹560 | Let expire | ₹0 | −₹20 loss |

When the stock reaches ₹560, the ₹500 call allows you to buy at ₹500 and sell at ₹560 in the market, yielding a ₹60 gross payoff (560 − 500). Subtracting the ₹20 premium leaves a net gain of ₹40 (60 − 20). If the price falls to ₹420, you do not exercise; you walk away and lose only the ₹20 fee.

Conversely, a ₹500 put option when the stock falls to ₹420 gives an ₹80 gross payoff (500 − 420), leaving a net profit of ₹60 (80 − 20).

---

## What Determines the Premium?

**An option premium is made of two distinct components: intrinsic value and time value.**

- **Intrinsic Value:** The built-in cash profit if the contract were exercised immediately. If a stock trades at ₹530, a ₹500 call has an intrinsic value of ₹30 (530 − 500). If the stock trades at or below ₹500, the call has zero intrinsic value.
- **Time Value:** The additional amount buyers pay for the possibility that the stock price moves favorably before expiry. More remaining calendar days mean greater potential for movement, leading to higher time value.
- **Expected Volatility:** When market participants anticipate wider price swings, options become pricier across the board. Wide swings expand the upside potential for option holders while keeping their downside capped at the premium. This forward-looking volatility priced into options is what creates implied volatility.

- **A strictly zero-sum payoff.** Every rupee gained by an option holder comes directly from the pocket of an option writer, minus exchange fees and transaction friction.
- **Rapid time decay.** Unlike owning equity where holding patiently can work, an option's time value erodes every day. This daily erosion, known as theta decay, accelerates as expiry approaches.
- **The lottery trap.** Capped downside does not make buying options safe. Most out-of-the-money options expire completely worthless, quietly draining capital over repeated trades.
- **Severe seller exposure.** Selling options offers frequent small premium payouts during calm periods, but subjects sellers to catastrophic, open-ended losses when sudden tail events occur.

Meera sips her tea. "So if the share falls to ₹400, your call option simply expires without another rupee lost."

Vikram nods. "The ₹20 premium is gone, but nobody can force me to buy at ₹500."

"A paid right to walk away," Meera says.

Am I paying for an asymmetric right with a ticking clock, or accepting an open liability for a fixed fee?

Option contracts exchange upfront certainty for asymmetric future payoff profiles, but their value decays relentlessly as time runs out.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" style="width:100%;height:auto;display:block;border-radius:14px;">
<rect x="16" y="16" width="928" height="508" rx="18" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="1.5"/>
  <text x="480.0" y="58.0" fill="#1E293B" font-size="24" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="title"><tspan x="480.0" dy="0.0">Call Option Net Payoff at Expiry (Strike ₹500, Premium</tspan><tspan x="480.0" dy="30.7">₹20)</tspan></text>
  
<text x="332.0" y="168.4" fill="#1E293B" font-size="14" font-weight="700" text-anchor="end" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="332.0" dy="0.0">Stock at ₹420</tspan></text>
  <rect x="348.0" y="149.4" width="240.0" height="38.0" rx="8" fill="#0F766E"/>
  <text x="598.0" y="168.4" fill="#0F766E" font-size="15" font-weight="800" text-anchor="start" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="598.0" dy="0.0">-20</tspan></text>
  <text x="332.0" y="241.2" fill="#1E293B" font-size="14" font-weight="700" text-anchor="end" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="332.0" dy="0.0">Stock at ₹480</tspan></text>
  <rect x="348.0" y="222.2" width="240.0" height="38.0" rx="8" fill="#C2410C"/>
  <text x="598.0" y="241.2" fill="#C2410C" font-size="15" font-weight="800" text-anchor="start" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="598.0" dy="0.0">-20</tspan></text>
  <text x="332.0" y="314.0" fill="#1E293B" font-size="14" font-weight="700" text-anchor="end" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="332.0" dy="0.0">Stock at ₹500</tspan></text>
  <rect x="348.0" y="295.0" width="240.0" height="38.0" rx="8" fill="#3730A3"/>
  <text x="598.0" y="314.0" fill="#3730A3" font-size="15" font-weight="800" text-anchor="start" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="598.0" dy="0.0">-20</tspan></text>
  <text x="332.0" y="386.8" fill="#1E293B" font-size="14" font-weight="700" text-anchor="end" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="332.0" dy="0.0">Stock at ₹520</tspan></text>
  <rect x="348.0" y="367.8" width="10.0" height="38.0" rx="8" fill="#DC2626"/>
  <text x="368.0" y="386.8" fill="#DC2626" font-size="15" font-weight="800" text-anchor="start" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="368.0" dy="0.0">0</tspan></text>
  <text x="332.0" y="459.6" fill="#1E293B" font-size="14" font-weight="700" text-anchor="end" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="332.0" dy="0.0">Stock at ₹560</tspan></text>
  <rect x="348.0" y="440.6" width="480.0" height="38.0" rx="8" fill="#0F766E"/>
  <text x="838.0" y="459.6" fill="#0F766E" font-size="15" font-weight="800" text-anchor="start" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="838.0" dy="0.0">40</tspan></text>
</svg>

*Net payoff profile of a ₹500 strike call option purchased for a ₹20 premium across various expiry prices.*

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/options-basics.en.svg" alt="Comparison of Call and Put options showing rights, market view, payoff conditions, and downside risk." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Key mechanics of call and put contracts from the buyer&#x27;s perspective</figcaption>
</figure>
