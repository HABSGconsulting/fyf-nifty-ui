---
title: "The Yield Curve: Shape, Slope and the 10-Year Minus 1-Year Gap"
slug: "yield-curve-explained"
description: "What steep, flat, and inverted yield curves describe, how the 10-year minus 1-year gap is built, and why bond slope is a thermometer, not a crystal ball."
canonical: "https://markets.fundyourfreedom.in/guides/yield-curve-explained/"
domain: "data"
track: "Interest Rates and Bonds"
level: "applied"
prerequisites: []
also_covers: ["10-Year Minus 1-Year G-Sec Spread", "Steep, Flat and Inverted Yield Curves", "Term Structure of Interest Rates"]
terminal_section: "Yield curve"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# The Yield Curve: Shape, Slope and the 10-Year Minus 1-Year Gap

*By the end of this guide, you will know what the yield curve maps, how the gap between long and short bonds is measured, and why its slope describes today rather than promising tomorrow.*

Over Sunday morning tea, Varun points to a bond headline. "The 10-year G-Sec yield is 7.20%, but the 1-year paper trades at 6.50% (*illustration only*). Locking in for ten years gives barely more than one year." His sister Meera tilts her head. "Isn't longer always supposed to pay much higher?"

Not always. When the gap between long and short debt changes, the market is pricing a shift in liquidity and expectations.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Yield Curve Postures Across Maturities">
  <title>Yield Curve Postures Across Maturities</title>
  <desc>Three classic yield curve postures: Normal (upward), Flat, and Inverted.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="yield-curve-explained-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="yield-curve-explained-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#0F766E" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#0F766E" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="yield-curve-explained-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="yield-curve-explained-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="yield-curve-explained-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="yield-curve-explained-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#yield-curve-explained-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#yield-curve-explained-en__blurShadow)"/>
  </g>

  <g id="yield-curve-explained-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Yield Curve Postures Across Maturities</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <line x1="300.0" y1="760.0" x2="1640.0" y2="760.0" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="768.0" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">6</text><line x1="300.0" y1="642.5" x2="1640.0" y2="642.5" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="650.5" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">6</text><line x1="300.0" y1="525.0" x2="1640.0" y2="525.0" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="533.0" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">7</text><line x1="300.0" y1="407.5" x2="1640.0" y2="407.5" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="415.5" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">7</text><line x1="300.0" y1="290.0" x2="1640.0" y2="290.0" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="298.0" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">8</text><line x1="300.0" y1="760.0" x2="1640.0" y2="760.0" stroke="#1E293B" stroke-width="3"/>
    <text x="300.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">1Y</text><text x="746.7" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">3Y</text><text x="1193.3" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">5Y</text><text x="1640.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">10Y</text><polyline points="300.0,714.5 746.7,588.2 1193.3,461.8 1640.0,335.5" fill="none" stroke="#0F766E" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" pathLength="1" class="svga-ma" style="animation-duration:2.0s;animation-delay:0.4s;"/><circle cx="300.0" cy="714.5" r="7" fill="#0F766E" class="svga-late" style="animation-delay:1.4s;"/><circle cx="746.7" cy="588.2" r="7" fill="#0F766E" class="svga-late" style="animation-delay:1.4s;"/><circle cx="1193.3" cy="461.8" r="7" fill="#0F766E" class="svga-late" style="animation-delay:1.4s;"/><circle cx="1640.0" cy="335.5" r="7" fill="#0F766E" class="svga-late" style="animation-delay:1.4s;"/><polyline points="300.0,461.8 746.7,461.8 1193.3,461.8 1640.0,461.8" fill="none" stroke="#C2410C" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" pathLength="1" class="svga-ma" style="animation-duration:2.0s;animation-delay:0.8s;"/><circle cx="300.0" cy="461.8" r="7" fill="#C2410C" class="svga-late" style="animation-delay:1.7s;"/><circle cx="746.7" cy="461.8" r="7" fill="#C2410C" class="svga-late" style="animation-delay:1.7s;"/><circle cx="1193.3" cy="461.8" r="7" fill="#C2410C" class="svga-late" style="animation-delay:1.7s;"/><circle cx="1640.0" cy="461.8" r="7" fill="#C2410C" class="svga-late" style="animation-delay:1.7s;"/><polyline points="300.0,430.2 746.7,461.8 1193.3,493.4 1640.0,525.0" fill="none" stroke="#3730A3" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" pathLength="1" class="svga-ma" style="animation-duration:2.0s;animation-delay:1.2s;"/><circle cx="300.0" cy="430.2" r="7" fill="#3730A3" class="svga-late" style="animation-delay:2.0s;"/><circle cx="746.7" cy="461.8" r="7" fill="#3730A3" class="svga-late" style="animation-delay:2.0s;"/><circle cx="1193.3" cy="493.4" r="7" fill="#3730A3" class="svga-late" style="animation-delay:2.0s;"/><circle cx="1640.0" cy="525.0" r="7" fill="#3730A3" class="svga-late" style="animation-delay:2.0s;"/><rect x="420" y="876" width="28" height="10" rx="5" fill="#0F766E"/><text x="460" y="889" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="800" fill="#1E293B">Normal</text><rect x="860" y="876" width="28" height="10" rx="5" fill="#C2410C"/><text x="900" y="889" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="800" fill="#1E293B">Flat</text><rect x="1300" y="876" width="28" height="10" rx="5" fill="#3730A3"/><text x="1340" y="889" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="800" fill="#1E293B">Inverted</text>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Three classic yield curve postures: Normal (upward), Flat, and Inverted.</figcaption>
</figure>

## Connecting the Dots: What the Curve Maps

**A yield curve is a single line that connects the annual interest rates paid by government bonds of different maturities on the same day.** When the Government of India borrows, it issues bonds spanning 91 days to 40 years. Because all of these sovereign bonds share the same borrower, the curve isolates one pure variable: the price of time.

Under normal conditions, locking your money up for ten years carries more uncertainty than parking it for twelve months. Lenders demand extra return for inflation risk and interest rate swings. Because longer loans usually carry higher yields, a typical yield curve slopes upward.

---

## The Three Classic Shapes

**Market conditions shape the curve into three distinct postures.**

- **Normal (Upward-sloping):** Long-term rates sit comfortably above short-term rates. A healthy gap suggests lenders expect stable growth and standard compensation for locking capital away.
- **Flat:** Short-term and long-term rates line up at nearly identical levels. The compensation for holding a 10-year paper over a 1-year paper shrinks toward zero.
- **Inverted:** Short-term rates rise above long-term rates. This happens when near-term liquidity tightens sharply or when market participants aggressively buy long bonds, driving long-term yields down in expectation of future rate cuts.

| Curve Posture | 1-Year Yield | 10-Year Yield | 10Y − 1Y Spread |
| --- | --- | --- | --- |
| Steep | 6.20% | 7.40% | +1.20% (120 bps) |
| Moderate | 6.50% | 7.20% | +0.70% (70 bps) |
| Flat | 7.00% | 7.00% | 0.00% (0 bps) |
| Inverted | 7.10% | 6.80% | −0.30% (−30 bps) |

*All figures in the table are invented numbers for illustration only.*

---

## The 10-Year Minus 1-Year Gap

**Analysts track the slope by subtracting the 1-year yield from the 10-year yield.** This difference is called the term spread. If the 10-year bond trades at 7.20% and the 1-year treasury bill yields 6.50%, the spread is exactly +0.70 percentage points, or 70 basis points.

When this spread widens, commentators say the curve is *steepening*. When it shrinks, the curve is *flattening*. If it falls below zero, it becomes *inverted*. The gap condenses the entire shape into a single running indicator of how much reward long-term lending offers over short-term parking.

---

## How the Number Is Made

**In India, the sovereign yield curve is compiled daily by Financial Benchmark India Private Limited (FBIL) using trade data from the Clearing Corporation of India (CCIL).** Secondary market transactions in Government of India dated securities (G-Secs) and Treasury Bills are aggregated at the end of every trading session. FBIL fits a smooth mathematical curve through traded prices and yields, publishing the benchmark curve each evening. Unlike macro surveys, these yields are market-clearing prices reflecting real capital commitments, not revised statistical estimates.

---

## What the Slope Cannot Tell You

- **A thermometer, not a forecast.** An inverted or flat curve reflects what traders are paying to hedge or position today. It does not guarantee an economic slump or an imminent central bank rate cut.
- **Policy intervention at the short end.** The 1-year rate is heavily steered by the Reserve Bank of India's policy repo rate and near-term liquidity operations. A jump in short yields often reflects cash friction rather than long-term pessimism.
- **Global capital flows.** Foreign buying or statutory liquidity requirements from domestic institutions can pin down 10-year yields regardless of local economic views, warping the slope.
- **Non-parallel shifts.** The entire curve can shift upward or downward together without changing the spread at all. A 70 bps spread at 4% yields feels very different from a 70 bps spread at 8% yields.

---

## Back to the Balcony

Varun looks back at the 70 basis point difference on his screen. "So a 0.70 percentage point gap isn't a broken bond market. It just shows the current balance between short-term cash tightness and long-term appetite." Meera smiles. "It tells us what time costs today, not what the RBI will do next year."

---

## One Question to Keep

*When someone cites a flat or steep yield curve, are they reading today's cost of capital or pretending it can predict the future?*

**Honest reflection:** The yield curve cleanly measures the price of time across maturities right now, describing where buyers and sellers settled today rather than what economic weather will arrive tomorrow.

**See it on the terminal:** [Yield curve](/economy/)

---

## Check Yourself

**1. What does a yield curve display?**

- **A.** The historical price chart of a single 10-year government bond over a decade
- **B.** A comparison of dividends paid by different equity sectors
- **C.** The annual yields of bonds from the same borrower across varying maturities at a single point in time
- **D.** The difference between bank deposit interest rates and national inflation

<details><summary>Show answer</summary>

**C. The annual yields of bonds from the same borrower across varying maturities at a single point in time** — A yield curve plots the yields of bonds from the same issuer (usually the sovereign government) across different maturities on a specific day.

</details>

**2. If the 10-year G-Sec yield is 7.20% and the 1-year paper yields 6.50%, what is the 10Y − 1Y spread?**

- **A.** +0.70 percentage points (70 bps)
- **B.** +1.20 percentage points (120 bps)
- **C.** −0.70 percentage points (−70 bps)
- **D.** +13.70 percentage points

<details><summary>Show answer</summary>

**A. +0.70 percentage points (70 bps)** — Subtracting 6.50% from 7.20% gives +0.70 percentage points, or 70 basis points.

</details>

**3. Which organization in India compiles and publishes the official daily benchmark sovereign yield curve from trade data?**

- **A.** Association of Mutual Funds in India (AMFI)
- **B.** Financial Benchmark India Private Limited (FBIL)
- **C.** Insolvency and Bankruptcy Board of India (IBBI)
- **D.** Ministry of Statistics and Programme Implementation (MoSPI)

<details><summary>Show answer</summary>

**B. Financial Benchmark India Private Limited (FBIL)** — FBIL computes and publishes the benchmark yield curve each evening using secondary market transaction data from CCIL.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Yield Curve](/glossary/#yield-curve) · [G-Sec](/glossary/#g-sec) · [Basis Points](/glossary/#basis-points) · [Term Spread](/glossary/#term-spread) · [Inverted Yield Curve](/glossary/#inverted-yield-curve) · [Treasury Bill](/glossary/#treasury-bill)
