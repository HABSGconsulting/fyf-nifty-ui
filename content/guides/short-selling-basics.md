---
title: "Short Selling and Going Short"
slug: "short-selling-basics"
description: "How selling before buying works, the mechanics of borrowing shares or using derivatives, and why short selling carries asymmetric risk."
lang: "en"
track: "Derivatives Basics"
domain: "concepts"
level: "foundation"
last_reviewed: "2026-12-10"
also_covers: ["Profiting From a Falling Price", "Going Short in Equities & Futures", "Short Squeeze Risk"]
---

# Short Selling and Going Short

*By the end of this guide, you will know how a trader profits when a price drops, how short positions work in practice, and why the downside behaves differently from regular investing.*

Over evening tea at a tech park cafeteria, Dev taps his phone screen. "Shares of this company fell 10% today," he sighs, "so everyone lost money."
Meera stirs her cup. "Not everyone. Some people made a profit because it fell."
Dev looks up. "How can you sell something you never bought?"

Most investing means buying low and selling high. Going short reverses that sequence, selling first and buying later to capture a decline.

## Selling First, Buying Later

**Short selling is an agreement to deliver a security now and buy it back later at a different price.** In everyday life, people buy an asset, wait for its value to climb, and sell it to pocket the difference. Short selling flips the timeline: you sell first at today's price and aim to repurchase the asset later at a lower price.

The arithmetic is identical, just reversed (*illustration only*):
- If you sell a share at ₹1,000 and buy it back later at ₹800, you keep the difference of ₹200.
- If the share rises instead to ₹1,200, buying it back costs ₹1,200, resulting in a loss of ₹200.

In the cash market, you cannot simply invent shares to sell. An investor borrows the shares from a lender through a formal lending mechanism, sells those borrowed shares in the open market, and later buys them back on the exchange to return them to the lender. The lender receives a fee for loaning the stock.

---

## Three Ways to Go Short

**Traders express a negative view through three main channels, each with distinct timeframes and obligations.**

- **Intraday cash shorting.** In regular stock trading, exchanges permit selling shares you do not own during the morning, provided the position is bought back before the market closes that afternoon. If a trader fails to buy the shares back by closing time, the broker or exchange forcibly settles the trade through an auction.
- **Securities lending and borrowing (SLB).** For holding a short position across days or weeks in the cash market, an investor borrows shares through an official exchange-cleared lending platform, pays borrowing interest, and returns the shares when closing the position.
- **Derivatives contracts.** Rather than physically borrowing shares, many market participants sell futures contracts or buy put options. Selling a futures contract locks in an obligation to deliver the index or stock at the agreed price, gaining when the market falls.

---

## The Asymmetry of Risk

**A traditional long investment has limited losses and unlimited upside, but a short position has the exact opposite risk profile.**

When you buy a share for ₹1,000, the worst outcome is that the company goes bankrupt and the stock price drops to ₹0. Your maximum possible loss is ₹1,000, or 100% of your capital. Meanwhile, the price could theoretically rise to ₹2,000, ₹5,000, or higher.

When you short a share at ₹1,000, the best outcome is that the company drops to ₹0. Your maximum possible profit is capped at ₹1,000. But if the stock surges to ₹2,500, repurchasing it creates a loss of ₹1,500—greater than the initial value of the asset. Because a stock price has no upper ceiling, a short position faces open-ended potential losses.

| Position | Maximum Profit | Maximum Loss |
| --- | --- | --- |
| Long (Buy at ₹1,000) | Unlimited | ₹1,000 (100%) |
| Short (Sell at ₹1,000) | ₹1,000 | Theoretically unlimited |

*Table values are for illustration only.*

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/short-selling-basics.en.svg" alt="Comparison of risk and return limits between long positions and short positions." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Comparing payoff asymmetry between buying and short selling shares</figcaption>
</figure>

- **Short squeeze danger.** If a heavily shorted stock begins to rise, short sellers rush to buy shares to cut their losses. That wave of panic buying drives the price even higher, trapping remaining short sellers in a cascading price spike.
- **Borrowing costs and recalls.** Borrowing shares is not free; lenders charge interest that accrues daily, eroding potential gains. Furthermore, the lender can demand their shares back at inconvenient times.
- **Dividend liability.** A short seller does not own the stock; they borrowed it. If the company pays a dividend while the position is open, the short seller must pay the dividend value back to the original lender.
- **Margin calls and forced exits.** Brokers require collateral to maintain open short positions. If the market moves upward against the position, the broker demands additional cash immediately, liquidating the position if funds are not provided.

Meera hands Dev a fresh napkin. "Think of it like borrowing a friend's textbook to sell at the bookstore today, hoping you can buy another copy cheaper next week."
Dev nods slowly. "And if the book gets rare and expensive next week, returning it costs more than I made."
"Exactly," Meera smiles. "You owe the asset, not the rupees."

If this position moves against me, what is the maximum amount I could lose?

Short selling allows markets to reflect negative news and price discovery, but borrowing costs, dividend obligations, and uncapped upside risk make it fundamentally more fragile than holding assets.
