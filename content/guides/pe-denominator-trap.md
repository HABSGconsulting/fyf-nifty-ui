---
title: "The Denominator Trap: What the FTSE 100 Teaches About Trailing P/E (Part 2 of 2)"
slug: "pe-denominator-trap"
description: "Why a P/E can shoot up without prices rising, how falling earnings create that, and why P/B and dividend yield belong beside it, using the FTSE 100 in 2020."
canonical: "https://markets.fundyourfreedom.in/guides/pe-denominator-trap/"
track: "Valuation"
terminal_section: "Valuation Context"
terminal_anchor: "/#valuationPanel"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["nifty-pe-march-2021-shift"]
also_covers: ["P/B and Other Valuation Ratios"]
---

# The Denominator Trap: What the FTSE 100 Teaches About Trailing P/E (Part 2 of 2)

*By the end of this guide, you will know why a P/E can shoot up without prices rising, how falling earnings create that, and why P/B and dividend yield belong beside it.*

Dhruv sees a headline: "Valuations hit a record high" (*a hypothetical headline*). The P/E for an index has leapt. His friend Ira asks the question the headline skips: "Did prices rise, or did earnings fall?"

---

## Two Parts, Two Questions

**A P/E is price divided by earnings, so it can rise because the top went up or because the bottom went down.** In [Part 1](/guides/nifty-pe-march-2021-shift/), the bottom changed because NSE switched earnings basis. This guide covers another way: the earnings themselves fall.

**Rule of thumb: the P/E moves by the price change relative to the earnings change.** Exactly, the new P/E is the old one times (1 + price change) ÷ (1 + earnings change). Subtracting the two changes is a fair shortcut only for small moves. If prices are flat and earnings halve, the P/E doubles. The price did not change, but the earnings it is measured against did.

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="The Denominator Trap: FTSE 100 in 2020">
  <title>The Denominator Trap: FTSE 100 in 2020</title>
  <desc>In 2020, the FTSE 100 fell 14% while earnings collapsed by 90%, causing the trailing P/E ratio to artificially shoot up to roughly 170.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="pe-denominator-trap-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="pe-denominator-trap-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="pe-denominator-trap-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="pe-denominator-trap-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="pe-denominator-trap-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="pe-denominator-trap-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#pe-denominator-trap-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#pe-denominator-trap-en__blurShadow)"/>
  </g>

  <g id="pe-denominator-trap-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">The Denominator Trap: FTSE 100 in 2020</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B">Price change vs earnings change vs trailing P/E impact</text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="447" y="762" width="198" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="546" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">-14</text><text x="546" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Index Price</text></g><g><rect x="861" y="762" width="198" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="960" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">-90</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Index Earnings</text></g><g><rect x="1274" y="370" width="198" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1373" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">170</text><text x="1373" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Trailing P/E</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">In 2020, the FTSE 100 fell 14% while earnings collapsed by 90%, causing the trailing P/E ratio to artificially shoot up to roughly 170.</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## The FTSE 100 in 2020

**The UK's FTSE 100 gives a clean example because earnings collapsed in 2020 while prices fell far less.** The price figures are month-end levels of the FTSE 100 price index. The P/E and earnings figures come from [Siblis Research](https://siblisresearch.com/data/ftse-100-cape-pe-yield/), retrieved on 9 December 2026. Its trailing P/E divides aggregate market capitalisation by aggregate *normalised* net income over the previous twelve months. Its earnings index sets the end of 2016 to 100. Other providers may compute these differently.

| Date | Index level | Trailing P/E | Earnings index (2016 = 100) |
| --- | --- | --- | --- |
| End 2019 | 7,542 | 18.8 | 308.5 |
| End 2020 | 6,461 (−14% for the year) | 169.5 | 29.2 |
| End 2021 | 7,385 (+14% for the year) | 17.1 | 331.1 |

During 2020 the price index fell about 14%, while the earnings index fell about 90%. Dividing one by the other multiplies the P/E by about nine, which takes 18.8 to about 170. The ratio rose because earnings sank toward zero, not because prices climbed. A year later, earnings recovered by roughly eleven times, and the P/E fell back to about 17.

---

## Why Trailing Numbers Lag

**A trailing P/E uses earnings from the last four quarters, so it reports the past.** On 24 March 2020, with prices already sharply lower, [Russell Investments](https://russellinvestments.com/ca/blog/2020-global-market-outlook-q2-update-cycle-further-interrupted) put the FTSE 100's trailing P/E under 10 and its dividend yield toward 7%. Those figures leaned on earnings and dividends from before the pandemic hit. As cuts arrived, the picture changed. By one tally, [53 current or former members](https://www.ajbell.co.uk/sites/default/files/AJBYI_Q4_Dividend_dashboard.pdf) of the index cut, deferred or cancelled over £37 billion of dividends in calendar 2020.

So the price reacts at once, and the earnings arrive later. Forward P/E, which uses analyst estimates for the next twelve months, tells a different story. At the end of 2020, the same provider shows a forward P/E of about 14 against the trailing 170.

---

## Why P/B and Yield Belong Beside It

**No single ratio is safe when earnings are unusual.** Two others give a second and third view:

- **P/B (price to book)** divides price by the company's net assets per share. Book value changes more slowly than earnings, but it can drop sharply through write-downs.
- **Dividend yield** divides the cash paid out by the price. It reflects what was actually paid, but a falling price raises the yield, and dividend cuts lower it.

Reading them together can show which part moved. A useful heuristic is to check the price chart, then P/B, then the yield. It is a rule of thumb, not a procedure, and each ratio has its own blind spot.

---

## Where It Misleads

**When earnings approach zero, a P/E becomes huge, and when they turn negative it has no meaning.** Data providers often show NA or drop the point, so check which applies to a historical series. A reading like 170 is a statement about collapsed earnings, not about what investors paid.

**This is one episode from one index.** It shows how the arithmetic can work, not how often it will, and providers compute trailing earnings differently.

---

## Does This Apply to the NIFTY?

**The arithmetic does, because the NIFTY P/E is also market value divided by trailing earnings.** NSE's version includes profits and losses of the constituents, so a sharp fall in combined earnings would lift the ratio even with flat prices. This guide says nothing about where the NIFTY P/E might go. When a NIFTY P/E moves, check the price chart, the earnings basis from Part 1, and NSE's published P/B and dividend yield.

---

## Back to the Headline

Dhruv checks the index chart. Prices barely moved. Then he checks the earnings. "So the P/E leapt because the earnings fell," he says.

Ira nods. "The headline told us the ratio rose. It didn't say which side of the fraction moved."

---

## The Question Behind the Ratio

*When a ratio changes, which part moved, and what do the other measures say?*

**See it on the terminal:** [Valuation Context](/#valuationPanel)
---

*This guide is for general educational purposes only. It explains how an index ratio is calculated and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [The March 2021 Shift: Why Apples-to-Apples NIFTY P/E Starts Here (Part 1 of 2)](/guides/nifty-pe-march-2021-shift/) · [Bogle's Return Decomposition: Earnings, Dividends and Multiple Shifts](/guides/bogle-return-decomposition/)
- **Glossary Terms:** [P/E Ratio](/glossary/#pe-ratio) · [P/B Ratio](/glossary/#pb-ratio) · [Dividend Yield](/glossary/#dividend-yield)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/pe-denominator-trap.en.svg" alt="FTSE 100 in 2020: index price fell 14% while earnings crashed 90%, causing trailing P/E to artificially spike." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Prices fell slightly while earnings collapsed, blowing up the trailing P/E</figcaption>
</figure>
