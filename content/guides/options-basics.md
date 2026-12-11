---
title: "Options Basics: Calls, Puts, Premium and Strike"
slug: "options-basics"
description: "Understand rights without obligations, how strike prices and premiums interact, and the fundamental mechanics of call and put options."
canonical: "https://markets.fundyourfreedom.in/guides/options-basics/"
domain: "concepts"
track: "Derivatives Basics"
level: "foundation"
prerequisites: []
also_covers: ["Call and Put Options Explained", "Option Premium and Strike Price", "Right Without Obligation"]
terminal_section: "Guides Hub"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# Options Basics: Calls, Puts, Premium and Strike

*By the end of this guide, you will understand the structural mechanics of call and put options, how strike prices and premiums interact, and why options create asymmetric rights rather than obligations.*

At the office pantry, Vikram sets down his chai. "A colleague told me I can pay ₹20 today to lock in the right to buy a stock at ₹500 next month."

Meera looks skeptical. "What if the price crashes to ₹400? Are you forced to pay ₹500?"

Options can sound like magical insurance or reckless gambles. At their core lies a simple mechanical structure: one party buys a choice, while the other sells a commitment.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Call Option Net Payoff at Expiry (Strike ₹500, Premium ₹20)">
  <title>Call Option Net Payoff at Expiry (Strike ₹500, Premium ₹20)</title>
  <desc>Net payoff profile of a ₹500 strike call option purchased for a ₹20 premium across various expiry prices.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="options-basics-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="options-basics-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="options-basics-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="options-basics-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="options-basics-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="options-basics-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#options-basics-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#options-basics-en__blurShadow)"/>
  </g>

  <g id="options-basics-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Call Option Net Payoff at Expiry (Strike ₹500, Premium ₹20)</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="405" y="762" width="119" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="464" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">-20</text><text x="464" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Stock at ₹420</text></g><g><rect x="653" y="762" width="119" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="712" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">-20</text><text x="712" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Stock at ₹480</text></g><g><rect x="901" y="762" width="119" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="960" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">-20</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Stock at ₹500</text></g><g><rect x="1149" y="762" width="119" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1208" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">0</text><text x="1208" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Stock at ₹520</text></g><g><rect x="1397" y="370" width="119" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.95s;"/><text x="1456" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:2.20s;">40</text><text x="1456" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Stock at ₹560</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Net payoff profile of a ₹500 strike call option purchased for a ₹20 premium across various expiry prices.</figcaption>
</figure>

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

---

## What Options Leave Out

- **A strictly zero-sum payoff.** Every rupee gained by an option holder comes directly from the pocket of an option writer, minus exchange fees and transaction friction.
- **Rapid time decay.** Unlike owning equity where holding patiently can work, an option's time value erodes every day. This daily erosion, known as theta decay, accelerates as expiry approaches.
- **The lottery trap.** Capped downside does not make buying options safe. Most out-of-the-money options expire completely worthless, quietly draining capital over repeated trades.
- **Severe seller exposure.** Selling options offers frequent small premium payouts during calm periods, but subjects sellers to catastrophic, open-ended losses when sudden tail events occur.

---

## Back to the Chai Break

Meera sips her tea. "So if the share falls to ₹400, your call option simply expires without another rupee lost."

Vikram nods. "The ₹20 premium is gone, but nobody can force me to buy at ₹500."

"A paid right to walk away," Meera says.

---

## One Question to Keep

*Am I paying for an asymmetric right with a ticking clock, or accepting an open liability for a fixed fee?*

**Honest reflection:** Option contracts exchange upfront certainty for asymmetric future payoff profiles, but their value decays relentlessly as time runs out.

---

## Check Yourself

**1. What does purchasing a call option provide to the investor?**

- **A.** An obligation to buy the underlying stock at expiry regardless of price
- **B.** A right to buy the underlying stock at the strike price without an obligation
- **C.** A guaranteed quarterly dividend payout from the underlying company
- **D.** An automatic refund of the premium if the stock price drops

<details><summary>Show answer</summary>

**B. A right to buy the underlying stock at the strike price without an obligation** — A call option gives the holder the legal right, but never an obligation, to buy the underlying security at the strike price before or at expiry.

</details>

**2. An investor buys a call option with a strike price of ₹500 for a ₹20 premium. At expiry, the stock price settles at ₹560. What is the net profit per share?**

- **A.** ₹40
- **B.** ₹60
- **C.** ₹20
- **D.** ₹80

<details><summary>Show answer</summary>

**A. ₹40** — The gross payoff is ₹560 − ₹500 = ₹60. After deducting the upfront ₹20 premium paid, the net profit is ₹60 − ₹20 = ₹40.

</details>

**3. An investor holds a put option with a strike price of ₹500 after paying a ₹20 premium. If the stock settles at ₹560 at expiry, what is the investor's total loss?**

- **A.** ₹60
- **B.** ₹40
- **C.** ₹20
- **D.** ₹0

<details><summary>Show answer</summary>

**C. ₹20** — Because the market price (₹560) is higher than the strike price (₹500), the put option expires worthless. The buyer's loss is capped at the ₹20 premium paid upfront.

</details>

**4. Why does an option contract lose time value as it nears its expiration date?**

- **A.** Exchange regulations mandate an automated daily markdown
- **B.** The strike price automatically resets closer to the current market price
- **C.** The option writer pulls collateral from the clearing corporation
- **D.** There is less remaining time for the underlying price to make a favorable move

<details><summary>Show answer</summary>

**D. There is less remaining time for the underlying price to make a favorable move** — Time value reflects uncertainty and possibility. As calendar days run out, there is less opportunity for large favorable swings to occur, causing time value to decay toward zero.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [Implied vs Realised Volatility: What India VIX Actually Measures](/guides/implied-vs-realised-volatility-india-vix/)
- **Glossary Terms:** [Call Option](/glossary/#call-option) · [Put Option](/glossary/#put-option) · [Strike Price](/glossary/#strike-price) · [Option Premium](/glossary/#option-premium) · [Time Decay](/glossary/#time-decay) · [Intrinsic Value](/glossary/#intrinsic-value)
