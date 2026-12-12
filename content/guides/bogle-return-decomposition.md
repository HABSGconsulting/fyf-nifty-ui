---
title: "Bogle's Return Decomposition: Earnings, Dividends and Multiple Shifts"
slug: "bogle-return-decomposition"
description: "How an index's return splits into earnings growth, dividends and changes in the P/E multiple, and how to read which one drove a past gain."
canonical: "https://markets.fundyourfreedom.in/guides/bogle-return-decomposition/"
track: "Returns & Compounding"
terminal_section: "Trailing returns"
terminal_anchor: "/#returnsGrid"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["arithmetic-vs-geometric-returns"]
also_covers: ["Earnings, EPS and the P/E Ratio"]
---

# Bogle's Return Decomposition: Earnings, Dividends and Multiple Shifts

*By the end of this guide, you will know the three engines behind an index's return, and how to tell whether a gain came from companies earning more or from people paying more.*

Rohan reads a headline: "Nifty gave 14% last year" (*illustrative number*). His colleague Sneha says, "So companies earned 14% more." Rohan frowns. "Or people just paid more for the same earnings."

Who is right? Possibly both, and there is a way to split the answer.

---

## Price = Earnings × Multiple

**An index level is two things multiplied together: what companies earn, and how much people pay for each rupee of those earnings.** The second number is the price-to-earnings ratio, or [P/E](/glossary/#pe-ratio), also called the *multiple*. A P/E of 20 means paying ₹20 for every ₹1 of yearly earnings.

So the price can rise for two reasons. Earnings can grow, or the multiple can grow. Dividends add a third source on top.

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Bogle's Return Decomposition (Worked Example)">
  <title>Bogle's Return Decomposition (Worked Example)</title>
  <desc>How a 15.3% total return decomposes into earnings growth, multiple change, and dividend yield (illustration only).</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="bogle-return-decomposition-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="bogle-return-decomposition-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bogle-return-decomposition-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="bogle-return-decomposition-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="bogle-return-decomposition-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="bogle-return-decomposition-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#bogle-return-decomposition-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#bogle-return-decomposition-en__blurShadow)"/>
  </g>

  <g id="bogle-return-decomposition-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Bogle&#x27;s Return Decomposition (Worked Example)</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B">Contribution of each engine to total index return</text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="405" y="571" width="119" height="219" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="464" y="551" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">8</text><text x="464" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Earnings Growth</text></g><g><rect x="653" y="637" width="119" height="153" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="712" y="617" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">5.6</text><text x="712" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Multiple Shift (P/E)</text></g><g><rect x="901" y="755" width="119" height="35" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="960" y="735" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">1.3</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Dividend Yield</text></g><g><rect x="1149" y="762" width="119" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1208" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">0.4</text><text x="1208" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Interaction Effect</text></g><g><rect x="1397" y="370" width="119" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.95s;"/><text x="1456" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:2.20s;">15.3</text><text x="1456" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Total Return</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How a 15.3% total return decomposes into earnings growth, multiple change, and dividend yield (illustration only).</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## The Three Engines

**John Bogle, who founded Vanguard, split stock returns into pieces.** He called the first two "investment return" and the third "speculative return".

- **Earnings growth.** Companies earned more.
- **Dividends.** Companies paid some earnings out in cash.
- **Change in the multiple.** Investors paid more, or less, for each rupee of earnings.

**Rule of thumb: total return ≈ earnings growth + dividend yield + change in the multiple.**

*For the curious: price return = (1 + earnings growth) × (1 + multiple change) − 1. Adding the pieces is an approximation, because the two effects also compound on each other.*

---

## A Worked Example

**Here is an invented year, to show the arithmetic (*illustration only*).**

| Step | Start | End | Change |
| --- | --- | --- | --- |
| Index earnings (illustrative) | 1,000 | 1,080 | +8.0% |
| P/E multiple | 20.00 | 21.11 | +5.6% |
| Index level | 20,000 | 22,800 | **+14.0%** |
| Dividend yield | — | — | about +1.3% |
| Total return | — | — | about **+15.3%** |

So the 14% had two sources. Earnings supplied 8.0 points, and the higher multiple supplied 5.6. That adds to 13.6, and the last 0.4 comes from the two effects compounding. The multiple accounts for about 40% of the move. Dividends then added about 1.3 points that the price index does not show.

---

## What Each Engine Tells You

**Earnings and dividends describe what the businesses delivered. The multiple describes what people were willing to pay.** The multiple moves with mood, interest rates and expectations, so it can swing a lot in a single year. Bogle's work on US stocks found that earnings and dividends explained most of the long-term return, while emotion-driven multiple changes showed up most in shorter periods.

Whether the same pattern holds for the Nifty depends on the period. This guide looks backward only. Bogle also used the pieces to form forecasts, but we do not project the engines forward here.

---

## Where It Misleads

**The multiple is a leftover.** It is whatever remains after earnings are accounted for, so it absorbs everything else, from sentiment to interest rates to accounting quirks.

**A higher multiple does not always mean optimism.** Suppose the index is flat, but earnings fall 20%. The multiple rises 25% (1 ÷ 0.8), even though nobody got more excited. It rose because the earnings under it shrank (*invented numbers*).

**The split depends on the definition.** Trailing or forward earnings, and standalone or consolidated figures, give different splits. If a window crosses a change in how earnings are counted, the split can break. Always check which definition the source uses.

**The window changes the answer.** A single year can be dominated by the multiple, while ten years is usually dominated by earnings and dividends. Compare the same window each time.

---

## Back to the Office

Sneha looks at the table. "So earnings grew about 8%, and the multiple added about 5.6." Rohan nods. "And dividends are on top of that."

"Next time a headline says 'Nifty gave 14%'," Sneha says, "I should ask where it came from."

---

## One Question to Keep

*When a return headline appears, how much came from earnings and dividends, and how much from a change in the multiple?*

**Honest reflection:** The three engines describe where a past return came from. They cannot tell you which engine will drive the next return, or whether the multiple will rise or fall.

**See it on the terminal:** [Trailing Returns](/#returnsGrid)

---

*This guide is for general educational purposes only. It describes past returns and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [Price Index vs Total Return (TRI) and Dividend Yield Traps](/guides/price-index-vs-tri-dividend-yield/) · [What Nifty P/E Actually Measures](/guides/nifty-pe-march-2021-shift/) · [The Denominator Trap](/guides/pe-denominator-trap/)
- **Glossary Terms:** [P/E Ratio](/glossary/#pe-ratio) · [Dividend Yield](/glossary/#dividend-yield) · [Total Return](/glossary/#total-return)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/bogle-return-decomposition.en.svg" alt="Formula showing Total Return as the sum of Dividend Yield, Earnings Growth, and P/E Multiple Change." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>How total equity returns break into three fundamental drivers</figcaption>
</figure>
