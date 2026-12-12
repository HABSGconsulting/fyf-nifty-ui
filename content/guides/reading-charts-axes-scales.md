---
title: "Reading a Chart: Axes, Scales and Time Windows"
slug: "reading-charts-axes-scales"
description: "How linear vs log scales, truncated vertical axes, and arbitrary start dates reshape chart lines, and how to read the underlying data with clear eyes."
lang: "en"
track: "Statistics for Market Data"
domain: "concepts"
level: "foundation"
last_reviewed: "2026-12-10"
also_covers: ["Linear vs Logarithmic Chart Scale", "Truncated Y-Axis Misleading Charts", "Choosing Chart Time Windows"]
---

# Reading a Chart: Axes, Scales and Time Windows

*By the end of this guide, you will know how vertical scale choices and start dates change the visual story of a chart, and how to inspect the axes before believing the slope.*

Divya tilts her phone to show her colleague Vikram a financial news graphic. "Look at this steep plunge," she says. "It looks like a total collapse." Vikram peers at the vertical axis. "Wait. The axis starts at 98 and stops at 100."

A tiny fluctuation can masquerade as a catastrophic drop if the axis cuts off the floor. Before you react to the slope, you have to read the frame.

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

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/reading-charts-axes-scales.en.svg" alt="Visual drop of a 2 percent index change on a full 0 to 100 axis versus a truncated 97 to 100 axis." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>A 2% index drop takes over 2/3 of the frame when truncated</figcaption>
</figure>

- **Visual slope is not percentage volatility.** A wide, short aspect ratio makes wild price swings look gentle, while a tall, narrow aspect ratio makes gentle fluctuations look frantic.
- **Zero-baselines are not universal rules for line charts.** Forcing a zero floor on bond yields or currency rates hides meaningful macroeconomic shifts; the danger is forgetting to check whether zero is present.
- **Log scales hide raw rupee destruction during drawdowns.** While log scales clarify long-term growth rates, a 50% plunge looks visually identical whether you lose ₹5,000 or ₹50 lakh.
- **Preset date filters disguise the full path.** Preset buttons like "1 Year" or "Year to Date" choose arbitrary calendar boundaries that may conceal a major cyclical top or bottom resting just outside the frame.

Divya checks the numbers along the vertical edge of her screen. "So a drop from 100 to 98 took up two-thirds of the screen simply because the designer set the bottom at 97." Vikram nods. "Change the frame, and you change the panic."

Before I react to how steep the line looks, where do the axes start, and what do the scale ticks actually measure?

Because a chart's visual slope is merely an artifact of axis boundaries, aspect ratio, and scale type, accurately reading data requires checking the numbers printed on the rulers rather than trusting the emotional impression of the line.
