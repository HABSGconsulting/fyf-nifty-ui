---
title: "Routine Noise vs Real Moves: Reading Daily Standard Deviation"
slug: "daily-standard-deviation-sigma"
description: "How to use daily standard deviation to judge whether a market move is routine or unusual, and why the answer depends on recent volatility."
canonical: "https://markets.fundyourfreedom.in/guides/daily-standard-deviation-sigma/"
track: "Foundations"
terminal_section: "Closing level"
terminal_anchor: "/#hero-quote"
last_reviewed: "2026-12-09"
domain: "markets"
level: "core"
prerequisites: ["average-median-mode", "probability-plain-words", "spread-and-standard-deviation", "bell-curve-normal-distribution"]
also_covers: ["1-Sigma Daily Move", "Market Noise vs Significant Move", "Daily Return Volatility"]
---

# Routine Noise vs Real Moves: Reading Daily Standard Deviation

*By the end of this guide, you will know how big a "normal" daily move is, how to tell when a day is unusual, and why the answer changes with the mood of the market.*

Isha opens her app and sees the Nifty down 1.8% in one day. Her WhatsApp group lights up. One friend writes, "Crash!" Another writes, "Relax, that's just a Tuesday."

Who is right? The answer depends on what a normal day looks like right now.

---

## The Typical Size of a Day

**Standard deviation (SD) is, roughly, the typical size of a daily move, ignoring direction.** Traders write it as σ (sigma). If the Nifty's daily SD is 1%, a typical day moves about 1% up or down. It is a yardstick, not a limit.

We will use 1% as a round number (*illustration only*). Watch what happens to the same 1.8% fall as we change the yardstick, because that is the main idea of this guide.

*For the curious: SD is the square root of the average squared gap between each day's move and the average move. It matches a "typical move" best when the average daily move is close to zero, which it usually is.*

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Daily Moves and Sigma Ruler (1% SD Baseline)">
  <title>Daily Moves and Sigma Ruler (1% SD Baseline)</title>
  <desc>How a daily move compares to standard deviation: about 68% fall within ±1 SD, while Isha's −1.8% move sits between 1 and 2 SD.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="daily-standard-deviation-sigma-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="daily-standard-deviation-sigma-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#0F766E" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#0F766E" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="daily-standard-deviation-sigma-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="daily-standard-deviation-sigma-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="daily-standard-deviation-sigma-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="daily-standard-deviation-sigma-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#daily-standard-deviation-sigma-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#daily-standard-deviation-sigma-en__blurShadow)"/>
  </g>

  <g id="daily-standard-deviation-sigma-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Daily Moves and Sigma Ruler (1% SD Baseline)</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <polygon points="376.7,765.3 409.1,762.4 441.5,758.0 473.9,751.5 506.3,742.4 538.7,729.8 571.1,713.2 603.5,691.8 635.9,665.3 668.3,633.6 700.7,597.3 733.1,557.3 765.6,515.3 798.0,473.2 830.4,433.7 862.8,399.4 895.2,372.7 927.6,355.8 960.0,350.0 992.4,355.8 1024.8,372.7 1057.2,399.4 1089.6,433.7 1122.0,473.2 1154.4,515.3 1186.9,557.3 1219.3,597.3 1251.7,633.6 1284.1,665.3 1316.5,691.8 1348.9,713.2 1381.3,729.8 1413.7,742.4 1446.1,751.5 1478.5,758.0 1510.9,762.4 1543.3,765.3 1543.3,770.0 376.7,770.0" fill="#3730A3" fill-opacity="0.10" class="svga-late" style="animation-delay:0.4s;"/>
    <polygon points="571.1,713.2 592.7,699.5 614.3,683.5 635.9,665.3 657.5,644.7 679.1,622.0 700.7,597.3 722.3,571.0 744.0,543.4 765.6,515.3 787.2,487.1 808.8,459.6 830.4,433.7 852.0,410.1 873.6,389.5 895.2,372.7 916.8,360.2 938.4,352.6 960.0,350.0 981.6,352.6 1003.2,360.2 1024.8,372.7 1046.4,389.5 1068.0,410.1 1089.6,433.7 1111.2,459.6 1132.8,487.1 1154.4,515.3 1176.0,543.4 1197.7,571.0 1219.3,597.3 1240.9,622.0 1262.5,644.7 1284.1,665.3 1305.7,683.5 1327.3,699.5 1348.9,713.2 1348.9,770.0 571.1,770.0" fill="#C2410C" fill-opacity="0.16" class="svga-late" style="animation-delay:0.75s;"/>
    <polygon points="765.6,515.3 776.4,501.1 787.2,487.1 798.0,473.2 808.8,459.6 819.6,446.4 830.4,433.7 841.2,421.5 852.0,410.1 862.8,399.4 873.6,389.5 884.4,380.6 895.2,372.7 906.0,365.9 916.8,360.2 927.6,355.8 938.4,352.6 949.2,350.6 960.0,350.0 970.8,350.6 981.6,352.6 992.4,355.8 1003.2,360.2 1014.0,365.9 1024.8,372.7 1035.6,380.6 1046.4,389.5 1057.2,399.4 1068.0,410.1 1078.8,421.5 1089.6,433.7 1100.4,446.4 1111.2,459.6 1122.0,473.2 1132.8,487.1 1143.6,501.1 1154.4,515.3 1154.4,770.0 765.6,770.0" fill="#0F766E" fill-opacity="0.24" class="svga-late" style="animation-delay:1.1s;"/>
    <line x1="960.0" y1="335.0" x2="960.0" y2="770.0" stroke="#64748B" stroke-width="2.5" stroke-dasharray="8 8"/>
    <text x="960.0" y="318.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="24" font-weight="800" fill="#1E293B">Mean (μ)</text>
    <polyline points="260.0,769.4 271.7,769.2 283.3,769.0 295.0,768.8 306.7,768.5 318.3,768.2 330.0,767.8 341.7,767.3 353.3,766.8 365.0,766.1 376.7,765.3 388.3,764.4 400.0,763.4 411.7,762.1 423.3,760.7 435.0,759.0 446.7,757.1 458.3,754.9 470.0,752.4 481.7,749.6 493.3,746.4 505.0,742.8 516.7,738.8 528.3,734.3 540.0,729.3 551.7,723.7 563.3,717.6 575.0,710.9 586.7,703.5 598.3,695.5 610.0,686.9 621.7,677.6 633.3,667.6 645.0,656.9 656.7,645.6 668.3,633.6 680.0,621.1 691.7,607.9 703.3,594.3 715.0,580.1 726.7,565.6 738.3,550.7 750.0,535.6 761.7,520.4 773.3,505.1 785.0,489.9 796.7,474.9 808.3,460.2 820.0,445.9 831.7,432.2 843.3,419.2 855.0,407.0 866.7,395.7 878.3,385.5 890.0,376.4 901.7,368.5 913.3,361.9 925.0,356.7 936.7,353.0 948.3,350.8 960.0,350.0 971.7,350.8 983.3,353.0 995.0,356.7 1006.7,361.9 1018.3,368.5 1030.0,376.4 1041.7,385.5 1053.3,395.7 1065.0,407.0 1076.7,419.2 1088.3,432.2 1100.0,445.9 1111.7,460.2 1123.3,474.9 1135.0,489.9 1146.7,505.1 1158.3,520.4 1170.0,535.6 1181.7,550.7 1193.3,565.6 1205.0,580.1 1216.7,594.3 1228.3,607.9 1240.0,621.1 1251.7,633.6 1263.3,645.6 1275.0,656.9 1286.7,667.6 1298.3,677.6 1310.0,686.9 1321.7,695.5 1333.3,703.5 1345.0,710.9 1356.7,717.6 1368.3,723.7 1380.0,729.3 1391.7,734.3 1403.3,738.8 1415.0,742.8 1426.7,746.4 1438.3,749.6 1450.0,752.4 1461.7,754.9 1473.3,757.1 1485.0,759.0 1496.7,760.7 1508.3,762.1 1520.0,763.4 1531.7,764.4 1543.3,765.3 1555.0,766.1 1566.7,766.8 1578.3,767.3 1590.0,767.8 1601.7,768.2 1613.3,768.5 1625.0,768.8 1636.7,769.0 1648.3,769.2 1660.0,769.4" fill="none" stroke="#0F766E" stroke-width="6" stroke-linecap="round" pathLength="1" class="svga-ma" style="animation-duration:2.0s;"/>
    <line x1="260.0" y1="770.0" x2="1660.0" y2="770.0" stroke="#1E293B" stroke-width="3.5"/>
    <line x1="376.7" y1="770.0" x2="376.7" y2="784.0" stroke="#64748B" stroke-width="2.5"/><text x="376.7" y="818.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="700" fill="#1E293B">-3σ</text><line x1="571.1" y1="770.0" x2="571.1" y2="784.0" stroke="#64748B" stroke-width="2.5"/><text x="571.1" y="818.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="700" fill="#1E293B">-2σ</text><line x1="765.6" y1="770.0" x2="765.6" y2="784.0" stroke="#64748B" stroke-width="2.5"/><text x="765.6" y="818.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="700" fill="#1E293B">-1σ</text><line x1="960.0" y1="770.0" x2="960.0" y2="784.0" stroke="#64748B" stroke-width="2.5"/><text x="960.0" y="818.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="700" fill="#1E293B">Mean</text><line x1="1154.4" y1="770.0" x2="1154.4" y2="784.0" stroke="#64748B" stroke-width="2.5"/><text x="1154.4" y="818.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="700" fill="#1E293B">+1σ</text><line x1="1348.9" y1="770.0" x2="1348.9" y2="784.0" stroke="#64748B" stroke-width="2.5"/><text x="1348.9" y="818.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="700" fill="#1E293B">+2σ</text><line x1="1543.3" y1="770.0" x2="1543.3" y2="784.0" stroke="#64748B" stroke-width="2.5"/><text x="1543.3" y="818.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="700" fill="#1E293B">+3σ</text>
    <g class="svga-late" style="animation-delay:1.4s;">
      <rect x="330" y="868" width="360" height="62" rx="14" fill="#0F766E" fill-opacity="0.14"/>
      <text x="510" y="908" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="800" fill="#0F766E">±1σ · 68.3%</text>
      <rect x="780" y="868" width="360" height="62" rx="14" fill="#C2410C" fill-opacity="0.14"/>
      <text x="960" y="908" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="800" fill="#C2410C">±2σ · 95.4%</text>
      <rect x="1230" y="868" width="360" height="62" rx="14" fill="#3730A3" fill-opacity="0.12"/>
      <text x="1410" y="908" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="800" fill="#3730A3">±3σ · 99.7%</text>
    </g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How a daily move compares to standard deviation: about 68% fall within ±1 SD, while Isha's −1.8% move sits between 1 and 2 SD.</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## A Ruler for Surprise

**A simple rule of thumb: about two days in three land within one SD, and about 19 in 20 within two SDs.** With a 1% SD, a bell curve would say:

- Roughly 68% of days move less than ±1%.
- Roughly 95% of days move less than ±2%.
- Only about 0.3% of days, less than one a year, would move more than ±3%.

A year has about 252 trading days, so a move beyond 2 SD would show up about 11 or 12 times a year. These are the "interesting" days. They are normal in small numbers.

To judge a day, divide the move by the SD. Isha's 1.8% fall is 1.8 SD. A move that size, up or down, happens about one day in 14. It is a big day, but not a rare one.

---

## Which Baseline Are You Using?

**The same move can be routine in one month and alarming in another.** What matters is the SD of the recent past, so you must choose how far back to look. The terminal's sigma band on the Closing Level card uses the past year, about 252 sessions. Here we contrast that with a shorter window: the last 20 trading days, about a month (*illustration only*).

| Recent market mood | Last-20-day SD | Isha's -1.8% day equals |
| --- | --- | --- |
| Calm month | 0.6% | 3 SD: very unusual |
| Turbulent month | 1.5% | 1.2 SD: an ordinary day |

So "was that a big move?" has no answer until you ask "big compared with what?" A different window, such as 60 days, can give a different answer again.

---

## Where It Misleads

**Real markets are not perfect bell curves.** Daily returns show "[fat tails](/glossary/#fat-tails)": more very quiet days and more very large moves than the bell curve predicts. So a 3 SD day happens more often than the bell curve's "less than once a year", and the bands understate surprises.

**SD is not constant.** Volatility clusters: calm days tend to follow calm days, and turbulent days follow turbulent ones. A long-run average can mislead if the market has recently changed mood.

**SD ignores direction.** A +2% day and a -2% day count the same. In many periods, equity falls have been sharper than rises, so the downside can be heavier than the SD suggests. This is common, not guaranteed.

**A one-day SD misses slow drift.** Four small falls of 0.7%, 0.8%, 0.6% and 0.9% each look routine against a 1% SD, yet together they cost close to 3% (*invented numbers*). Judge the days one by one, but also add them up.

For how SD connects to yearly volatility and India VIX, see [Implied vs Realised Volatility](/guides/implied-vs-realised-volatility-india-vix/).

---

## Back to the Group Chat

Isha checks the last 20 days. Daily moves have mostly been small, around 0.6%. A 1.8% fall is three times the usual size. She writes back: "Not a crash, but it is a real jolt compared with this month. Let's see if the next few days are also big."

Her friend replies with a thumbs up. The same -1.8% would be a jolt in a calm month and an ordinary day in a turbulent one. Both friends were right about different baselines.

---

## One Question to Keep

*Big compared with what: the last month, the last year, or all history?*

**Honest reflection:** Daily SD tells you how unusual a day is compared with a past baseline. It cannot tell you whether the next day will go up or down, or whether an unusual day is the start of something larger.

**See it on the terminal:** [Closing Level](/#hero-quote)

---

*This guide is for general educational purposes only. It explains how market movements are measured and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [Implied vs Realised Volatility: What India VIX Actually Measures](/guides/implied-vs-realised-volatility-india-vix/)
- **Glossary Terms:** [Standard Deviation](/glossary/#standard-deviation) · [Fat Tails](/glossary/#fat-tails) · [Realised Volatility](/glossary/#realised-volatility)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/daily-standard-deviation-sigma.en.svg" alt="Bell curve showing daily market moves where 68% fall within plus or minus 1 sigma and an observed move of 1.8% falls beyond 1 sigma." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Interpreting daily swings against a 1% standard deviation baseline</figcaption>
</figure>
