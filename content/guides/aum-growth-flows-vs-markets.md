---
title: "AUM Growth: New Money vs Market Movement"
slug: "aum-growth-flows-vs-markets"
description: "Why mutual fund AUM can rise without a single new investor, and how to separate net inflows from market gains."
canonical: "https://markets.fundyourfreedom.in/guides/aum-growth-flows-vs-markets/"
domain: "data"
track: "Mutual Fund Industry Data"
level: "applied"
prerequisites: []
also_covers: ["Net Inflows vs Mark-to-Market Gains", "Decomposing Mutual Fund AUM Growth", "Organic vs Market-Driven AUM"]
terminal_section: "SIP and AUM"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# AUM Growth: New Money vs Market Movement

*By the end of this guide, you will know why mutual fund assets can swell even when no new money arrives, and how to separate genuine investor flows from market-driven price moves.*

Over morning tea, Vikram points to the business daily. "Industry assets surged by ₹2 lakh crore this quarter. Indian savers are pouring cash into funds at a record pace." 

Tanya raises an eyebrow. "Didn't the equity benchmark also gain 8% over the same three months?"

A fund house's asset book can expand rapidly even when clients are pulling money out. Looking only at the final asset total mixes up market price changes with genuine investor participation.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="AUM Growth Decomposition">
  <title>AUM Growth Decomposition</title>
  <desc>How starting assets combine with market moves and investor decisions to produce ending AUM.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="aum-growth-flows-vs-markets-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="aum-growth-flows-vs-markets-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="aum-growth-flows-vs-markets-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="aum-growth-flows-vs-markets-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="aum-growth-flows-vs-markets-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="aum-growth-flows-vs-markets-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#aum-growth-flows-vs-markets-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#aum-growth-flows-vs-markets-en__blurShadow)"/>
  </g>

  <g id="aum-growth-flows-vs-markets-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">AUM Growth Decomposition</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Starting AUM</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Initial asset book at</text><text x="375" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">start of period (e.g.</text><text x="375" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">₹10,000 cr)</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Mark-to-Market</text><text x="765" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Shift</text><text x="765" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Portfolio value rises or</text><text x="765" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">falls with asset prices</text><text x="765" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">(+₹1,000 cr)</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Net Investor Flows</text><text x="1155" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Gross inflows minus gross</text><text x="1155" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">redemptions (−₹500 cr)</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Ending AUM</text><text x="1545" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Final asset total</text><text x="1545" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">reflecting both market</text><text x="1545" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">action and flows (₹10,500</text><text x="1545" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">cr)</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How starting assets combine with market moves and investor decisions to produce ending AUM.</figcaption>
</figure>

## The Two Engines of Asset Growth

**Total Assets Under Management (AUM) changes for exactly two reasons: new cash arriving or departing, and the changing value of existing investments.**

When you see an asset total climb from ₹100 crore to ₹112 crore, that extra ₹12 crore came from one of two sources—or a combination of both:

- **Net flows (organic change):** Fresh purchases minus redemptions. This is new capital handed to the fund manager to deploy.
- **Mark-to-market performance (market change):** The existing holdings gained value because share prices or bond yields shifted, without any investor adding a single rupee.

$$\text{Ending AUM} = \text{Beginning AUM} + \text{Net Flows} + \text{Market Gains (or Losses)}$$

Confusing these two engines makes market rallies look like saving booms, and market drops look like mass panics.

---

## A Worked Example: Separating the Pieces

**Decomposing an asset move shows who drove the headline (*illustration only*).**

Suppose a mid-sized equity fund begins the year managing ₹10,000 crore. Over the next twelve months, existing portfolio holdings rise by 10% in line with the broader market. Over the same period, existing investors redeem ₹1,500 crore while new investors add ₹1,000 crore.

| Step | Amount | What It Represents |
| --- | --- | --- |
| Starting AUM | ₹10,000 crore | Initial asset base |
| Portfolio gain (+10%) | +₹1,000 crore | Unrealised mark-to-market gain |
| Gross inflows | +₹1,000 crore | Fresh money from investors |
| Gross outflows (redemptions) | −₹1,500 crore | Cash withdrawn by investors |
| **Net flows** | **−₹500 crore** | Net investor withdrawal |
| **Ending AUM** | **₹10,500 crore** | Final asset book |

A press release might announce that the fund "grew by ₹500 crore." In reality, the fund suffered a net cash drain of ₹500 crore. The only reason the asset book expanded was a ₹1,000 crore tailwind from the underlying market.

*For the curious:* In professional fund accounting, daily cash flows are weighted by timing to calculate precise asset-weighted returns and organic growth rates.

---

## Why Fund Houses Prefer Organic Flow

**Market performance is volatile and unearned, whereas net new flows represent sticky, fee-generating customer trust.**

Fund management revenues depend on charging a percentage fee on daily AUM. A bull market automatically lifts revenue without acquiring a single new client. But that lift vanishes instantly during a market downturn.

Organic net inflows, by contrast, build durable scale. When analysts evaluate an asset management company (AMC), they track organic growth rate: net flows divided by starting AUM. An AMC that adds 15% in organic flow during a flat market is building distribution muscle. An AMC whose AUM rises 15% purely because the index rose 15% is simply surfing the tide.

---

## How the Number Is Made

**In India, the Association of Mutual Funds in India (AMFI) compiles and publishes monthly industry data.**

AMFI releases comprehensive mutual fund data around the tenth of every calendar month for the preceding month. The report distinguishes between monthly average AUM (AAUM), month-end AUM, gross sales, redemptions, and net inflows across every category (equity, debt, hybrid, liquid, and passive).

Because AMFI collects primary transactional filings directly from all registered AMCs, the headline numbers rarely require significant retrospective revisions, though occasional reclassifications occur when schemes merge.

---

## What Headline AUM Leaves Out

- **Lumping debt and liquid funds with equities.** Corporate treasuries park hundreds of crores in liquid funds on Friday and pull them out on Monday. These massive short-term flow swings distort total industry AUM figures without reflecting retail investing trends.
- **The base effect on percentage gains.** A 10% market rise on a mature ₹50,000 crore fund adds ₹5,000 crore to AUM without any effort, while a younger ₹500 crore fund working aggressively to gather ₹250 crore in net flows shows an AUM gain of just half that amount.
- **Reinvested dividends masking exits.** In schemes with reinvestment options, internal payouts re-enter the scheme automatically, sometimes recorded under gross purchases despite representing no new external savings.
- **Ignoring market pullbacks.** When markets correct by 20%, an AMC with record net monthly inflows may still see its headline AUM fall, misleading observers into believing investors fled.

---

## Back to the Office Canteen

Vikram looks at the numbers again. "So the ₹2 lakh crore headline doesn't prove people saved more." 

Tanya nods. "Check the AMFI monthly bulletin for net inflows. The asset total tells you how big the pool is today; net flows tell you if water is actually being pumped in."

---

## One Question to Keep

*When a fund house reports an asset jump, how much came from fresh client cheques and how much was simply the market lifting the boats?*

**Honest reflection:** Headline AUM reflects the current market worth of managed assets, but only net new cash flows reveal whether investors are placing fresh trust in the fund.

**See it on the terminal:** [SIP and AUM](/economy/)

---

## Check Yourself

**1. A fund starts the year with ₹1,000 crore. During the year, it experiences ₹100 crore in net redemptions, but portfolio investments gain 15%. What is the ending AUM?**

- **A.** ₹1,000 crore
- **B.** ₹1,050 crore
- **C.** ₹1,150 crore
- **D.** ₹900 crore

<details><summary>Show answer</summary>

**B. ₹1,050 crore** — Starting AUM (₹1,000 cr) plus 15% market gain (+₹150 cr) minus net redemptions (−₹100 cr) equals ₹1,050 crore.

</details>

**2. Why do analysts monitor organic growth rate rather than simple AUM growth when evaluating fund managers?**

- **A.** Organic growth is legally required for dividend distributions
- **B.** Simple AUM growth excludes debt and liquid mutual funds
- **C.** Organic growth isolates fresh client acquisition from passive market tailwinds
- **D.** Simple AUM is only reported once every three years by SEBI

<details><summary>Show answer</summary>

**C. Organic growth isolates fresh client acquisition from passive market tailwinds** — Organic growth measures net new inflows relative to starting assets, demonstrating whether the firm is attracting new capital regardless of whether the market goes up or down.

</details>

**3. Which organisation collects primary transactional data directly from mutual fund houses in India and releases monthly flow and AUM reports?**

- **A.** AMFI (Association of Mutual Funds in India)
- **B.** RBI (Reserve Bank of India)
- **C.** MoSPI (Ministry of Statistics and Programme Implementation)
- **D.** NSDL (National Securities Depository Limited)

<details><summary>Show answer</summary>

**A. AMFI (Association of Mutual Funds in India)** — AMFI compiles and publishes official monthly mutual fund industry statistics in India, including sales, redemptions, and category-wise AUM.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [AUM (Assets Under Management)](/glossary/#aum) · [Net Inflow](/glossary/#net-inflow) · [Mark-to-Market](/glossary/#mark-to-market) · [Organic Growth Rate](/glossary/#organic-growth-rate) · [Average AUM (AAUM)](/glossary/#average-aum) · [Redemption](/glossary/#redemption)
