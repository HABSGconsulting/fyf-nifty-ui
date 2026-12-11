---
title: "Reading a Chart: Axes, Scales and Time Windows"
slug: "reading-charts-axes-scales"
description: "How linear vs log scales, truncated vertical axes, and arbitrary start dates reshape chart lines, and how to read the underlying data with clear eyes."
canonical: "https://markets.fundyourfreedom.in/guides/reading-charts-axes-scales/"
domain: "concepts"
track: "Statistics for Market Data"
level: "foundation"
prerequisites: []
also_covers: ["Linear vs Logarithmic Chart Scale", "Truncated Y-Axis Misleading Charts", "Choosing Chart Time Windows"]
terminal_section: "Guides Hub"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# Reading a Chart: Axes, Scales and Time Windows

*By the end of this guide, you will know how vertical scale choices and start dates change the visual story of a chart, and how to inspect the axes before believing the slope.*

Divya tilts her phone to show her colleague Vikram a financial news graphic. "Look at this steep plunge," she says. "It looks like a total collapse." Vikram peers at the vertical axis. "Wait. The axis starts at 98 and stops at 100."

A tiny fluctuation can masquerade as a catastrophic drop if the axis cuts off the floor. Before you react to the slope, you have to read the frame.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Chart Framing: Scale and Axis Tradeoffs">
  <title>Chart Framing: Scale and Axis Tradeoffs</title>
  <desc>Comparing common chart construction choices, what they emphasize, and how they can mislead.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="reading-charts-axes-scales-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="reading-charts-axes-scales-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="reading-charts-axes-scales-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="reading-charts-axes-scales-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="reading-charts-axes-scales-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="reading-charts-axes-scales-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#reading-charts-axes-scales-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#reading-charts-axes-scales-en__blurShadow)"/>
  </g>

  <g id="reading-charts-axes-scales-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Chart Framing: Scale and Axis Tradeoffs</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.45s;"><rect x="210" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><rect x="210" y="290" width="710" height="82" rx="24" fill="#0F766E" fill-opacity="0.14"/><text x="565" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#0F766E"></text><circle cx="258" cy="432" r="7" fill="#0F766E"/><text x="282" y="440" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Truncated Y-Axis (Non-Zero Floor): Small, su</text><circle cx="258" cy="518" r="7" fill="#0F766E"/><text x="282" y="526" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Linear Vertical Scale: Absolute rupee or poi</text><circle cx="258" cy="604" r="7" fill="#0F766E"/><text x="282" y="612" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Logarithmic Vertical Scale: Equal percentage</text><circle cx="258" cy="690" r="7" fill="#0F766E"/><text x="282" y="698" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Selective Time Window: Performance over a sp</text></g>
    <g class="svga-btn" style="animation-delay:0.80s;"><rect x="1000" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><rect x="1000" y="290" width="710" height="82" rx="24" fill="#C2410C" fill-opacity="0.14"/><text x="1355" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#C2410C"></text><circle cx="1048" cy="432" r="7" fill="#C2410C"/><text x="1072" y="440" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Truncated Y-Axis (Non-Zero Floor): Magnifies</text><circle cx="1048" cy="518" r="7" fill="#C2410C"/><text x="1072" y="526" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Linear Vertical Scale: Makes steady compound</text><circle cx="1048" cy="604" r="7" fill="#C2410C"/><text x="1072" y="612" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Logarithmic Vertical Scale: Visually compres</text><circle cx="1048" cy="690" r="7" fill="#C2410C"/><text x="1072" y="698" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Selective Time Window: Hides preceding peaks</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Comparing common chart construction choices, what they emphasize, and how they can mislead.</figcaption>
</figure>

## The Zero Baseline and Truncated Axes

**A truncated vertical axis magnifies tiny ripples into dramatic mountains and cliffs.** When a bar chart or line plot cuts off the baseline rather than starting at zero, small percentage changes look enormous (*illustration only*).

Consider an index level moving from 100 to 98. On a full scale running from 0 to 100, the line dips barely 2% of the frame's height—a modest ripple. Now truncate the vertical axis so it spans only 97 to 100. That identical two-point drop suddenly spans two-thirds of the entire visual chart area. The underlying movement has not changed; the chartmaker simply zoomed in until normal noise looks like an emergency.

| Axis Range | Starting Value | Ending Value | Actual Change | Visual Drop Across Chart Height |
| --- | --- | --- | --- | --- |
| 0 to 100 | 100 | 98 | −2.0% | 2% of vertical frame |
| 97 to 100 | 100 | 98 | −2.0% | 67% of vertical frame |

Truncation is not always dishonest—tracking a currency exchange rate between ₹82 and ₹85 on a scale from ₹0 to ₹100 would turn the line into an unreadable flat wire. But whenever the bottom axis is detached from zero, the steepness of the slope describes the zoom level, not the severity of the real-world shift.

---

## Linear vs Logarithmic: Adding vs Multiplying

**A linear scale treats equal rupee steps identically, while a logarithmic scale treats equal percentage changes identically.** Over long horizons or large price swings, choosing the wrong scale fundamentally distorts visual history.

On a linear vertical axis, the gap between ₹100 and ₹200 is physically identical to the gap between ₹10,000 and ₹10,100. Both represent an absolute increase of ₹100. Yet moving from ₹100 to ₹200 is a 100% gain—a complete doubling of money—while moving from ₹10,000 to ₹10,100 is a 1% gain.

On a logarithmic scale, equal vertical distances represent equal percentage moves (*illustration only*):

- The visual distance from ₹100 to ₹200 (+100%) equals the distance from ₹1,000 to ₹2,000 (+100%).
- A steady 10% annual compound growth traces a straight diagonal line on a log scale.
- That same steady 10% compounding curves exponentially upward into a towering vertical rocket on a linear scale, creating an illusion of accelerating momentum when the underlying rate never accelerated at all.

*For the curious: whenever you view multi-decade compounded growth, a logarithmic scale prevents the most recent years from visually drowning out the earlier history.*

---

## Window Choice and Endpoint Anchoring

**Where a chart starts and stops often controls the emotional narrative more than the line itself.** By cherry-picking the start date—often called endpoint selection or start-date bias—a presenter can make the exact same asset look like a triumph or a disaster.

Suppose an investment experiences a sharp market crash, dropping from ₹100 to ₹60 over six months, followed by a steady recovery to ₹90 over the next two years. If a chart sets its start date at the ₹100 peak, the viewer sees an asset down 10% (from 100 to 90). If the presenter shifts the window forward just six months to start at the ₹60 bottom, the chart displays a soaring 50% gain (from 60 to 90).

Both charts show genuine historical transactions. Neither chart is fabricated. Yet the two windows deliver diametrically opposite emotional verdicts because one anchors to a peak and the other anchors to a trough.

---

## What the Visual Shape Alone Cannot Tell You

- **Visual slope is not percentage volatility.** A wide, short aspect ratio makes wild price swings look gentle, while a tall, narrow aspect ratio makes gentle fluctuations look frantic.
- **Zero-baselines are not universal rules for line charts.** Forcing a zero floor on bond yields or currency rates hides meaningful macroeconomic shifts; the danger is forgetting to check whether zero is present.
- **Log scales hide raw rupee destruction during drawdowns.** While log scales clarify long-term growth rates, a 50% plunge looks visually identical whether you lose ₹5,000 or ₹50 lakh.
- **Preset date filters disguise the full path.** Preset buttons like "1 Year" or "Year to Date" choose arbitrary calendar boundaries that may conceal a major cyclical top or bottom resting just outside the frame.

---

## Back to the Screen

Divya checks the numbers along the vertical edge of her screen. "So a drop from 100 to 98 took up two-thirds of the screen simply because the designer set the bottom at 97." Vikram nods. "Change the frame, and you change the panic."

---

## One Question to Keep

*Before I react to how steep the line looks, where do the axes start, and what do the scale ticks actually measure?*

**Honest reflection:** Because a chart's visual slope is merely an artifact of axis boundaries, aspect ratio, and scale type, accurately reading data requires checking the numbers printed on the rulers rather than trusting the emotional impression of the line.

---

## Check Yourself

**1. Why does a 10% annual compounding growth path look like an upward-curving hockey stick on a linear scale chart?**

- **A.** Because the compound interest rate is secretly accelerating every single year.
- **B.** Because equal rupee increases take up more space at the top of the chart than at the bottom.
- **C.** Because each year's 10% gain adds more absolute rupees than the previous year, and linear scales plot rupee increments equally.
- **D.** Because the chartmaker accidentally applied a truncated vertical axis to the starting date.

<details><summary>Show answer</summary>

**C. Because each year's 10% gain adds more absolute rupees than the previous year, and linear scales plot rupee increments equally.** — On a linear scale, every rupee increment takes the exact same vertical distance. A 10% gain on ₹100 adds ₹10, but a 10% gain on ₹1,000 adds ₹100, which requires ten times the physical vertical height, producing a curve.

</details>

**2. What happens when a chart of an asset moving from ₹100 to ₹98 sets its vertical axis limits between ₹97 and ₹100?**

- **A.** A 2% actual decline visually fills two-thirds (about 67%) of the chart's total vertical height.
- **B.** The asset's actual percentage loss expands mathematically from 2% to 67%.
- **C.** The chart automatically converts the data into a logarithmic compounding curve.
- **D.** The line flattens completely into a horizontal wire because the scale is too narrow.

<details><summary>Show answer</summary>

**A. A 2% actual decline visually fills two-thirds (about 67%) of the chart's total vertical height.** — The asset only lost 2 rupees on 100 (a 2% fall). However, because the vertical frame covers only 3 rupees (from 97 to 100), the 2-rupee loss spans 2 out of 3 visual units (about 67% of the chart height).

</details>

**3. When is a logarithmic vertical scale most helpful when reading investment performance?**

- **A.** When evaluating tiny intraday currency fluctuations that stay within a fraction of a rupee.
- **B.** When comparing multi-year or multi-decade compounding where percentage growth matters more than absolute rupee points.
- **C.** When you want to guarantee that the vertical axis starts firmly at zero.
- **D.** When comparing two assets measured in entirely different currencies on the same axis.

<details><summary>Show answer</summary>

**B. When comparing multi-year or multi-decade compounding where percentage growth matters more than absolute rupee points.** — A logarithmic scale maps equal percentage gains to equal visual heights. This allows a 100% gain thirty years ago to be fairly compared to a 100% gain today without being dwarfed by raw rupee levels.

</details>

**4. How does 'endpoint selection' (choosing start and end dates) distort how an asset's record appears?**

- **A.** It alters the raw daily closing numbers logged by the stock exchange.
- **B.** It forces the software to invert positive returns into negative returns automatically.
- **C.** Starting right after a deep market trough can make a mediocre long-term recovery look like a roaring bull run.
- **D.** It changes the free-float market capitalisation weights of the underlying index constituents.

<details><summary>Show answer</summary>

**C. Starting right after a deep market trough can make a mediocre long-term recovery look like a roaring bull run.** — By shifting the start date from a previous peak to the trough of a crash, the chart measures gains from an unusually depressed starting point, creating an impression of runaway outperformance.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [How to Read Waterfall Calendars, Bridges, and Moving Averages](/guides/waterfall-calendar-bridges-moving-averages/)
- **Glossary Terms:** [Linear Scale](/glossary/#linear-scale) · [Logarithmic Scale](/glossary/#logarithmic-scale) · [Truncated Axis](/glossary/#truncated-axis) · [Endpoint Bias](/glossary/#endpoint-bias) · [Aspect Ratio](/glossary/#aspect-ratio)
