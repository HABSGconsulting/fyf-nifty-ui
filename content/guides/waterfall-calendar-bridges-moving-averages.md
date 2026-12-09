---
title: "How to Read the Waterfall Calendar, Bridges and Moving Averages"
slug: "waterfall-calendar-bridges-moving-averages"
description: "How daily close-to-close waterfall steps, weekend bridges, and 20-, 50-, and 200-day moving averages work together -- and why SMA 200 looks nearly flat on a 30-day view."
canonical: "https://markets.fundyourfreedom.in/guides/waterfall-calendar-bridges-moving-averages/"
track: "Internals & Calendar"
wave: "A"
terminal_section: "Waterfall Calendar & SMAs"
terminal_anchor: "/#waterfallWrap"
last_reviewed: "2026-12-09"
---

# How to Read the Waterfall Calendar, Bridges and Moving Averages

*After reading this guide, you will know how to read daily waterfall steps, calendar bridges, and moving averages -- and why the 200-day line looks almost flat on a 30-day chart.*

A forward pops into your group chat: "Nifty just crossed its 200-day average -- bullish!" Meanwhile, on the terminal's [Waterfall Calendar](/#waterfallWrap) with **SMA 20**, **SMA 50**, and **SMA 200** toggled on, the green and red daily bars step briskly across the screen, thin horizontal bridges span the weekends, and the 200-day line sits almost flat -- or off-screen altogether.

That sparks a plain question: **why is there a horizontal bridge across the weekend, and why does a 200-day line barely move over a month?**

Both details come directly from how daily closes and rolling averages are constructed.

## Three Layers on One Chart

<figure class="gd-chart-box"><svg viewBox="0 0 680 180" class="gd-svg" role="img" aria-label="30-session waterfall steps with SMA 20 and SMA 200"><line x1="58" y1="152" x2="664" y2="152" stroke="currentColor" stroke-opacity="0.16"/><rect x="61.6" y="52.0" width="12.9" height="2.0" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="81.8" y="53.3" width="12.9" height="7.3" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="102.0" y="60.6" width="12.9" height="2.1" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="122.2" y="61.4" width="12.9" height="2.0" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="142.4" y="61.4" width="12.9" height="6.1" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="162.6" y="67.6" width="12.9" height="7.4" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="182.8" y="75.0" width="12.9" height="10.5" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="203.0" y="83.1" width="12.9" height="2.4" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="223.2" y="83.1" width="12.9" height="4.1" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="243.4" y="87.2" width="12.9" height="14.4" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="263.6" y="96.5" width="12.9" height="5.1" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="283.8" y="93.8" width="12.9" height="2.7" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="304.0" y="89.9" width="12.9" height="3.9" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="324.2" y="86.4" width="12.9" height="3.5" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="344.4" y="86.4" width="12.9" height="4.4" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="364.6" y="84.7" width="12.9" height="6.1" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="384.8" y="84.7" width="12.9" height="19.8" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="405.0" y="100.5" width="12.9" height="4.0" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="425.2" y="100.5" width="12.9" height="18.6" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="445.4" y="119.1" width="12.9" height="3.3" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="465.6" y="122.4" width="12.9" height="4.9" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="485.8" y="127.4" width="12.9" height="10.2" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="506.0" y="130.7" width="12.9" height="6.9" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="526.2" y="119.3" width="12.9" height="11.4" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="546.4" y="119.3" width="12.9" height="8.9" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="566.6" y="128.3" width="12.9" height="19.2" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="586.8" y="132.5" width="12.9" height="14.9" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="607.0" y="132.5" width="12.9" height="8.1" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="627.2" y="122.1" width="12.9" height="18.5" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="647.4" y="122.1" width="12.9" height="5.1" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><polyline fill="none" stroke="#0284C7" stroke-width="1.8" points="68.1,40.0 88.3,41.8 108.5,43.8 128.7,45.6 148.9,47.6 169.1,49.8 189.3,52.4 209.5,54.7 229.7,57.2 249.9,60.3 270.1,62.7 290.3,64.8 310.5,67.1 330.7,69.2 350.9,71.5 371.1,73.8 391.3,76.8 411.5,79.2 431.7,82.8 451.9,86.3 472.1,90.0 492.3,93.9 512.5,97.3 532.7,100.2 552.9,103.2 573.1,106.8 593.3,109.2 613.5,112.1 633.7,113.8 653.9,115.1"/><polyline fill="none" stroke="#D97706" stroke-width="2.2" points="68.1,23.1 88.3,23.5 108.5,24.1 128.7,24.6 148.9,25.1 169.1,25.7 189.3,26.4 209.5,27.0 229.7,27.8 249.9,28.5 270.1,29.2 290.3,29.9 310.5,30.6 330.7,31.4 350.9,32.1 371.1,32.8 391.3,33.6 411.5,34.3 431.7,35.2 451.9,36.0 472.1,36.9 492.3,37.8 512.5,38.6 532.7,39.4 552.9,40.3 573.1,41.3 593.3,42.2 613.5,43.0 633.7,43.8 653.9,44.7"/><text x="52" y="24" text-anchor="end" font-size="10" fill="currentColor" fill-opacity="0.7">24,739</text><text x="52" y="152" text-anchor="end" font-size="10" fill="currentColor" fill-opacity="0.7">22,143</text><text x="58" y="172" font-size="10" fill="currentColor" fill-opacity="0.7">2026-09-01 (Blue = SMA 20, Amber = SMA 200)</text><text x="664" y="172" text-anchor="end" font-size="10" fill="currentColor" fill-opacity="0.7">2026-10-14</text></svg><figcaption>Frozen historical slice (2026-09-01 to 2026-10-14, 30 sessions, NIFTY 50 close-to-close): daily steps vs. SMA 20 (blue) and SMA 200 (amber).</figcaption></figure>

- **Close-to-close waterfall steps:** Unlike a plain daily-change bar chart where every bar starts at zero, each [trading day](/glossary/#trading-day) step starts at the **previous trading day's close** and ends at **today's close** ([close-to-close](/glossary/#close-to-close)), showing whether a month's move came from steady steps or one or two large days.
- **Weekend and holiday bridges:** Thin horizontal lines bridge Saturdays, Sundays, and NSE holidays so elapsed calendar time stays honest. Because the waterfall plots close-to-close steps rather than opening prices, Monday's bar starts at Friday's close and already contains any weekend news inside that single step.
- **Simple Moving Averages ([SMA](/glossary/#sma) 20, 50, 200):** Each [moving average](/glossary/#moving-average) is the unweighted mean of the last *N* closes. Over 30 sessions, `SMA 200` looks nearly flat because of **input replacement**:

| Average | Weight of Each New Close | Share of Inputs Replaced in 30 Sessions |
| --- | --- | --- |
| **SMA 20** | 5.0% (1 / 20) | 100% (all 20 closes replaced) |
| **SMA 50** | 2.0% (1 / 50) | 60% (30 of 50 closes replaced) |
| **SMA 200** | 0.5% (1 / 200) | 15% (keeps 170 of 200 old closes) |

Suppose today closes **2,000 points higher** than the close dropping off from 200 trading days ago -- roughly an 8% difference over ten months on an illustrative 25,000 index (*illustration only; not a forecast*). `SMA 200` shifts by just `2,000 / 200 = 10 points` a day -- or roughly 300 points (~1.2%) across 30 sessions *assuming that 2,000-point gap holds each day*. Because the vertical axis scales to the visible 30-day range, a 1.2% drift looks nearly flat -- and if `SMA 200` sits far from current prices, it lies outside the visible vertical frame.

## Where Moving Averages Mislead

Every moving average is a **rear-view mirror**: it lags turning points, crossing only *after* a trend has already shifted, and in sideways markets daily closes repeatedly hop above and below `SMA 20` and `SMA 50` in false whipsaws. Treat moving averages as descriptive reference lines, never as support walls or buy/sell cues.

## Back to the Forward

That chat forward treats a moving-average crossing as an automatic bullish signal, yet an average only summarises past closes with a lag -- and on a 30-session view, the 200-day line is still carrying 170 older closes from months earlier.

## One Question to Keep

*When you look at a chart line that the market just crossed, are you seeing a forecast of where prices must go next -- or simply a summary of where prices have already been?*

**Honest reflection:** Moving averages summarise past closes with a lag; crossings and positions carry no fixed predictive meaning. **See it on the terminal:** [Waterfall Calendar & SMAs](/#waterfallWrap)  [Underwater Panel](/#drawdownWrap)

---

*This guide is for general educational purposes only. Moving averages and chart overlays describe historical price behaviour; they are not buy, sell, or timing signals, and do not constitute personalised financial, investment, or tax advice.*
