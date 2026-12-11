---
title: "Investors, Hedgers, Speculators and Arbitrageurs: Why Futures Track the Cash Market"
slug: "futures-hedgers-speculators-arbitrageurs"
description: "What each kind of market participant wants, how arbitrageurs keep futures prices close to the Nifty, and how the arbitrage fund category is built on that structure."
canonical: "https://markets.fundyourfreedom.in/guides/futures-hedgers-speculators-arbitrageurs/"
track: "Volatility & Risk"
terminal_section: "Volatility and Risk"
terminal_anchor: "/#volRiskSection"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["market-participants", "hedging-basics", "futures-basics", "leverage-and-margin"]
also_covers: ["Spot vs Futures Pricing", "Cost of Carry & Arbitrage Spread", "How Arbitrage Funds Work"]
---

# Investors, Hedgers, Speculators and Arbitrageurs: Why Futures Track the Cash Market

*By the end of this guide, you will know who trades futures and why, why the futures price stays close to the Nifty itself, and how an arbitrage fund uses that link.*

Dev, new to markets, asks his friend Tara: "If futures are bets, why does the futures price never wander far from the Nifty itself?"

Tara smiles. "Because there is a gap, and someone is paid to close it."

---

## Four People, Four Goals

**Four kinds of participants trade around the same market, each wanting something different.**

- **Investors** buy shares in the cash market to own businesses for years.
- **Hedgers** already own something and want to reduce its risk. For example, a holder of a large share portfolio can sell Nifty futures to offset a possible fall, without selling the shares.
- **Speculators** take a view on direction and accept the risk for a possible gain. Futures need only a margin, which is a deposit, but losses can exceed that deposit.
- **Arbitrageurs** do not care about direction. They look for price gaps between the futures and the cash market, and try to capture them.

The fourth group is the reason futures stay close to the Nifty.

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="How Arbitrage Keeps Futures Bound to Spot">
  <title>How Arbitrage Keeps Futures Bound to Spot</title>
  <desc>How cash-and-carry arbitrage locks in a mispricing and pulls futures back to spot by expiry.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="futures-hedgers-speculators-arbitrageurs-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="futures-hedgers-speculators-arbitrageurs-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="futures-hedgers-speculators-arbitrageurs-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="futures-hedgers-speculators-arbitrageurs-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="futures-hedgers-speculators-arbitrageurs-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="futures-hedgers-speculators-arbitrageurs-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#futures-hedgers-speculators-arbitrageurs-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#futures-hedgers-speculators-arbitrageurs-en__blurShadow)"/>
  </g>

  <g id="futures-hedgers-speculators-arbitrageurs-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">How Arbitrage Keeps Futures Bound to Spot</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Price Gap Emerges</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Futures drift to 25,115</text><text x="375" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">while fair value is</text><text x="375" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">25,103 and cash spot sits</text><text x="375" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">at 25,000.</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Opposite Legs</text><text x="765" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Taken</text><text x="765" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Arbitrageur buys spot</text><text x="765" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">shares at 25,000 and</text><text x="765" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">sells the overpriced</text><text x="765" y="645" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">futures at 25,115.</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Convergence at</text><text x="1155" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Expiry</text><text x="1155" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Both legs merge into one</text><text x="1155" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">settlement price; 115</text><text x="1155" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">points of gross basis are</text><text x="1155" y="645" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">locked in.</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Gravity Enforced</text><text x="1545" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Carry costs (~103 pts)</text><text x="1545" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">leave a ~12-pt edge,</text><text x="1545" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">pulling market prices</text><text x="1545" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">back in line.</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How cash-and-carry arbitrage locks in a mispricing and pulls futures back to spot by expiry.</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## The Fair Price Rule

**A futures price is the cash price plus the cost of waiting.** Buying shares ties up your money today. Buying a future lets you pay later, so the future is priced higher by that interest, less the dividends a shareholder collects meanwhile.

**Fair futures price ≈ Nifty + interest cost − expected dividends.** The gap between futures and cash is called the *basis*, and this rule is the *cost of carry*.

Say the Nifty is at 25,000, short-term interest is 6% a year, and expiry is 30 days away (*illustration only*). The interest cost is about 123 points. If expected dividends are about 20 points, the fair futures price is near 25,103.

---

## How Arbitrageurs Close the Gap

**If the futures price drifts above fair value, arbitrageurs buy the shares and sell the futures.** Say the futures trade at 25,115, only 12 points above fair value.

An arbitrageur buys the Nifty basket at 25,000 and sells the futures at 25,115. At expiry, the two prices become equal. If the market has risen, the shares gain and the futures lose, and the reverse if it has fallen. The two legs offset, and the 115-point gap is captured if held to expiry. After about 103 points of net carry cost (interest less dividends), roughly 12 points remain, before trading costs.

Real gaps are small and short-lived. Every arbitrageur doing this pushes the two prices back together. That is the "gravity" Tara meant.

---

## What Moves the Gap

- **Interest rates and dividends.** Higher rates widen the fair gap, and larger dividends shrink it.
- **Time.** The gap shrinks toward zero at expiry, because the futures settle at the index level.
- **Discounts.** Futures can also trade below the Nifty, for example when expected dividends exceed interest costs or selling pressure is heavy.

---

## It Is Never Risk-Free

**Capturing a gap is not a guarantee.** Several things can eat into it:

- **Spread compression.** If the gap narrows before you enter or exit, the profit shrinks.
- **Rollover costs.** To stay in the trade past expiry, you must close the old futures and open new ones. Each roll costs fees, and the new gap may be smaller.
- **Margin.** The futures leg needs margin, and daily gains and losses are settled in cash. You must have money ready, even when the shares offset it on paper.
- **Costs and execution.** Brokerage, taxes and slippage between the two legs reduce the gap.

---

## Where Arbitrage Funds Fit

**An arbitrage fund is a mutual fund category built on this structure.** SEBI defines it as a scheme following an arbitrage strategy, with at least 65% of assets in equity and equity-related instruments. The fund buys shares in the cash market and sells matching futures. Debt is limited to short-term government securities and repos, within SEBI's rules.

Its result depends mostly on the size of the gaps the fund can capture over time, not on whether the market rises or falls. Returns are not guaranteed, expenses apply, and all the risks above remain. This guide describes only the mechanics.

---

## Back to Tara and Dev

Dev nods. "So when futures trade above the Nifty, the market isn't predicting a rise?" Tara shakes her head. "Mostly it's financing. The extra is interest, less dividends. It is not a forecast."

"And arbitrageurs close any leftover gap?" "They try. But it is never risk-free: gaps shrink, rolling costs money, and margin must be paid."

---

## One Question to Keep

*When a futures price differs from the Nifty, how much is financing, and how much is something else?*

**Honest reflection:** The cost-of-carry rule explains why futures and the cash market stay close. It cannot tell you whether any particular gap will be worth capturing, or whether any strategy will work.


**See it on the terminal:** [Volatility and Risk](/#volRiskSection)
---

*This guide is for general educational purposes only and does not constitute personalised financial, investment, or tax advice. Futures and other derivatives involve risk of loss, and this guide does not encourage trading. Mutual Fund investments are subject to market risks, read all scheme related documents carefully.*

### Continue Exploring

- **Related Guides:** [Implied vs Realised Volatility: What India VIX Actually Measures](/guides/implied-vs-realised-volatility-india-vix/) · [Direction vs Width: Why "Elevated Swings" Doesn't Mean a Falling Market](/guides/direction-vs-width-market-temperament/)
- **Glossary Terms:** [Futures](/glossary/#futures) · [Cost of Carry](/glossary/#cost-of-carry) · [Basis](/glossary/#basis) · [Arbitrage](/glossary/#arbitrage) · [Margin](/glossary/#margin)
