---
title: "How to Read the Waterfall Calendar, Bridges and Moving Averages"
slug: "waterfall-calendar-bridges-moving-averages"
description: "How daily close-to-close waterfall steps, weekend bridges, and 20-, 50-, and 200-day moving averages work together—and why SMA 200 looks nearly flat on a 30-day view."
canonical: "https://markets.fundyourfreedom.in/guides/waterfall-calendar-bridges-moving-averages/"
track: "Internals & Calendar"
wave: "A"
terminal_section: "Waterfall Calendar & SMAs"
terminal_anchor: "/#waterfallWrap"
last_reviewed: "2026-12-09"
---

# How to Read the Waterfall Calendar, Bridges and Moving Averages

*After reading this guide, you will know how to read daily waterfall steps, calendar bridges, and moving averages—and why the 200-day line looks almost flat on a 30-day chart.*

A forward pops into your group chat: "Nifty just crossed its 200-day average—bullish!" Meanwhile, on the terminal's [Waterfall Calendar](/#waterfallWrap) with **SMA 20**, **SMA 50**, and **SMA 200** toggled on, the green and red daily bars step briskly across the screen, thin horizontal bridges span the weekends, and the 200-day line sits almost flat—or off-screen altogether.

That sparks a plain question: **why is there a horizontal bridge across the weekend, and why does a 200-day line barely move over a month?**

Both details come directly from how daily closes and rolling averages are constructed.

## Three Layers on One Chart

<figure class="gd-chart-box"><svg viewBox="0 0 680 180" class="gd-svg" role="img" aria-label="30-session waterfall steps with SMA 20 and SMA 200"><line x1="56" y1="152" x2="664" y2="152" stroke="currentColor" stroke-opacity="0.16"/><rect x="59.6" y="52.0" width="13.0" height="2.0" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="79.9" y="53.3" width="13.0" height="7.3" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="100.2" y="60.6" width="13.0" height="2.1" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="120.4" y="61.4" width="13.0" height="2.0" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="140.7" y="61.4" width="13.0" height="6.1" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="161.0" y="67.6" width="13.0" height="7.4" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="181.2" y="75.0" width="13.0" height="10.5" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="201.5" y="83.1" width="13.0" height="2.4" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="221.8" y="83.1" width="13.0" height="4.1" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="242.0" y="87.2" width="13.0" height="14.4" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="262.3" y="96.5" width="13.0" height="5.1" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="282.6" y="93.8" width="13.0" height="2.7" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="302.8" y="89.9" width="13.0" height="3.9" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="323.1" y="86.4" width="13.0" height="3.5" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="343.4" y="86.4" width="13.0" height="4.4" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="363.6" y="84.7" width="13.0" height="6.1" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="383.9" y="84.7" width="13.0" height="19.8" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="404.2" y="100.5" width="13.0" height="4.0" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="424.4" y="100.5" width="13.0" height="18.6" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="444.7" y="119.1" width="13.0" height="3.3" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="465.0" y="122.4" width="13.0" height="4.9" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="485.2" y="127.4" width="13.0" height="10.2" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="505.5" y="130.7" width="13.0" height="6.9" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="525.8" y="119.3" width="13.0" height="11.4" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="546.0" y="119.3" width="13.0" height="8.9" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="566.3" y="128.3" width="13.0" height="19.2" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="586.6" y="132.5" width="13.0" height="14.9" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="606.8" y="132.5" width="13.0" height="8.1" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><rect x="627.1" y="122.1" width="13.0" height="18.5" rx="1.5" fill="#15803D" fill-opacity="0.82"/><rect x="647.4" y="122.1" width="13.0" height="5.1" rx="1.5" fill="#DC2626" fill-opacity="0.82"/><polyline fill="none" stroke="#0284C7" stroke-width="1.8" points="66.1,40.0 86.4,41.8 106.7,43.8 126.9,45.6 147.2,47.6 167.5,49.8 187.7,52.4 208.0,54.7 228.3,57.2 248.5,60.3 268.8,62.7 289.1,64.8 309.3,67.1 329.6,69.2 349.9,71.5 370.1,73.8 390.4,76.8 410.7,79.2 430.9,82.8 451.2,86.3 471.5,90.0 491.7,93.9 512.0,97.3 532.3,100.2 552.5,103.2 572.8,106.8 593.1,109.2 613.3,112.1 633.6,113.8 653.9,115.1"/><polyline fill="none" stroke="#D97706" stroke-width="2.2" points="66.1,23.1 86.4,23.5 106.7,24.1 126.9,24.6 147.2,25.1 167.5,25.7 187.7,26.4 208.0,27.0 228.3,27.8 248.5,28.5 268.8,29.2 289.1,29.9 309.3,30.6 329.6,31.4 349.9,32.1 370.1,32.8 390.4,33.6 410.7,34.3 430.9,35.2 451.2,36.0 471.5,36.9 491.7,37.8 512.0,38.6 532.3,39.4 552.5,40.3 572.8,41.3 593.1,42.2 613.3,43.0 633.6,43.8 653.9,44.7"/><text x="50" y="24" text-anchor="end" font-size="10" fill="currentColor" fill-opacity="0.65">24,739</text><text x="50" y="152" text-anchor="end" font-size="10" fill="currentColor" fill-opacity="0.65">22,143</text><text x="56" y="172" font-size="10" fill="currentColor" fill-opacity="0.65">2026-09-01 (Blue = SMA 20 · Amber = SMA 200)</text><text x="664" y="172" text-anchor="end" font-size="10" fill="currentColor" fill-opacity="0.65">2026-10-14</text></svg><figcaption>Frozen historical slice (2026-09-01 to 2026-10-14, 30 sessions, NIFTY 50 close-to-close): daily steps vs. SMA 20 (blue) and SMA 200 (amber).</figcaption></figure>

- **Close-to-close waterfall steps:** Unlike a plain daily-change bar chart where every bar starts at zero, each [trading day](/glossary/#trading-day) step starts at the **previous trading day's close** and ends at **today's close** ([close-to-close](/glossary/#close-to-close)), showing whether a month's move came from steady steps or one or two large days.
- **Weekend and holiday bridges:** Thin horizontal lines bridge Saturdays, Sundays, and NSE holidays so elapsed calendar time stays honest. Because the waterfall plots close-to-close steps rather than opening prices, Monday's bar starts at Friday's close and already contains any weekend news inside that single step.
- **Simple Moving Averages ([SMA](/glossary/#sma) 20, 50, 200):** Each [moving average](/glossary/#moving-average) is the unweighted mean of the last *N* closes. Over 30 sessions, `SMA 200` looks nearly flat because of **input replacement**:

| Average | Weight of Each New Close | Share of Inputs Replaced in 30 Sessions |
| --- | --- | --- |
| **SMA 20** | 5.0% (1 ÷ 20) | 100% (all 20 closes replaced) |
| **SMA 50** | 2.0% (1 ÷ 50) | 60% (30 of 50 closes replaced) |
| **SMA 200** | 0.5% (1 ÷ 200) | 15% (keeps 170 of 200 old closes) |

Suppose today closes **2,000 points higher** than the close dropping off from 200 trading days ago—roughly an 8% difference over ten months on an illustrative 25,000 index (*illustration only; not a forecast*). `SMA 200` shifts by just `2,000 ÷ 200 = 10 points` a day—or roughly 300 points (~1.2%) across 30 sessions *assuming that 2,000-point gap holds each day*. Because the vertical axis scales to the visible 30-day range, a 1.2% drift looks nearly flat—and if `SMA 200` sits far from current prices, it lies outside the visible vertical frame.

## Where Moving Averages Mislead

Every moving average is a **rear-view mirror**: it lags turning points, crossing only *after* a trend has already shifted, and in sideways markets daily closes repeatedly hop above and below `SMA 20` and `SMA 50` in false whipsaws. Treat moving averages as descriptive reference lines, never as support walls or buy/sell cues.

## Back to the Forward

That chat forward treats a moving-average crossing as an automatic bullish signal, yet an average only summarises past closes with a lag—and on a 30-session view, the 200-day line is still carrying 170 older closes from months earlier.

## One Question to Keep

*When you look at a chart line that the market just crossed, are you seeing a forecast of where prices must go next—or simply a summary of where prices have already been?*

**Honest reflection:** Moving averages summarise past closes with a lag; crossings and positions carry no fixed predictive meaning. **See it on the terminal:** [Waterfall Calendar & SMAs](/#waterfallWrap) · [Underwater Panel](/#drawdownWrap)

---

*This guide is for general educational purposes only. Moving averages and chart overlays describe historical price behaviour; they are not buy, sell, or timing signals, and do not constitute personalised financial, investment, or tax advice.*
