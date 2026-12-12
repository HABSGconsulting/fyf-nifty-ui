---
title: "Routine Noise vs Real Moves: Reading Daily Standard Deviation"
slug: "daily-standard-deviation-sigma"
description: "How to use daily standard deviation to judge whether a market move is routine or unusual, and why the answer depends on recent volatility."
canonical: "https://markets.fundyourfreedom.in/guides/daily-standard-deviation-sigma/"
track: "Foundations"
terminal_section: "Closing level"
terminal_anchor: "/#hero-quote"
last_reviewed: "2026-12-09"
domain: "markets"
level: "core"
prerequisites: ["average-median-mode", "probability-plain-words", "spread-and-standard-deviation", "bell-curve-normal-distribution"]
also_covers: ["1-Sigma Daily Move", "Market Noise vs Significant Move", "Daily Return Volatility"]
---

# Routine Noise vs Real Moves: Reading Daily Standard Deviation

*By the end of this guide, you will know how big a "normal" daily move is, how to tell when a day is unusual, and why the answer changes with the mood of the market.*

Isha opens her app and sees the Nifty down 1.8% in one day. Her WhatsApp group lights up. One friend writes, "Crash!" Another writes, "Relax, that's just a Tuesday."

Who is right? The answer depends on what a normal day looks like right now.

---

## The Typical Size of a Day

**Standard deviation (SD) is, roughly, the typical size of a daily move, ignoring direction.** Traders write it as σ (sigma). If the Nifty's daily SD is 1%, a typical day moves about 1% up or down. It is a yardstick, not a limit.

We will use 1% as a round number (*illustration only*). Watch what happens to the same 1.8% fall as we change the yardstick, because that is the main idea of this guide.

*For the curious: SD is the square root of the average squared gap between each day's move and the average move. It matches a "typical move" best when the average daily move is close to zero, which it usually is.*

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">

<figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How a daily move compares to standard deviation: about 68% fall within ±1 SD, while Isha's −1.8% move sits between 1 and 2 SD.</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## A Ruler for Surprise

**A simple rule of thumb: about two days in three land within one SD, and about 19 in 20 within two SDs.** With a 1% SD, a bell curve would say:

- Roughly 68% of days move less than ±1%.
- Roughly 95% of days move less than ±2%.
- Only about 0.3% of days, less than one a year, would move more than ±3%.

A year has about 252 trading days, so a move beyond 2 SD would show up about 11 or 12 times a year. These are the "interesting" days. They are normal in small numbers.

To judge a day, divide the move by the SD. Isha's 1.8% fall is 1.8 SD. A move that size, up or down, happens about one day in 14. It is a big day, but not a rare one.

---

## Which Baseline Are You Using?

**The same move can be routine in one month and alarming in another.** What matters is the SD of the recent past, so you must choose how far back to look. The terminal's sigma band on the Closing Level card uses the past year, about 252 sessions. Here we contrast that with a shorter window: the last 20 trading days, about a month (*illustration only*).

| Recent market mood | Last-20-day SD | Isha's -1.8% day equals |
| --- | --- | --- |
| Calm month | 0.6% | 3 SD: very unusual |
| Turbulent month | 1.5% | 1.2 SD: an ordinary day |

So "was that a big move?" has no answer until you ask "big compared with what?" A different window, such as 60 days, can give a different answer again.

---

## Where It Misleads

**Real markets are not perfect bell curves.** Daily returns show "[fat tails](/glossary/#fat-tails)": more very quiet days and more very large moves than the bell curve predicts. So a 3 SD day happens more often than the bell curve's "less than once a year", and the bands understate surprises.

**SD is not constant.** Volatility clusters: calm days tend to follow calm days, and turbulent days follow turbulent ones. A long-run average can mislead if the market has recently changed mood.

**SD ignores direction.** A +2% day and a -2% day count the same. In many periods, equity falls have been sharper than rises, so the downside can be heavier than the SD suggests. This is common, not guaranteed.

**A one-day SD misses slow drift.** Four small falls of 0.7%, 0.8%, 0.6% and 0.9% each look routine against a 1% SD, yet together they cost close to 3% (*invented numbers*). Judge the days one by one, but also add them up.

For how SD connects to yearly volatility and India VIX, see [Implied vs Realised Volatility](/guides/implied-vs-realised-volatility-india-vix/).

---

## Back to the Group Chat

Isha checks the last 20 days. Daily moves have mostly been small, around 0.6%. A 1.8% fall is three times the usual size. She writes back: "Not a crash, but it is a real jolt compared with this month. Let's see if the next few days are also big."

Her friend replies with a thumbs up. The same -1.8% would be a jolt in a calm month and an ordinary day in a turbulent one. Both friends were right about different baselines.

---

## One Question to Keep

*Big compared with what: the last month, the last year, or all history?*

**Honest reflection:** Daily SD tells you how unusual a day is compared with a past baseline. It cannot tell you whether the next day will go up or down, or whether an unusual day is the start of something larger.

**See it on the terminal:** [Closing Level](/#hero-quote)

---

*This guide is for general educational purposes only. It explains how market movements are measured and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [Implied vs Realised Volatility: What India VIX Actually Measures](/guides/implied-vs-realised-volatility-india-vix/)
- **Glossary Terms:** [Standard Deviation](/glossary/#standard-deviation) · [Fat Tails](/glossary/#fat-tails) · [Realised Volatility](/glossary/#realised-volatility)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/daily-standard-deviation-sigma.en.svg" alt="Bell curve showing daily market moves where 68% fall within plus or minus 1 sigma and an observed move of 1.8% falls beyond 1 sigma." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Interpreting daily swings against a 1% standard deviation baseline</figcaption>
</figure>
