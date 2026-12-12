---
title: "Why Rolling Returns and SIP XIRR Give a Fuller Picture"
slug: "rolling-returns-and-sip-xirr"
description: "How one start date can mislead, how rolling returns show the full range of outcomes, and how lump sums and monthly investing respond differently to the same market path."
canonical: "https://markets.fundyourfreedom.in/guides/rolling-returns-and-sip-xirr/"
track: "Returns & Compounding"
terminal_section: "Rolling returns"
terminal_anchor: "/#rollingSection"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["time-value-of-money", "percentiles-quartiles-ranges", "samples-windows-overlap", "sip-mechanics"]
also_covers: ["Start-Date Luck in Investing", "Consistency of Returns Over Time", "Rolling SIP Performance"]
---

# Why Rolling Returns and SIP XIRR Give a Fuller Picture

*By the end of this guide, you will know why one start date can mislead, how rolling returns show the full range of outcomes, and how lump sums and monthly investing differ.*

Nikhil says, "Five years in the Nifty gave me 13% a year." His friend Pooja says, "Mine gave 4%." They both tracked the same index over five years, but they quoted different start dates (*invented numbers*).

Both are right. The start date changed the answer.

---

## Start-Date Luck

**A point-to-point return depends on two dates: when you started and when you stopped.** Move either date, and the answer moves. A chart that shows one five-year window is showing one outcome from many that were possible.

That outcome can look better or worse than typical, simply because of where the dates fell. That is start-date luck. A single window is still useful, but it is one answer, not the whole picture.

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Lump Sum vs Monthly SIP (5-Year Paths)">
  <title>Lump Sum vs Monthly SIP (5-Year Paths)</title>
  <desc>How market path changes outcomes: a dip with recovery rewards monthly SIP via rupee-cost averaging, while a steady rise slightly favours a lump sum.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="rolling-returns-and-sip-xirr-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="rolling-returns-and-sip-xirr-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="rolling-returns-and-sip-xirr-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="rolling-returns-and-sip-xirr-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="rolling-returns-and-sip-xirr-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="rolling-returns-and-sip-xirr-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#rolling-returns-and-sip-xirr-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#rolling-returns-and-sip-xirr-en__blurShadow)"/>
  </g>

  <g id="rolling-returns-and-sip-xirr-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Lump Sum vs Monthly SIP (5-Year Paths)</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="421" y="601" width="148" height="189" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="495" y="581" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">5.4</text><text x="495" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Path A (Dip &amp; Recovery): Lump Sum</text></g><g><rect x="731" y="370" width="148" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="805" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">12</text><text x="805" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Path A (Dip &amp; Recovery): SIP XIRR</text></g><g><rect x="1041" y="601" width="148" height="189" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1115" y="581" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">5.4</text><text x="1115" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Path B (Steady Rise): Lump Sum</text></g><g><rect x="1351" y="608" width="148" height="182" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1425" y="588" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">5.2</text><text x="1425" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Path B (Steady Rise): SIP XIRR</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How market path changes outcomes: a dip with recovery rewards monthly SIP via rupee-cost averaging, while a steady rise slightly favours a lump sum.</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## Rolling Returns

**A rolling return slides the window forward and records the answer each time.** Take every possible five-year window, one starting each month, and work out the yearly return for each. You end up with many answers instead of one.

Then you read the spread: the **minimum** (the worst window), the **median** (the middle one) and the **maximum** (the best). A wide gap between the minimum and maximum means start dates mattered a lot.

Here is an invented history of 120 rolling five-year windows on a price index (*illustration only*):

| Measure | Yearly return |
| --- | --- |
| Minimum | −2% |
| Median | 10% |
| Maximum | 22% |

The median says what a typical window gave. The minimum and maximum say how far a start date could take you either way. Nikhil's 13% and Pooja's 4% are two points in that range.

**How much history is needed?** 120 monthly start dates cover 10 years, and each window then runs for five more. So 120 windows need about 15 years of data. Five years of data gives just one window.

A price index leaves out dividends. A total return version would sit higher; see the [price index vs TRI guide](/guides/price-index-vs-tri-dividend-yield/).

---

## Lump Sum vs Monthly Investing

**A lump sum puts all the money in on day one. A monthly SIP puts in a fixed amount every month.** Monthly investing is measured with [XIRR](/glossary/#xirr), because each instalment is in the market for a different length of time.

**A rolling SIP XIRR repeats this for every start month.** Pick a start month, invest the same amount each month for five years, and work out the XIRR. Then move to the next start month and repeat. You get a range of XIRRs, one per start month.

The two methods respond differently to the path. Here are two invented five-year paths (*illustration only*). The index level is shown at the end of each year, with straight lines between. The SIP is ₹1,000 at the start of each month, ₹60,000 in total.

| Year | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Path A: dip, then recovery | 100 | 90 | 80 | 95 | 110 | 130 |
| Path B: steady rise | 100 | 106 | 112 | 118 | 124 | 130 |

| Path | Lump sum (yearly) | Monthly investing (XIRR) |
| --- | --- | --- |
| A: dip, then recovery | about 5.4% | about 12.0% |
| B: steady rise | about 5.4% | about 5.2% |

Both paths end 30% higher. On Path A, monthly instalments buy more at the low prices, so the XIRR is higher. On Path B, later instalments buy at higher prices and have less time to grow, so the lump sum does slightly better. Neither is better in general. They give different shapes of outcome.

---

## Where It Misleads

**Rolling ranges are history, not forecasts.** The minimum, median and maximum describe the sample you measured. A future window can fall outside them.

**Overlapping windows are not independent.** Consecutive five-year windows share 59 of 60 months, so 120 windows do not mean 120 separate experiences. Twenty years of history holds only about four separate five-year blocks.

**The sample defines the answer.** Which index, whether it counts dividends, and which dates are covered all change the range. A range from a calm era says little about a stormy one.

**A median is not a promise.** Half of all windows were below it, and the minimum is a reminder that a bad start date can happen.

---

## How Holding Period Narrows the Range

**As the window lengthens, the spread of yearly returns usually narrows.** A one-year window can swing wildly between its best and worst. A ten-year window averages across more ups and downs, so the minimum and maximum sit closer together. This describes past windows. It does not say what any future window will return.

---

## Back to Nikhil and Pooja

Pooja looks at the table. "So 13% and 4% are both inside the range." Nikhil nods. "And the median is the middle."

"Next time someone shows me one chart," Pooja says, "I'll ask what other start dates gave."

---

## One Question to Keep

*If I had started a year earlier or later, how different would this answer be?*

**Honest reflection:** A rolling range describes what past windows delivered. It cannot say which window you will live through, or whether the future will stay inside it.

**See it on the terminal:** [Rolling Returns](/#rollingSection)

---

*This guide is for general educational purposes only. It explains how return ranges are measured and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [How to Read a Return: Absolute, CAGR and XIRR](/guides/absolute-cagr-xirr/) · [Price Index vs Total Return (TRI) and Dividend Yield Traps](/guides/price-index-vs-tri-dividend-yield/) · [Real Returns: What Inflation Does to ₹1 Lakh](/guides/real-returns-inflation/)
- **Glossary Terms:** [Rolling Returns](/glossary/#rolling-returns) · [XIRR](/glossary/#xirr) · [SIP](/glossary/#sip)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/rolling-returns-and-sip-xirr.en.svg" alt="Comparison of Lump Sum vs Monthly SIP across market trends and start-date sensitivity." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>How market path and timing fundamentally shape investment outcomes</figcaption>
</figure>
