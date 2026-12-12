---
title: "How to Read the Waterfall Calendar, Bridges and Moving Averages"
slug: "waterfall-calendar-bridges-moving-averages"
description: "How to read a waterfall calendar and its bridges, why the step after a weekend can look big, and why a 200-day moving average looks almost flat inside a 30-day window."
canonical: "https://markets.fundyourfreedom.in/guides/waterfall-calendar-bridges-moving-averages/"
track: "Charts"
terminal_section: "Waterfall Calendar"
terminal_anchor: "/#waterfallWrap"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["average-median-mode", "reading-charts-axes-scales"]
also_covers: ["200-Day Moving Average (SMA 200)", "Weekend Price Gaps", "Monthly Return Waterfall Charts"]
---

# How to Read the Waterfall Calendar, Bridges and Moving Averages

*By the end of this guide, you will know how to read a waterfall calendar and its bridges, why the step after a weekend can look big, and why a 200-day average looks almost flat inside a 30-day window.*

Neel opens the chart and asks two questions. "Why is there a big step after the weekend? And why is the 200-day line almost flat while the price jumps around?"

---

## How to Read the Waterfall Calendar

**In this guide, a waterfall calendar shows each trading day's close-to-close step as a bar, laid out by calendar date.** An up-step is one colour and a down-step another. The bars add up to the total change over the period.

**A bridge marks the days the market was shut between two bars.** There are three kinds:

- **Weekend bridge:** Saturday and Sunday between Friday and Monday.
- **Holiday bridge:** a market holiday between two trading days.
- **Special-session note:** a weekend or holiday session, such as a Budget Sunday. The bridge is split around it.

A bridge is a reminder that adjacent bars are not equal lengths of calendar time.

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">

<figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How a waterfall calendar bridges non-trading days, and why a 200-day average moves slowly: each new session replaces just 1/200th of the calculation.</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## Steps Add Up

**A close-to-close step is one trading day's close minus the previous trading day's close.** Here is a real example from the Nifty 50:

| Close | Level | Step (points) | Step (%) |
| --- | --- | --- | --- |
| Fri 4 Dec 2026 | 25,698.90 | n/a | n/a |
| Mon 7 Dec | 25,921.20 | +222.30 | +0.87% |
| Tue 8 Dec | 25,935.35 | +14.15 | +0.05% |
| Wed 9 Dec | 25,963.35 | +28.00 | +0.11% |

The three steps add up to +264.45 points, which is exactly 25,963.35 − 25,698.90. Percentages compare better across years.

---

## Why the Step After the Weekend Looks Big

**A weekend step is one trading step that spans three calendar days.** Friday's close to Monday's close covers Saturday and Sunday, when the market was shut. The Monday step is the first chance for the price to reflect anything that happened in between.

Does that make weekend steps bigger? In the Nifty 50 data for September to December 2026, 11 regular Friday-to-Monday steps averaged 1.08% in absolute terms, against 0.77% across all 67 steps. The directions were mixed. With 11 weekends, this is a description of one stretch, not a rule.

---

## What a 200-Day Average Is

**A 200-day simple moving average (SMA 200) is the average of the last 200 closes.** Each trading day, the newest close enters and the oldest leaves.

**Rule of thumb: the line moves by one 200th of the gap between the day that enters and the day that leaves.** If today's close is 2,000 points above the close that drops out, the average rises by only 10 points.

The line also lags. The closes in a 200-day average have an average age of about 100 days, so it reflects the middle of the last 200 days, not today.

---

## Why It Looks Flat in 30 Days

**Over 30 days, only 30 of the 200 closes change.** The other 170 stay in the average. So the line moves slowly even when the price jumps.

A real example from the Nifty 50, using 232 daily closes from a market-data feed (1 January to 9 December 2026, retrieved 9 December 2026):

- Over the 30 sessions to 9 December, the index rose about 14%, from about 22,750 to 25,963. Inside the window it ranged from 22,699 to 26,151.
- Over the same 30 sessions, the SMA 200 went from about 24,084 to about 24,004, a fall of 0.33%.
- Its whole range in that window was about 0.3%, against about 15% for the price.

The line even fell while the price rose. The 30 closes that dropped out (5 January to mid-February) averaged about 25,600. The 30 that entered averaged about 25,065. A higher-priced old stretch left, a lower-priced new stretch came in, and the average edged down.

On a chart scaled to the price, a 0.3% movement looks like a flat line.

---

## Descriptive, Not a Signal

**A moving average describes where prices have been on average.** On 9 December 2026 the Nifty closed about 8% above its roughly 24,000 200-day average. That says where the price sits relative to its own recent history.

It is not a buy or sell signal. This guide doesn't use crossovers, and nothing here says what happens next.

---

## For the Curious

New SMA = old SMA + (new close − oldest close) ÷ 200. Over 30 days, the SMA changes by the sum of 30 such terms. In the example, (25,065 − 25,602) × 30 ÷ 200 ≈ −80 points, which is −0.33% of 24,084.

---

## Back to Neel

Neel looks again. The Monday bar is one step across a weekend bridge. The flat line is 170 closes that stay in the average, plus 30 that changed. "So the line moves slowly because most of it stays put," he says.

---

## One Question to Keep

*When a bar looks tall or a long moving average looks flat, am I checking the bridge behind the bar and how many old closes stay in the average?*

**Honest reflection:** Close-to-close steps, calendar bridges, and moving averages describe where prices have been; they are not buy or sell signals.

**See it on the terminal:** [Waterfall Calendar](/#waterfallWrap)

---

*This guide is for general educational purposes only. It describes how chart elements are calculated and does not predict prices or constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [A Flat Index, an Active Market](/guides/flat-index-active-market/) · [Reading Historical Ranges Without Turning Them Into Forecasts](/guides/reading-historical-ranges/)
- **Glossary Terms:** [Close-to-Close Step](/glossary/#close-to-close) · [Simple Moving Average](/glossary/#sma) · [Weekend Bridge](/glossary/#bridge)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/waterfall-calendar-bridges-moving-averages.en.svg" alt="Anatomy of waterfall steps showing daily returns, weekend bridges across non-trading days, and the slow-moving 200-day average line." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>How non-trading bridges and long moving averages work together</figcaption>
</figure>
