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

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" style="width:100%;height:auto;display:block;border-radius:14px;">
<rect x="16" y="16" width="928" height="508" rx="18" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="1.5"/>
  <text x="480.0" y="58.0" fill="#1E293B" font-size="24" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="title"><tspan x="480.0" dy="0.0">Lifecycle of a Stock Trade in India</tspan></text>
  
<rect x="52.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#0F766E" stroke-width="2"/>
  <circle cx="148.5" cy="182.0" r="18" fill="#0F766E"/>
  <text x="148.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="148.5" dy="0.0">1</tspan></text>
  <text x="148.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="148.5" dy="0.0">Step 1</tspan></text>
  <text x="148.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="148.5" dy="0.0">Broker routes buy/sell</tspan><tspan x="148.5" dy="17.6">orders to NSE/BSE</tspan><tspan x="148.5" dy="17.6">matching engine to</tspan><tspan x="148.5" dy="17.6">execute on price-time pr…</tspan></text>
  <line x1="249.0" y1="299.0" x2="259.0" y2="299.0" stroke="#64748B" stroke-width="2.2" stroke-linecap="round"/><path d="M 259.0,293.0 L 269.0,299.0 L 259.0,305.0 Z" fill="#64748B"/>
  <rect x="273.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#C2410C" stroke-width="2"/>
  <circle cx="369.5" cy="182.0" r="18" fill="#C2410C"/>
  <text x="369.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="369.5" dy="0.0">2</tspan></text>
  <text x="369.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="369.5" dy="0.0">Step 2</tspan></text>
  <text x="369.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="369.5" dy="0.0">Clearing corporation</tspan><tspan x="369.5" dy="17.6">steps in as central</tspan><tspan x="369.5" dy="17.6">counterparty,</tspan><tspan x="369.5" dy="17.6">guaranteeing the trade</tspan><tspan x="369.5" dy="17.6">for bo…</tspan></text>
  <line x1="470.0" y1="299.0" x2="480.0" y2="299.0" stroke="#64748B" stroke-width="2.2" stroke-linecap="round"/><path d="M 480.0,293.0 L 490.0,299.0 L 480.0,305.0 Z" fill="#64748B"/>
  <rect x="494.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#3730A3" stroke-width="2"/>
  <circle cx="590.5" cy="182.0" r="18" fill="#3730A3"/>
  <text x="590.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="590.5" dy="0.0">3</tspan></text>
  <text x="590.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="590.5" dy="0.0">Step 3</tspan></text>
  <text x="590.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="590.5" dy="0.0">All buy and sell obligations</tspan><tspan x="590.5" dy="17.6">across members are netted</tspan><tspan x="590.5" dy="17.6">down to a single cash and</tspan><tspan x="590.5" dy="17.6">sha…</tspan></text>
  <line x1="691.0" y1="299.0" x2="701.0" y2="299.0" stroke="#64748B" stroke-width="2.2" stroke-linecap="round"/><path d="M 701.0,293.0 L 711.0,299.0 L 701.0,305.0 Z" fill="#64748B"/>
  <rect x="715.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#DC2626" stroke-width="2"/>
  <circle cx="811.5" cy="182.0" r="18" fill="#DC2626"/>
  <text x="811.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="811.5" dy="0.0">4</tspan></text>
  <text x="811.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="811.5" dy="0.0">Step 4</tspan></text>
  <text x="811.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="811.5" dy="0.0">Cash transfers through</tspan><tspan x="811.5" dy="17.6">clearing banks and</tspan><tspan x="811.5" dy="17.6">electronic shares credit</tspan><tspan x="811.5" dy="17.6">to your demat via…</tspan></text>
</svg>

*The four main stages a stock trade moves through from submission to final ownership.*
