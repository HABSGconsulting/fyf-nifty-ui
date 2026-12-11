---
title: "SIP Mechanics: Rupee-Cost Averaging and Cash-Flow Timing"
slug: "sip-mechanics"
description: "How a Systematic Investment Plan buys units across market cycles, how rupee-cost averaging works mathematically, and why timing instalments cannot remove market risk."
canonical: "https://markets.fundyourfreedom.in/guides/sip-mechanics/"
domain: "concepts"
track: "Mutual Fund Basics"
level: "foundation"
prerequisites: []
also_covers: ["Rupee-Cost Averaging Explained", "Systematic Investment Plan Timing", "What SIP Does and Does Not Guarantee"]
terminal_section: "Guides Hub"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# SIP Mechanics: Rupee-Cost Averaging and Cash-Flow Timing

*By the end of this guide, you will know exactly how a SIP purchases fund units, how rupee-cost averaging lowers your average purchase cost, and what automated investing cannot protect you against.*

Dev shows Meera his phone over evening tea. "I set up a ₹10,000 monthly SIP so my equity investments are protected from market crashes." Meera sets her cup down. "A SIP does not stop your portfolio from falling. It just buys whatever the market prices that day."

A Systematic Investment Plan is often marketed like a shield against loss. In reality, it is simply an automated schedule of purchases.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Units Purchased per ₹10,000 Instalment">
  <title>Units Purchased per ₹10,000 Instalment</title>
  <desc>How fixed rupee instalments acquire unequal units when prices fluctuate (Month 1: ₹200 NAV, Month 2: ₹100 NAV, Month 3: ₹200 NAV).</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="sip-mechanics-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="sip-mechanics-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="sip-mechanics-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="sip-mechanics-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="sip-mechanics-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="sip-mechanics-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#sip-mechanics-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#sip-mechanics-en__blurShadow)"/>
  </g>

  <g id="sip-mechanics-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Units Purchased per ₹10,000 Instalment</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="447" y="580" width="198" height="210" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="546" y="560" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">50</text><text x="546" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Month 1 (NAV ₹200)</text></g><g><rect x="861" y="370" width="198" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="960" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">100</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Month 2 (NAV ₹100)</text></g><g><rect x="1274" y="580" width="198" height="210" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1373" y="560" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">50</text><text x="1373" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Month 3 (NAV ₹200)</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How fixed rupee instalments acquire unequal units when prices fluctuate (Month 1: ₹200 NAV, Month 2: ₹100 NAV, Month 3: ₹200 NAV).</figcaption>
</figure>

## How a SIP Actually Buys

**A Systematic Investment Plan is a recurring bank instruction, not an asset class or an insurance policy.** Every month or quarter, a fixed rupee sum leaves your bank account to buy units of a chosen mutual fund at that day's Net Asset Value (NAV). If the NAV is high, your fixed sum purchases fewer units; if the NAV drops, that same sum purchases more units.

You do not buy a fixed number of shares or units. You spend a fixed amount of cash, letting the price dictate the quantity.

---

## Rupee-Cost Averaging at Work

**Rupee-cost averaging works because buying equal rupee amounts forces you to acquire more units at low prices than at high prices.** The math is straightforward. Consider three consecutive monthly instalments of ₹10,000 each (*illustration only*):

| Month | Fixed Instalment | Fund NAV | Units Bought |
| --- | --- | --- | --- |
| Month 1 | ₹10,000 | ₹200 | 50 |
| Month 2 | ₹10,000 | ₹100 | 100 |
| Month 3 | ₹10,000 | ₹200 | 50 |

Over three months, you invested a total of ₹30,000 and accumulated 200 units. Your average cost per unit is ₹150 (₹30,000 ÷ 200). Notice that the simple arithmetic average of the three NAVs is about ₹167 ((200 + 100 + 200) ÷ 3). Your actual cost per unit is lower than the average price over the period because half of all your units were purchased during the Month 2 dip.

At the end of Month 3, with the NAV back at ₹200, your 200 units are worth ₹40,000 (200 × ₹200), yielding an unrealised gain of ₹10,000 despite the market merely returning to its starting level.

---

## Cash-Flow Timing vs Lump Sums

**A SIP aligns investing with when you earn cash, but it does not inherently beat investing money upfront.** If you receive a monthly salary, a SIP is the natural way to invest money as it arrives. However, comparing a SIP to a lump sum depends entirely on the path of prices.

In a market that climbs steadily, a lump sum invested on day one puts every rupee to work at the lowest price. A SIP in that same rising market buys each successive instalment at higher prices, raising your average purchase cost. Conversely, in a falling or volatile sideways market, a SIP shines by picking up cheaper units along the way. Neither approach is universally superior; each responds differently to the market's sequence of prices.

---

## The Dilution of the Averaging Effect

**Rupee-cost averaging matters most when your accumulated balance is small relative to your monthly instalment.** In your first year, a ₹10,000 monthly instalment meaningfully changes your portfolio's average cost. After ten years, when your accumulated portfolio might stand at ₹25 lakh (*illustration only*), adding another ₹10,000 barely moves the needle.

At that stage, a 10% market drop removes ₹2.5 lakh from your portfolio in days, while your fresh ₹10,000 purchase merely buys a small handful of discounted units. The disciplined schedule continues, but the cushion of rupee-cost averaging fades as your total wealth grows.

---

## What a SIP Cannot Do

- **Downside protection.** A SIP does not prevent losses. When the underlying market falls, the entire accumulated corpus drops in value regardless of how gradually you bought it.
- **Superiority over lump sum.** A SIP is not mathematically superior in all environments; in a steady bull market, staggering purchases delivers a lower return than deploying capital immediately.
- **Guaranteed positive returns.** Staggering purchases across a declining market only results in a gain if the asset eventually recovers above your average cost. If an asset permanently declines, averaging down simply accumulates losses.
- **Date sensitivity.** Switching your monthly debit date from the 1st to the 15th creates no predictable advantage; over multi-year horizons, date selection produces negligible differences.

---

## Back to the Balcony

Dev reviews the three-month numbers on his napkin. "So a SIP lowers my average cost during dips because ₹10,000 buys 100 units instead of 50." Meera nods. "Exactly. It manages your behaviour and timing, but if the whole market drops twenty percent after ten years, your accumulated units still feel every bit of that fall."

---

## One Question to Keep

*Is my monthly instalment still large enough to average down my total portfolio, or has accumulated wealth made market direction the dominant force?*

**Honest reflection:** While a Systematic Investment Plan is a practical mechanism for matching investments to monthly income and avoiding the temptation to time purchases, it cannot eliminate asset volatility or protect an accumulated portfolio from a broader market decline.

---

## Check Yourself

**1. Why does rupee-cost averaging result in an average purchase cost lower than the simple average of market prices?**

- **A.** Fund managers waive management fees during market drawdowns
- **B.** The investor automatically buys more units at lower prices and fewer units at higher prices
- **C.** Mutual funds provide bonus units whenever market benchmarks decline
- **D.** The exchange guarantees a discounted execution price on automated orders

<details><summary>Show answer</summary>

**B. The investor automatically buys more units at lower prices and fewer units at higher prices** — Because a fixed rupee sum is invested each month, more units are purchased when the NAV is depressed and fewer units when the NAV is elevated, pulling the weighted average cost below the simple arithmetic average.

</details>

**2. Under which market condition does a one-time lump sum investment mathematically outperform an equivalent SIP staggered over the same period?**

- **A.** A protracted sideways volatile market
- **B.** A sustained and continuous bull market
- **C.** A sharp multi-year market downturn
- **D.** A market experiencing alternating annual cycles

<details><summary>Show answer</summary>

**B. A sustained and continuous bull market** — In a continuous bull market, deploying the entire sum on day one captures the lowest available prices, whereas a SIP buys successive tranches at progressively higher NAVs.

</details>

**3. What happens to the averaging benefit of a fixed monthly SIP instalment as the total portfolio grows over ten or fifteen years?**

- **A.** The averaging benefit increases exponentially as total units accumulate
- **B.** The averaging benefit remains identical because monthly instalments never change
- **C.** The averaging benefit dilutes because the new instalment becomes a tiny fraction of the total balance
- **D.** The averaging benefit converts automatically into an assured capital guarantee

<details><summary>Show answer</summary>

**C. The averaging benefit dilutes because the new instalment becomes a tiny fraction of the total balance** — As the total portfolio balance expands to many multiples of the monthly instalment, a fresh purchase barely alters the overall portfolio cost basis, leaving total wealth predominantly exposed to overall market swings.

</details>

**4. Which of the following is an accurate statement about Systematic Investment Plans?**

- **A.** A SIP guarantees positive returns if held for at least three years
- **B.** A SIP protects the accumulated capital from market crashes
- **C.** A SIP is a disciplined cash-flow mechanism, not a separate asset class or insurance
- **D.** Changing your SIP execution date to mid-month reliably boosts long-term returns

<details><summary>Show answer</summary>

**C. A SIP is a disciplined cash-flow mechanism, not a separate asset class or insurance** — A SIP is an automated order mechanism to deploy savings into mutual funds. It offers neither downside capital guarantees nor magic return boosts based on calendar dates.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [Why Rolling Returns and SIP XIRR Give a Fuller Picture](/guides/rolling-returns-and-sip-xirr/) · [How to Read FII, DII, and SIP Flows Without Guessing the Cause](/guides/reading-fii-dii-sip-flows/)
- **Glossary Terms:** [Systematic Investment Plan (SIP)](/glossary/#systematic-investment-plan) · [Rupee-Cost Averaging](/glossary/#rupee-cost-averaging) · [Net Asset Value (NAV)](/glossary/#net-asset-value) · [Lump Sum Investing](/glossary/#lump-sum-investing) · [Sequence of Returns](/glossary/#sequence-of-returns)
