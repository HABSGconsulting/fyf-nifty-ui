---
title: "Percentiles, Quartiles and Ranges"
slug: "percentiles-quartiles-ranges"
description: "What 'higher than 80% of the last 10 years' means, how to slice historical data into quartiles, and how to read a range of market outcomes."
lang: "en"
---

# Percentiles, Quartiles and Ranges

*By the end of this guide, you will know what a percentile rank actually tells you, how quartiles split a spread of historical data, and how to read ranges without confusing rank with magnitude.*

At an afternoon tea break, Vikram glances at a financial app on his phone. "A valuation metric sits at the 80th percentile of the last ten years," he says. "Does that mean the market is 80% overvalued?"

Tanya shakes her head. "No. It means that out of past daily readings, 80% were lower than today."

A percentile is a rank in a line, not a percentage markup on a price tag. Confusing the two turns a simple ranking into a false panic.

## Standing in a Line of 100 Days

**A percentile tells you what share of historical observations fell below a specific reading.** Imagine lining up 100 daily readings of any market metric from the lowest on the far left to the highest on the far right. Each spot in line is a percentile.

If today's reading sits at the 80th percentile, exactly 80 of those 100 past days saw lower numbers, while 20 saw higher numbers. It describes order, not distance. A stock index at the 80th percentile is not 80% more expensive than its average; it merely ranks above four-fifths of the sample.

*For the curious: the 50th percentile is the median. Half of all historical observations sat below it, and half sat above it.*

---

## Cutting History Into Four Baskets: The Quartiles

**Quartiles divide an ordered dataset into four equal quarters using three cut-off points.** Analysts use quartiles because they immediately show whether a number is unusually quiet, typical, or stretched without getting distracted by a single freak high or low.

- **First Quartile (Q1 or 25th percentile):** One-quarter of past readings fell below this line.
- **Second Quartile (Q2 or 50th percentile):** The middle reading, identical to the median.
- **Third Quartile (Q3 or 75th percentile):** Three-quarters of past readings fell below this line.

Here is an invented set of 100 daily price-to-earnings readings to show how the slices work (*illustration only*):

| Level | Value | Meaning |
| --- | --- | --- |
| Minimum | 12 | The lowest reading in the sample |
| 25th Percentile (Q1) | 16 | 25% of past days were at or below 16 |
| 50th Percentile (Median) | 20 | Half of past days were below 20; half above |
| 75th Percentile (Q3) | 24 | 75% of past days were at or below 24 |
| Maximum | 32 | The highest reading in the sample |

---

## Range and the Middle Fifty

**The full range is the gap between the absolute extremes, while the interquartile range captures the middle half of normal life.** The total range in our illustrative table runs from 12 to 32, a span of 20 points (32 − 12). But full ranges are easily distorted by one panic low or one bubble peak.

To see where typical days clustered, subtract Q1 from Q3. In this example, the interquartile range spans 8 points (24 − 16). That 8-point corridor holds the middle 50% of history. If today's reading sits between 16 and 24, it sits squarely inside the zone where the market spent half its time.

---

## Dense Centers and Stretched Tails

**Percentiles space out evenly in count, but the underlying numbers cluster tightly in the middle and stretch wide at the edges.** Moving from the 50th percentile to the 60th percentile might require a tiny move of just 1 point. But moving from the 89th percentile to the 99th percentile might require a massive leap of 6 points.

A percentile tells you how rare a reading is, not how many rupees or valuation points separate it from the neighbor next door.

- **Rank is not magnitude.** Moving from the 80th percentile to the 90th percentile does not mean valuations rose 10%. It only means another slice of history was crossed, even if the underlying number barely shifted.
- **The lookback window defines the rank.** A reading that ranks at the 85th percentile over a quiet 3-year window might rank at the 55th percentile over a volatile 10-year period that included severe crashes and bubbles.
- **History is not a ceiling.** Reaching the 95th percentile does not mean a number cannot climb higher. It only records what happened within the recorded sample, not what is possible in the future.
- **Clusters fool the eye.** Because market metrics often hover around a central zone, dozens of daily readings can share almost identical values while spanning wide percentile bands.

Vikram looks down at the table on his phone screen. "So being at the 80th percentile just means four out of five historical days had a lower number than today."

Tanya sips her tea. "Exactly. It tells you where today stands in the lineup, not that the market is about to tumble 80%."

When a chart highlights an extreme percentile, how long was the lookback window, and how wide is the actual numerical gap from the median?

Percentile ranks provide valuable historical perspective on where today sits relative to the past, but they cannot tell you if those patterns will persist or signal whether a high ranking will revert or climb even higher.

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
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Illustrative Distribution of 100 Historical Readings</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="405" y="580" width="119" height="210" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="464" y="560" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">16</text><text x="464" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Min to Q1 (Bottom 25%)</text></g><g><rect x="653" y="528" width="119" height="262" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="712" y="508" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">20</text><text x="712" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Q1 to Median (IQR Lower)</text></g><g><rect x="901" y="475" width="119" height="315" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="960" y="455" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">24</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Median to Q3 (IQR Upper)</text></g><g><rect x="1149" y="449" width="119" height="341" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1208" y="429" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">26</text><text x="1208" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Q3 to 80th Pct</text></g><g><rect x="1397" y="370" width="119" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.95s;"/><text x="1456" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:2.20s;">32</text><text x="1456" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">80th Pct to Max</text></g>
  </g>
</svg>

*How historical observations split into quartiles and percentiles across an illustrative range.*
