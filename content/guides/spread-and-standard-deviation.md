---
title: "Spread and Standard Deviation: How Much Numbers Vary"
slug: "spread-and-standard-deviation"
description: "How range, variance, and standard deviation measure the spread of data around an average, explained step by step with everyday numbers."
lang: "en"
track: "Statistics for Market Data"
domain: "concepts"
level: "foundation"
last_reviewed: "2026-12-10"
also_covers: ["Range and Variance Basics", "Measuring Data Dispersion", "How Wide Numbers Spread"]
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

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/spread-and-standard-deviation.en.svg" alt="Four sequential steps to compute standard deviation: find deviations, square them, calculate variance, and take the square root." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>From raw deviations to the final measure in original units</figcaption>
</figure>

- **Outlier sensitivity.** Because distances are squared before averaging, a single extreme number pulls the standard deviation upward far more violently than an everyday fluctuation.
- **Symmetry assumption.** Standard deviation treats swings above the average and swings below the average as equally wide, but real-world data like stock market crashes or hospital queues often slant heavily in one direction.
- **Ignoring the average scale.** A standard deviation of ₹10 is massive if an item costs ₹20, but negligible if an item costs ₹1,00,000; spread must always be read in context of the baseline level.
- **Masking the pattern.** Two datasets can share the exact same standard deviation while having completely different shapes, such as a smooth cluster versus two separate clumps.

Vikram looks at the numbers on Meera's napkin. "Route A has a standard deviation of about 1.4 minutes, while Route B swings by 14 minutes."

Meera puts her pen down. "Both routes take 30 minutes on average, but Route B has ten times the spread."

"Which means on Route B," Vikram laughs, "an average day is a day that never actually happens."

When an average looks manageable, how wide is the standard deviation around that middle mark?

Standard deviation measures how widely historical numbers spread around their average, but it cannot guarantee that tomorrow's reality will stay within past boundaries.
