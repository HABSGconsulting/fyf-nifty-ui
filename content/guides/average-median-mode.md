---
title: "Average, Median and Mode: Which ‘Typical’ Do You Mean?"
slug: "average-median-mode"
description: "Three ways to describe a typical value, how extreme outliers pull the arithmetic mean, and when the median gives a truer picture."
lang: "en"
---

# Average, Median and Mode: Which ‘Typical’ Do You Mean?

*By the end of this guide, you will know the difference between the mean, median, and mode, why extreme outliers distort everyday averages, and how to spot which summary number to trust.*

At an apartment society meeting, Dev reads out a notice: "The average monthly income of residents in our block is ₹1,20,000." Priya looks around the room in surprise. "Almost everyone here is a junior teacher or bank clerk earning around ₹40,000. Who is making ₹1,20,000?"

Dev points to the top floor penthouse. "The industrialist who bought three combined flats last year."

A single outsized number can pull a standard average skyward. When that happens, the headline number ceases to represent almost anyone in the room.

## Three Different Mirrors

**Every time someone says "typical," they are choosing one of three mathematical tools to summarize a group of numbers.** Those three tools are the mean, the median, and the mode. Each looks at the same collection of facts through a different lens, and each can produce a drastically different answer.

- **Mean (arithmetic average):** You add up all the values and divide by the count of items. It gives every single rupee equal mathematical weight.
- **Median (the middle checkpoint):** You sort all values from smallest to largest and pick the exact middle one. Half the group sits below it; half sits above it.
- **Mode (the crowd favourite):** The single value that appears most often on the list.

When data forms a neat, balanced spread, all three sit close together. But real financial life—salaries, house prices, P/E ratios, and portfolio drawdowns—is rarely balanced.

---

## The Penthouse Effect

**The arithmetic mean is fragile because a single extreme outlier drags it along.** Consider five residents in Dev's society (*illustration only*):

| Resident | Monthly Income (₹) |
| --- | --- |
| Resident 1 | 30,000 |
| Resident 2 | 40,000 |
| Resident 3 | 40,000 |
| Resident 4 | 50,000 |
| Resident 5 (Penthouse) | 4,40,000 |

Let us run the three tools across this group:

- **The Mean:** Add all five: ₹30,000 + ₹40,000 + ₹40,000 + ₹50,000 + ₹4,40,000 = ₹6,00,000. Divide by 5, and the mean is **₹1,20,000**.
- **The Median:** Line them up in order: 30,000, 40,000, **40,000**, 50,000, 4,40,000. The middle value is **₹40,000**.
- **The Mode:** The number that repeats most often is **₹40,000** (appearing twice).

Notice the disconnect: four out of five residents earn less than half the "average" of ₹1,20,000. If an outsider uses the mean to gauge whether residents can afford a luxury lift upgrade, they will badly misjudge four families out of five. The median of ₹40,000 represents the typical resident far better because the billionaire penthouse cannot pull the middle position.

---

## Symmetrical Bells vs Tilted Slopes

**When data is symmetrical, the mean and median agree; when data is skewed, the mean runs toward the long tail.** In a classic symmetric bell curve—such as adult heights—the average matches the median closely. Very few people are three metres tall, and nobody is zero metres tall.

Money, however, has a hard floor at zero and an unbounded ceiling. One company in an index can earn ten times more than the rest, or trade at a multiple that stretches far into triple digits. Because positive values can stretch toward infinity while negative values cannot fall below zero, financial distributions are heavily skewed to the right.

*Rule of thumb: when the mean is noticeably higher than the median, a few high outliers are tugging the leash. When the mean is noticeably lower, large negative outliers are pulling it down.*

---

## When to Use Which Tool

**The right metric depends on whether you care about the aggregate total or the ordinary participant.** If the government wants to calculate total income tax collections from the building, the mean matters: 5 residents × ₹1,20,000 mean gives the true total pool of ₹6,00,000. The tax department taxes every rupee, regardless of whose pocket it sits in.

But if you want to know what a representative resident actually experiences, the median is indispensable. It ignores whether Resident 5 earns ₹4,40,000 or ₹44,00,000—the median remains ₹40,000 either way.

- **Skewed financial ratios.** When tracking index valuation, a handful of loss-making or ultra-expensive firms can distort the arithmetic average P/E. A median P/E protects against these isolated distortions.
- **Bimodal splits.** If half a class scores 20% and the other half scores 90%, the average score is 55%. Yet not a single student actually scored near 55%. The mean invents a middle that nobody lives in.
- **Zero dispersion context.** A median of ₹50,000 could describe five people earning exactly ₹50,000, or people earning ₹10,000, ₹20,000, ₹50,000, ₹90,000, and ₹5,00,000. A single summary number never reveals the width of the spread underneath.

Dev crosses out the headline on the society noticeboard and writes two lines instead.

"Mean income: ₹1,20,000. Median income: ₹40,000."

Priya nods. "Now everyone sees both truths: the total wealth in the building, and the actual life of four out of five families."

When someone quotes an average, did a few extreme outliers build that number, and what does the median say instead?

While summary numbers conveniently compress disparate lives or market data into a single digit that reveals the centre of gravity, they cannot tell you whether anyone inside that group actually resembles the average.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" style="width:100%;height:auto;display:block;border-radius:14px;">
<rect x="16" y="16" width="928" height="508" rx="18" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="1.5"/>
  <text x="480.0" y="58.0" fill="#1E293B" font-size="24" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="title"><tspan x="480.0" dy="0.0">Mean vs Median in Skewed Income Data (₹)</tspan></text>
  
<text x="332.0" y="167.7" fill="#1E293B" font-size="14" font-weight="700" text-anchor="end" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="332.0" dy="0.0">Mode (Most Common)</tspan></text>
  <rect x="348.0" y="148.7" width="160.0" height="38.0" rx="8" fill="#0F766E"/>
  <text x="518.0" y="167.7" fill="#0F766E" font-size="15" font-weight="800" text-anchor="start" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="518.0" dy="0.0">40000</tspan></text>
  <text x="332.0" y="299.0" fill="#1E293B" font-size="14" font-weight="700" text-anchor="end" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="332.0" dy="0.0">Median (Middle Value)</tspan></text>
  <rect x="348.0" y="280.0" width="160.0" height="38.0" rx="8" fill="#C2410C"/>
  <text x="518.0" y="299.0" fill="#C2410C" font-size="15" font-weight="800" text-anchor="start" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="518.0" dy="0.0">40000</tspan></text>
  <text x="332.0" y="430.3" fill="#1E293B" font-size="14" font-weight="700" text-anchor="end" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="332.0" dy="0.0">Mean (Arithmetic Average)</tspan></text>
  <rect x="348.0" y="411.3" width="480.0" height="38.0" rx="8" fill="#3730A3"/>
  <text x="838.0" y="430.3" fill="#3730A3" font-size="15" font-weight="800" text-anchor="start" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="838.0" dy="0.0">120000</tspan></text>
</svg>

*How a single large outlier pulls the arithmetic mean far above the median and mode.*

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/average-median-mode.en.svg" alt="Comparison of monthly income metrics showing how the mean reaches 120000 rupees while the median and mode remain at 40000 rupees." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>How one extreme outlier skews the arithmetic mean vs median</figcaption>
</figure>
