---
title: "CPI vs WPI: Two Inflation Numbers, Two Baskets"
slug: "cpi-vs-wpi"
description: "What each index measures, whose prices it follows, and why retail and wholesale inflation can point in different directions."
canonical: "https://markets.fundyourfreedom.in/guides/cpi-vs-wpi/"
domain: "data"
track: "Inflation"
level: "applied"
prerequisites: []
also_covers: ["Retail Inflation vs Wholesale Inflation", "Consumer vs Producer Price Baskets", "Why CPI and WPI Diverge"]
terminal_section: "Inflation"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# CPI vs WPI: Two Inflation Numbers, Two Baskets

*By the end of this guide, you will know the difference between what consumers pay and what producers charge, and why CPI and WPI can tell two different stories about price changes.*

Amit looks at a news headline about falling wholesale inflation, then looks at his neighborhood grocery bill which went up. He asks the shopkeeper, "How can wholesale prices fall while my basket costs more?"

Wholesale and retail prices track different stages of the economic pipeline, so they frequently point in opposite directions.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Basket Composition Comparison">
  <title>Basket Composition Comparison</title>
  <desc>Comparing CPI and WPI composition across major economic sectors (*illustration only*).</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="cpi-vs-wpi-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="cpi-vs-wpi-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="cpi-vs-wpi-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="cpi-vs-wpi-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="cpi-vs-wpi-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="cpi-vs-wpi-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#cpi-vs-wpi-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#cpi-vs-wpi-en__blurShadow)"/>
  </g>

  <g id="cpi-vs-wpi-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Basket Composition Comparison</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="421" y="762" width="148" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="495" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">0</text><text x="495" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Food &amp; Beverages</text></g><g><rect x="731" y="762" width="148" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="805" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">0</text><text x="805" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Manufactured Goods</text></g><g><rect x="1041" y="762" width="148" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1115" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">0</text><text x="1115" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Fuel &amp; Power</text></g><g><rect x="1351" y="762" width="148" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1425" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">0</text><text x="1425" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Services</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Comparing CPI and WPI composition across major economic sectors (*illustration only*).</figcaption>
</figure>

## Two Baskets, Two Realities

**CPI tracks what households buy for daily living, while WPI tracks what businesses trade at factory and wholesale gates.** Retail baskets include personal services, housing rent, schooling, and finished groceries. Wholesale baskets focus heavily on raw materials, bulk minerals, manufactured inputs, and fuel before they reach the final consumer. For instance, a household buying a packet of branded tea pays for the tea leaves, processing, colourful packaging, retail shop rent, and delivery costs. WPI captures primarily the bulk tea leaves auction price, leaving out most of those downstream retail services.

---

## The Anatomy of the Gap

**Taxes, transport costs, and retail profit margins sit squarely between factory gates and neighborhood store shelves.** A manufacturer might sell a bag of flour at a lower wholesale rate, but freight charges, packaging, distribution overhead, and retail markups alter the final price paid at the counter. Consider a simple example of edible oil or packaged biscuits. When raw commodity prices jump globally, factories feel the pinch immediately in their wholesale input costs, causing WPI to spike. However, grocery stores may exhaust existing inventory slowly, or brands may absorb part of the cost temporarily to protect sales volumes, delaying the retail CPI reflection.

| Stage | Primary Focus | Key Cost Elements | (*illustration only*) |
| --- | --- | --- | --- |
| Wholesale (WPI) | Factory gate / Bulk | Raw materials, fuel, metals | — |
| Retail (CPI) | Household basket | Food, rent, healthcare, services | — |

*For the curious: the wedge between WPI and CPI can widen during commodity price shocks because raw material spikes hit factories instantly, while retail prices adjust more gradually.*

---

## How the Number Is Made

**Official inflation numbers are published monthly by government bodies using structured sample surveys.** CPI is compiled and published monthly by MoSPI (Ministry of Statistics and Programme Implementation), tracking thousands of items across hundreds of urban and rural markets. WPI is published monthly by the Office of Economic Adviser under the Department for Promotion of Industry and Internal Trade (DPIIT), focusing on producer transactions.

---

## Why They Diverge

**A divergence between the two indexes simply reflects where price pressures are currently absorbed.** If companies squeeze their margins to avoid passing raw material hikes to consumers, WPI can rise sharply while CPI remains calm. Conversely, if service sector costs rise while industrial goods stay flat, CPI can climb while WPI looks muted.

---

## Where WPI and CPI Mislead

- **Different weights.** WPI gives massive weight to manufactured products, fuel, and raw materials, completely ignoring services like healthcare, school fees, and rent that dominate actual household budgets. If steel or crude oil prices plunge on global exchanges, WPI can drop sharply even while your local grocery and utility bills stay completely flat or continue to climb.
- **Lagging transmission.** Wholesale price shifts take months to filter through supply chains, transport networks, and distributor margins before appearing on retail store shelves. A factory gate price cut for packaged snacks rarely lowers the corner shop price immediately, meaning WPI acts as an early pipeline signal rather than an instant mirror of consumer reality.
- **Tax inclusion and retail markups.** Wholesale prices are tracked at the factory gate before certain indirect taxes and distribution margins are added, whereas retail prices include every local tax, logistics cost, and final retailer markup. Comparing them directly is like comparing the wholesale cost of raw fabric to the price of a stitched designer outfit in a high street store.
- **Hidden producer absorption.** Manufacturers frequently absorb rising raw material costs during competitive squeezes without passing them down immediately to retail buyers. Consequently, WPI can surge for quarters while consumer prices remain steady, or conversely, retail prices can inflate due to local supply bottlenecks while wholesale indices remain subdued.

---

## Back to the Shop

Amit shakes his head. "So the wholesale drop reflects factory gate conditions, not my grocery bill." The shopkeeper nods. "Exactly. Two different baskets, two different stories."

---

## One Question to Keep

*When headline inflation figures are published, are they measuring factory gates or neighborhood shops?*

**Honest reflection:** These two inflation indexes describe different parts of the economic chain and cannot replace your personal experience of household expenses.

**See it on the terminal:** [Inflation](/economy/)

---

## Check Yourself

**1. Which index primarily measures price changes from the perspective of the end consumer?**

- **A.** Wholesale Price Index (WPI)
- **B.** Consumer Price Index (CPI)
- **C.** Index of Industrial Production (IIP)
- **D.** Foreign Exchange Reserve Index

<details><summary>Show answer</summary>

**B. Consumer Price Index (CPI)** — CPI measures the price of a basket of goods and services bought by typical households.

</details>

**2. Who publishes the Consumer Price Index (CPI) in India?**

- **A.** Reserve Bank of India (RBI)
- **B.** Securities and Exchange Board of India (SEBI)
- **C.** Ministry of Statistics and Programme Implementation (MoSPI)
- **D.** BSE Limited

<details><summary>Show answer</summary>

**C. Ministry of Statistics and Programme Implementation (MoSPI)** — MoSPI compiles and releases the Consumer Price Index monthly.

</details>

**3. Why might WPI and CPI diverge significantly in a given month?**

- **A.** They use identical item weights and pricing sources
- **B.** WPI includes services while CPI excludes food
- **C.** WPI tracks producer/factory gates while CPI tracks retail consumer purchases including services and taxes
- **D.** One is calculated daily while the other is calculated annually

<details><summary>Show answer</summary>

**C. WPI tracks producer/factory gates while CPI tracks retail consumer purchases including services and taxes** — WPI focuses on wholesale and factory gate transactions, whereas CPI covers retail items including vital services omitted in WPI.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [CPI](/glossary/#cpi) · [WPI](/glossary/#wpi) · [Inflation](/glossary/#inflation) · [Wholesale Price Index](/glossary/#wholesale-price-index) · [Consumer Price Index](/glossary/#consumer-price-index)
