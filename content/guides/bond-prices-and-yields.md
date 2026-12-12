---
title: "Bond Prices and Yields: Why They Move in Opposite Directions"
slug: "bond-prices-and-yields"
description: "Why an existing bond loses value when new bonds pay more, how mark-to-market repricing works, and how to read the bond seesaw."
lang: "en"
---

# Bond Prices and Yields: Why They Move in Opposite Directions

*By the end of this guide, you will understand why bond prices fall when interest rates rise, how duration amplifies the move, and what published bond yields actually measure.*

Vikram looks up from his tablet over morning tea. "Interest rates went up across the country, but my bond fund value dropped. Shouldn't higher rates mean higher returns?"

Priya sets down her cup. "If newly issued bonds pay more, why would anyone buy your older one at full price?"

When freshly minted paper offers better interest, yesterday's paper must drop in price so its effective yield catches up with the market.

## The Secondhand Shop for Loans

**A bond is simply a tradable loan that pays a fixed cash rupee amount every year until maturity.** That fixed rupee payment is the coupon. When a government or company borrows ₹100 with an 8% coupon, it promises to pay exactly ₹8 each year, plus the ₹100 face value when the loan ends.

Now imagine market interest rates climb. New borrowers must offer 10% to attract money. Anyone with ₹100 in hand can buy a brand new bond and collect ₹10 every year.

Suppose you hold the older bond paying ₹8 and want to sell it today. No buyer will give you ₹100 for an ₹8 payout when fresh ₹10 payouts cost ₹100. To sell your bond, you must discount its price until your ₹8 payment gives the buyer the same 10% return.

---

## The Seesaw Arithmetic

**Bond price and bond yield sit on opposite ends of a playground seesaw: as one pushes up, the other tilts down.** The coupon paid by the issuer never changes; only the price you pay on the secondary market changes.

Consider an ongoing bond paying an annual coupon of ₹8 (*illustration only*):

| Market Rate Environment | Annual Cash Payout | Market Price of Bond | Effective Yield to Buyer |
| --- | --- | --- | --- | 
| Rates fall to 5% | ₹8 | ₹160 | 5.0% |
| Original rate at 8% | ₹8 | ₹100 | 8.0% |
| Rates rise to 10% | ₹8 | ₹80 | 10.0% |

If market rates surge to 10%, a buyer demands a 10% return on their money. To turn an ₹8 fixed coupon into a 10% return, the price of that bond must fall to ₹80 (since 8 ÷ 0.10 = 80). Conversely, if market rates collapse to 5%, your ₹8 coupon becomes unusually valuable. Buyers will bid the price up to ₹160 (since 8 ÷ 0.05 = 160).

*For the curious: this simplified arithmetic applies directly to perpetual bonds. For fixed-maturity bonds, the formula accounts for the return of the ₹100 principal at the end, pulling the price gradually back toward ₹100 as maturity approaches.*

---

## Why Maturity Multiplies the Swing

**The longer a bond has left until maturity, the more sensitive its price is to a change in interest rates.** If a bond matures in one month, receiving an inferior coupon for just thirty days barely matters. The buyer gets their ₹100 back almost immediately, so the price drops only fractionally.

If the bond matures in ten years, the buyer is stuck with an inferior coupon for a decade. The cumulative cash shortfall is huge, so the price must drop sharply to compensate.

This sensitivity is measured as duration. A bond portfolio with a duration of seven years drops roughly 7% in value if market yields rise by 1 percentage point (*illustration only*).

---

## How the Number Is Made

**India's benchmark sovereign yields are calculated daily from secondary market trading on the RBI-managed NDS-OM platform.** The Clearing Corporation of India (CCIL) records executed trades, and Financial Benchmarks India Pvt Ltd (FBIL) publishes reference yields and daily valuation matrices after market close.

These published yields are market-clearing rates, not administrative decrees. Unlike bank deposits, benchmark bond yields update continuously throughout every trading session. Benchmark figures reflect actual secondary trades without retrospective revisions, while illiquid bonds rely on matrix spreads assessed against sovereign curves.

- **Paper loss versus default.** A falling bond price does not mean the issuer stopped paying. If you hold a government bond until maturity, you still receive every promised coupon and the original principal.
- **Yield to maturity is not a locked return.** A published yield assumes every future coupon is reinvested at that exact same interest rate, which rarely occurs in practice.
- **Credit spreads can swamp rate cuts.** A corporate bond price can tumble even when national interest rates fall if the market suspects the borrowing company may fail to repay.
- **Short-term noise vs long-term reinvestment.** While rising rates cause immediate capital losses on existing bonds, they allow future coupons and new savings to be invested at higher rates.

Priya empties her cup. "Your bond fund didn't lose cash. It holds older paper that had to be marked down so its yield matches today's new rates."

Vikram nods. "So higher rates hurt what I already own today, but pay more on the money I invest tomorrow."

When yields change on the screen, am I holding this paper to maturity or selling it into the market today?

While the bond seesaw explains daily fluctuations in debt portfolio values, it cannot predict which way the central bank will move policy rates next or tell you when yields have reached their cycle peak.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" style="width:100%;height:auto;display:block;border-radius:14px;">
<rect x="16" y="16" width="928" height="508" rx="18" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="1.5"/>
  <text x="480.0" y="58.0" fill="#1E293B" font-size="24" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="title"><tspan x="480.0" dy="0.0">Bond Price Response to Shifting Market Yields</tspan></text>
  
<line x1="52.0" y1="432.0" x2="908.0" y2="432.0" stroke="#D6CBB8" stroke-width="1.5"/>
  <rect x="139.7" y="138.0" width="110.0" height="294.0" rx="10" fill="#0F766E"/>
  <text x="194.7" y="126.0" fill="#0F766E" font-size="18" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="194.7" dy="0.0">160</tspan></text>
  <text x="194.7" y="454.0" fill="#1E293B" font-size="14" font-weight="700" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="194.7" dy="0.0">Rates fall to 5%</tspan></text>
  <rect x="425.0" y="248.2" width="110.0" height="183.8" rx="10" fill="#C2410C"/>
  <text x="480.0" y="236.2" fill="#C2410C" font-size="18" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="480.0" dy="0.0">100</tspan></text>
  <text x="480.0" y="454.0" fill="#1E293B" font-size="14" font-weight="700" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="480.0" dy="0.0">Original issue at 8%</tspan></text>
  <rect x="710.3" y="285.0" width="110.0" height="147.0" rx="10" fill="#3730A3"/>
  <text x="765.3" y="273.0" fill="#3730A3" font-size="18" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif" data-role="value-label"><tspan x="765.3" dy="0.0">80</tspan></text>
  <text x="765.3" y="454.0" fill="#1E293B" font-size="14" font-weight="700" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="axis-label"><tspan x="765.3" dy="0.0">Rates rise to 10%</tspan></text>
</svg>

*How a fixed ₹8 annual coupon reprices across different market yield environments (illustration only).*

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/bond-prices-and-yields.en.svg" alt="Comparison showing bond price at 5%, 8%, and 10% market yields for a fixed 8 rupee coupon." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Fixed ₹8 annual coupon repricing to match prevailing rates</figcaption>
</figure>
