---
title: "Investors, Hedgers, Speculators and Arbitrageurs: Why Futures Track the Cash Market"
slug: "futures-hedgers-speculators-arbitrageurs"
description: "How four market participants keep cash and futures prices aligned, why a futures premium is mostly a financing mechanic, and why direction-hedged spreads are not risk-free."
canonical: "https://markets.fundyourfreedom.in/guides/futures-hedgers-speculators-arbitrageurs/"
track: "Volatility & Risk"
wave: "A"
terminal_section: "Volatility & Risk"
terminal_anchor: "/#volRiskSection"
last_reviewed: "2026-12-09"
---

# Investors, Hedgers, Speculators and Arbitrageurs: Why Futures Track the Cash Market

*After reading this guide, you will know why index futures usually trade above the spot price -- and why that gap is mostly a financing mechanic, not a forecast.*

At morning chai, a colleague looks at the market screen and says, "If futures contracts are bets on where the index goes next, why does the futures price never wander far from the NIFTY 50 itself -- and why is it usually sitting 100 or 120 points higher?"

That raises a plain puzzle: **when index futures trade above the cash price, are big traders predicting a rally -- or simply pricing the cost of money?**

The futures premium -- also called the [basis](/glossary/#basis) -- is simply the futures price minus the spot price. In most sessions, that premium is mostly a financing mechanic called [cost of carry](/glossary/#cost-of-carry), held in place by four distinct groups sharing one price chain.

## Four Participants, One Price Chain

Every day across the cash and derivatives markets, four groups interact:

- **Long-term investors** buy or sell shares in the cash market to own businesses over years.
- **Hedgers** use futures to offset price risk on portfolios they already hold -- for example, an institution selling index futures to cushion a portfolio for a month without selling its underlying shares.
- **Speculators** take directional positions on whether prices will rise or fall over short windows.
- **Arbitrageurs** watch for gaps between cash and futures prices, buying the cheaper leg and selling the dearer one at the same time.

Hedgers and speculators often take opposite sides of price risk, while arbitrageurs keep the futures price tethered near spot plus carry.

## Why Futures Usually Trade Above Spot

Buying shares in the cash market requires paying the full amount upfront. Buying a futures contract requires only a partial margin deposit, letting the futures buyer keep the remaining cash earning short-term interest until expiry. To keep both routes fair, futures usually trade above spot by roughly that short-term interest cost, minus any expected dividends before expiry.

On an illustrative 25,000 spot index with 30 days to expiry and an assumed 6% annual short-term rate (*illustration only; assumed rate*), one month of carry is `25,000 x 6% x (30 / 365) about  123 points` (expected dividends before expiry would trim a few points off fair value).

In a single-stock example (*illustration only; assumed 6% annual rate*), suppose a share trades at **Rs. 1,000** in cash while its one-month future trades at **Rs. 1,007**. One month of funding costs roughly **Rs. 5**, leaving about **Rs. 2** above fair carry before brokerage, taxes, and margin costs. An arbitrageur buys the share at Rs. 1,000 and sells the future at Rs. 1,007: whether the share finishes at Rs. 1,150 (+Rs. 150 cash, Rs. 143 future) or Rs. 900 (Rs. 100 cash, +Rs. 107 future), the outcome is **Rs. 7 gross, about Rs. 2 after funding** before brokerage, taxes, and margin expenses.

Higher short-term interest rates raise carry and widen fair premiums; [volatility](/glossary/#volatility) is not inside the carry formula, yet choppy stretches often bring heavier demand for leveraged positions and tighter limits on arbitrage capital, which can push the basis either way. In India, some mutual fund schemes -- arbitrage funds -- use cash-futures spreads as one part of their strategy alongside short-term debt and cash held as margin. *(Structural description only, not a recommendation; Mutual Fund investments are subject to market risks, read all scheme related documents carefully.)*

## Where Direction-Hedged Thinking Misleads

Direction-hedged does not mean risk-free. Because the short futures leg is marked to market daily, a sharp mid-month rally can trigger cash margin calls before the offsetting spot gain is realised. During sudden selloffs, futures can briefly trade below spot (a discount); while a held-to-expiry position still converges at expiry, anyone forced to unwind early or roll into the next month's contract when the new spread is narrower can earn far less than expected -- alongside funding, brokerage, tax, and margin-instrument risks.

## Back to the Morning Screen

That 120-point futures gap your colleague noticed is not a collective forecast of next month's market -- it is mostly one month's financing cost kept in line by arbitrageurs, and it shrinks steadily toward zero as expiry approaches.

## One Question to Keep

*The next time you see futures trading above spot, are you looking at a forecast of tomorrow's market -- or simply the price of carrying money until expiry?*

**Honest reflection:** Futures basis reflects financing and positioning mechanics; it cannot tell you where the index will close next month. **See it on the terminal:** [India VIX](/#vixStatCell)  [Realised Volatility Cone](/#volRiskSection) *(the terminal does not currently show futures basis or short-term rates; check exchange futures quotes and RBI short-term government bill yields separately)*.

---

*This guide is for general educational purposes only. It explains market structure and derivatives mechanics and does not constitute personalised financial, investment, or tax advice. Futures and other derivatives involve risk of loss that can exceed the initial margin deposited; this guide does not encourage trading.*
