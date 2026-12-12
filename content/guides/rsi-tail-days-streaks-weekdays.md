---
title: "RSI, Tail Days, Streaks and Weekday Claims"
slug: "rsi-tail-days-streaks-weekdays"
description: "How to test a claim like 'Mondays are bad for the market,' and what RSI, streaks and 2% days do and do not tell you, with the sample size shown each time."
canonical: "https://markets.fundyourfreedom.in/guides/rsi-tail-days-streaks-weekdays/"
track: "Charts"
terminal_section: "Streaks & Dispersion"
terminal_anchor: "/#streaksGrid"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["probability-plain-words", "fat-tails-and-skew", "samples-windows-overlap"]
also_covers: ["Relative Strength Index (RSI)", "2% Tail Days & Winning Streaks", "Day-of-Week Market Myths"]
---

# RSI, Tail Days, Streaks and Weekday Claims

*By the end of this guide, you will know how to test a claim like "Mondays are bad for the market," what RSI, streaks and 2% days do and do not tell you, and why sample size matters in every one of them.*

Rhea sees a reel: "Mondays are bad for the market." Her friend Kunal says, "Check it. How many Mondays, and what happened?"

Everything below uses 231 daily steps of the Nifty 50 from 1 January to 9 December 2026. That is one year, so every number is a description, not a rule. "Bad" could mean fewer up days, a negative average return or bigger falls, so the table shows all three.

---

## Testing the Reel

| Weekday | Days counted | Up days | Average return | Average size of move |
| --- | --- | --- | --- | --- |
| Monday | 47 | 57% | +0.01% | 0.85% |
| Tuesday | 43 | 42% | +0.03% | 0.68% |
| Wednesday | 49 | 53% | +0.13% | 0.71% |
| Thursday | 45 | 49% | −0.08% | 0.66% |
| Friday | 45 | 53% | −0.04% | 0.74% |

*Two special Sunday sessions are left out. Two of the 47 Mondays (2 February and 9 November) follow a Sunday session, so their steps were not measured against Friday. The size of a move ignores direction.*

Mondays were up on 57% of days, and their average return was about zero, so the reel's claim did not show up in 2026. Mondays also had the largest average move, which could be the weekend gap or chance.

**Pick the weakest of five weekdays and it will look bad.** Tuesday's 42% up days (18 of 43) is the same kind of noise: its 95% range runs from roughly 28% to 57%.

Randomly shuffling the weekday labels across the same 229 days gives a best-to-worst gap as large as this one (Monday 57% against Tuesday 42%) more than half the time. Monday's up-rate was 56% in the first half of the year and 59% in the second. One year can't show a weekday pattern, and it can't rule one out either.

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">

<figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Comparing percentage of positive closing days across weekdays in the 2026 sample: variation sits within normal statistical noise.</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## Streaks Happen by Chance

**A streak is a run of consecutive up days or down days.** In 2026 the longest up run was 7 days, and so was the longest down run.

That sounds striking, but chance does the same. Simulating a coin flipped 231 times with the same 51% chance of heads, the longest run lands between 6 and 12 in 90% of tries, with a median of 8. So a 7-day run is ordinary. A streak says what happened, not what comes next.

---

## Tail Days Come in Clusters

**A tail day here is a day when the Nifty's close moved more than 2% either way.** There were 11 of them in 231 steps, or about 5%.

Nine fell within two windows: six between 13 March and 8 April, and three in November. Three of the 11 were Mondays, against about a fifth of all sessions being Mondays, so there is no sign that tail days favour any weekday.

---

## RSI as a Speed Reading

**RSI (the relative strength index) measures how lopsided the last 14 days of moves were.** It compares the average gain per day with the average loss per day, counting down days as zero gain and up days as zero loss. RSI = 100 − 100 ÷ (1 + average gain ÷ average loss).

Equal gains and losses give 50. A reading of 70 means the average gain was about 2.3 times the average loss. A reading of 30 means the opposite. The 70 and 30 lines are common charting conventions, and nothing special happens at them.

Over the last 14 steps to 9 December 2026, the simple version works out like this: average gain about 140 points a day, average loss about 88 points, so RSI is about 62. The smoothed version most charts use gives about 65. Either way, the recent 14 days leaned upward.

Across 218 daily readings in 2026, RSI was above 70 on 15 days (7%) and below 30 on 24 days (11%). Those counts describe the year. They don't say what came after.

---

## Keeping Them in Proportion

**None of these tools times anything.** A weekday up-rate, a streak length, a tail-day count or an RSI value describes past moves. Each needs its sample size next to it, and each can look meaningful on a short history.

---

## For the Curious

The up-rate ranges are Wilson 95% intervals (Tuesday 18 of 43). The weekday shuffle and the streak simulation used at least 20,000 runs, the streak one with an up-day probability of 0.506. The smoothed RSI uses Wilder's method: each new average = (previous average × 13 + new value) ÷ 14. Data are 232 daily closes from a market-data feed retrieved on 9 December 2026, with the trading calendar matched to the feed's gaps. They may differ slightly from NSE's official series.

---

## Back to the Reel

Rhea shows Kunal the table. "Forty-seven Mondays, up 57% of the time," she says. "The reel gave no sample size and no year."

Kunal nods. "So one year doesn't support the claim, and one year can't settle it."

---

## One Question to Keep

*When someone claims a weekday, streak, or indicator predicts the market, how many days did they count — and would random chance look similar?*

**Honest reflection:** Weekday win-rates, streaks, tail-day counts, and RSI describe past sessions; none of them predicts the next session.

**See it on the terminal:** [Streaks & Dispersion](/#streaksGrid)

---

*This guide is for general educational purposes only. It describes past index moves and chart indicators and does not predict prices or constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [How to Read the Waterfall Calendar, Bridges and Moving Averages](/guides/waterfall-calendar-bridges-moving-averages/) · [Why the Best and Worst Market Days Often Cluster Together](/guides/cost-of-missing-best-days/)
- **Glossary Terms:** [RSI](/glossary/#rsi) · [Tail Day](/glossary/#tail-day) · [Sample Size](/glossary/#sample-size)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/rsi-tail-days-streaks-weekdays.en.svg" alt="Bar chart comparing percentage of positive closing days across weekdays for Nifty 50 in 2026, ranging from 42% to 57%." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Percentage of positive sessions across weekdays shows noise, not pattern</figcaption>
</figure>
