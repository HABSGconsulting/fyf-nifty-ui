---
title: "How Rate Changes Reach Debt Mutual Funds: Accrual, Duration and Price"
slug: "rates-and-debt-funds"
description: "How interest rate movements flow into debt mutual funds, how accrual balances duration, and why bond prices fall when yields rise."
lang: "en"
track: "Interest Rates and Bonds"
domain: "data"
level: "applied"
last_reviewed: "2026-12-11"
terminal_anchor: "/economy/"
terminal_section: "Yield curve, Rates"
also_covers: ["Accrual vs Duration Strategy", "How RBI Rate Moves Affect Debt Funds", "Debt Fund NAV Sensitivity"]
---

# How Rate Changes Reach Debt Mutual Funds: Accrual, Duration and Price

*By the end of this guide, you will know how interest rate moves flow into debt mutual fund values, how accrual balances duration, and why bond prices fall when yields rise.*

At tea, Varun glances at his banking app. "The Reserve Bank just cut repo rates," he says. "My debt fund NAV should jump immediately." Meera pauses her cup. "Depends on what bonds it holds. Some hardly budge, and some move before the RBI even speaks."

A rate cut sounds like simple good news for debt funds. Yet different fund categories respond in opposite ways to the very same central bank headline.

## Two Ways a Debt Fund Generates Value

**A debt mutual fund earns returns through two distinct engines: regular interest accrual and bond price changes.**

When a mutual fund holds debt securities, it earns periodic interest payments from the borrowers, whether they are the central government, state governments, or private corporations. This interest is called coupon accrual. It accumulates day by day, steadily lifting the fund's net asset value (NAV).

The second engine is capital gain or loss. Existing bonds trade actively in the secondary debt market. When market yields fluctuate, the prices of those existing bonds shift to match new market conditions.

---

## The Seesaw: Why Bond Prices Move Opposite to Yields

**When market interest rates rise, existing bond prices fall; when market rates drop, existing bond prices rise.**

Imagine holding an existing bond that pays a 7% annual coupon (*illustration only*). If new bonds enter the market offering 8%, buyers will no longer pay full price for your 7% bond. To sell it, you must discount its price until its overall return matches the prevailing 8% yield.

The metric that measures this price sensitivity is **modified duration**, expressed in years. It acts as a direct multiplier on yield shifts:

- A 1.0 percentage point rise in market yield pushes a bond's price down by roughly (modified duration × 1.0)%.
- A 1.0 percentage point fall in market yield lifts a bond's price up by roughly (modified duration × 1.0)%.

Funds holding long-maturity bonds carry high duration and wide price swings. Funds holding ultra-short papers carry near-zero duration, relying almost entirely on daily interest accrual.

---

## How the Number Is Made

**Debt fund NAVs reflect daily mark-to-market valuations computed under uniform valuation rules prescribed by the Securities and Exchange Board of India (SEBI) and AMFI.**

Mutual fund houses do not set their own bond valuations. Instead, independent valuation agencies appointed by the Association of Mutual Funds in India (such as CRISIL and ICRA) calculate benchmark prices every working evening.

These agencies track actual secondary market trades, primary auction cut-offs, and sovereign yield curves across all maturities. Even when a corporate bond does not trade on a given day, agencies calculate its fair valuation using an objective spread matrix. This guarantees that identical bonds carry identical values across all fund houses.

---

## Accrual vs Duration: A Worked Illustration

**Over an investment horizon, coupon accrual works to offset or amplify initial duration shocks (*illustration only*).**

Suppose you allocate ₹10,000 across a debt fund category with a 6.0% starting yield and a 4-year modified duration:

| Market shift | Immediate price impact | 1-year coupon accrual | Estimated 1-year outcome |
| --- | --- | --- | --- |
| Yields rise 1.0% | −4.0% (−₹400) | +6.0% (+₹600) | +2.0% (+₹200) |
| Yields stay flat | 0.0% (₹0) | +6.0% (+₹600) | +6.0% (+₹600) |
| Yields fall 1.0% | +4.0% (+₹400) | +6.0% (+₹600) | +10.0% (+₹1,000) |

The initial rate hike inflicts an immediate paper markdown of ₹400. However, the portfolio continues earning its underlying coupon, generating ₹600 over the year. The accrual gradually cushions the price blow.

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/rates-and-debt-funds.en.svg" alt="Comparison of coupon accrual and duration price changes in debt mutual funds." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>How accrual and duration drive returns differently</figcaption>
</figure>

- **Policy rates vs market yields.** The RBI sets the overnight repo rate, but market yields on 5-year or 10-year bonds move months ahead based on forward expectations. By the time a rate cut is officially announced, market bond prices have often already absorbed the move.
- **Credit risk is not duration risk.** A debt category offering an unusually high yield often takes on credit risk rather than high duration. Default risk or a credit rating downgrade will drag an NAV down regardless of rate cuts.
- **Yield to Maturity (YTM) is not a locked return.** YTM is a portfolio snapshot assuming all bonds are held until maturity and all coupons are reinvested at that same rate.
- **Yield curve twists.** Rates do not move equally across all maturities. Short-term yields can drop while long-term yields remain sticky, altering fund categories differently.

Varun checks his debt fund category factsheet on his phone. "Average maturity is under ninety days, and modified duration is 0.2 years," he notes. Meera nods. "A central bank rate cut will barely lift its price; it is built for steady accrual, not duration rallies."

Is my debt fund category relying on daily coupon accrual, or is its return riding on market interest rate moves?

A debt fund's duration reveals how sharply its NAV will react to yield shifts today, but it cannot predict which direction interest rates or credit ratings will move tomorrow.
