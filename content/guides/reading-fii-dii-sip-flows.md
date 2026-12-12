---
title: "Reading FII, DII and SIP Flows Without Guessing Why"
slug: "reading-fii-dii-sip-flows"
description: "What daily FII and DII flow data shows, what it cannot show, and how to quote a flow number without turning it into a story."
canonical: "https://markets.fundyourfreedom.in/guides/reading-fii-dii-sip-flows/"
track: "Market Structure"
terminal_section: "Trailing Returns"
terminal_anchor: "/#returnsGrid"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["how-a-stock-exchange-works", "market-participants", "sip-mechanics"]
also_covers: ["Foreign vs Domestic Institutional Flows", "FII Selling and DII Buying", "Flow Data vs Market Direction"]
---

# Reading FII, DII and SIP Flows Without Guessing Why

*By the end of this guide, you will know what daily flow data actually shows, what it cannot show, and how to quote a flow number without turning it into a story.*

A headline (*hypothetical*) reads: "Foreign investors sold heavily, Nifty falls." Isha tells her uncle, "So the selling pulled the market down." He asks, "Or did the market falling make them sell? How would we know?"

---

## What Flow Data Shows

**Flow data shows who bought and who sold, in rupees.** Each trading day, NSE publishes figures for FIIs or FPIs (foreign portfolio investors) and DIIs (domestic institutions, typically mutual funds, insurers, banks and pension funds). Net flow is buying minus selling, in ₹ crore.

The groups depend on how trades are classified. NSE builds the FII/FPI figures from PANs supplied by NSDL. The DII figures rely on the client category that trading members assign when an order is entered. The data is [provisional and subject to change](https://www.nseindia.com/reports/fii-dii), and final FII/FPI figures come later from the depositories.

**Every sale has a buyer, so flows are the same trades seen from two sides.** If FIIs net sell, someone else net buys. Here is an invented day:

| Group | Net flow (illustrative) |
| --- | --- |
| FIIs | −₹5,000 crore |
| DIIs | +₹4,000 crore |
| Everyone else (inferred as the balance) | +₹1,000 crore |
| Total | 0 |

The table says nothing about why anyone traded.

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Two Sides of Every Trade: Net Institutional Flow (Illustrative Day)">
  <title>Two Sides of Every Trade: Net Institutional Flow (Illustrative Day)</title>
  <desc>Every rupee sold by one participant is bought by another. Net flows reflect matched transactions across categories, not market direction or sentiment reasons.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="reading-fii-dii-sip-flows-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="reading-fii-dii-sip-flows-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="reading-fii-dii-sip-flows-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="reading-fii-dii-sip-flows-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="reading-fii-dii-sip-flows-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="reading-fii-dii-sip-flows-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#reading-fii-dii-sip-flows-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#reading-fii-dii-sip-flows-en__blurShadow)"/>
  </g>

  <g id="reading-fii-dii-sip-flows-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Two Sides of Every Trade: Net Institutional Flow (Illustrative Day)</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="447" y="762" width="198" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="546" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">-5000</text><text x="546" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">FIIs (Foreign)</text></g><g><rect x="861" y="370" width="198" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="960" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">4000</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">DIIs (Domestic)</text></g><g><rect x="1274" y="685" width="198" height="105" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1373" y="665" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">1000</text><text x="1373" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Others (Retail/Prop)</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Every rupee sold by one participant is bought by another. Net flows reflect matched transactions across categories, not market direction or sentiment reasons.</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## Two Real Windows

On 8 December 2026, NSE's report for trades across NSE, BSE and MSEI showed FIIs net selling about ₹10,230 crore and DIIs net buying about ₹14,879 crore. That implies everyone else net sold about ₹4,650 crore. The Nifty 50 closed that day up 0.05%.

In November 2026, aggregators summing NSE's daily figures, such as [Ansaar](https://www.ansaar.in/equities/fii-dii-data/2026-11), report FIIs net buying about ₹1.36 lakh crore and DIIs net selling about ₹58,000 crore. The Nifty 50 rose about 13% that month.

**On 8 December, FIIs sold and the Nifty rose. In November, FIIs bought and the Nifty rose.** The same data series paired selling with a rise on one occasion and buying with a rise on the other. Neither pairing says why.

Over 2026 so far, aggregators compiling the same daily data show FIIs net selling about ₹3.2 lakh crore and DIIs net buying about ₹6.65 lakh crore. The Nifty 50 is roughly flat for the year, down about 0.6% from its 2025 close. This is a description only.

---

## One Number, Opposite Stories

**The same flow supports opposite explanations, and the number cannot choose between them.**

| Flow | One reading | Opposite reading |
| --- | --- | --- |
| FIIs net sell | They are losing confidence in India. | They are booking profits, rebalancing across countries, or meeting redemptions abroad. |
| DIIs net buy | Domestic investors see value. | SIP money arrives regardless of market view. |

Each reading may be right on some day. The data cannot say which one, because it records actions, not reasons.

**Flows also don't establish cause and effect.** Prices form when buyers and sellers agree, and the same price move can prompt trades, such as selling after a fall. So selling can follow a fall as easily as precede it. The data alone doesn't show the sequence.

---

## SIP Flows Are a Different Thing

**A SIP figure is money flowing into mutual funds each month, not shares bought on a given day.** The latest AMFI figure confirmed here is [₹29,445 crore for November 2025](https://economictimes.indiatimes.com/mf/mf-news/equity-mutual-funds-log-57th-straight-month-of-inflows-aum-rises-1-4-to-rs-35-66-lakh-crore-in-november-amfi/printarticle/125930083.cms).

Fund managers decide when and what to buy with that money. SIP data is monthly, and DII buying is daily. They are related, but not the same series. A big SIP month does not tell you which stocks were bought, or when.

---

## Before You Quote a Flow Number

1. Name the dataset and its source.
2. State the segment (cash market, not derivatives), the exchanges covered and the period.
3. Say whether it is provisional.
4. Report what happened, and leave out "because."

**Different compilations can give different numbers for the same day.** NSE's own report shows 8 December two ways: combined across exchanges (FIIs −₹10,230 crore) and NSE-only (FIIs −₹9,449 crore). On 30 November 2026, an aggregator showed FII net buying of about ₹6,305 crore from NSE's provisional data, while [Moneycontrol's FII equity table](https://www.moneycontrol.com/markets/fii-dii-data/fii-sebi/) showed about ₹10,146 crore. Both can be correct for what they measure. The first step is to name which one you are quoting.

---

## Back to Isha's Uncle

Isha shows her uncle the numbers. FIIs sold and the Nifty rose slightly on one day. "So the data shows what happened," he says, "and not why."

---

## For the Curious

Net flow = gross purchases − gross sales. Across all participants, net flows sum to zero for a given set of trades, so any group's net buying equals everyone else's net selling.

---

## One Question to Keep

*When I read a daily FII or DII flow headline, am I looking at what actually happened, or at a guessed 'because'?*

**Honest reflection:** Daily flow figures record who bought and who sold in a given segment; they cannot reveal why anyone traded or where prices go next.

**See it on the terminal:** [Trailing Returns](/#returnsGrid)

---

*This guide is for general educational purposes only. The tables use invented figures where marked illustrative, and the real figures describe past days. Nothing here predicts markets or is personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [A Flat Index, an Active Market](/guides/flat-index-active-market/) · [Reading Historical Ranges Without Turning Them Into Forecasts](/guides/reading-historical-ranges/)
- **Glossary Terms:** [FII / FPI](/glossary/#fii) · [DII](/glossary/#dii) · [SIP](/glossary/#sip)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/reading-fii-dii-sip-flows.en.svg" alt="Illustrative net institutional flows showing FIIs selling 5000 crore while DIIs buy 4000 crore and others buy 1000 crore." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Every rupee sold by one group is bought by another</figcaption>
</figure>
