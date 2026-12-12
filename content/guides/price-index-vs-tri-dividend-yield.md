---
title: "Price Index vs Total Return (TRI) and Dividend Yield Traps"
slug: "price-index-vs-tri-dividend-yield"
description: "Why two charts of the same index can show different results, how reinvested dividends compound, and why a rising dividend yield can simply mean the price fell."
canonical: "https://markets.fundyourfreedom.in/guides/price-index-vs-tri-dividend-yield/"
track: "Returns & Compounding"
terminal_section: "Trailing returns"
terminal_anchor: "/#returnsGrid"
last_reviewed: "2026-12-09"
domain: "markets"
level: "core"
prerequisites: ["simple-vs-compound-interest", "what-is-nifty-50"]
also_covers: ["Dividends: Yield, Payout and Ex-Date"]
---

# Price Index vs Total Return (TRI) and Dividend Yield Traps

*By the end of this guide, you will know why two charts of the same index can show different results, how reinvested dividends compound, and why a rising dividend yield is not always good news.*

Meher puts two ten-year charts of the Nifty 50 side by side. Her brother Armaan points. "One ends much higher. Which one is wrong?"

Neither is wrong. One of them counts dividends, and the other does not.

---

## Two Versions of the Same Index

**A price index tracks only the prices of the shares. A total return index (TRI) tracks the prices and also adds the dividends back in.** NSE publishes both versions for the NIFTY 50. They hold the same 50 companies with the same weights, and they differ only in how they treat dividends.

The standard headline number, the one most people quote, is the price version. It ignores the cash that companies pay out to shareholders.

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="₹10,000 Over 10 Years: Price Index vs TRI">
  <title>₹10,000 Over 10 Years: Price Index vs TRI</title>
  <desc>How reinvesting dividends widens the gap over a decade starting from ₹10,000 (illustrative numbers).</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="price-index-vs-tri-dividend-yield-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="price-index-vs-tri-dividend-yield-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="price-index-vs-tri-dividend-yield-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="price-index-vs-tri-dividend-yield-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="price-index-vs-tri-dividend-yield-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="price-index-vs-tri-dividend-yield-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#price-index-vs-tri-dividend-yield-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#price-index-vs-tri-dividend-yield-en__blurShadow)"/>
  </g>

  <g id="price-index-vs-tri-dividend-yield-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">₹10,000 Over 10 Years: Price Index vs TRI</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="447" y="424" width="198" height="366" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="546" y="404" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">25900</text><text x="546" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Price Index Only</text></g><g><rect x="861" y="390" width="198" height="400" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="960" y="370" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">28300</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Dividends as Cash</text></g><g><rect x="1274" y="370" width="198" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1373" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">29700</text><text x="1373" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">TRI (Reinvested)</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How reinvesting dividends widens the gap over a decade starting from ₹10,000 (illustrative numbers).</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## Why the Price Index Dips

**When a company pays a dividend, its share price drops by about the same amount on the ex-dividend date.** Say a ₹100 share pays a ₹5 dividend. On the ex-date, it opens near ₹95 (all else equal). The price index records the ₹5 drop as if value vanished. The TRI counts the ₹5 as received, so the two charts part ways a little each time dividends are paid.

---

## How Dividends Compound

**The TRI assumes every dividend is immediately used to buy more of the index.** Those extra units then earn their own dividends and price gains, which is compounding.

Take an invented decade (*illustration only*). Starting at ₹10,000, prices grow 10% a year, and each year's dividend is 1.5% of the index level at the start of that year.

| Version | After 10 years | What it counts |
| --- | --- | --- |
| Price index only | about ₹25,900 | Price gains only |
| Dividends kept as cash | about ₹28,300 | Price gains plus ₹2,400 of dividends, earning no interest |
| Total return (reinvested) | about ₹29,700 | Price gains plus dividends, compounded |

The reinvested version is about 14.5% bigger than the price-only one. That is not a better index. It simply counts more of what an owner of the shares receives. Reinvesting adds about ₹1,400 more than keeping the dividends in cash.

*For the curious: the total return here grows at about 11.5% a year, which is the 10% price growth plus the 1.5% yield.*

---

## The Yield Trap

**Dividend yield is the yearly dividend divided by the price.** A ₹5 dividend on a ₹100 share is a 5% yield. It is a ratio, so it can move because the top changes or because the bottom changes.

Suppose the price falls from ₹100 to ₹50 while the dividend stays at ₹5. The yield doubles to 10%. It looks more generous, but the owner is down 50% on price. Adding the ₹5 dividend still leaves about −45% (*invented numbers*). A rising yield can simply mean the price fell.

---

## Where It Misleads

**A high yield can be a warning.** The market may expect the dividend to be cut, which is one reason the price fell. If the dividend is then reduced, the yield that attracted you disappears.

**Yield depends on which dividends it counts.** Trailing yield uses dividends paid over the past year. Forward yield uses dividends expected over the next year, which are an estimate. A one-time special dividend can inflate the trailing figure.

**The TRI is a simplified owner.** It assumes dividends are reinvested at once, with no costs or taxes. Dividends and capital gains are taxed differently, and tax rules change, so a real investor's result will differ. Check current rules.

**Compare like with like.** If a return includes dividends, set it against the TRI. If it excludes them, set it against the price index. Mixing the two quietly changes the result.

---

## Why Time Magnifies the Gap

**A 1.5% yield looks tiny next to a year's price swings, but it does not stay small.** Each reinvested dividend buys units that earn their own returns. Over a decade, the gap in the table grows to about 14.5%.

This is the dividend engine from the [return decomposition guide](/guides/bogle-return-decomposition/): price return comes from earnings growth and the multiple, and the yield sits on top of it.

---

## Back to the Two Charts

Armaan looks again. "So the higher chart counts the dividends." Meher nods. "And if a stock's yield jumps, I should check whether the price just fell."

---

## One Question to Keep

*Does this return include dividends, and is the yield high because the payout grew or because the price fell?*

**Honest reflection:** The total return index shows what the index delivered, past dividends included. It cannot tell you what you will earn, and it says nothing about your own taxes or costs.

**See it on the terminal:** [Trailing Returns](/#returnsGrid)

---

*This guide is for general educational purposes only. It explains how index returns are measured and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [Bogle's Return Decomposition: Earnings, Dividends and Multiple Shifts](/guides/bogle-return-decomposition/) · [How to Read a Return: Absolute, CAGR and XIRR](/guides/absolute-cagr-xirr/) · [What the NIFTY 50 Actually Is](/guides/what-is-nifty-50/)
- **Glossary Terms:** [Total Return Index (TRI)](/glossary/#tri) · [Dividend Yield](/glossary/#dividend-yield) · [Compounding](/glossary/#compounding)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/price-index-vs-tri-dividend-yield.en.svg" alt="Comparison showing that Price Index only tracks share prices while Total Return Index reinvests dividends back into the index." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>How the two versions of the same index treat dividends</figcaption>
</figure>
