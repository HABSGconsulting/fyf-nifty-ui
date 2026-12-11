---
title: "How Rate Changes Reach Debt Mutual Funds: Accrual, Duration and Price"
slug: "rates-and-debt-funds"
description: "How interest rate movements flow into debt mutual funds, how accrual balances duration, and why bond prices fall when yields rise."
canonical: "https://markets.fundyourfreedom.in/guides/rates-and-debt-funds/"
domain: "data"
track: "Interest Rates and Bonds"
level: "applied"
prerequisites: []
also_covers: ["Accrual vs Duration Strategy", "How RBI Rate Moves Affect Debt Funds", "Debt Fund NAV Sensitivity"]
terminal_section: "Yield curve, Rates"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# How Rate Changes Reach Debt Mutual Funds: Accrual, Duration and Price

*By the end of this guide, you will know how interest rate moves flow into debt mutual fund values, how accrual balances duration, and why bond prices fall when yields rise.*

At tea, Varun glances at his banking app. "The Reserve Bank just cut repo rates," he says. "My debt fund NAV should jump immediately." Meera pauses her cup. "Depends on what bonds it holds. Some hardly budge, and some move before the RBI even speaks."

A rate cut sounds like simple good news for debt funds. Yet different fund categories respond in opposite ways to the very same central bank headline.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="NAV Price Reaction to a 1% Fall in Market Yields">
  <title>NAV Price Reaction to a 1% Fall in Market Yields</title>
  <desc>Higher modified duration magnifies price sensitivity to interest rate shifts, while low-duration categories rely almost purely on accrual.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="rates-and-debt-funds-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="rates-and-debt-funds-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="rates-and-debt-funds-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="rates-and-debt-funds-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="rates-and-debt-funds-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="rates-and-debt-funds-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#rates-and-debt-funds-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#rates-and-debt-funds-en__blurShadow)"/>
  </g>

  <g id="rates-and-debt-funds-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">NAV Price Reaction to a 1% Fall in Market Yields</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="421" y="762" width="148" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="495" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">0.1</text><text x="495" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Overnight / Liquid Fund (~0.1 yr duration)</text></g><g><rect x="731" y="685" width="148" height="105" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="805" y="665" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">2</text><text x="805" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Short Duration Fund (~2 yr duration)</text></g><g><rect x="1041" y="580" width="148" height="210" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1115" y="560" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">4</text><text x="1115" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Medium Duration Fund (~4 yr duration)</text></g><g><rect x="1351" y="370" width="148" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1425" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">8</text><text x="1425" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Long Duration / Gilt Fund (~8 yr duration)</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Higher modified duration magnifies price sensitivity to interest rate shifts, while low-duration categories rely almost purely on accrual.</figcaption>
</figure>

## Two Ways a Debt Fund Generates Value

**A debt mutual fund earns returns through two distinct engines: regular interest accrual and bond price changes.**

When a mutual fund holds debt securities, it earns periodic interest payments from the borrowers, whether they are the central government, state governments, or private corporations. This interest is called coupon accrual. It accumulates day by day, steadily lifting the fund's net asset value (NAV).

The second engine is capital gain or loss. Existing bonds trade actively in the secondary debt market. When market yields fluctuate, the prices of those existing bonds shift to match new market conditions.

---

## The Seesaw: Why Bond Prices Move Opposite to Yields

**When market interest rates rise, existing bond prices fall; when market rates drop, existing bond prices rise.**

Imagine holding an existing bond that pays a 7% annual coupon (*illustration only*). If new bonds enter the market offering 8%, buyers will no longer pay full price for your 7% bond. To sell it, you must discount its price until its overall return matches the prevailing 8% yield.

The metric that measures this price sensitivity is **modified duration**, expressed in years. It acts as a direct multiplier on yield shifts:

- A 1.0 percentage point rise in market yield pushes a bond's price down by roughly (modified duration × 1.0)%.
- A 1.0 percentage point fall in market yield lifts a bond's price up by roughly (modified duration × 1.0)%.

Funds holding long-maturity bonds carry high duration and wide price swings. Funds holding ultra-short papers carry near-zero duration, relying almost entirely on daily interest accrual.

---

## How the Number Is Made

**Debt fund NAVs reflect daily mark-to-market valuations computed under uniform valuation rules prescribed by the Securities and Exchange Board of India (SEBI) and AMFI.**

Mutual fund houses do not set their own bond valuations. Instead, independent valuation agencies appointed by the Association of Mutual Funds in India (such as CRISIL and ICRA) calculate benchmark prices every working evening.

These agencies track actual secondary market trades, primary auction cut-offs, and sovereign yield curves across all maturities. Even when a corporate bond does not trade on a given day, agencies calculate its fair valuation using an objective spread matrix. This guarantees that identical bonds carry identical values across all fund houses.

---

## Accrual vs Duration: A Worked Illustration

**Over an investment horizon, coupon accrual works to offset or amplify initial duration shocks (*illustration only*).**

Suppose you allocate ₹10,000 across a debt fund category with a 6.0% starting yield and a 4-year modified duration:

| Market shift | Immediate price impact | 1-year coupon accrual | Estimated 1-year outcome |
| --- | --- | --- | --- |
| Yields rise 1.0% | −4.0% (−₹400) | +6.0% (+₹600) | +2.0% (+₹200) |
| Yields stay flat | 0.0% (₹0) | +6.0% (+₹600) | +6.0% (+₹600) |
| Yields fall 1.0% | +4.0% (+₹400) | +6.0% (+₹600) | +10.0% (+₹1,000) |

The initial rate hike inflicts an immediate paper markdown of ₹400. However, the portfolio continues earning its underlying coupon, generating ₹600 over the year. The accrual gradually cushions the price blow.

---

## Where the Mechanics Mislead

- **Policy rates vs market yields.** The RBI sets the overnight repo rate, but market yields on 5-year or 10-year bonds move months ahead based on forward expectations. By the time a rate cut is officially announced, market bond prices have often already absorbed the move.
- **Credit risk is not duration risk.** A debt category offering an unusually high yield often takes on credit risk rather than high duration. Default risk or a credit rating downgrade will drag an NAV down regardless of rate cuts.
- **Yield to Maturity (YTM) is not a locked return.** YTM is a portfolio snapshot assuming all bonds are held until maturity and all coupons are reinvested at that same rate.
- **Yield curve twists.** Rates do not move equally across all maturities. Short-term yields can drop while long-term yields remain sticky, altering fund categories differently.

---

## Back to the Tea Break

Varun checks his debt fund category factsheet on his phone. "Average maturity is under ninety days, and modified duration is 0.2 years," he notes. Meera nods. "A central bank rate cut will barely lift its price; it is built for steady accrual, not duration rallies."

---

## One Question to Keep

*Is my debt fund category relying on daily coupon accrual, or is its return riding on market interest rate moves?*

**Honest reflection:** A debt fund's duration reveals how sharply its NAV will react to yield shifts today, but it cannot predict which direction interest rates or credit ratings will move tomorrow.

**See it on the terminal:** [Yield curve, Rates](/economy/)

---

## Check Yourself

**1. If a debt mutual fund portfolio has a modified duration of 5 years, how will its NAV price roughly respond if market yields rise by 1 percentage point?**

- **A.** Rise by about 5%
- **B.** Fall by about 5%
- **C.** Remain completely unchanged
- **D.** Fall by about 1%

<details><summary>Show answer</summary>

**B. Fall by about 5%** — Bond prices move inversely to yields. With a modified duration of 5 years, a 1 percentage point increase in yields results in an approximate 5% drop in portfolio market price.

</details>

**2. What role do AMFI-appointed independent valuation agencies play in debt mutual fund NAVs?**

- **A.** They forecast future central bank interest rate changes for investors
- **B.** They guarantee that bond issuers will not default on coupon payments
- **C.** They provide standardized daily mark-to-market prices for all underlying debt securities
- **D.** They decide which individual corporate bonds a fund manager is permitted to buy

<details><summary>Show answer</summary>

**C. They provide standardized daily mark-to-market prices for all underlying debt securities** — SEBI requires mutual funds to value their debt holdings daily using matrix and market prices calculated independently by AMFI-appointed agencies (such as CRISIL and ICRA) to ensure transparent mark-to-market NAVs.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Modified Duration](/glossary/#modified-duration) · [Yield to Maturity (YTM)](/glossary/#yield-to-maturity) · [Coupon Accrual](/glossary/#coupon-accrual) · [Mark-to-Market](/glossary/#mark-to-market) · [Credit Risk](/glossary/#credit-risk)
