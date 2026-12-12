---
title: "Probability in Plain Words: Odds, Frequency and ‘One in Twenty’"
slug: "probability-plain-words"
description: "What phrases like 'two days in three' or 'one in twenty' really describe, how frequency turns into probability, and why odds never promise a schedule."
lang: "en"
track: "Statistics for Market Data"
domain: "concepts"
level: "foundation"
last_reviewed: "2026-12-10"
also_covers: ["Odds and Relative Frequency", "Base Rates in Market Data", "Probability vs Certainty"]
---

# Probability in Plain Words: Odds, Frequency and ‘One in Twenty’

*By the end of this guide, you will know what probability phrases actually describe in plain English, how to translate frequencies and odds back and forth, and why an unlikely event is never impossible.*

Sharing a cab home, Vikram taps a financial newsletter. "It says a 2% drop is a one-in-twenty-day event, but we just had two in a single week." Divya glances over. "So either the math broke, or one in twenty doesn't mean what you think."

When market commentary quotes odds, it sounds like a train timetable. But probability counts long-run weights, not an orderly queue.

## Three Ways to Say the Same Thing

**A probability simply compares how many ways an event happens against the total number of tries.** In ordinary life and market commentary, people express this single idea in three interchangeable languages: frequencies, percentages, and odds.

Take an event that happens 5 times out of every 100 sessions (*illustration only*):

- **Frequency:** "5 sessions in 100", or simplified to "1 day in 20".
- **Percentage:** 5 ÷ 100 = 5% of trading days.
- **Odds:** 1 to 19 against (1 time it happens for every 19 times it does not).

None of these formats changes the underlying likelihood. If an analyst says "two days in three", they are describing a 66.7% frequency (2 ÷ 3), or odds of 2 to 1 in favour. Switching to plain fractions often cuts through exaggerated claims.

---

## The Memoryless Coin

**A probability describes what happens over a very long run, not what is due on the next turn.** If a balanced coin lands on heads five times in a row, the chance of heads on the sixth toss remains exactly 50%. The coin has no memory, no guilt, and no urge to balance the books.

People often fall into the gambler's fallacy: believing that because an event has not happened recently, it is "due". In financial charts, if a standard daily drop has a base rate of 1 in 20 (a 5% frequency), that does not mean the calendar sets an alarm. A 1-in-20 event can happen on Monday, Tuesday, and then vanish for three months.

Over 1,000 trading sessions, you would still expect roughly 50 such days (1,000 × 0.05). But they arrive in unpredictable clusters rather than evenly spaced appointments.

---

## Base Rates and Rare Outliers

**Before judging any single day's move, you need the base rate—the normal frequency of that event across history.** Without a baseline, numbers sound either terrifying or miraculous.

| Phrase | Equivalent Percentage | Expected in 100 Sessions | Illustrative Market Context |
| --- | --- | --- | --- |
| Two days in three | about 66.7% | about 67 sessions | Normal calm drift within routine noise |
| One day in twenty | 5.0% | 5 sessions | A noticeably sharp daily drop or jump |
| One day in a hundred | 1.0% | 1 session | An outsized shock or major policy reaction |

*All figures are for illustration only.*

Notice that "one in a hundred" is not zero. A standard trading year contains roughly 250 sessions. A 1% event will happen about 2.5 times every year on average (250 × 0.01). If you hold an investment across five years—around 1,250 sessions—a 1-in-100 occurrence will likely cross your path a dozen times.

---

## Odds vs Frequencies in Practice

**Frequencies tell you how often an event arrives; odds weigh the chances of happening against not happening.** Bookmakers and derivative traders frequently quote odds, which trip up casual readers.

If the odds of a market index closing green are 3 to 2:
- The first number (3) is the ways it happens.
- The second number (2) is the ways it fails.
- The total tries equal 3 + 2 = 5.
- The probability is 3 ÷ 5 = 0.60, or 60%.

When you see "10 to 1 against", the chance is not 10%. It is 1 ÷ (10 + 1) = 1 ÷ 11, which is about 9.1%. Converting every quoted odd into a simple percentage prevents mental miscalculations.

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/probability-plain-words.en.svg" alt="Comparison of probability phrases showing their equivalent percentage, frequency in 100 sessions, and typical market context." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>How common expressions translate into percentages and frequency</figcaption>
</figure>

- **Clustering.** Random processes naturally produce streaks. Seeing three rare days in a row does not prove the underlying odds permanently shifted.
- **Fat tails.** Textbook probability models assume smooth bell curves. Real-world financial moves suffer far more extreme outlier sessions than coin-toss math predicts.
- **Sample size.** Measuring a 1-in-20 event over just 10 sessions is meaningless noise. You need hundreds of observations before observed frequencies match theoretical probabilities.
- **Changing conditions.** Unlike a physical roulette wheel, economic rules and participant behaviours evolve, meaning historical base rates can drift over decades.

Divya checks the arithmetic on her phone. "If something happens one day in twenty, getting two in one week is just an unlucky cluster, not broken math." Vikram nods slowly. "So 'one in twenty' tells me how common it is over years, not when it takes its turn."

When someone quotes a probability, are they describing a measured long-term base rate, or assuming an orderly schedule that never exists in reality?

Probability measures the weight of possibilities across many repetitions, but it cannot tell you what will happen on any individual day or guarantee that rare events will wait their turn.
