---
title: "Percentiles, Quartiles and Ranges"
slug: "percentiles-quartiles-ranges"
description: "What 'higher than 80% of the last 10 years' means, how to slice historical data into quartiles, and how to read a range of market outcomes."
lang: "en"
track: "Statistics for Market Data"
domain: "concepts"
level: "foundation"
last_reviewed: "2026-12-10"
also_covers: ["10-Year Historical Percentile", "Interquartile Range (IQR)", "Ranking Today Against History"]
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

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/percentiles-quartiles-ranges.en.svg" alt="Comparison table displaying quartile levels, illustrative P/E values, and their ranking interpretations." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>How historical observations split into key benchmark levels</figcaption>
</figure>

- **Rank is not magnitude.** Moving from the 80th percentile to the 90th percentile does not mean valuations rose 10%. It only means another slice of history was crossed, even if the underlying number barely shifted.
- **The lookback window defines the rank.** A reading that ranks at the 85th percentile over a quiet 3-year window might rank at the 55th percentile over a volatile 10-year period that included severe crashes and bubbles.
- **History is not a ceiling.** Reaching the 95th percentile does not mean a number cannot climb higher. It only records what happened within the recorded sample, not what is possible in the future.
- **Clusters fool the eye.** Because market metrics often hover around a central zone, dozens of daily readings can share almost identical values while spanning wide percentile bands.

Vikram looks down at the table on his phone screen. "So being at the 80th percentile just means four out of five historical days had a lower number than today."

Tanya sips her tea. "Exactly. It tells you where today stands in the lineup, not that the market is about to tumble 80%."

When a chart highlights an extreme percentile, how long was the lookback window, and how wide is the actual numerical gap from the median?

Percentile ranks provide valuable historical perspective on where today sits relative to the past, but they cannot tell you if those patterns will persist or signal whether a high ranking will revert or climb even higher.
