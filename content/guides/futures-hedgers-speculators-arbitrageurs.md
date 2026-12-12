---
title: "Investors, Hedgers, Speculators and Arbitrageurs: Why Futures Track the Cash Market"
slug: "futures-hedgers-speculators-arbitrageurs"
description: "What each kind of market participant wants, how arbitrageurs keep futures prices close to the Nifty, and how the arbitrage fund category is built on that structure."
lang: "en"
canonical: "https://markets.fundyourfreedom.in/guides/futures-hedgers-speculators-arbitrageurs/"
track: "Volatility & Risk"
domain: "markets"
level: "applied"
last_reviewed: "2026-12-09"
terminal_anchor: "/#volRiskSection"
terminal_section: "Volatility and Risk"
prerequisites: ["market-participants", "hedging-basics", "futures-basics", "leverage-and-margin"]
also_covers: ["Spot vs Futures Pricing", "Cost of Carry & Arbitrage Spread", "How Arbitrage Funds Work"]
---

# Investors, Hedgers, Speculators and Arbitrageurs: Why Futures Track the Cash Market

*By the end of this guide, you will know who trades futures and why, why the futures price stays close to the Nifty itself, and how an arbitrage fund uses that link.*

Dev, new to markets, asks his friend Tara: "If futures are bets, why does the futures price never wander far from the Nifty itself?"

Tara smiles. "Because there is a gap, and someone is paid to close it."

---

## Four People, Four Goals

**Four kinds of participants trade around the same market, each wanting something different.**

- **Investors** buy shares in the cash market to own businesses for years.
- **Hedgers** already own something and want to reduce its risk. For example, a holder of a large share portfolio can sell Nifty futures to offset a possible fall, without selling the shares.
- **Speculators** take a view on direction and accept the risk for a possible gain. Futures need only a margin, which is a deposit, but losses can exceed that deposit.
- **Arbitrageurs** do not care about direction. They look for price gaps between the futures and the cash market, and try to capture them.

The fourth group is the reason futures stay close to the Nifty.

---

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/futures-hedgers-speculators-arbitrageurs.en.svg" alt="Anatomy of four market participants: investors, hedgers, speculators, and arbitrageurs." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Each participant operates with distinct goals and risk profiles</figcaption>
</figure>

## The Fair Price Rule

**A futures price is the cash price plus the cost of waiting.** Buying shares ties up your money today. Buying a future lets you pay later, so the future is priced higher by that interest, less the dividends a shareholder collects meanwhile.

**Fair futures price ≈ Nifty + interest cost − expected dividends.** The gap between futures and cash is called the *basis*, and this rule is the *cost of carry*.

Say the Nifty is at 25,000, short-term interest is 6% a year, and expiry is 30 days away (*illustration only*). The interest cost is about 123 points. If expected dividends are about 20 points, the fair futures price is near 25,103.

---

## How Arbitrageurs Close the Gap

**If the futures price drifts above fair value, arbitrageurs buy the shares and sell the futures.** Say the futures trade at 25,115, only 12 points above fair value.

An arbitrageur buys the Nifty basket at 25,000 and sells the futures at 25,115. At expiry, the two prices become equal. If the market has risen, the shares gain and the futures lose, and the reverse if it has fallen. The two legs offset, and the 115-point gap is captured if held to expiry. After about 103 points of net carry cost (interest less dividends), roughly 12 points remain, before trading costs.

Real gaps are small and short-lived. Every arbitrageur doing this pushes the two prices back together. That is the "gravity" Tara meant.

---

## What Moves the Gap

- **Interest rates and dividends.** Higher rates widen the fair gap, and larger dividends shrink it.
- **Time.** The gap shrinks toward zero at expiry, because the futures settle at the index level.
- **Discounts.** Futures can also trade below the Nifty, for example when expected dividends exceed interest costs or selling pressure is heavy.

---

## It Is Never Risk-Free

**Capturing a gap is not a guarantee.** Several things can eat into it:

- **Spread compression.** If the gap narrows before you enter or exit, the profit shrinks.
- **Rollover costs.** To stay in the trade past expiry, you must close the old futures and open new ones. Each roll costs fees, and the new gap may be smaller.
- **Margin.** The futures leg needs margin, and daily gains and losses are settled in cash. You must have money ready, even when the shares offset it on paper.
- **Costs and execution.** Brokerage, taxes and slippage between the two legs reduce the gap.

---

## Where Arbitrage Funds Fit

**An arbitrage fund is a mutual fund category built on this structure.** SEBI defines it as a scheme following an arbitrage strategy, with at least 65% of assets in equity and equity-related instruments. The fund buys shares in the cash market and sells matching futures. Debt is limited to short-term government securities and repos, within SEBI's rules.

Its result depends mostly on the size of the gaps the fund can capture over time, not on whether the market rises or falls. Returns are not guaranteed, expenses apply, and all the risks above remain. This guide describes only the mechanics.

---

## Back to Tara and Dev

Dev nods. "So when futures trade above the Nifty, the market isn't predicting a rise?" Tara shakes her head. "Mostly it's financing. The extra is interest, less dividends. It is not a forecast."

"And arbitrageurs close any leftover gap?" "They try. But it is never risk-free: gaps shrink, rolling costs money, and margin must be paid."

---

## One Question to Keep

*When a futures price differs from the Nifty, how much is financing, and how much is something else?*

**Honest reflection:** The cost-of-carry rule explains why futures and the cash market stay close. It cannot tell you whether any particular gap will be worth capturing, or whether any strategy will work.

**See it on the terminal:** [Volatility and Risk](/#volRiskSection)
---

*This guide is for general educational purposes only and does not constitute personalised financial, investment, or tax advice. Futures and other derivatives involve risk of loss, and this guide does not encourage trading. Mutual Fund investments are subject to market risks, read all scheme related documents carefully.*

### Continue Exploring

- **Related Guides:** [Implied vs Realised Volatility: What India VIX Actually Measures](/guides/implied-vs-realised-volatility-india-vix/) · [Direction vs Width: Why "Elevated Swings" Doesn't Mean a Falling Market](/guides/direction-vs-width-market-temperament/)
- **Glossary Terms:** [Futures](/glossary/#futures) · [Cost of Carry](/glossary/#cost-of-carry) · [Basis](/glossary/#basis) · [Arbitrage](/glossary/#arbitrage) · [Margin](/glossary/#margin)
