---
title: "Real Interest Rates: Rates After Inflation"
slug: "real-interest-rates"
description: "How the repo rate compares to inflation, why a positive or negative sign transforms your purchasing power, and how high nominal rates can still leave you behind."
canonical: "https://markets.fundyourfreedom.in/guides/real-interest-rates/"
domain: "data"
track: "Interest Rates and Bonds"
level: "applied"
prerequisites: []
also_covers: ["Repo Rate Minus CPI Inflation", "Positive vs Negative Real Rates", "Real Return on Fixed Deposits"]
terminal_section: "Rates (derived tile)"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# Real Interest Rates: Rates After Inflation

*By the end of this guide, you will know how to strip inflation out of any headline interest rate, why the sign of the real rate matters to savers and borrowers, and how a high rate can shrink your wealth in purchasing power.*

Over evening chai, Meera tells her brother Dev, "Fixed deposit rates are 7.5%, so money grows nicely now." Dev pauses over his cup. "Only if grocery bills aren't growing at 7.0% at the exact same time."

A high interest rate feels comforting on paper. But if prices jump by the same amount, your extra rupees buy no extra goods.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Nominal vs Inflation: Finding the Real Rate">
  <title>Nominal vs Inflation: Finding the Real Rate</title>
  <desc>Nominal interest rate compared to inflation across three scenarios, showing how the net real rate can turn negative even when nominal yields are high.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="real-interest-rates-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="real-interest-rates-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="real-interest-rates-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="real-interest-rates-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="real-interest-rates-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="real-interest-rates-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#real-interest-rates-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#real-interest-rates-en__blurShadow)"/>
  </g>

  <g id="real-interest-rates-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Nominal vs Inflation: Finding the Real Rate</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="447" y="370" width="198" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="546" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">8</text><text x="546" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Regime A (High Rate, High Inflation)</text></g><g><rect x="861" y="528" width="198" height="262" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="960" y="508" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">5</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Regime B (Moderate Rate, Low Inflation)</text></g><g><rect x="1274" y="449" width="198" height="341" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1373" y="429" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">6.5</text><text x="1373" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Regime C (Neutral)</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Nominal interest rate compared to inflation across three scenarios, showing how the net real rate can turn negative even when nominal yields are high.</figcaption>
</figure>

## The Gap Between the Sticker and the Shield

**A real interest rate is what remains of your interest after price rises take their bite.** The nominal rate is the sticker number published by the bank or central bank. The real rate measures whether that return actually gives you more goods and services next year.

The basic formula is simple:

**Real interest rate ≈ nominal interest rate − inflation rate**

*For the curious: the exact Fisher relationship is (1 + nominal rate) ÷ (1 + inflation rate) − 1. For ordinary everyday rates, the subtraction rule gets you within a fraction of a percent.*

Suppose the central bank's policy rate, known as the repo rate, sits at 6.50% (*illustration only*). If annual inflation is 4.50%, the policy real rate is:

6.50% − 4.50% = +2.00%

That positive 2.00 percentage points means borrowing has a genuine cost above inflation, and money saved in equivalent sovereign paper earns purchasing power.

---

## How the Number Is Made

**The policy real rate pairs a central bank decision with a government price survey.** In India, the policy rate is the repo rate, set by the Reserve Bank of India (RBI) through its Monetary Policy Committee (MPC) across six scheduled meetings each year. It is the rate at which commercial banks borrow short-term funds from the central bank against government securities.

The inflation counterweight is the headline Consumer Price Index (CPI), published monthly by the Ministry of Statistics and Programme Implementation (MoSPI). MoSPI collects retail prices across rural and urban markets each month and releases the year-on-year inflation rate around the twelfth of the following month. These monthly prints are routinely revised the subsequent month as final price reports arrive.

When analysts compute the current real policy rate, they usually take today's repo rate and subtract the latest available headline CPI inflation print.

---

## Positive vs Negative: Why the Sign Matters

**The sign of the real rate determines whether the economic tide pushes wealth toward savers or toward borrowers.** It is not just a statistical subtraction; it changes financial behavior across the entire economy.

| Setting | Nominal Rate | Inflation | Real Rate | What It Means (*illustration only*) |
| --- | --- | --- | --- | --- |
| Regime A | 8.00% | 9.00% | −1.00% | High rate, but purchasing power evaporates |
| Regime B | 5.00% | 3.00% | +2.00% | Modest rate, yet purchasing power expands |
| Regime C | 6.50% | 6.50% | 0.00% | Running fast just to stand still |

When real rates are negative, borrowers repay their debts with rupees that buy substantially less than the rupees they originally borrowed. Savers, meanwhile, find their interest income cannot keep up with retail bills. When real rates are positive, lenders earn true purchasing power, but businesses face real hurdles before taking on debt to build new factories.

---

## The Saver's Equation

**A bank deposit operates under the exact same arithmetic, with an added drag from taxes.** If Meera locks ₹1,00,000 into a fixed deposit offering 7.50% for one year, her account balance grows to ₹1,07,500 (*illustration only*).

If inflation over that same year runs at 6.00%, an item that cost ₹1,00,000 at the start costs ₹1,06,000 at maturity. Her real pre-tax gain is ₹1,500, or +1.50%:

7.50% − 6.00% = +1.50%

If inflation instead accelerates to 8.00%, the basket of goods costs ₹1,08,000. Her ₹1,07,500 falls short by ₹500. Even though her statement shows a ₹7,500 profit, her real return is −0.50%:

7.50% − 8.00% = −0.50%

A sticker rate of 7.50% is meaningless without knowing whether prices climbed 4%, 6%, or 8%.

---

## Where Real Rates Mislead

- **Backward vs Forward Inflation.** Subtracting last month's past inflation from today's rate gives a backward-looking real rate. Your actual real return depends on the inflation that happens during your holding period, which nobody knows in advance.
- **Taxes Erode the Nominal Leg First.** Tax authorities levy income tax on the entire nominal interest payout, not just the real gain. If you earn 7.00% interest and face a 30.00% tax slab, you keep 4.90%. With 5.00% inflation, an apparently positive pre-tax rate of +2.00% becomes a negative post-tax rate of −0.10%.
- **Wholesale vs Retail Disconnect.** The real rate looks different depending on whether you subtract Wholesale Price Index (WPI) inflation or CPI inflation. Corporate borrowers care about output prices, while households care about grocery baskets.
- **Personal Inflation Differences.** Headline CPI reflects an average national consumption basket. If your personal expenses lean heavily toward school fees, rent, and healthcare, your personal inflation rate may be higher, turning a positive national real rate into a negative personal outcome.

---

## Back to the Chai Break

Dev sets down his cup. "An 8.0% return when prices rise 9.0% leaves you poorer than a 5.0% return when prices rise 2.0%."

Meera nods, checking her deposit slip. "The bank prints the sticker. Inflation decides what it's worth."

---

## One Question to Keep

*When you see an interest rate, are prices rising faster or slower than that number?*

**Honest reflection:** While real interest rates show how purchasing power shifted historically, they cannot predict future inflation or ensure that official baskets match your personal expenses.

**See it on the terminal:** [Rates (derived tile)](/economy/)

---

## Check Yourself

**1. If a bank fixed deposit pays 7.0% nominal interest while consumer inflation is 5.0%, what is the approximate real rate of return before taxes?**

- **A.** +2.0 percentage points
- **B.** +12.0 percentage points
- **C.** −2.0 percentage points
- **D.** +0.71 percentage points

<details><summary>Show answer</summary>

**A. +2.0 percentage points** — Subtracting inflation from nominal yield gives the approximate real rate: 7.0% − 5.0% = +2.0 percentage points.

</details>

**2. Why can an economy with an 8.0% repo rate feel looser for borrowers than one with a 5.0% repo rate?**

- **A.** Because central banks only set rates on paper without enforcing them
- **B.** Because if inflation is 9.0%, the real borrowing cost is negative (−1.0%), making debt cheaper in real terms
- **C.** Because commercial banks always ignore repo rate changes when setting loan rates
- **D.** Because higher numbers always indicate easier access to credit regardless of inflation

<details><summary>Show answer</summary>

**B. Because if inflation is 9.0%, the real borrowing cost is negative (−1.0%), making debt cheaper in real terms** — When inflation exceeds the nominal interest rate, the real rate is negative. Borrowers repay their loans with money that has lost more purchasing power than the nominal interest charged.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Real Interest Rate](/glossary/#real-interest-rate) · [Nominal Interest Rate](/glossary/#nominal-interest-rate) · [Repo Rate](/glossary/#repo-rate) · [Consumer Price Index](/glossary/#consumer-price-index) · [Fisher Equation](/glossary/#fisher-equation) · [Purchasing Power](/glossary/#purchasing-power)
