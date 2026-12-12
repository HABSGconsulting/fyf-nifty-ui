---
title: "Implied vs Realised Volatility: What India VIX Actually Measures"
slug: "implied-vs-realised-volatility-india-vix"
description: "What India VIX prices, how to turn it into plain daily and monthly numbers, and how implied volatility differs from the volatility that actually happens."
canonical: "https://markets.fundyourfreedom.in/guides/implied-vs-realised-volatility-india-vix/"
track: "Volatility & Risk"
terminal_section: "Volatility and risk"
terminal_anchor: "/#volRiskSection"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["annualising-returns-and-volatility", "bell-curve-normal-distribution", "options-basics", "risk-volatility-and-loss"]
also_covers: ["India VIX Explained", "Fear Gauge vs Historical Volatility", "30-Day Expected Market Swing"]
---

# Implied vs Realised Volatility: What India VIX Actually Measures

*By the end of this guide, you will know what India VIX is pricing, how to turn it into plain numbers, and how it differs from the volatility that actually happens.*

At dinner, Kabir's father looks up from the news. "VIX is up, fear is back." Kabir glances at his phone. India VIX shows 16 (*illustrative number*). "Is that high?" he asks. "And what is it measuring?"

---

## A Price for Protection

**India VIX is the price the options market charges for protection against big moves in the Nifty over roughly the next month.** It is quoted as a yearly percentage. It does not predict where the market is going. It prices how bumpy the options market expects the ride to be.

An [option](/glossary/#options) gives the buyer the right, not the obligation, to buy or sell at a set price if they choose. Think of it as insurance. When the road looks riskier, insurers charge a higher premium. When the road looks calmer, the premium falls. VIX is the premium, and [implied volatility](/glossary/#implied-volatility) is the expected bumpiness hidden inside it.

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Implied vs Realised Volatility">
  <title>Implied vs Realised Volatility</title>
  <desc>How forward-looking implied volatility (VIX) contrasts with backward-looking realised volatility.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="implied-vs-realised-volatility-india-vix-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="implied-vs-realised-volatility-india-vix-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="implied-vs-realised-volatility-india-vix-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="implied-vs-realised-volatility-india-vix-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="implied-vs-realised-volatility-india-vix-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="implied-vs-realised-volatility-india-vix-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#implied-vs-realised-volatility-india-vix-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#implied-vs-realised-volatility-india-vix-en__blurShadow)"/>
  </g>

  <g id="implied-vs-realised-volatility-india-vix-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Implied vs Realised Volatility</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.45s;"><rect x="210" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><rect x="210" y="290" width="710" height="82" rx="24" fill="#0F766E" fill-opacity="0.14"/><text x="565" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#0F766E"></text></g>
    <g class="svga-btn" style="animation-delay:0.80s;"><rect x="1000" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><rect x="1000" y="290" width="710" height="82" rx="24" fill="#C2410C" fill-opacity="0.14"/><text x="1355" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#C2410C"></text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How forward-looking implied volatility (VIX) contrasts with backward-looking realised volatility.</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## Turning VIX Into Plain Numbers

**Two rules of thumb make VIX readable.** VIX is a yearly figure, so divide it down:

- **Monthly:** VIX ÷ 3.5. At 16, that is about 4.6%.
- **Daily:** VIX ÷ 16. At 16, that is about 1%.

So VIX at 16 implies that about two months in three, the Nifty would end within roughly 4.6% of where it started, and about one in three would be bigger. Daily moves of about 1% are the typical size.

*For the curious: volatility grows with the square root of time. The square root of 12 months is about 3.5, and the square root of 252 trading days is about 16.*

---

## What Actually Happened

**Realised volatility is the same measurement, taken on the past.** It looks at how much the Nifty really moved. Say the last month's daily moves averaged 0.9% in size. Multiply by 16 and you get about 14% a year.

| | Implied (VIX) | Realised |
| --- | --- | --- |
| Looks | Forward | Backward |
| Example | 16 | 14 |
| Source | Option prices | Actual price moves |

**This table is not a premium test.** It sets today's forward-looking VIX against last month's backward-looking movement. A fair test compares the VIX on one date with the volatility that followed over the next month. Windows also differ across the site: this guide uses about a month, the daily standard deviation guide uses 20 sessions, and the terminal's cone uses its own windows.

---

## The Premium Idea

**Insurance usually costs more than the average claim, and VIX often behaves the same way.** Sellers of options want to be paid for surprises, so implied volatility has often sat above what followed. That is a common tendency, not a fact about every period. In a real shock, realised volatility can overtake it. Treat it as a pattern to test, not a rule to rely on.

---

## What VIX Cannot Tell You

- **Direction.** VIX says how wide, not which way. See [Direction vs Width](/guides/direction-vs-width-market-temperament/).
- **Fat tails.** The "two in three" figure assumes a tidy bell curve. Real markets have more extreme days than that, so the bands understate [fat tails](/glossary/#fat-tails).
- **Event windows.** Before a known event such as the Budget, protection costs more because the uncertainty is concentrated. VIX can rise ahead of the event and drop after it, even if little changes in the market itself.

---

## Back to Dinner

Kabir turns to his father. "VIX measures the price of protection for the next month. At 16, it implies about 4.6% either way. 'Fear' is the anchor's label for it."

His father smiles. "So it's a premium, not a prediction."

---

## One Question to Keep

*When someone says VIX is up, what price changed, and how far ahead does it look?*

**Honest reflection:** VIX describes what the options market is charging today. It cannot tell you what will happen, or whether the price will turn out to be fair.

**See it on the terminal:** [Volatility and Risk](/#volRiskSection)

---

*This guide is for general educational purposes only and does not constitute personalised financial, investment, or tax advice. Options and other derivatives involve risk of loss, and this guide does not encourage trading.*

### Continue Exploring

- **Related Guides:** [Routine Noise vs Real Moves: Reading Daily Standard Deviation](/guides/daily-standard-deviation-sigma/) · [Futures and the Cost of Carry](/guides/futures-hedgers-speculators-arbitrageurs/)
- **Glossary Terms:** [Options](/glossary/#options) · [Implied Volatility](/glossary/#implied-volatility) · [Realised Volatility](/glossary/#realised-volatility) · [India VIX](/glossary/#india-vix) · [Fat Tails](/glossary/#fat-tails)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/implied-vs-realised-volatility-india-vix.en.svg" alt="Comparison between implied volatility looking forward 30 days and realised volatility measuring past swings." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>How expected market swing differs from actual historical movement</figcaption>
</figure>
