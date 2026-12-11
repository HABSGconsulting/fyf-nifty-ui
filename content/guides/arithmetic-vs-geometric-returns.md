---
title: "Arithmetic vs Geometric Returns: Why −50% Needs +100%"
slug: "arithmetic-vs-geometric-returns"
description: "Why simple average returns mislead, why a 50% loss requires a 100% gain to break even, and how volatility drag drains your compounded wealth."
canonical: "https://markets.fundyourfreedom.in/guides/arithmetic-vs-geometric-returns/"
domain: "concepts"
track: "Numbers and the Maths of Money"
level: "foundation"
prerequisites: []
also_covers: ["Drawdown Recovery Maths", "Average Return vs Actual Compounded Return", "Volatility Drag"]
terminal_section: "Guides Hub"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# Arithmetic vs Geometric Returns: Why −50% Needs +100%

*By the end of this guide, you will know why an average return does not equal the money in your account, and how the maths of recovery works after any drawdown.*

Over morning chai, Divya shows Arjun her portfolio dashboard. "Last year it gained 50%, this year it dropped 50%," she says. "My average return is 0%, so I should be right back where I started."

Arjun taps the screen. "Your balance started at ₹100, but right now it shows ₹75."

A simple average adds the numbers and divides by two. Your actual wealth multiplies them, and the order of percentages does not balance the way ordinary addition does.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Drawdown Loss vs Required Gain to Break Even">
  <title>Drawdown Loss vs Required Gain to Break Even</title>
  <desc>Drawdowns vs required recovery gains illustrating the non-linear math of wealth restoration.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="arithmetic-vs-geometric-returns-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="arithmetic-vs-geometric-returns-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="arithmetic-vs-geometric-returns-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="arithmetic-vs-geometric-returns-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="arithmetic-vs-geometric-returns-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="arithmetic-vs-geometric-returns-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#arithmetic-vs-geometric-returns-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#arithmetic-vs-geometric-returns-en__blurShadow)"/>
  </g>

  <g id="arithmetic-vs-geometric-returns-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Drawdown Loss vs Required Gain to Break Even</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="421" y="762" width="148" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="495" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">11.1</text><text x="495" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">10% Loss</text></g><g><rect x="731" y="762" width="148" height="28" rx="18" fill="#C2410C" class="svga-candle" style="animation-delay:0.90s;"/><text x="805" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#C2410C" class="svga-late" style="animation-delay:1.15s;">25</text><text x="805" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">20% Loss</text></g><g><rect x="1041" y="685" width="148" height="105" rx="18" fill="#3730A3" class="svga-candle" style="animation-delay:1.25s;"/><text x="1115" y="665" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#3730A3" class="svga-late" style="animation-delay:1.50s;">100</text><text x="1115" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">50% Loss</text></g><g><rect x="1351" y="370" width="148" height="420" rx="18" fill="#DC2626" class="svga-candle" style="animation-delay:1.60s;"/><text x="1425" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#DC2626" class="svga-late" style="animation-delay:1.85s;">400</text><text x="1425" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">80% Loss</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Drawdowns vs required recovery gains illustrating the non-linear math of wealth restoration.</figcaption>
</figure>

## The Asymmetry of Losses

**A percentage drop shrinks the base on which all future gains must work.** When an investment falls by half, getting back to even requires twice that percentage in gains.

Imagine starting with ₹100 (*illustration only*). A 50% loss removes ₹50, leaving you with ₹50. To reach ₹100 again, you do not need ₹50 added to an untouched ₹100 base; you must generate that ₹50 entirely from your remaining ₹50. That is a 100% gain on the surviving capital.

| Drop from peak | Rupee value of ₹100 | Gain needed to break even |
| --- | --- | --- |
| −10% | ₹90 | +11.1% |
| −20% | ₹80 | +25% |
| −50% | ₹50 | +100% |
| −80% | ₹20 | +400% |
| −90% | ₹10 | +900% |

Every extra percentage point of loss requires a steeply accelerating climb just to recover what you had. A mild dip needs a slightly larger recovery; a severe drawdown demands a mountain.

---

## Arithmetic vs Geometric: The Average Trap

**The arithmetic return is the simple average of individual periods, while the geometric return is the real compounded rate of growth.** One describes what happens on a paper summary; the other tells you how many rupees are left in your hands.

Take Divya's two years. In year one, ₹100 grows 50% to ₹150. In year two, ₹150 falls 50% to ₹75.

- **Arithmetic average:** (+50% − 50%) ÷ 2 = 0% per year.
- **Geometric return:** Over two years, ₹100 became ₹75. That is a total loss of 25%, or about −13.4% per year compounded.

The simple average promises zero loss, but the compounded reality delivered a loss of one quarter of her initial savings. An arithmetic average always sits higher than the geometric return whenever returns fluctuate. The only time the two match is when returns are identical every single year.

---

## Volatility Drag: The Hidden Tax on Bumps

**The gap between the simple average and your compounded return is called volatility drag.** The wilder the swings in your portfolio, the larger the wedge between the returns you read in brochures and the money you actually keep.

Consider two paths that both produce an arithmetic average of 10% per year over two years (*illustration only*):

- **Smooth Path:** +10% in year one, +10% in year two. ₹100 becomes ₹110, then ₹121.
- **Bumpy Path:** +30% in year one, −10% in year two. Average is still (+30% − 10%) ÷ 2 = 10%. But ₹100 becomes ₹130, and then falls 10% to ₹117.

Both paths have the exact same 10% average, but the smooth path leaves you with ₹121 while the bumpy path leaves you with ₹117. The ₹4 gap is volatility drag. Fluctuations consume wealth even when the average looks respectable. The wider the swings, the more capital is quietly eroded along the way.

*For the curious: a common rule of thumb approximates the geometric return as the arithmetic average minus half the variance (the square of standard deviation). Greater volatility directly depresses the compounded outcome.*

---

## Where the Maths Catches People Out

- **Pitch decks and averages.** Marketers frequently quote simple arithmetic averages across multiple years or asset classes because the number is mathematically higher than what an investor compounding money actually earned.
- **Small drops feel deceptively easy.** A 20% drawdown requires a 25% gain to recover, which feels manageable; but once a drop crosses 50%, the required gain passes 100%, turning recovery into a monumental task.
- **Ignoring capital preservation.** Because losses hurt future compounding far more than equal gains help, avoiding massive drawdowns is mathematically more powerful than chasing occasional speculative spikes.

---

## Back to the Chai Break

Arjun shows Divya the math on a napkin. "Your ₹100 turned into ₹150, but then losing half wiped out ₹75, leaving you with ₹75."

Divya stares at the paper. "So a 50% drop needed a 100% gain to repair, not a 50% gain."

"Exactly," Arjun says. "Averages tell you about the numbers; geometry tells you about your rupees."

---

## One Question to Keep

*When reviewing past performance, am I looking at a simple average or the true compounded annual growth rate?*

**Honest reflection:** Knowing the recovery arithmetic reveals why protecting capital from deep drawdowns matters far more to your final wealth than chasing volatile peaks.

---

## Check Yourself

**1. If an investment falls by 20%, what percentage gain is required from the new balance to break even?**

- **A.** 20%
- **B.** 25%
- **C.** 30%
- **D.** 15%

<details><summary>Show answer</summary>

**B. 25%** — Starting at ₹100, a 20% drop brings the balance to ₹80. To return to ₹100, you need to gain ₹20 on an ₹80 base: (20 ÷ 80) × 100 = 25%.

</details>

**2. An asset gains +50% in Year 1 and falls −50% in Year 2. What is its compounded geometric result over both years?**

- **A.** 0%
- **B.** +25%
- **C.** −25%
- **D.** −50%

<details><summary>Show answer</summary>

**C. −25%** — ₹100 grows by 50% to ₹150, and then drops by 50% to ₹75. The overall compounded loss is ₹25 on ₹100, which is −25%.

</details>

**3. What causes volatility drag in an investment portfolio?**

- **A.** Fluctuations in returns shrinking the compounding base after down periods
- **B.** Higher fees charged exclusively on volatile trading days
- **C.** The difference between dividend yield and capital gains
- **D.** Government transaction taxes applied to year-end statements

<details><summary>Show answer</summary>

**A. Fluctuations in returns shrinking the compounding base after down periods** — Volatility drag arises because negative returns shrink the principal base on which subsequent returns compound, widening the gap between simple average returns and true compounded growth.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [Bogle's Return Decomposition: Earnings, Dividends, and Multiple Change](/guides/bogle-return-decomposition/) · [Underwater Curves and Intra-Year Drawdowns: The Admission Price of Equity](/guides/underwater-curves-intra-year-drawdowns/) · [Why the Market's Best and Worst Days Often Cluster Together](/guides/cost-of-missing-best-days/)
- **Glossary Terms:** [Arithmetic Return](/glossary/#arithmetic-return) · [Geometric Return](/glossary/#geometric-return) · [CAGR](/glossary/#cagr) · [Drawdown](/glossary/#drawdown) · [Volatility Drag](/glossary/#volatility-drag)
