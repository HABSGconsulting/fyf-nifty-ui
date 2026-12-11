---
title: "Reading Category Flows: Gross, Net and What Each Category Counts"
slug: "reading-category-flows"
description: "How mutual fund category flows are reported, how gross sales differ from net inflows, what each asset bucket holds, and why flows do not predict markets."
canonical: "https://markets.fundyourfreedom.in/guides/reading-category-flows/"
domain: "data"
track: "Mutual Fund Industry Data"
level: "applied"
prerequisites: []
also_covers: ["Gross Sales, Redemptions and Net Flows", "Equity, Debt, Hybrid & Passive Flows", "Why Category Flows Are Not Signals"]
terminal_section: "Category flows"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# Reading Category Flows: Gross, Net and What Each Category Counts

*By the end of this guide, you will know the difference between gross sales and net flows, how the four main mutual fund buckets behave, and why monthly flow headlines are not a trading signal.*

Divya slides her phone across the cafeteria table. "Look at the headline—investors poured ₹80,000 crore into mutual funds last month." Meera looks closely at the table underneath. "That is gross sales. The actual net addition was barely ₹25,000 crore."

A huge gross headline often masks equally large withdrawals. Without separating the money coming in from the money walking out, headline numbers tell half a story.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="From Gross Inflow to Net Category Flow">
  <title>From Gross Inflow to Net Category Flow</title>
  <desc>How gross sales and redemptions combine to create reported net category flow.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="reading-category-flows-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="reading-category-flows-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="reading-category-flows-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="reading-category-flows-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="reading-category-flows-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="reading-category-flows-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#reading-category-flows-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#reading-category-flows-en__blurShadow)"/>
  </g>

  <g id="reading-category-flows-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">From Gross Inflow to Net Category Flow</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="480" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="440" cy="362" r="32" fill="#0F766E"/><text x="440" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="440" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">1</text><text x="440" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Total fresh money</text><text x="440" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">entering the category via</text><text x="440" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">SIPs, lump-sums, and</text><text x="440" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">switches.</text></g><line x1="686" y1="580" x2="714" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="714,580 702,571 702,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="720" y="300" width="480" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="960" cy="362" r="32" fill="#3730A3"/><text x="960" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="960" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">2</text><text x="960" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Total capital pulled out</text><text x="960" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">through unit sales or</text><text x="960" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">outward switches.</text></g><line x1="1206" y1="580" x2="1234" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="1234,580 1222,571 1222,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="1240" y="300" width="480" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1480" cy="362" r="32" fill="#C2410C"/><text x="1480" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1480" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">3</text><text x="1480" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">The retained cash</text><text x="1480" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">balance: positive</text><text x="1480" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">indicates category</text><text x="1480" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">expansion, negative</text><text x="1480" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">indicates contraction.</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How gross sales and redemptions combine to create reported net category flow.</figcaption>
</figure>

## Gross Sales, Redemptions, and Net Inflow

**Every rupee movement in a fund category breaks into two opposite directions: money arriving and money departing.** Gross sales represent all new cash invested during the calendar month, including fresh systematic investment plans (SIPs), lump-sum purchases, and switches from other schemes. Redemptions represent all units cashed out or switched away by exiting investors.

**Net Flow = Gross Sales − Redemptions.**

Consider a simple month across an entire fund category (*illustration only*):

| Flow Component | Amount | What It Means |
| --- | --- | --- |
| Gross Sales | ₹80,000 crore | Total new money entering schemes |
| Redemptions | ₹55,000 crore | Total capital withdrawn by unit holders |
| Net Flow | **₹25,000 crore** | Actual new capital retained in the category |

If a headline announces "₹80,000 crore poured into funds," it reports gross turnover. But ₹55,000 crore left through the exit door during the exact same four weeks. The true balance added to the system was ₹25,000 crore. When redemptions exceed gross sales, net flow turns negative, meaning the category shrank in unit terms even if gross buying appeared substantial.

---

## The Four Broad Buckets

**The industry groups mutual fund flows into four distinct structural categories, each serving entirely different liquidity and risk needs.**

- **Equity Schemes.** These include active flexi-cap, large-cap, mid-cap, and sectoral funds. Inflows here tend to be relatively sticky because retail investors often participate via recurring monthly commitments.
- **Debt Schemes.** These span overnight, liquid, money market, and longer-duration bond funds. Debt flows are heavily dominated by corporate treasuries and financial institutions parking working capital. Because businesses deposit cash between tax cycles and withdraw before quarter-end deadlines, debt flows swing wildly from massive positive surges to massive negative net drains within weeks.
- **Hybrid Schemes.** These house dynamic asset allocation, balanced advantage, and multi-asset funds. Their flows often swell when investors want equity exposure alongside automatic asset-class rebalancing.
- **Passive Schemes.** This bucket tracks index funds and exchange-traded funds (ETFs). It includes both domestic equity index trackers and institutional investments from retirement bodies.

---

## How the Number Is Made

**Category flow data is compiled and released monthly by the Association of Mutual Funds in India (AMFI).** Every registered asset management company (AMC) reports its monthly subscription and redemption figures across standardized SEBI categories at the close of each month.

AMFI releases the compiled industry-wide totals usually within the first ten calendar days of the following month. Because the figures represent actual cash transactions logged across fund transfer agencies, they are finalized operational data rather than survey estimates. However, AMFI occasionally restates historical category classifications when regulatory bucket definitions are revised.

---

## A Mirror of the Past, Not a Compass

**Category flows reflect decisions investors have already executed, not where asset prices are headed next.** Market participants frequently commit the mistake of treating heavy monthly inflows into equity schemes as a bullish buy signal, or net debt redemptions as a warning of impending liquidity strain.

In reality, retail flows tend to be pro-cyclical: people commit the highest volume of capital after a category has experienced a strong, sustained run. A record net inflow into small-cap or thematic equity funds typically measures peak public enthusiasm for past returns, not an informed forecast of future gains.

---

## Where Flow Data Misleads

- **Gross turnover versus net growth.** A fund house showing massive gross sales may simultaneously experience high client churn, leaving net assets stagnant.
- **Quarter-end institutional distortion.** Institutional advance tax payments routinely pull lakhs of crores out of liquid and debt funds every March, June, September, and December, only for the cash to return days later. Treating these institutional movements as long-term market sentiment misreads standard corporate cash-flow timing.
- **Asset price changes versus cash flows.** Total industry Assets Under Management (AUM) can jump simply because stock prices rose, even if net monthly cash flows were negative. Flow measures physical cash moved, while AUM reflects cash plus market price appreciation.
- **Lumping passives into one basket.** Passive numbers combine retail index fund buyers with massive institutional retirement mandates, obscuring whether individual savers are actually buying.

---

## Back to the Office

Meera points to the redemptions column on the screen. "So when people read ₹80,000 crore of buying, they miss that ₹55,000 crore walked out the door." Divya nods. "And net flow simply shows what was left after the door closed—not what markets will do tomorrow."

---

## One Question to Keep

*When a headline highlights record fund flows, am I looking at gross sales, true net additions, or institutional quarter-end plumbing?*

**Honest reflection:** Monthly category flows document where investors put their money last month and describe past collective sentiment, but they cannot reveal whether those capital allocators were right or where prices will go next.

**See it on the terminal:** [Category flows](/economy/)

---

## Check Yourself

**1. If an equity mutual fund category registers ₹10,000 crore of gross sales and ₹12,000 crore of redemptions in a month, what is the net flow?**

- **A.** A positive inflow of ₹2,000 crore
- **B.** A net outflow of ₹2,000 crore
- **C.** A neutral net flow of ₹0
- **D.** A total turnover of ₹22,000 crore

<details><summary>Show answer</summary>

**B. A net outflow of ₹2,000 crore** — Net flow equals gross sales minus redemptions. Here, ₹10,000 crore − ₹12,000 crore = −₹2,000 crore, representing a net outflow.

</details>

**2. Why do debt fund categories routinely experience sharp net outflows toward the end of calendar quarters?**

- **A.** Retail investors systematically sell bonds every three months
- **B.** Corporates withdraw treasury cash to pay advance taxes and liquidity obligations
- **C.** Fund houses freeze redemptions across debt schemes
- **D.** Mutual funds are legally required to sell underlying bonds before quarter-end

<details><summary>Show answer</summary>

**B. Corporates withdraw treasury cash to pay advance taxes and liquidity obligations** — Debt fund flows are heavily driven by institutional treasuries, which routinely withdraw cash at quarter-ends to fulfill statutory advance tax and working capital requirements.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Gross Sales](/glossary/#gross-sales) · [Redemptions](/glossary/#redemptions) · [Net Flow](/glossary/#net-flow) · [Assets Under Management](/glossary/#assets-under-management) · [Liquid Fund](/glossary/#liquid-fund) · [AMFI](/glossary/#amfi)
