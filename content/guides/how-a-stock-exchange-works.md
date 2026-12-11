---
title: "How a Stock Exchange Works: From Order to Settlement"
slug: "how-a-stock-exchange-works"
description: "How a trade travels from your phone to an exchange order book, through clearing and netting, to final settlement in your demat account."
lang: "en"
---

# How a Stock Exchange Works: From Order to Settlement

*By the end of this guide, you will know what happens when you press buy or sell, who ensures the other side delivers, and how a trade moves from order match to settled shares.*

At an office chai break, Arjun checks his phone. "I tapped buy at 10:15 AM, and my app said executed instantly. So the shares are mine now, right?"

Meera takes a sip. "The price was locked instantly. But the shares aren't in your demat account yet."

A screen confirmation feels like a completed purchase, yet the journey across the financial plumbing has barely begun.

## Step 1: The Order Meets the Book

**A stock exchange is an electronic auction that matches buyers and sellers using an order book.** When you tap buy on your trading app, your broker forwards your order to an exchange like the NSE or BSE.

Inside the exchange engine, orders sit in a live queue. The engine pairs buyers willing to pay a certain price with sellers willing to accept it, prioritising the best price first, and then whoever arrived earlier (*price-time priority*).

When a match happens, the trade is executed. The price is fixed, and both parties are legally committed. But no money or shares have changed hands yet. Execution is simply the agreement.

---

## Step 2: The Clearing Corporation Steps In

**To ensure nobody defaults, a clearing corporation steps between the buyer and the seller through a process called novation.** In India, entities such as NSE Clearing or Indian Clearing Corporation act as the central counterparty.

Once an order matches, the direct legal link between buyer and seller vanishes:
- The clearing corporation becomes the buyer to every seller.
- The clearing corporation becomes the seller to every buyer.

Even if the original seller fails to deliver their shares, the clearing corporation guarantees delivery to the buyer by buying them in an auction. You never have to worry about whether a stranger on the other end honours their word.

---

## Step 3: Multilateral Netting

**Clearing corporations do not transfer shares and cash for every single trade one by one; they net them out.** Thousands of brokers buy and sell the same shares throughout the trading session.

Consider an illustrative example of netting for a single broker during one session (*illustration only*):

| Client Activity | Shares of Company X | Cash Flow |
| --- | --- | --- |
| Client A buys 100 shares at ₹500 | +100 shares | −₹50,000 |
| Client B sells 40 shares at ₹500 | −40 shares | +₹20,000 |
| **Net Broker Position** | **+60 shares** | **−₹30,000** |

Instead of shifting 140 separate shares and ₹70,000 back and forth, the clearing corporation only requires the broker to deliver ₹30,000 in cash and receive 60 shares. This shrinks systemic risk and frees up market liquidity.

---

## Step 4: Settlement in Demat

**Settlement is the actual handover of money to the seller and electronic shares to the buyer's demat account.** In India, equity trades settle on a **T+1 cycle**, where T is the trading day. A trade agreed on Monday completes on Tuesday.

Two central depositories—NSDL and CDSL—hold Indian shares in electronic form, much like banks hold money in digital ledgers. Your depository participant (your broker or bank) holds an account on your behalf. On settlement day, the clearing corporation moves the net funds to the seller's broker and instructs the depository to credit the electronic shares into the buyer's demat account.

- **Execution vs Settlement.** An order match locks the transaction price immediately, but legal ownership of the asset transfers only when the depository finalises settlement on the next business day.
- **Brokers vs Exchanges.** Your broker is merely an access gateway and clearing member; the broker does not match trades or create prices internally.
- **Market Order Slips.** Placing a market order does not guarantee the last seen screen price, because the order book fills against whatever orders exist when your request hits the matching engine.
- **Holidays Delay the Cycle.** The T+1 settlement clock counts only official clearing business days, so weekend days and exchange holidays pause the physical transfer of shares.

Meera tosses her paper cup into the bin. "Your broker locked the price today at 10:15 AM, but the clearing corporation nets everything tonight, and the depository credits your demat tomorrow."

Arjun nods, looking at his confirmation screen. "So execution is the contract, and settlement is the delivery."

When I see a trade executed on screen, do I know which entity guarantees delivery and when legal ownership actually transfers?

Knowing the mechanics of order matching and settlement explains how trades clear safely, but it cannot protect you from market price moves between execution and long-term ownership.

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
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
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
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Lifecycle of a Stock Trade in India</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Order Matching</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">Broker routes buy/sell</text><text x="375" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">orders to NSE/BSE</text><text x="375" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">matching engine to</text><text x="375" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">execute on price-time</text><text x="375" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">priority.</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Novation</text><text x="765" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">Clearing corporation</text><text x="765" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">steps in as central</text><text x="765" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">counterparty,</text><text x="765" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">guaranteeing the trade</text><text x="765" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">for both sides.</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Netting</text><text x="1155" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">All buy and sell</text><text x="1155" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">obligations across</text><text x="1155" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">members are netted down</text><text x="1155" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">to a single cash and</text><text x="1155" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">share balance.</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">T+1 Settlement</text><text x="1545" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">Cash transfers through</text><text x="1545" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">clearing banks and</text><text x="1545" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">electronic shares credit</text><text x="1545" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">to your demat via NSDL or</text><text x="1545" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">CDSL.</text></g>
  </g>
</svg>

*The four main stages a stock trade moves through from submission to final ownership.*
