---
title: "RSI, Tail Days, Streaks and Weekday Claims"
slug: "rsi-tail-days-streaks-weekdays"
description: "How to test a claim like 'Mondays are bad for the market,' and what RSI, streaks and 2% days do and do not tell you, with the sample size shown each time."
canonical: "https://markets.fundyourfreedom.in/guides/rsi-tail-days-streaks-weekdays/"
track: "Charts"
terminal_section: "Streaks & Dispersion"
terminal_anchor: "/#streaksGrid"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["probability-plain-words", "fat-tails-and-skew", "samples-windows-overlap"]
also_covers: ["Relative Strength Index (RSI)", "2% Tail Days & Winning Streaks", "Day-of-Week Market Myths"]
---

# RSI, Tail Days, Streaks and Weekday Claims

*By the end of this guide, you will know how to test a claim like "Mondays are bad for the market," what RSI, streaks and 2% days do and do not tell you, and why sample size matters in every one of them.*

Rhea sees a reel: "Mondays are bad for the market." Her friend Kunal says, "Check it. How many Mondays, and what happened?"

Everything below uses 231 daily steps of the Nifty 50 from 1 January to 9 December 2026. That is one year, so every number is a description, not a rule. "Bad" could mean fewer up days, a negative average return or bigger falls, so the table shows all three.

---

## Testing the Reel

| Weekday | Days counted | Up days | Average return | Average size of move |
| --- | --- | --- | --- | --- |
| Monday | 47 | 57% | +0.01% | 0.85% |
| Tuesday | 43 | 42% | +0.03% | 0.68% |
| Wednesday | 49 | 53% | +0.13% | 0.71% |
| Thursday | 45 | 49% | −0.08% | 0.66% |
| Friday | 45 | 53% | −0.04% | 0.74% |

*Two special Sunday sessions are left out. Two of the 47 Mondays (2 February and 9 November) follow a Sunday session, so their steps were not measured against Friday. The size of a move ignores direction.*

Mondays were up on 57% of days, and their average return was about zero, so the reel's claim did not show up in 2026. Mondays also had the largest average move, which could be the weekend gap or chance.

**Pick the weakest of five weekdays and it will look bad.** Tuesday's 42% up days (18 of 43) is the same kind of noise: its 95% range runs from roughly 28% to 57%.

Randomly shuffling the weekday labels across the same 229 days gives a best-to-worst gap as large as this one (Monday 57% against Tuesday 42%) more than half the time. Monday's up-rate was 56% in the first half of the year and 59% in the second. One year can't show a weekday pattern, and it can't rule one out either.

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Percentage of Up Days by Weekday (2026 Sample)">
  <title>Percentage of Up Days by Weekday (2026 Sample)</title>
  <desc>Comparing percentage of positive closing days across weekdays in the 2026 sample: variation sits within normal statistical noise.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="rsi-tail-days-streaks-weekdays-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="rsi-tail-days-streaks-weekdays-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="rsi-tail-days-streaks-weekdays-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="rsi-tail-days-streaks-weekdays-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="rsi-tail-days-streaks-weekdays-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="rsi-tail-days-streaks-weekdays-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#rsi-tail-days-streaks-weekdays-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#rsi-tail-days-streaks-weekdays-en__blurShadow)"/>
  </g>

  <g id="rsi-tail-days-streaks-weekdays-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Percentage of Up Days by Weekday (2026 Sample)</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="405" y="370" width="119" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="464" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">57</text><text x="464" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Monday</text></g><g><rect x="653" y="481" width="119" height="309" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="712" y="461" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">42</text><text x="712" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Tuesday</text></g><g><rect x="901" y="400" width="119" height="390" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="960" y="380" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">53</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Wednesday</text></g><g><rect x="1149" y="429" width="119" height="361" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1208" y="409" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">49</text><text x="1208" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Thursday</text></g><g><rect x="1397" y="400" width="119" height="390" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.95s;"/><text x="1456" y="380" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:2.20s;">53</text><text x="1456" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Friday</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Comparing percentage of positive closing days across weekdays in the 2026 sample: variation sits within normal statistical noise.</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## Streaks Happen by Chance

**A streak is a run of consecutive up days or down days.** In 2026 the longest up run was 7 days, and so was the longest down run.

That sounds striking, but chance does the same. Simulating a coin flipped 231 times with the same 51% chance of heads, the longest run lands between 6 and 12 in 90% of tries, with a median of 8. So a 7-day run is ordinary. A streak says what happened, not what comes next.

---

## Tail Days Come in Clusters

**A tail day here is a day when the Nifty's close moved more than 2% either way.** There were 11 of them in 231 steps, or about 5%.

Nine fell within two windows: six between 13 March and 8 April, and three in November. Three of the 11 were Mondays, against about a fifth of all sessions being Mondays, so there is no sign that tail days favour any weekday.

---

## RSI as a Speed Reading

**RSI (the relative strength index) measures how lopsided the last 14 days of moves were.** It compares the average gain per day with the average loss per day, counting down days as zero gain and up days as zero loss. RSI = 100 − 100 ÷ (1 + average gain ÷ average loss).

Equal gains and losses give 50. A reading of 70 means the average gain was about 2.3 times the average loss. A reading of 30 means the opposite. The 70 and 30 lines are common charting conventions, and nothing special happens at them.

Over the last 14 steps to 9 December 2026, the simple version works out like this: average gain about 140 points a day, average loss about 88 points, so RSI is about 62. The smoothed version most charts use gives about 65. Either way, the recent 14 days leaned upward.

Across 218 daily readings in 2026, RSI was above 70 on 15 days (7%) and below 30 on 24 days (11%). Those counts describe the year. They don't say what came after.

---

## Keeping Them in Proportion

**None of these tools times anything.** A weekday up-rate, a streak length, a tail-day count or an RSI value describes past moves. Each needs its sample size next to it, and each can look meaningful on a short history.

---

## For the Curious

The up-rate ranges are Wilson 95% intervals (Tuesday 18 of 43). The weekday shuffle and the streak simulation used at least 20,000 runs, the streak one with an up-day probability of 0.506. The smoothed RSI uses Wilder's method: each new average = (previous average × 13 + new value) ÷ 14. Data are 232 daily closes from a market-data feed retrieved on 9 December 2026, with the trading calendar matched to the feed's gaps. They may differ slightly from NSE's official series.

---

## Back to the Reel

Rhea shows Kunal the table. "Forty-seven Mondays, up 57% of the time," she says. "The reel gave no sample size and no year."

Kunal nods. "So one year doesn't support the claim, and one year can't settle it."

---

## One Question to Keep

*When someone claims a weekday, streak, or indicator predicts the market, how many days did they count — and would random chance look similar?*

**Honest reflection:** Weekday win-rates, streaks, tail-day counts, and RSI describe past sessions; none of them predicts the next session.

**See it on the terminal:** [Streaks & Dispersion](/#streaksGrid)

---

*This guide is for general educational purposes only. It describes past index moves and chart indicators and does not predict prices or constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [How to Read the Waterfall Calendar, Bridges and Moving Averages](/guides/waterfall-calendar-bridges-moving-averages/) · [Why the Best and Worst Market Days Often Cluster Together](/guides/cost-of-missing-best-days/)
- **Glossary Terms:** [RSI](/glossary/#rsi) · [Tail Day](/glossary/#tail-day) · [Sample Size](/glossary/#sample-size)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/rsi-tail-days-streaks-weekdays.en.svg" alt="Bar chart comparing percentage of positive closing days across weekdays for Nifty 50 in 2026, ranging from 42% to 57%." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Percentage of positive sessions across weekdays shows noise, not pattern</figcaption>
</figure>
