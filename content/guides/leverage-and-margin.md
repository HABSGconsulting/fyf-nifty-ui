---
title: "Leverage and Margin: Why Small Deposits Create Big Exposure"
slug: "leverage-and-margin"
description: "How a small cash deposit lets you control a much larger asset, why leverage multiplies both gains and losses, and how a margin call works."
canonical: "https://markets.fundyourfreedom.in/guides/leverage-and-margin/"
domain: "concepts"
track: "Derivatives Basics"
level: "foundation"
prerequisites: []
also_covers: ["Margin Trading & Exposure", "How Leverage Magnifies Losses", "Margin Calls Explained"]
terminal_section: "Guides Hub"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# Leverage and Margin: Why Small Deposits Create Big Exposure

*By the end of this guide, you will know how a margin deposit creates outsized exposure, why leverage works equally in both directions, and what triggers a margin call.*

Over evening chai at their office cafeteria, Dev taps his phone screen. "I can trade ₹5 lakh worth of shares with just ₹1 lakh upfront," he tells Meera. "My broker calls it 5× leverage."

Meera sips her tea. "If you put down one rupee to move five, what happens when those five rupees drop?"

A small deposit gets you the full move of a big position. But because gains and losses attach to the entire asset, leverage multiplies your percentage risk just as fast as your profit.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Return on Invested Capital: 10% Asset Move">
  <title>Return on Invested Capital: 10% Asset Move</title>
  <desc>How a 10% move in the underlying asset impacts cash buyers versus 5× leveraged margin buyers.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="leverage-and-margin-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="leverage-and-margin-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="leverage-and-margin-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="leverage-and-margin-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="leverage-and-margin-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="leverage-and-margin-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#leverage-and-margin-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#leverage-and-margin-en__blurShadow)"/>
  </g>

  <g id="leverage-and-margin-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Return on Invested Capital: 10% Asset Move</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="540" y="370" width="220" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="650" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">10</text><text x="650" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Asset Rises 10%</text></g><g><rect x="1160" y="762" width="220" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="1270" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">-10</text><text x="1270" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Asset Falls 10%</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How a 10% move in the underlying asset impacts cash buyers versus 5× leveraged margin buyers.</figcaption>
</figure>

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

---

## Where Leverage Breaks Down

- **Asymmetric recovery math.** If a 5× leveraged position loses 50% of its margin, your cash drops from ₹20,000 to ₹10,000. To get back to ₹20,000, your remaining capital must now double (+100%), requiring a massive move in the underlying asset.
- **Gap risk and slippage.** In sharp market drops, prices can leap past your liquidation point before an automatic stop-loss or broker sale executes. You can end up owing more than your initial deposit.
- **Borrowing costs.** Margin is borrowed exposure. Financing charges, interest rates, and rollover fees silently chip away at your capital every day you keep a leveraged position open.
- **Volatile chop vs trend.** A position that would have broken even over six months can be forcibly closed during an intraday dip because of a brief margin breach.

---

## Back to the Cafeteria

Dev stares at the figures on his notepad. "So at 5× leverage, a 10% drop isn't a small bruise. It cuts half my capital away."

Meera nods. "And if it drops 20%, you don't get to wait for tomorrow's recovery. The broker sells you out today."

Dev closes his trading app. "The deposit is small, but the risk is full-sized."

---

## One Question to Keep

*If this asset drops 10% or 15% before going where I expect, do I have enough cash cushion to survive the margin call?*

**Honest reflection:** Leverage magnifies percentage outcomes symmetrically, meaning it cannot improve your analytical accuracy and drastically reduces your room to be temporarily wrong.

---

## Check Yourself

**1. If an investor deposits ₹25,000 to hold an equity derivative position worth ₹1,00,000, what is the effective leverage ratio?**

- **A.** 2.5×
- **B.** 4×
- **C.** 5×
- **D.** 0.25×

<details><summary>Show answer</summary>

**B. 4×** — Leverage equals total exposure divided by margin deposited. ₹1,00,000 ÷ ₹25,000 = 4×.

</details>

**2. What happens when an asset underlying a 4× leveraged position drops by 25% in price?**

- **A.** The trader loses 25% of their deposited margin
- **B.** The trader loses 50% of their deposited margin
- **C.** The trader's deposited margin is completely erased (100% loss)
- **D.** The broker absorbs the loss because margin acts as an insurance policy

<details><summary>Show answer</summary>

**C. The trader's deposited margin is completely erased (100% loss)** — At 4× leverage, percentage gains and losses are multiplied by four. A 25% decline in the underlying asset translates to a 100% loss (25% × 4) of the deposited margin.

</details>

**3. Why does a broker issue a margin call?**

- **A.** Because the asset gained too much value and exceeds regulatory position limits
- **B.** Because trading losses caused account equity to fall below the required maintenance margin
- **C.** To remind the trader that annual brokerage account maintenance fees are due
- **D.** To force the trader to take profit before an options contract expires

<details><summary>Show answer</summary>

**B. Because trading losses caused account equity to fall below the required maintenance margin** — A margin call is triggered when paper losses reduce the trader's equity below the mandatory maintenance margin, requiring an immediate deposit to prevent forced liquidation.

</details>

**4. Which risk is unique to leveraged positions compared to holding full-cash unleveraged assets?**

- **A.** The price of the underlying asset can fluctuate during market hours
- **B.** The investor can lose purchasing power over decades due to inflation
- **C.** A temporary price dip can trigger forced liquidation, locking in losses before any recovery
- **D.** Dividends paid by the underlying company are always cancelled

<details><summary>Show answer</summary>

**C. A temporary price dip can trigger forced liquidation, locking in losses before any recovery** — Unleveraged cash investors can wait out temporary downturns as long as they choose, whereas leveraged positions can be forcibly closed by the broker if margin thresholds are breached.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [Investors, Hedgers, Speculators, and Arbitrageurs: Why Futures Stay Close to Spot](/guides/futures-hedgers-speculators-arbitrageurs/)
- **Glossary Terms:** [Margin](/glossary/#margin) · [Leverage](/glossary/#leverage) · [Exposure](/glossary/#exposure) · [Maintenance Margin](/glossary/#maintenance-margin) · [Margin Call](/glossary/#margin-call) · [Mark-to-Market](/glossary/#mark-to-market)
