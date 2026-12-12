---
title: "Duration in Plain Words: Why Longer Bonds Move More"
slug: "duration-in-plain-words"
description: "A simple way to see how much a bond's price changes for a given change in yield, and why longer maturities swing more."
lang: "en"
track: "Interest Rates and Bonds"
domain: "data"
level: "applied"
last_reviewed: "2026-12-11"
terminal_anchor: "/economy/"
terminal_section: "Yield curve"
also_covers: ["Macaulay & Modified Duration", "Why Long-Term Bonds Move More", "Yield Change Price Impact"]
---

# Duration in Plain Words: Why Longer Bonds Move More

*By the end of this guide, you will know what bond duration measures, how to turn it into an approximate price change, and why longer-dated papers swing further when interest rates move.*

Over afternoon chai, Vikram scans a market summary on his tablet. "Benchmark yields fell by 1 percentage point today," he says. "So shouldn't all bonds gain the exact same amount?" Meera shakes her head. "A ten-year paper surged nearly 7%, while a two-year paper barely moved 2%."

Both bonds felt the exact same interest rate drop, yet their prices reacted completely differently. The missing link is duration.

## The Seesaw and the Leve

**Bond prices and market yields move in opposite directions, like two ends of a playground seesaw.** When market yields go up, existing bonds with older, lower payouts look less appealing, so their price drops. When market yields drop, existing bonds paying higher fixed coupons become more valuable, so their price rises.

Duration tells you where on the seesaw your bond sits. A bond with a short duration sits near the pivot, barely moving as the plank tilts. A bond with a long duration sits out at the far tip, swinging through a wide arc for every tiny tilt in yield.

---

## Macaulay vs Modified Duration

**Macaulay duration measures waiting time in years, while modified duration measures price sensitivity in percentage points.**

When you buy a bond, you get money back in two ways: regular interest payments (coupons) and the face value at the very end. Macaulay duration calculates the weighted average time it takes to get your invested cash back. Because coupons arrive along the way, a bond maturing in 10 years usually has a Macaulay duration well below 10 years.

Modified duration adjusts that waiting time into a practical rule of thumb:

**Rule of thumb: percentage price change ≈ − modified duration × change in yield.**

Notice the minus sign. If yields fall, prices go up; if yields rise, prices go down.

---

## Two Bonds in Action

**Here is how two ₹10,000 bonds respond when market yields drop by 1 percentage point (*illustration only*).**

| Bond | Maturity | Modified Duration | Yield Move | Price Change | Final Value |
| --- | --- | --- | --- | --- | --- |
| Short Paper | 2 years | 2.0 | −1.0% | +2.0% | ₹10,200 |
| Long Paper | 10 years | 7.0 | −1.0% | +7.0% | ₹10,700 |

For the short paper, the price change is −2.0 × (−1.0%) = +2.0%, lifting its value by ₹200. For the long paper, the price change is −7.0 × (−1.0%) = +7.0%, lifting its value by ₹700.

The long paper moves 3.5 times as far because its cash flows sit much further in the future. You are locked into today's rates for a longer stretch of time, making every shift in market rates far more consequential to its present value.

---

## How the Number Is Made

**Bond valuation benchmarks in India are published daily by Financial Benchmarks India Pvt Ltd (FBIL), while debt fund factsheets publish portfolio duration monthly under SEBI mandates.**

FBIL uses actual secondary market trades and polling matrices to publish end-of-day yield curves across government securities and corporate debt. Mutual funds calculate their portfolio's weighted average modified duration using these daily pricing feeds and disclose them monthly in mandatory scheme factsheets. When market conditions shift rapidly, these published durations are updated at the next scheduled reporting cycle.

- **Large yield moves.** The simple formula assumes a straight line, but the real relationship between bond price and yield is a curve (convexity). For large rate moves, duration underestimates price gains when yields drop and overstates price losses when yields rise.
- **Non-parallel curve shifts.** Duration assumes that short-term and long-term interest rates move by the identical amount. In real markets, short yields can jump while long yields stay flat, making a single duration number incomplete.
- **Credit risk confusion.** Duration isolates interest rate risk only. If an issuer faces solvency trouble or gets downgraded, its bond price can plunge regardless of what duration implies.
- **Holding to maturity.** If you plan to hold an individual default-free bond until its redemption date, interim price swings driven by duration do not alter your final repayment.

Vikram looks down at the tablet numbers again. "So the ten-year paper didn't jump because it got luckier," he says. "It jumped because its cash flows are further away, giving it a duration of 7." Meera nods. "Exactly—longer lever, bigger swing."

When interest rates shift by one percentage point, how far does this bond's duration allow its price to swing?

Duration estimates price sensitivity to small interest rate moves, but it cannot tell you which way yields will head next.
