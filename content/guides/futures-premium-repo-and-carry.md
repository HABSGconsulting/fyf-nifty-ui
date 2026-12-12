---
title: "Why a Future Trades Above the Index: Repo, Dividends and Carry"
slug: "futures-premium-repo-and-carry"
description: "How the gap between the Nifty future and the index is built from interest at the repo rate, less dividends, and why annualising that gap can mislead close to expiry."
lang: "en"
track: "Derivatives Basics"
domain: "markets"
level: "applied"
last_reviewed: "2026-12-12"
prerequisites: ["futures-basics", "repo-rate-explained", "percent-percentage-points-basis-points"]
terminal_anchor: "/#futuresPanel"
terminal_section: "Futures term structure"
also_covers: ["Futures Premium and Basis", "Cost of Carry and Fair Value", "Annualised Premium vs the Repo Rate"]
---

# Why a Future Trades Above the Index: Repo, Dividends and Carry

*By the end of this guide, you will know what the gap between a Nifty future and the index is made of, how to turn it into a yearly figure, and why that yearly figure can look dramatic without meaning anything dramatic.*

Over tea, Dev turns his laptop around. "The December Nifty future closed 95 points above the index. Is the market telling us something?" Meera leans in. "Ninety-five points on twenty-six thousand. What would it be if the future simply matched the index?"

A gap that looks like a message is usually a price tag. The question is what that price tag pays for.

## Two Ways to Hold the Same Exposure

**Owning the index shares and holding a future on them give you the same exposure, but you pay for them at different times.** With shares, you pay the full amount today, and you receive the dividends the companies declare. With a future, you pay at expiry; the money stays with you until then, and you receive no dividends.

That difference in timing is the whole story. Money kept for a month can earn interest. Dividends not received are income given up. The future's price has to reflect both, or one side of the choice would be plainly better than the other.

---

## Building the Gap, Piece by Piece

**The gap between a future and the index is roughly interest at the funding rate, less the dividends the future holder does not receive.** The funding rate is usually taken to be close to the RBI repo rate, which is the benchmark cost of short-term money in the banking system.

Here is an invented example (*illustration only*): an index at 25,000, a repo rate of 6%, an assumed dividend yield of 1%, and 30 days to expiry.

| Step | Working | Index points |
| --- | --- | --- |
| Interest on the money kept | 25,000 × 6% × 30 ÷ 365 | +123.3 |
| Dividends the future does not pay | 25,000 × 1% × 30 ÷ 365 | −20.5 |
| Rough fair value | 25,000 + 123.3 − 20.5 | 25,102.7 |

Suppose the future actually closes at 25,140. The gap to the index is 140 points. The simple model accounts for about 103 of them. The remaining 37 points are not explained by it.

**That leftover is normal, and it is not a message.** Real funding costs differ from the repo rate. Dividends arrive unevenly through the year, so a month heavy with dividends narrows the gap and a quiet month does not. Trading costs, margin requirements and the demand for leveraged exposure all push a little. The model is a reference line, not a verdict.

---

## Turning the Gap into a Yearly Figure

**To compare a gap with the repo rate, the gap has to be stated as a rate per year.** Divide the gap by the index to get a percentage, then scale it from the days remaining to a 365-day year.

In the example, 140 ÷ 25,000 is 0.56%. Scaled by 365 ÷ 30, that is about 6.8% a year, against a repo rate of 6.0%. The difference is 0.8 percentage points, which is the number to watch rather than the raw 6.8%, because a change in the repo rate shifts every premium with it. (If percentage points are still a tricky unit, the prerequisite guide covers them.)

This scaling has a catch. The same small gap becomes a very different yearly figure depending on how many days are left:

| Days to expiry | Same 100-point gap on a 25,000 index | Annualised |
| --- | --- | --- |
| 30 | 0.40% | 4.9% a year |
| 15 | 0.40% | 9.7% a year |
| 7 | 0.40% | 20.9% a year |
| 3 | 0.40% | 48.7% a year |

Nothing about the gap changed. Only the multiplier did. **That is why annualised figures near expiry swing wildly and should not be read as a change in anything real.** The Markets terminal hides the annualised figure once a contract is inside seven days and moves its headline to the next month.

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/futures-premium-repo-and-carry.en.svg" alt="Bridge from the index to the future: interest at the repo rate adds points, missed dividends subtract points, leaving a small unexplained gap." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Interest adds to the gap, dividends take away from it, and the remainder is what the simple model does not explain</figcaption>
</figure>

---

## Why the Gap Cannot Wander Far

**If the future drifts well above its fair value, arbitrageurs step in, and their trades pull it back.** An arbitrageur can buy the index shares and sell the future, holding both until expiry. At expiry the future must settle at the index, so the gap closes, and what remains is the difference between the interest earned and the cost of carrying the position. Enough of that activity keeps the gap close to the interest-less-dividends reference line.

This is also why the premium falls to zero on expiry day. On that day the future settles at the index, so there is no time left for interest to accrue. Some mutual fund schemes that follow an arbitrage approach earn their returns from this kind of gap. Their results depend on conditions, costs and tax treatment, and they are not guaranteed.

---

## What the Page Is and Is Not Telling You

- **It describes pricing, not direction.** A larger premium does not say the index will rise, and a smaller one does not say it will fall.
- **A gap over repo changes meaning when repo changes.** When the RBI moves the repo rate, the same premium sits differently against it, so compare the gap with the current repo, not with last year's.
- **Dividend months narrow it.** Heavy dividend months can push the premium low, or even below zero, without any change in how the market views the future.
- **Spreads between months are the same idea.** The price difference between the next two contracts is roughly the interest for the extra weeks, again scaled to a yearly rate.
- **Futures are leveraged.** Losses can exceed the margin deposited. None of this is a recommendation to trade.

Dev closes the laptop. "So ninety-five points is mostly interest on the money I would have tied up, less dividends I would have missed." Meera nods. "And the part the model leaves out is just the real world being untidy."

If the future must meet the index on expiry day, what is the premium paying for in between?

The gap between a future and the index is mostly the price of waiting, interest earned less dividends forgone, and it only becomes an annualised percentage once you scale it by the days left.
