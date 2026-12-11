---
title: "Duration in Plain Words: Why Longer Bonds Move More"
slug: "duration-in-plain-words"
description: "A simple way to see how much a bond's price changes for a given change in yield, and why longer maturities swing more."
canonical: "https://markets.fundyourfreedom.in/guides/duration-in-plain-words/"
domain: "data"
track: "Interest Rates and Bonds"
level: "applied"
prerequisites: []
also_covers: ["Macaulay & Modified Duration", "Why Long-Term Bonds Move More", "Yield Change Price Impact"]
terminal_section: "Yield curve"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# Duration in Plain Words: Why Longer Bonds Move More

*By the end of this guide, you will know what bond duration measures, how to turn it into an approximate price change, and why longer-dated papers swing further when interest rates move.*

Over afternoon chai, Vikram scans a market summary on his tablet. "Benchmark yields fell by 1 percentage point today," he says. "So shouldn't all bonds gain the exact same amount?" Meera shakes her head. "A ten-year paper surged nearly 7%, while a two-year paper barely moved 2%."

Both bonds felt the exact same interest rate drop, yet their prices reacted completely differently. The missing link is duration.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Price Impact of a 1% Drop in Yield">
  <title>Price Impact of a 1% Drop in Yield</title>
  <desc>Price sensitivity comparison: Short vs Long paper for a 1% drop in yield.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="duration-in-plain-words-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="duration-in-plain-words-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="duration-in-plain-words-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="duration-in-plain-words-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="duration-in-plain-words-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="duration-in-plain-words-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#duration-in-plain-words-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#duration-in-plain-words-en__blurShadow)"/>
  </g>

  <g id="duration-in-plain-words-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Price Impact of a 1% Drop in Yield</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="540" y="670" width="220" height="120" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="650" y="650" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">2.0</text><text x="650" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Short Paper (Duration 2.0)</text></g><g><rect x="1160" y="370" width="220" height="420" rx="18" fill="#C2410C" class="svga-candle" style="animation-delay:0.90s;"/><text x="1270" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#C2410C" class="svga-late" style="animation-delay:1.15s;">7.0</text><text x="1270" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Long Paper (Duration 7.0)</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Price sensitivity comparison: Short vs Long paper for a 1% drop in yield.</figcaption>
</figure>

## The Seesaw and the Leve

**Bond prices and market yields move in opposite directions, like two ends of a playground seesaw.** When market yields go up, existing bonds with older, lower payouts look less appealing, so their price drops. When market yields drop, existing bonds paying higher fixed coupons become more valuable, so their price rises.

Duration tells you where on the seesaw your bond sits. A bond with a short duration sits near the pivot, barely moving as the plank tilts. A bond with a long duration sits out at the far tip, swinging through a wide arc for every tiny tilt in yield.

---

## Macaulay vs Modified Duration

**Macaulay duration measures waiting time in years, while modified duration measures price sensitivity in percentage points.**

When you buy a bond, you get money back in two ways: regular interest payments (coupons) and the face value at the very end. Macaulay duration calculates the weighted average time it takes to get your invested cash back. Because coupons arrive along the way, a bond maturing in 10 years usually has a Macaulay duration well below 10 years.

Modified duration adjusts that waiting time into a practical rule of thumb:

**Rule of thumb: percentage price change ≈ − modified duration × change in yield.**

Notice the minus sign. If yields fall, prices go up; if yields rise, prices go down.

---

## Two Bonds in Action

**Here is how two ₹10,000 bonds respond when market yields drop by 1 percentage point (*illustration only*).**

| Bond | Maturity | Modified Duration | Yield Move | Price Change | Final Value |
| --- | --- | --- | --- | --- | --- |
| Short Paper | 2 years | 2.0 | −1.0% | +2.0% | ₹10,200 |
| Long Paper | 10 years | 7.0 | −1.0% | +7.0% | ₹10,700 |

For the short paper, the price change is −2.0 × (−1.0%) = +2.0%, lifting its value by ₹200. For the long paper, the price change is −7.0 × (−1.0%) = +7.0%, lifting its value by ₹700.

The long paper moves 3.5 times as far because its cash flows sit much further in the future. You are locked into today's rates for a longer stretch of time, making every shift in market rates far more consequential to its present value.

---

## How the Number Is Made

**Bond valuation benchmarks in India are published daily by Financial Benchmarks India Pvt Ltd (FBIL), while debt fund factsheets publish portfolio duration monthly under SEBI mandates.**

FBIL uses actual secondary market trades and polling matrices to publish end-of-day yield curves across government securities and corporate debt. Mutual funds calculate their portfolio's weighted average modified duration using these daily pricing feeds and disclose them monthly in mandatory scheme factsheets. When market conditions shift rapidly, these published durations are updated at the next scheduled reporting cycle.

---

## Where Duration Misleads

- **Large yield moves.** The simple formula assumes a straight line, but the real relationship between bond price and yield is a curve (convexity). For large rate moves, duration underestimates price gains when yields drop and overstates price losses when yields rise.
- **Non-parallel curve shifts.** Duration assumes that short-term and long-term interest rates move by the identical amount. In real markets, short yields can jump while long yields stay flat, making a single duration number incomplete.
- **Credit risk confusion.** Duration isolates interest rate risk only. If an issuer faces solvency trouble or gets downgraded, its bond price can plunge regardless of what duration implies.
- **Holding to maturity.** If you plan to hold an individual default-free bond until its redemption date, interim price swings driven by duration do not alter your final repayment.

---

## Back to the Cafeteria

Vikram looks down at the tablet numbers again. "So the ten-year paper didn't jump because it got luckier," he says. "It jumped because its cash flows are further away, giving it a duration of 7." Meera nods. "Exactly—longer lever, bigger swing."

---

## One Question to Keep

*When interest rates shift by one percentage point, how far does this bond's duration allow its price to swing?*

**Honest reflection:** Duration estimates price sensitivity to small interest rate moves, but it cannot tell you which way yields will head next.

**See it on the terminal:** [Yield curve](/economy/)

---

## Check Yourself

**1. If a bond portfolio has a modified duration of 6 years and market yields rise by 1 percentage point, what is the approximate price change?**

- **A.** Rises by about 6%
- **B.** Falls by about 6%
- **C.** Falls by about 1%
- **D.** Remains unchanged until maturity

<details><summary>Show answer</summary>

**B. Falls by about 6%** — Because bond prices and yields move in opposite directions, the percentage price change is approximately −modified duration × yield change = −6 × (+1%) = −6%.

</details>

**2. Why does a 10-year bond typically have a Macaulay duration lower than 10 years?**

- **A.** Because credit rating agencies discount the maturity
- **B.** Because regular coupon payments return part of the cash before year 10
- **C.** Because inflation reduces the face value of the bond
- **D.** Because government bonds mature earlier than corporate bonds

<details><summary>Show answer</summary>

**B. Because regular coupon payments return part of the cash before year 10** — Macaulay duration is the weighted average time until all cash flows are received. Since interim coupon payments arrive throughout the life of the bond, the average waiting time is shorter than the final maturity date.

</details>

**3. What happens to the price sensitivity of a bond as its duration increases?**

- **A.** Price sensitivity decreases because long bonds are more stable
- **B.** Price sensitivity is unaffected by duration
- **C.** Price sensitivity increases, causing larger swings for any change in yield
- **D.** Price sensitivity becomes positive for both rate hikes and cuts

<details><summary>Show answer</summary>

**C. Price sensitivity increases, causing larger swings for any change in yield** — Duration acts like a lever: the longer the duration, the further the bond sits from the pivot, causing larger percentage price moves for any given yield change.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Duration](/glossary/#duration) · [Modified Duration](/glossary/#modified-duration) · [Macaulay Duration](/glossary/#macaulay-duration) · [Yield](/glossary/#yield) · [Convexity](/glossary/#convexity) · [Bond Price](/glossary/#bond-price)
