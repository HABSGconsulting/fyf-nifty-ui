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

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" style="width:100%;height:auto;display:block;border-radius:14px;">
<rect x="16" y="16" width="928" height="508" rx="18" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="1.5"/>
  <text x="480.0" y="58.0" fill="#1E293B" font-size="24" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="title"><tspan x="480.0" dy="0.0">Return on Invested Capital: 10% Asset Move</tspan></text>
  
<line x1="52.0" y1="432.0" x2="908.0" y2="432.0" stroke="#D6CBB8" stroke-width="1.5"/>
  <rect x="211.0" y="138.0" width="110.0" height="294.0" rx="10" fill="#0F766E"/>
  <text x="266.0" y="126.0" fill="#0F766E" font-size="18" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="266.0" dy="0.0">60</tspan></text>
  <text x="266.0" y="454.0" fill="#1E293B" font-size="14" font-weight="700" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="266.0" dy="0.0">Option 1</tspan></text>
  <rect x="639.0" y="236.0" width="110.0" height="196.0" rx="10" fill="#C2410C"/>
  <text x="694.0" y="224.0" fill="#C2410C" font-size="18" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="694.0" dy="0.0">40</tspan></text>
  <text x="694.0" y="454.0" fill="#1E293B" font-size="14" font-weight="700" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="694.0" dy="0.0">Option 2</tspan></text>
</svg>

*How a 10% move in the underlying asset impacts cash buyers versus 5× leveraged margin buyers.*

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/leverage-and-margin.en.svg" alt="Comparison table illustrating returns and losses on 100000 cash versus 20000 margin with 5x leverage under a 10 percent move." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Impact of a 10% move on cash capital versus 5x margin</figcaption>
</figure>
