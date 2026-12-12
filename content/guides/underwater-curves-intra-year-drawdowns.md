---
title: "Underwater Curves and Intra-Year Dips: The Admission Price of Equity"
slug: "underwater-curves-intra-year-drawdowns"
description: "Why a year can end up and still contain a deep fall, how an underwater curve shows depth and duration, and how to read recovery time as a range."
canonical: "https://markets.fundyourfreedom.in/guides/underwater-curves-intra-year-drawdowns/"
track: "Volatility & Risk"
terminal_section: "ATH & Drawdown Tracker"
terminal_anchor: "/#drawdownTrackerSection"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["arithmetic-vs-geometric-returns", "risk-volatility-and-loss"]
also_covers: ["Peak-to-Trough Market Fall", "Maximum Drawdown & Recovery Time", "Intra-Year Market Corrections"]
---

# Underwater Curves and Intra-Year Dips: The Admission Price of Equity

*By the end of this guide, you will know why a year can end "up" and still contain a deep fall, how an underwater curve shows that fall, and how to read recovery time as a range.*

Farhan opens his year-end statement. The Nifty was up about 15% for 2020, and the statement says so. But he still remembers March, when the screen turned red and the news used the word "crash."

Both memories are true. A year-end number keeps only the endpoints, and the dips in between are what people call the "admission price" of equity: the discomfort that can come with owning it. It is not a fee that buys any particular result.

---

## Two Numbers for One Year

**A calendar-year return compares the first day with the last day. A drawdown measures the fall from a peak to the lowest point after it.** They answer different questions.

An *intra-year dip* happens inside one calendar year. Some drawdowns last longer and stretch across years, as in 2008.

In 2020, the Nifty 50 price index closed about 14.9% above its level at the end of 2019. Yet it fell about 38.4% from its 14 January close of 12,362 to its 23 March close of 7,610. The year ended "up" with a deep dip in the middle.

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Underwater Curve: Depth vs Recovery">
  <title>Underwater Curve: Depth vs Recovery</title>
  <desc>An underwater curve tracks the drop from previous all-time peaks down to the trough, staying negative until a full recovery to new highs.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="underwater-curves-intra-year-drawdowns-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="underwater-curves-intra-year-drawdowns-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#0F766E" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#0F766E" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="underwater-curves-intra-year-drawdowns-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="underwater-curves-intra-year-drawdowns-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="underwater-curves-intra-year-drawdowns-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="underwater-curves-intra-year-drawdowns-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#underwater-curves-intra-year-drawdowns-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#underwater-curves-intra-year-drawdowns-en__blurShadow)"/>
  </g>

  <g id="underwater-curves-intra-year-drawdowns-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Underwater Curve: Depth vs Recovery</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <line x1="300.0" y1="760.0" x2="1640.0" y2="760.0" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="768.0" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">-12</text><line x1="300.0" y1="642.5" x2="1640.0" y2="642.5" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="650.5" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">19</text><line x1="300.0" y1="525.0" x2="1640.0" y2="525.0" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="533.0" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">50</text><line x1="300.0" y1="407.5" x2="1640.0" y2="407.5" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="415.5" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">81</text><line x1="300.0" y1="290.0" x2="1640.0" y2="290.0" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="298.0" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">112</text><line x1="300.0" y1="760.0" x2="1640.0" y2="760.0" stroke="#1E293B" stroke-width="3"/>
    <text x="300.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">Peak</text><text x="568.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">Drop begins</text><text x="836.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">Trough</text><text x="1104.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">Rebound</text><text x="1372.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">Recovery</text><text x="1640.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">New high</text>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">An underwater curve tracks the drop from previous all-time peaks down to the trough, staying negative until a full recovery to new highs.</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## The Underwater Curve

**An underwater curve shows, for every day, how far the index is below its previous high.** On a day at a new high, the curve sits at zero. When the index falls, the curve drops below zero, and it stays there until a new high is reached.

*For the curious: drawdown = (current level ÷ previous peak) − 1. A fall from 100 to 62 is −38%.*

The curve shows two things at once. **Depth** is how far down it went. **Duration** is how long it stayed under water. A deep dip that recovers quickly and a shallow one that lingers look very different on this curve.

---

## Why Falls Cost More to Undo

**The gain needed to get back is bigger than the fall.** After a 38.4% drop, the index must rise about 62% to return to the old high (12,362 ÷ 7,610 ≈ 1.62). A 60% fall needs about a 150% rise.

This is why the underwater curve is useful. It keeps the depth in view, which a simple yearly return can hide.

---

## Recovery Time as a Range

**Past falls took very different lengths of time to get back to the old peak.** Here are three, using daily closing levels of the Nifty 50 price index. These figures exclude dividends.

| Peak close | Lowest close | Fall | First close above the old peak | Peak to recovery |
| --- | --- | --- | --- | --- |
| 8 Jan 2008 (6,288) | 27 Oct 2008 (2,524) | −59.9% | Nov 2010 | about 2 years 10 months |
| 9 Nov 2010 (6,302) | 20 Dec 2011 (4,544) | −27.9% | 1 Nov 2013 (6,307) | about 3 years |
| 14 Jan 2020 (12,362) | 23 Mar 2020 (7,610) | −38.4% | 9 Nov 2020 | about 10 months |

So the recovery times run from under a year to about three years. Three episodes are a small sample, and they say what happened, not what will happen. A different index, a single stock or a different era can look quite different, and some falls never fully recover.

---

## Where It Misleads

**Past recovery is not a promise.** Every fall in the table was later regained. That describes the past, and it gives no guarantee that the next one will follow the same pattern or timing.

**The data frequency matters.** A chart of month-end values can miss the lowest point. Daily closes catch more of the dip, and intraday lows go lower still.

**Dividends shorten the climb.** Counting dividends would bring recoveries slightly earlier. See [price index vs TRI](/guides/price-index-vs-tri-dividend-yield/).

**Seeing it is different from living it.** The curve shows what the index did. It does not show what any person did during the fall, and each person's result depends on their own timing and choices.

---

## Why a Good Year Still Feels Rough

**Memory records the lows, while a statement records the finish.** This is the same point as in the [direction vs width guide](/guides/direction-vs-width-market-temperament/): the endpoint can hide a bumpy road.

---

## Back to the Statement

Farhan looks at the underwater curve for 2020. It dropped to −38% by late March and was back at zero by November. "So the statement was right," he says. "And so was my memory of March."

---

## A Question for Your Own Statement

*Besides how a year ended, how far below its peak did it go, and for how long?*

**What the curve cannot tell you:** when the next fall will come, how deep it will be, or whether and when it will recover.

**See it on the terminal:** [Drawdown](/#drawdownTrackerSection)

---

*This guide is for general educational purposes only. It describes past market falls and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [Direction vs Width: Why "Elevated Swings" Doesn't Mean a Falling Market](/guides/direction-vs-width-market-temperament/) · [Price Index vs Total Return (TRI) and Dividend Yield Traps](/guides/price-index-vs-tri-dividend-yield/) · [Why Rolling Returns and SIP XIRR Give a Fuller Picture](/guides/rolling-returns-and-sip-xirr/)
- **Glossary Terms:** [Drawdown](/glossary/#drawdown) · [Underwater Curve](/glossary/#underwater-curve)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/underwater-curves-intra-year-drawdowns.en.svg" alt="Comparison between calendar-year returns that measure end-to-end performance and drawdowns that measure peak-to-trough falls." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Two distinct metrics describing the same investment journey</figcaption>
</figure>
