---
title: "Two Lines That Move Together: Correlation Is Not Cause"
slug: "correlation-is-not-cause"
description: "Why charts of rates, flows or the rupee moving together rarely prove that one drives the other, and how third factors create illusions."
canonical: "https://markets.fundyourfreedom.in/guides/correlation-is-not-cause/"
domain: "data"
track: "Reading Economic Data"
level: "foundation"
prerequisites: []
also_covers: ["Spurious Correlation in Charts", "Co-Movement vs Causation", "Reading Two-Line Macro Charts"]
terminal_section: "Flows, Rupee, Rates"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# Two Lines That Move Together: Correlation Is Not Cause

*By the end of this guide, you will know why two economic lines moving together does not prove one caused the other, and how hidden factors fool the eye.*

At the office pantry, Tarun shows Meera a chart on his tablet. "Look at this," he says. "Whenever foreign institutional flows rise, our stock index surges. Foreign buying clearly drives the rally."

Meera pauses over her chai. "Or does stronger corporate growth cause both foreign buying and the rally?"

Two lines moving in lockstep make an intuitive story. But in financial markets and macroeconomics, parallel lines almost never prove that one variable pulls the other.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Co-Movement vs True Causation">
  <title>Co-Movement vs True Causation</title>
  <desc>Why two lines move together: checking for cause, reverse drive, third factors, or pure coincidence.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="correlation-is-not-cause-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="correlation-is-not-cause-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="correlation-is-not-cause-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="correlation-is-not-cause-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="correlation-is-not-cause-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="correlation-is-not-cause-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#correlation-is-not-cause-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#correlation-is-not-cause-en__blurShadow)"/>
  </g>

  <g id="correlation-is-not-cause-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Co-Movement vs True Causation</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.45s;"><rect x="210" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><rect x="210" y="290" width="710" height="82" rx="24" fill="#0F766E" fill-opacity="0.14"/><text x="565" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#0F766E"></text></g>
    <g class="svga-btn" style="animation-delay:0.80s;"><rect x="1000" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><rect x="1000" y="290" width="710" height="82" rx="24" fill="#C2410C" fill-opacity="0.14"/><text x="1355" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#C2410C"></text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Why two lines move together: checking for cause, reverse drive, third factors, or pure coincidence.</figcaption>
</figure>

## The Seduction of Parallel Lines

**Correlation simply measures whether two data series tend to move in the same direction at the same time.** When line A climbs while line B climbs, statisticians call it positive correlation. When line A climbs while line B drops, it is negative correlation.

Humans naturally seek stories. When we see two lines tracking each other over months or quarters, our brain instinctively assumes that line A must be the engine pushing line B. Yet data alone only shows coincidence in time, never the physical pipe connecting them. In financial markets, two entirely unrelated assets can march in step for dozens of sessions purely by random drift.

---

## The Lurking Third Variable

**Most economic co-movements happen because an unseen third force is pushing both lines simultaneously.** Economists call this a confounding variable. If you ignore the hidden driver, you assign all the credit to whichever line looks more impressive.

Think of everyday examples. Ice cream sales and swimming pool visits climb together every summer across Indian cities. Buying an ice cream does not force anyone into a swimming pool, and swimming does not trigger a craving for ice cream. Both lines simply respond to a third factor: rising summer temperatures. In macroeconomics, broad domestic credit conditions, global risk sentiment, and energy import bills routinely act as the invisible weather moving dozens of market gauges at once.

---

## A Worked Comparison: Who Pushed Whom?

**Here is an invented four-quarter comparison showing how easy it is to confuse correlation with causation (*illustration only*).**

| Variable | Start | End | Change |
| --- | --- | --- | --- |
| Foreign portfolio flows (₹ crore) | 10,000 | 14,000 | +40.0% |
| Corporate earnings index | 200 | 224 | +12.0% |
| Domestic institutional flows (₹ crore) | 5,000 | 8,000 | +60.0% |
| Benchmark market index | 20,000 | 22,400 | +12.0% |

An analyst presents a chart comparing only two lines: foreign flows (+40.0%) and the benchmark index (+12.0%). The visual fit looks convincing. The headline announces: "Foreign inflows power a 2,400-point index surge."

Now look at the other rows. Corporate earnings expanded by 12.0%, and domestic institutional buying surged by 60.0%. Did foreign capital lift the market, or did stronger corporate profits attract both domestic and foreign investors while lifting index valuations? Perhaps a weakening dollar spurred all three independently.

The two-line chart cannot tell you. By omitting the underlying drivers, the chart collapses a complex web into a tidy, misleading headline that mistakes a passenger for the engine.

*For the curious: a correlation coefficient ranges from −1.0 (perfect opposite moves) to +1.0 (perfect identical moves). A reading of +0.8 shows strong co-movement, but offers exactly zero evidence of cause.*

---

## Where Two Lines Mislead

- **The lurking third factor.** Two lines that move together are frequently driven by a broader backdrop—such as central bank policy or global liquidity—that does not appear on the graphic.
- **Reverse causation.** Even when a genuine link exists, the arrow often points the other way. Rising stock prices frequently attract foreign capital, rather than incoming capital driving the price rise.
- **Dual-axis distortion.** By stretching one vertical axis and compressing the other, chartmakers can make two completely unrelated trends look identical on screen.
- **Spurious trends over time.** Any two metrics that naturally grow over time in an expanding economy—like mobile data usage and total mutual fund folios—will show high statistical correlation without any causal link.

---

## Back to the Chai Break

Meera points back to the table on Tarun's tablet. "Foreign buying jumped 40%, but domestic buying rose 60% and earnings grew 12% at the same time."

Tarun nods slowly. "So foreign flows didn't necessarily cause the rally. All three lines were riding the same underlying wave."

"Exactly," Meera says. "Two lines show co-movement, never the steering wheel."

---

## One Question to Keep

*When two economic lines move together, what third factor could be driving both of them?*

**Honest reflection:** A strong statistical correlation describes how two lines tracked each other in past data, but it cannot prove that one caused the other or that the relationship will hold tomorrow.

**See it on the terminal:** [Flows, Rupee, Rates](/economy/)

---

## Check Yourself

**1. Why does a high statistical correlation between two financial metrics fail to prove that one causes the other?**

- **A.** Financial correlation cannot be calculated using numbers
- **B.** An unmeasured third variable or sheer coincidence can make unrelated lines move together
- **C.** Correlation only applies to negative moves
- **D.** Regulators prohibit proving causality in economics

<details><summary>Show answer</summary>

**B. An unmeasured third variable or sheer coincidence can make unrelated lines move together** — Correlation measures co-movement in past numbers. It cannot identify whether an omitted third factor caused both moves, or if the parallel trend occurred by coincidence.

</details>

**2. What is a 'confounding variable' when reading macroeconomic charts?**

- **A.** A calculation error introduced by the software
- **B.** An unseen factor that influences both measured variables at the same time
- **C.** The axis label on a logarithmic chart
- **D.** A negative interest rate set by a central bank

<details><summary>Show answer</summary>

**B. An unseen factor that influences both measured variables at the same time** — A confounding variable is an external, unplotted factor (like broad economic growth or oil prices) that simultaneously moves both lines being compared.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Correlation](/glossary/#correlation) · [Causation](/glossary/#causation) · [Confounding Variable](/glossary/#confounding-variable) · [Spurious Correlation](/glossary/#spurious-correlation) · [Dual-Axis Chart](/glossary/#dual-axis-chart)
