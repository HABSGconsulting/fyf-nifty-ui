---
title: "Spread and Standard Deviation: How Much Numbers Vary"
slug: "spread-and-standard-deviation"
description: "How range, variance, and standard deviation measure the spread of data around an average, explained step by step with everyday numbers."
lang: "en"
---

# Spread and Standard Deviation: How Much Numbers Vary

*By the end of this guide, you will know how to measure the spread of a dataset from scratch, why averages alone mislead, and what standard deviation actually means in plain units.*

Meera checks her commute app over morning chai. "Route A and Route B both average exactly 30 minutes to the office," she tells Vikram.

Vikram grimaces. "Route A always takes between 28 and 32 minutes. Route B takes 10 minutes on a lucky morning and 50 minutes when the junction chokes."

Two routes share the exact same average, but one is predictable while the other routinely disrupts your morning. The average tells you where the centre sits, but tells you nothing about the spread around it.

## The Simplest Measure: Range

**The quickest way to gauge spread is to take the difference between the largest and smallest numbers.** This distance is called the range.

For Route A, the journey spans from 28 to 32 minutes, giving a range of 4 minutes. For Route B, the journey swings from 10 to 50 minutes, giving a range of 40 minutes (*illustration only*). Both averages are 30 minutes, but Route B has ten times the range of Route A.

Range is simple to find, but it has a big weakness. It looks only at the two extreme edges and ignores everything in between. If one single trip takes 90 minutes because of a fallen tree, the entire range blows up, even if every other trip was exactly 30 minutes. To understand the whole journey, we need to measure how far every observation sits from the centre.

---

## Distance From the Centre

**A better measure checks how far each individual number sits from the average.** Take five morning commutes for each route (*illustration only*).

| Day | Route A (minutes) | Route B (minutes) |
| --- | --- | --- |
| Monday | 28 | 10 |
| Tuesday | 29 | 20 |
| Wednesday | 30 | 30 |
| Thursday | 31 | 40 |
| Friday | 32 | 50 |
| **Average (Mean)** | **30** | **30** |

For Route A, the distances from the average of 30 minutes are −2, −1, 0, +1, and +2. For Route B, the distances are −20, −10, 0, +10, and +20.

If you simply add those distances together, the negative distances cancel out the positive distances, leaving zero every single time. That cancellation hides the movement. To stop negative numbers from wiping out positive numbers, statisticians square each distance.

---

## From Squared Gaps to Standard Deviation

**Variance is the average of those squared distances, and standard deviation brings the number back into original units.** Squaring turns every distance positive, but it changes the unit from minutes into "minutes squared", which no one uses in conversation.

To return to plain minutes, you take the square root of the variance. That final number is the standard deviation, often represented by the Greek letter σ.

Here is how the arithmetic works for Route A:

- The distances from 30 are −2, −1, 0, +1, +2.
- Square each distance: 4, 1, 0, 1, 4.
- Sum the squares: 4 + 1 + 0 + 1 + 4 = 10.
- Divide by the 5 days to find the variance: 10 ÷ 5 = 2.
- Take the square root of 2: about 1.41 minutes.

Now look at Route B:

- The distances from 30 are −20, −10, 0, +10, +20.
- Square each distance: 400, 100, 0, 100, 400.
- Sum the squares: 400 + 100 + 0 + 100 + 400 = 1000.
- Divide by the 5 days to find the variance: 1000 ÷ 5 = 200.
- Take the square root of 200: about 14.14 minutes.

*For the curious: dividing by the number of observations gives the population variance. When working with a small sample drawn from a larger universe, textbooks often divide by one less than the count to correct for sample bias.*

- **Outlier sensitivity.** Because distances are squared before averaging, a single extreme number pulls the standard deviation upward far more violently than an everyday fluctuation.
- **Symmetry assumption.** Standard deviation treats swings above the average and swings below the average as equally wide, but real-world data like stock market crashes or hospital queues often slant heavily in one direction.
- **Ignoring the average scale.** A standard deviation of ₹10 is massive if an item costs ₹20, but negligible if an item costs ₹1,00,000; spread must always be read in context of the baseline level.
- **Masking the pattern.** Two datasets can share the exact same standard deviation while having completely different shapes, such as a smooth cluster versus two separate clumps.

Vikram looks at the numbers on Meera's napkin. "Route A has a standard deviation of about 1.4 minutes, while Route B swings by 14 minutes."

Meera puts her pen down. "Both routes take 30 minutes on average, but Route B has ten times the spread."

"Which means on Route B," Vikram laughs, "an average day is a day that never actually happens."

When an average looks manageable, how wide is the standard deviation around that middle mark?

Standard deviation measures how widely historical numbers spread around their average, but it cannot guarantee that tomorrow's reality will stay within past boundaries.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;">
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="fyf_visual__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="fyf_visual__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="fyf_visual__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="fyf_visual__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="fyf_visual__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="fyf_visual__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#fyf_visual__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#fyf_visual__blurShadow)"/>
  </g>

  <g id="fyf_visual__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Spread Comparison: Route A vs Route B</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="421" y="748" width="148" height="42" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="495" y="728" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">4</text><text x="495" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Route A (Range)</text></g><g><rect x="731" y="370" width="148" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="805" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">40</text><text x="805" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Route B (Range)</text></g><g><rect x="1041" y="762" width="148" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1115" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">1.41</text><text x="1115" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Route A (Std Dev)</text></g><g><rect x="1351" y="642" width="148" height="148" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1425" y="622" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">14.14</text><text x="1425" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Route B (Std Dev)</text></g>
  </g>
</svg>

*Comparison of spread across two commute routes sharing an identical 30-minute average.*
