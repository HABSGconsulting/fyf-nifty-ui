---
title: "Credit Spreads: How Corporate Bonds Are Paid for Risk"
slug: "credit-spreads-explained"
description: "Why a corporate bond yields more than a government bond, what a credit spread measures, and what widening spreads reveal about market stress."
canonical: "https://markets.fundyourfreedom.in/guides/credit-spreads-explained/"
domain: "data"
track: "Interest Rates and Bonds"
level: "applied"
prerequisites: []
also_covers: ["AAA vs AA Corporate Bond Spreads", "Credit Risk Premium Over G-Secs", "Widening vs Tightening Spreads"]
terminal_section: "Yield curve (optional)"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# Credit Spreads: How Corporate Bonds Are Paid for Risk

*By the end of this guide, you will know why corporate bonds yield more than government debt, how credit spreads are calculated in basis points, and what widening or tightening spreads tell you about market stress.*

Over a mid-morning chai, Taran points to a bond brochure on his phone. "A 10-year corporate bond from a strong firm offers 8.5%, while a 10-year government bond offers 7.0%." Meera sets her cup down. "If they are both rated top-tier, why does the company pay an extra 1.5%?"

No private company can borrow as cheaply as a government that prints its own currency. That extra gap is not a gift—it is the price tag on corporate uncertainty.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Yield Components by Credit Quality">
  <title>Yield Components by Credit Quality</title>
  <desc>Credit spreads stack on top of the sovereign baseline according to credit tier (*illustration only*).</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="credit-spreads-explained-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="credit-spreads-explained-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="credit-spreads-explained-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="credit-spreads-explained-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="credit-spreads-explained-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="credit-spreads-explained-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#credit-spreads-explained-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#credit-spreads-explained-en__blurShadow)"/>
  </g>

  <g id="credit-spreads-explained-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Yield Components by Credit Quality</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="447" y="474" width="198" height="316" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="546" y="454" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">7</text><text x="546" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">10-Year G-Sec</text></g><g><rect x="861" y="407" width="198" height="383" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="960" y="387" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">8.5</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">10-Year AAA Corporate</text></g><g><rect x="1274" y="370" width="198" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1373" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">9.3</text><text x="1373" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">10-Year AA Corporate</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Credit spreads stack on top of the sovereign baseline according to credit tier (*illustration only*).</figcaption>
</figure>

## The Sovereign Benchmark

**A credit spread is the extra yield an investor demands to hold a corporate bond instead of a government security of identical maturity.**

When the central government borrows money through government securities (G-Secs), investors treat the repayment as sovereign debt backed by the state's power to tax and issue legal tender. A private company—no matter how profitable or respected—carries genuine business risks. Revenues can fall, industries can change, and companies can face liquidity crunches or default.

To entice you to lend them ₹1 lakh instead of placing it in a sovereign bond, a private borrower must offer extra yield. That extra yield is the credit spread, also known as the credit risk premium.

---

## Measuring the Spread in Basis Points

**Bond markets measure credit spreads in basis points, where one percentage point equals 100 basis points.**

Take two 10-year bonds (*illustration only*):
- 10-year Government Benchmark Yield: 7.00%
- 10-year AAA-rated Corporate Bond Yield: 8.50%

The credit spread is: 8.50% − 7.00% = 1.50 percentage points, or 150 basis points (bps).

Credit ratings create layers of spreads. A top-tier AAA company might borrow at 8.50% (a 150 bps spread over sovereign debt). A mid-tier AA-rated company with higher financial leverage might need to offer 9.30% for the same ten-year term:
- 10-year AA Corporate Bond Yield: 9.30%
- Spread over sovereign debt: 9.30% − 7.00% = 2.30 percentage points, or 230 bps.
- Rating gap between AA and AAA: 9.30% − 8.50% = 0.80 percentage points, or 80 bps.

*For the curious: credit spreads also compensate for lower liquidity. G-Secs trade in huge daily volumes on active order books, whereas corporate bonds trade infrequently. Part of the spread covers the friction of selling in a hurry.*

---

## Widening vs Tightening Spreads

**Credit spreads expand when investors worry about corporate defaults and contract when investors feel confident.**

Spreads are not fixed. They fluctuate daily based on perceived risk:
- **Widening spreads:** When the economy slows or banking liquidity tightens, investors worry that corporate profits will weaken. They demand higher compensation to hold corporate debt. If the 10-year G-Sec sits at 7.00% while the AAA yield rises to 8.90%, the spread widens to 190 bps. Widening signals rising credit stress.
- **Tightening spreads:** During broad economic optimism, investors feel comfortable taking credit risk. Competition to buy bonds drives corporate yields down relative to G-Secs. If the AAA yield falls to 8.00% while the G-Sec stays at 7.00%, the spread narrows to 100 bps. Tightening signals calm, risk-seeking conditions.

| Market Mood | Sovereign Yield | AAA Yield | Spread (bps) | Signal |
| --- | --- | --- | --- | --- |
| Optimistic | 7.00% | 8.00% | 100 bps | Tightening (low perceived risk) |
| Baseline | 7.00% | 8.50% | 150 bps | Normal conditions |
| Stressed | 7.00% | 8.90% | 190 bps | Widening (rising caution) |

*All figures are for illustration only.*

---

## How the Number Is Made

**Financial Benchmarks India Private Limited (FBIL) publishes daily corporate bond yield matrices and benchmark G-Sec curves.**

FBIL calculates benchmark yield curves every business day after market close. The sovereign curve uses actual secondary market trades reported on the NDS-OM platform. For corporate bonds, FBIL gathers reported trades from domestic exchange reporting platforms and polls primary market participants across rating categories and tenors.

Because many corporate bonds do not trade every single day, the published spreads reflect a combination of traded yields and matrix pricing models. Once published each evening, daily benchmark curves are final and rarely revised retroactively.

---

## What Credit Spreads Cannot Tell You

- **Credit risk is not the only driver.** A corporate spread bundles default risk, tax differentials, and liquidity risk into one number. A wider spread often reflects illiquidity rather than imminent default.
- **Spreads can widen while yields fall.** If the sovereign yield drops from 7.00% to 5.50% during a rate-cut cycle, but a corporate bond yield slips only to 7.20%, the absolute corporate yield fell, but the spread widened from 150 bps to 170 bps.
- **Rating agencies lag the market.** An agency rating can remain unchanged even after bond market participants have already dumped the bond, widening its spread well ahead of an official downgrade.

---

## Back to the Tea Break

Meera picks up the brochure again. "So the extra 1.5% is 150 basis points. It pays the investor for business risk and for being harder to trade than a sovereign bond." Taran nods. "And if that gap jumps to 200 basis points next month, the market is bracing for bad weather."

---

## One Question to Keep

*When a bond yields more than the sovereign curve, what part of the extra yield pays for default risk and what part pays for poor liquidity?*

**Honest reflection:** Credit spreads show how much extra compensation investors demand for business risk today, but they cannot prevent sudden defaults or ensure liquidity when conditions turn stormy.

**See it on the terminal:** [Yield curve (optional)](/economy/)

---

## Check Yourself

**1. If a 5-year G-Sec yields 7.10% and a 5-year corporate bond yields 8.60%, what is the credit spread?**

- **A.** 150 basis points
- **B.** 15 basis points
- **C.** 860 basis points
- **D.** 710 basis points

<details><summary>Show answer</summary>

**A. 150 basis points** — 8.60% − 7.10% = 1.50 percentage points. Since 1 percentage point equals 100 basis points, 1.50 percentage points equals 150 basis points.

</details>

**2. What typically causes corporate bond credit spreads to widen across the entire market?**

- **A.** A sudden economic boom where corporate profits reach all-time highs
- **B.** Rising economic uncertainty and tighter liquidity making investors more cautious about default
- **C.** A government decision to guarantee all private debt repayments
- **D.** A sharp increase in the number of daily trades in corporate bonds

<details><summary>Show answer</summary>

**B. Rising economic uncertainty and tighter liquidity making investors more cautious about default** — When investors foresee rising defaults or face tight market liquidity, they demand a larger risk premium over sovereign debt, causing spreads to widen.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Credit Spread](/glossary/#credit-spread) · [Basis Point](/glossary/#basis-point) · [Government Security (G-Sec)](/glossary/#government-security) · [Credit Rating](/glossary/#credit-rating) · [Liquidity Risk](/glossary/#liquidity-risk) · [Benchmark Yield](/glossary/#benchmark-yield)
