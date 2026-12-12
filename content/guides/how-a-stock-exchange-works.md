---
title: "How a Stock Exchange Works: From Order to Settlement"
slug: "how-a-stock-exchange-works"
description: "How a trade travels from your phone to an exchange order book, through clearing and netting, to final settlement in your demat account."
lang: "en"
track: "Market Structure and Valuation"
domain: "concepts"
level: "foundation"
last_reviewed: "2026-12-10"
also_covers: ["Order Matching & Clearing", "T+1 Trade Settlement in India", "Role of NSE, BSE and Clearing Corporations"]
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

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/how-a-stock-exchange-works.en.svg" alt="Four stages of an equity trade: Order matching in the book, novation by clearing house, multilateral netting, and demat settlement." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>How an equity trade moves through the Indian exchange plumbing</figcaption>
</figure>

- **Execution vs Settlement.** An order match locks the transaction price immediately, but legal ownership of the asset transfers only when the depository finalises settlement on the next business day.
- **Brokers vs Exchanges.** Your broker is merely an access gateway and clearing member; the broker does not match trades or create prices internally.
- **Market Order Slips.** Placing a market order does not guarantee the last seen screen price, because the order book fills against whatever orders exist when your request hits the matching engine.
- **Holidays Delay the Cycle.** The T+1 settlement clock counts only official clearing business days, so weekend days and exchange holidays pause the physical transfer of shares.

Meera tosses her paper cup into the bin. "Your broker locked the price today at 10:15 AM, but the clearing corporation nets everything tonight, and the depository credits your demat tomorrow."

Arjun nods, looking at his confirmation screen. "So execution is the contract, and settlement is the delivery."

When I see a trade executed on screen, do I know which entity guarantees delivery and when legal ownership actually transfers?

Knowing the mechanics of order matching and settlement explains how trades clear safely, but it cannot protect you from market price moves between execution and long-term ownership.
