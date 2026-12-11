---
title: "Leverage and Margin: Why Small Deposits Create Big Exposure"
slug: "leverage-and-margin"
description: "How a small cash deposit lets you control a much larger asset, why leverage multiplies both gains and losses, and how a margin call works."
lang: "en"
---

# Leverage and Margin: Why Small Deposits Create Big Exposure

*By the end of this guide, you will know how a margin deposit creates outsized exposure, why leverage works equally in both directions, and what triggers a margin call.*

Over evening chai at their office cafeteria, Dev taps his phone screen. "I can trade ₹5 lakh worth of shares with just ₹1 lakh upfront," he tells Meera. "My broker calls it 5× leverage."

Meera sips her tea. "If you put down one rupee to move five, what happens when those five rupees drop?"

A small deposit gets you the full move of a big position. But because gains and losses attach to the entire asset, leverage multiplies your percentage risk just as fast as your profit.

## The Token and the Exposure

**Margin is a good-faith deposit that lets you control a much larger total position.** When you buy an asset the traditional way with cash, you pay 100% of its value. If you buy shares worth ₹1,00,000, you pay ₹1,00,000 (*illustration only*).

Under margin trading, an exchange or broker asks for only a fraction of that total value as collateral. The total value of the asset you command is your **exposure**, while the cash you deposit is your **margin**.

The ratio between your exposure and your deposit is your **leverage**. If you place a margin deposit of ₹20,000 to control an exposure of ₹1,00,000, your leverage is 5× (calculated as 1,00,000 ÷ 20,000). You put down one rupee for every five rupees of exposure.

---

## The Two-Way Multiplier

**Leverage does not alter how the underlying asset behaves; it magnifies what happens to your deposit.** Every rupee of gain or loss on the full position belongs entirely to you, not to the broker who provided the leverage.

Consider what happens if the asset moves by 10% in either direction (*illustration only*):

| Scenario | Asset Move (10%) | Cash Buyer (₹1,00,000 capital) | Leveraged Buyer (₹20,000 margin, 5×) |
| --- | --- | --- | --- |
| Gain (+10%) | +₹10,000 | +₹10,000 on ₹1,00,000 (+10%) | +₹10,000 on ₹20,000 (**+50%**) |
| Loss (−10%) | −₹10,000 | −₹10,000 on ₹1,00,000 (−10%) | −₹10,000 on ₹20,000 (**−50%**) |

A 10% fall in the asset costs the cash buyer one-tenth of their capital. But for the leveraged trader holding a 5× position, that identical 10% drop erases 50% of their actual cash deposit.

If the asset drops by 20%, the cash position loses ₹20,000 and still holds ₹80,000. The leveraged trader loses ₹20,000—completely wiping out their entire ₹20,000 deposit (calculated as 20% × 5 = 100%).

---

## The Mechanics of a Margin Call

**A margin call occurs when losses eat into your required buffer, forcing you to add more cash immediately or face forced liquidation.** Brokers and exchanges do not absorb your trading losses. They set a minimum maintenance margin threshold to protect the system from default.

Imagine you post an initial margin of ₹20,000 on a ₹1,00,000 position, with a minimum required maintenance margin of ₹15,000 (*illustration only*):

- The asset price falls by 8%, producing an unrealised loss of ₹8,000.
- Your remaining equity drops from ₹20,000 to ₹12,000 (calculated as 20,000 − 8,000).
- Because ₹12,000 is below the ₹15,000 maintenance threshold, the broker issues a **margin call** for ₹8,000 to restore your account.

If you do not wire the funds quickly, the broker does not wait. They automatically sell your position at the prevailing market price to prevent the loss from exceeding your initial deposit. You realise the loss instantly, with zero opportunity to wait for a rebound.

*For the curious: in exchange-traded derivatives, accounts are settled every single day through a process known as mark-to-market. Profits are credited and losses are deducted from your cash balance at the close of each trading session.*

- **Asymmetric recovery math.** If a 5× leveraged position loses 50% of its margin, your cash drops from ₹20,000 to ₹10,000. To get back to ₹20,000, your remaining capital must now double (+100%), requiring a massive move in the underlying asset.
- **Gap risk and slippage.** In sharp market drops, prices can leap past your liquidation point before an automatic stop-loss or broker sale executes. You can end up owing more than your initial deposit.
- **Borrowing costs.** Margin is borrowed exposure. Financing charges, interest rates, and rollover fees silently chip away at your capital every day you keep a leveraged position open.
- **Volatile chop vs trend.** A position that would have broken even over six months can be forcibly closed during an intraday dip because of a brief margin breach.

Dev stares at the figures on his notepad. "So at 5× leverage, a 10% drop isn't a small bruise. It cuts half my capital away."

Meera nods. "And if it drops 20%, you don't get to wait for tomorrow's recovery. The broker sells you out today."

Dev closes his trading app. "The deposit is small, but the risk is full-sized."

If this asset drops 10% or 15% before going where I expect, do I have enough cash cushion to survive the margin call?

Leverage magnifies percentage outcomes symmetrically, meaning it cannot improve your analytical accuracy and drastically reduces your room to be temporarily wrong.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;">
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="fyf_visual__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="fyf_visual__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="fyf_visual__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="fyf_visual__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="fyf_visual__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="fyf_visual__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#fyf_visual__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#fyf_visual__blurShadow)"/>
  </g>

  <g id="fyf_visual__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Return on Invested Capital: 10% Asset Move</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="540" y="370" width="220" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="650" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">10</text><text x="650" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Asset Rises 10%</text></g><g><rect x="1160" y="762" width="220" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="1270" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">-10</text><text x="1270" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Asset Falls 10%</text></g>
  </g>
</svg>

*How a 10% move in the underlying asset impacts cash buyers versus 5× leveraged margin buyers.*
