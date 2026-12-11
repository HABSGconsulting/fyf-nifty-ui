---
title: "Annualising: Turning Days and Months into Yearly Numbers"
slug: "annualising-returns-and-volatility"
description: "How daily and monthly figures scale to a yearly standard, and why volatility scales with the square root of time rather than simple multiplication."
canonical: "https://markets.fundyourfreedom.in/guides/annualising-returns-and-volatility/"
domain: "concepts"
track: "Numbers and the Maths of Money"
level: "foundation"
prerequisites: []
also_covers: ["Square Root of Time Rule (√252)", "Scaling Daily Volatility to Annual", "Converting Monthly to Annual Returns"]
terminal_section: "Guides Hub"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# Annualising: Turning Days and Months into Yearly Numbers

*By the end of this guide, you will know how to scale short-period returns to a full year, and why volatility scales with the square root of time instead of simple multiplication.*

Over morning chai, Arjun shows Meera an investment app. "This liquid fund made 0.6% in 30 days," he says. "Multiply that by twelve and it gives 7.2% a year." Meera pauses. "Does money just multiply in straight lines?"

Scaling short periods into yearly rates looks easy, but returns compound while day-to-day market swings cancel each other out.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Scaling 1.0% Daily Volatility to One Year">
  <title>Scaling 1.0% Daily Volatility to One Year</title>
  <desc>Why volatility scales with the square root of time (√252) rather than straight multiplication (252×).</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="annualising-returns-and-volatility-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="annualising-returns-and-volatility-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="annualising-returns-and-volatility-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="annualising-returns-and-volatility-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="annualising-returns-and-volatility-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="annualising-returns-and-volatility-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#annualising-returns-and-volatility-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#annualising-returns-and-volatility-en__blurShadow)"/>
  </g>

  <g id="annualising-returns-and-volatility-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Scaling 1.0% Daily Volatility to One Year</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="447" y="762" width="198" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="546" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">1</text><text x="546" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Daily Base Volatility</text></g><g><rect x="861" y="762" width="198" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="960" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">15.87</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Correct Scaling (√252 ≈ 15.87×)</text></g><g><rect x="1274" y="370" width="198" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1373" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">252</text><text x="1373" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Flawed Linear Multiplication (252×)</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Why volatility scales with the square root of time (√252) rather than straight multiplication (252×).</figcaption>
</figure>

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

---

## Where Annualising Breaks Down

- **Extreme short-term magnification.** Annualising a three-day move multiplies temporary noise by more than 80 times, creating absurd percentage rates that nobody could ever sustain.
- **Assuming independent days.** The square root rule assumes each day's market move is completely independent of yesterday's. In real markets, panics and rallies cluster together, making true volatility jump higher than the textbook formula predicts.
- **Confusing an annualised rate with an earned return.** Earning an annualised 12% over 10 days puts roughly 0.3% into your bank account, not 12%.
- **Ignoring trading versus calendar days.** Applying 365 days to equity volatility instead of 252 trading days overstates the annualised risk by more than 20%.

---

## Back to the Chai Break

Arjun finishes his chai and recalculates. "So if my fund earns 0.6% in a month, compounding it across twelve months gives about 7.4%, not 7.2%." Meera smiles. "And if someone tells you a stock moves 1% a day, don't multiply it by 252. Multiply it by sixteen."

---

## One Question to Keep

*When I see an annualised number, how short was the actual measurement window, and did it scale risk with the square root of time?*

**Honest reflection:** Annualising turns different holding periods into a common language, but it reflects a mathematical rate of travel rather than the reality of what future months will bring.

---

## Check Yourself

**1. Why is daily volatility scaled to annual volatility by multiplying by √252 instead of 252?**

- **A.** Because stock exchanges are only open for a fraction of every 24-hour day
- **B.** Because daily gains and losses partly offset each other, so variance adds up rather than linear standard deviation
- **C.** Because SEBI rules mandate using square roots to reduce reported investment risk
- **D.** Because prices cannot change on weekends and official national holidays

<details><summary>Show answer</summary>

**B. Because daily gains and losses partly offset each other, so variance adds up rather than linear standard deviation** — Independent daily shocks add up in variance (the square of standard deviation). To convert total variance over 252 days back to standard deviation, you take the square root of 252.

</details>

**2. An investment delivers a 2.0% return in a single week. What is the danger of reporting this as an annualised return of over 180%?**

- **A.** It assumes that an unusually brief short-term pace will repeat without interruption for 52 consecutive weeks
- **B.** Compound interest only applies to investments held for longer than three calendar years
- **C.** Weekly returns cannot legally be multiplied by numbers greater than twelve
- **D.** Short-term gains are subject to higher taxes, which cancels out the scaling formula

<details><summary>Show answer</summary>

**A. It assumes that an unusually brief short-term pace will repeat without interruption for 52 consecutive weeks** — Annualising a tiny window acts like a magnifying glass: it assumes that temporary conditions will persist every single week for an entire year, creating unrealistic figures.

</details>

**3. If monthly volatility for an asset is 3.0%, what is the approximate multiplier to convert it into annualised volatility?**

- **A.** 12.00
- **B.** √12 (approximately 3.46)
- **C.** 252.00
- **D.** √252 (approximately 15.87)

<details><summary>Show answer</summary>

**B. √12 (approximately 3.46)** — Because there are 12 months in a year, monthly volatility scales to a yearly number by multiplying by the square root of 12 (approximately 3.46).

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [Implied vs Realised Volatility: What India VIX Actually Measures](/guides/implied-vs-realised-volatility-india-vix/)
- **Glossary Terms:** [Annualised Return](/glossary/#annualised-return) · [Annualised Volatility](/glossary/#annualised-volatility) · [Compounding](/glossary/#compounding) · [Standard Deviation](/glossary/#standard-deviation) · [Variance](/glossary/#variance) · [Trading Days](/glossary/#trading-days)
