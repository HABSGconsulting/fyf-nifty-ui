---
title: "How to Read the Waterfall Calendar, Bridges and Moving Averages"
slug: "waterfall-calendar-bridges-moving-averages"
description: "How to read a waterfall calendar and its bridges, why the step after a weekend can look big, and why a 200-day moving average looks almost flat inside a 30-day window."
canonical: "https://markets.fundyourfreedom.in/guides/waterfall-calendar-bridges-moving-averages/"
track: "Charts"
terminal_section: "Waterfall Calendar"
terminal_anchor: "/#waterfallWrap"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["average-median-mode", "reading-charts-axes-scales"]
also_covers: ["200-Day Moving Average (SMA 200)", "Weekend Price Gaps", "Monthly Return Waterfall Charts"]
---

# How to Read the Waterfall Calendar, Bridges and Moving Averages

*By the end of this guide, you will know how to read a waterfall calendar and its bridges, why the step after a weekend can look big, and why a 200-day average looks almost flat inside a 30-day window.*

Neel opens the chart and asks two questions. "Why is there a big step after the weekend? And why is the 200-day line almost flat while the price jumps around?"

---

## How to Read the Waterfall Calendar

**In this guide, a waterfall calendar shows each trading day's close-to-close step as a bar, laid out by calendar date.** An up-step is one colour and a down-step another. The bars add up to the total change over the period.

**A bridge marks the days the market was shut between two bars.** There are three kinds:

- **Weekend bridge:** Saturday and Sunday between Friday and Monday.
- **Holiday bridge:** a market holiday between two trading days.
- **Special-session note:** a weekend or holiday session, such as a Budget Sunday. The bridge is split around it.

A bridge is a reminder that adjacent bars are not equal lengths of calendar time.

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Anatomy of a Waterfall Step and 200-Day Average">
  <title>Anatomy of a Waterfall Step and 200-Day Average</title>
  <desc>How a waterfall calendar bridges non-trading days, and why a 200-day average moves slowly: each new session replaces just 1/200th of the calculation.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="waterfall-calendar-bridges-moving-averages-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="waterfall-calendar-bridges-moving-averages-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="waterfall-calendar-bridges-moving-averages-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="waterfall-calendar-bridges-moving-averages-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="waterfall-calendar-bridges-moving-averages-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="waterfall-calendar-bridges-moving-averages-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#waterfall-calendar-bridges-moving-averages-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#waterfall-calendar-bridges-moving-averages-en__blurShadow)"/>
  </g>

  <g id="waterfall-calendar-bridges-moving-averages-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Anatomy of a Waterfall Step and 200-Day Average</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Daily Close Step</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">Tracks change from prior</text><text x="375" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">trading close (e.g. Fri</text><text x="375" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">to Mon covers 3 calendar</text><text x="375" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">days across the weekend</text><text x="375" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">bridge).</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">The Non-Trading</text><text x="765" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Bridge</text><text x="765" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">Marks closed days</text><text x="765" y="573" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">(weekends or holidays)</text><text x="765" y="603" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">where external news</text><text x="765" y="633" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">accumulates before the</text><text x="765" y="663" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">next session opens.</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Rolling SMA 200</text><text x="1155" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">Drops the oldest close</text><text x="1155" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">(day -200) and adds</text><text x="1155" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">today&#x27;s close; 170 of 200</text><text x="1155" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">inputs remain unchanged</text><text x="1155" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">over 30 days.</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">The 1/200th</text><text x="1545" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Dampener</text><text x="1545" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">Even a 2,000-point jump</text><text x="1545" y="573" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">between the entering and</text><text x="1545" y="603" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">exiting close moves the</text><text x="1545" y="633" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">200-day average line by</text><text x="1545" y="663" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">only 10 points.</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How a waterfall calendar bridges non-trading days, and why a 200-day average moves slowly: each new session replaces just 1/200th of the calculation.</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## Steps Add Up

**A close-to-close step is one trading day's close minus the previous trading day's close.** Here is a real example from the Nifty 50:

| Close | Level | Step (points) | Step (%) |
| --- | --- | --- | --- |
| Fri 4 Dec 2026 | 25,698.90 | n/a | n/a |
| Mon 7 Dec | 25,921.20 | +222.30 | +0.87% |
| Tue 8 Dec | 25,935.35 | +14.15 | +0.05% |
| Wed 9 Dec | 25,963.35 | +28.00 | +0.11% |

The three steps add up to +264.45 points, which is exactly 25,963.35 − 25,698.90. Percentages compare better across years.

---

## Why the Step After the Weekend Looks Big

**A weekend step is one trading step that spans three calendar days.** Friday's close to Monday's close covers Saturday and Sunday, when the market was shut. The Monday step is the first chance for the price to reflect anything that happened in between.

Does that make weekend steps bigger? In the Nifty 50 data for September to December 2026, 11 regular Friday-to-Monday steps averaged 1.08% in absolute terms, against 0.77% across all 67 steps. The directions were mixed. With 11 weekends, this is a description of one stretch, not a rule.

---

## What a 200-Day Average Is

**A 200-day simple moving average (SMA 200) is the average of the last 200 closes.** Each trading day, the newest close enters and the oldest leaves.

**Rule of thumb: the line moves by one 200th of the gap between the day that enters and the day that leaves.** If today's close is 2,000 points above the close that drops out, the average rises by only 10 points.

The line also lags. The closes in a 200-day average have an average age of about 100 days, so it reflects the middle of the last 200 days, not today.

---

## Why It Looks Flat in 30 Days

**Over 30 days, only 30 of the 200 closes change.** The other 170 stay in the average. So the line moves slowly even when the price jumps.

A real example from the Nifty 50, using 232 daily closes from a market-data feed (1 January to 9 December 2026, retrieved 9 December 2026):

- Over the 30 sessions to 9 December, the index rose about 14%, from about 22,750 to 25,963. Inside the window it ranged from 22,699 to 26,151.
- Over the same 30 sessions, the SMA 200 went from about 24,084 to about 24,004, a fall of 0.33%.
- Its whole range in that window was about 0.3%, against about 15% for the price.

The line even fell while the price rose. The 30 closes that dropped out (5 January to mid-February) averaged about 25,600. The 30 that entered averaged about 25,065. A higher-priced old stretch left, a lower-priced new stretch came in, and the average edged down.

On a chart scaled to the price, a 0.3% movement looks like a flat line.

---

## Descriptive, Not a Signal

**A moving average describes where prices have been on average.** On 9 December 2026 the Nifty closed about 8% above its roughly 24,000 200-day average. That says where the price sits relative to its own recent history.

It is not a buy or sell signal. This guide doesn't use crossovers, and nothing here says what happens next.

---

## For the Curious

New SMA = old SMA + (new close − oldest close) ÷ 200. Over 30 days, the SMA changes by the sum of 30 such terms. In the example, (25,065 − 25,602) × 30 ÷ 200 ≈ −80 points, which is −0.33% of 24,084.

---

## Back to Neel

Neel looks again. The Monday bar is one step across a weekend bridge. The flat line is 170 closes that stay in the average, plus 30 that changed. "So the line moves slowly because most of it stays put," he says.

---

## One Question to Keep

*When a bar looks tall or a long moving average looks flat, am I checking the bridge behind the bar and how many old closes stay in the average?*

**Honest reflection:** Close-to-close steps, calendar bridges, and moving averages describe where prices have been; they are not buy or sell signals.

**See it on the terminal:** [Waterfall Calendar](/#waterfallWrap)

---

*This guide is for general educational purposes only. It describes how chart elements are calculated and does not predict prices or constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [A Flat Index, an Active Market](/guides/flat-index-active-market/) · [Reading Historical Ranges Without Turning Them Into Forecasts](/guides/reading-historical-ranges/)
- **Glossary Terms:** [Close-to-Close Step](/glossary/#close-to-close) · [Simple Moving Average](/glossary/#sma) · [Weekend Bridge](/glossary/#bridge)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/waterfall-calendar-bridges-moving-averages.en.svg" alt="Anatomy of waterfall steps showing daily returns, weekend bridges across non-trading days, and the slow-moving 200-day average line." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>How non-trading bridges and long moving averages work together</figcaption>
</figure>
