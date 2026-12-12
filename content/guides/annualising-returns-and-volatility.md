---
title: "Annualising: Turning Days and Months into Yearly Numbers"
slug: "annualising-returns-and-volatility"
description: "How daily and monthly figures scale to a yearly standard, and why volatility scales with the square root of time rather than simple multiplication."
lang: "en"
---

# Annualising: Turning Days and Months into Yearly Numbers

*By the end of this guide, you will know how to scale short-period returns to a full year, and why volatility scales with the square root of time instead of simple multiplication.*

Over morning chai, Arjun shows Meera an investment app. "This liquid fund made 0.6% in 30 days," he says. "Multiply that by twelve and it gives 7.2% a year." Meera pauses. "Does money just multiply in straight lines?"

Scaling short periods into yearly rates looks easy, but returns compound while day-to-day market swings cancel each other out.

## Comparing Apples to Apples

**Annualising converts a return or risk number from days, weeks, or months into a standard one-year measurement.** Without it, comparing a 15-day treasury bill to a five-year fixed deposit is like comparing metres to kilometres without converting units.

Annualising answers one specific question: *if this exact pace continued steadily for a full year, what would the figure be?* It is an exchange rate between time horizons, not a promise that the pace will actually hold.

---

## Annualising Returns: Compounding vs Multiplying

**Money grows on past growth, so scaling returns across periods requires compounding rather than simple multiplication.**

If an investment earns 1.0% in one month, simple multiplication suggests 12 × 1.0% = 12.0% a year (*illustration only*). But the profit earned in January earns its own return in February. The compound calculation multiplies twelve monthly factors of 1.01:

- (1 + 0.01)¹² − 1 = 1.1268 − 1 = **12.68%**

The difference of 0.68 percentage points is the compound interest on your interim gains. Over small rates and short holding spans, simple multiplication offers a rough estimate. Over larger numbers, ignoring compounding understates gains and distorts comparisons.

---

## Volatility and the Square Root of Time

**Market volatility does not scale by multiplying trading days, because daily swings reverse and partly cancel each other out.**

If a stock index swings by an average of 1.0% in a single day, multiplying by 252 trading days would suggest a nonsensical yearly volatility of 252%. A market does not travel 252 steps in the same direction. It steps up on Tuesday, down on Wednesday, and up on Thursday.

In statistics, the risk of independent random events adds up in **variance** (the square of volatility). If one day has a variance of 1, then 252 trading days accumulate a variance of 252. To convert variance back into standard deviation, you take the square root:

- **Annual volatility = Daily volatility × √252**

Because the square root of 252 is approximately **15.87**, a 1.0% daily volatility scales to an annualised volatility of **15.87%** (*illustration only*). If you work with 12 monthly periods, the multiplier is the square root of 12, which is approximately **3.46**.

| Measurement Horizon | Typical Base Units per Year | Volatility Multiplier | Example Base Volatility | Annualised Volatility |
| --- | --- | --- | --- | --- |
| Daily | 252 trading days | √252 ≈ 15.87 | 1.0% | 15.87% |
| Weekly | 52 weeks | √52 ≈ 7.21 | 2.0% | 14.42% |
| Monthly | 12 months | √12 ≈ 3.46 | 4.0% | 13.86% |

*Illustration only.* Notice how the multiplier shrinks dramatically relative to straight multiplication. The square root reflects the mathematical reality that random bumps dampen each other over time.

---

## Why the Trading Calendar Uses 252

**Indian equity markets operate on approximately 252 trading sessions a year, leaving out weekends and exchange holidays.** When converting daily price movement in stocks or equity mutual funds to a yearly figure, 252 is the standard convention. For fixed-income instruments that accrue interest every calendar day, institutions use 365 days instead.

- **Extreme short-term magnification.** Annualising a three-day move multiplies temporary noise by more than 80 times, creating absurd percentage rates that nobody could ever sustain.
- **Assuming independent days.** The square root rule assumes each day's market move is completely independent of yesterday's. In real markets, panics and rallies cluster together, making true volatility jump higher than the textbook formula predicts.
- **Confusing an annualised rate with an earned return.** Earning an annualised 12% over 10 days puts roughly 0.3% into your bank account, not 12%.
- **Ignoring trading versus calendar days.** Applying 365 days to equity volatility instead of 252 trading days overstates the annualised risk by more than 20%.

Arjun finishes his chai and recalculates. "So if my fund earns 0.6% in a month, compounding it across twelve months gives about 7.4%, not 7.2%." Meera smiles. "And if someone tells you a stock moves 1% a day, don't multiply it by 252. Multiply it by sixteen."

When I see an annualised number, how short was the actual measurement window, and did it scale risk with the square root of time?

Annualising turns different holding periods into a common language, but it reflects a mathematical rate of travel rather than the reality of what future months will bring.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" style="width:100%;height:auto;display:block;border-radius:14px;">
<rect x="16" y="16" width="928" height="508" rx="18" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="1.5"/>
  <text x="480.0" y="58.0" fill="#1E293B" font-size="24" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="title"><tspan x="480.0" dy="0.0">Scaling 1.0% Daily Volatility to One Year</tspan></text>
  
<text x="332.0" y="167.7" fill="#1E293B" font-size="14" font-weight="700" text-anchor="end" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="332.0" dy="0.0">Daily Base Volatility</tspan></text>
  <rect x="348.0" y="148.7" width="10.0" height="38.0" rx="8" fill="#0F766E"/>
  <text x="368.0" y="167.7" fill="#0F766E" font-size="15" font-weight="800" text-anchor="start" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="368.0" dy="0.0">1</tspan></text>
  <text x="332.0" y="299.0" fill="#1E293B" font-size="14" font-weight="700" text-anchor="end" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="332.0" dy="0.0">Correct Scaling</tspan></text>
  <rect x="348.0" y="280.0" width="30.2" height="38.0" rx="8" fill="#C2410C"/>
  <text x="388.2" y="299.0" fill="#C2410C" font-size="15" font-weight="800" text-anchor="start" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="388.2" dy="0.0">15.87</tspan></text>
  <text x="332.0" y="430.3" fill="#1E293B" font-size="14" font-weight="700" text-anchor="end" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="332.0" dy="0.0">Flawed Linear Multiplicat…</tspan></text>
  <rect x="348.0" y="411.3" width="480.0" height="38.0" rx="8" fill="#3730A3"/>
  <text x="838.0" y="430.3" fill="#3730A3" font-size="15" font-weight="800" text-anchor="start" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="838.0" dy="0.0">252</tspan></text>
</svg>

*Why volatility scales with the square root of time (√252) rather than straight multiplication (252×).*

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/annualising-returns-and-volatility.en.svg" alt="Comparison table showing how daily, weekly, and monthly volatility scales to annual numbers using square root multipliers." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Why volatility scales with square root of time instead of multiplication</figcaption>
</figure>
