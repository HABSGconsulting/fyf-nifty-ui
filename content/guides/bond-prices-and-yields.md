---
title: "Bond Prices and Yields: Why They Move in Opposite Directions"
slug: "bond-prices-and-yields"
description: "Why an existing bond loses value when new bonds pay more, how mark-to-market repricing works, and how to read the bond seesaw."
canonical: "https://markets.fundyourfreedom.in/guides/bond-prices-and-yields/"
domain: "data"
track: "Interest Rates and Bonds"
level: "applied"
prerequisites: []
also_covers: ["Inverse Relationship of Bond Price & Yield", "Interest Rate Sensitivity of Bonds", "Mark-to-Market Bond Moves"]
terminal_section: "Rates, Yield curve"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# Bond Prices and Yields: Why They Move in Opposite Directions

*By the end of this guide, you will understand why bond prices fall when interest rates rise, how duration amplifies the move, and what published bond yields actually measure.*

Vikram looks up from his tablet over morning tea. "Interest rates went up across the country, but my bond fund value dropped. Shouldn't higher rates mean higher returns?"

Priya sets down her cup. "If newly issued bonds pay more, why would anyone buy your older one at full price?"

When freshly minted paper offers better interest, yesterday's paper must drop in price so its effective yield catches up with the market.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Bond Price Response to Shifting Market Yields">
  <title>Bond Price Response to Shifting Market Yields</title>
  <desc>How a fixed ₹8 annual coupon reprices across different market yield environments (illustration only).</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="bond-prices-and-yields-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="bond-prices-and-yields-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bond-prices-and-yields-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="bond-prices-and-yields-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="bond-prices-and-yields-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="bond-prices-and-yields-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#bond-prices-and-yields-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#bond-prices-and-yields-en__blurShadow)"/>
  </g>

  <g id="bond-prices-and-yields-en__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Bond Price Response to Shifting Market Yields</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="447" y="370" width="198" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="546" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">160</text><text x="546" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Rates fall to 5%</text></g><g><rect x="861" y="528" width="198" height="262" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="960" y="508" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">100</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Original issue at 8%</text></g><g><rect x="1274" y="580" width="198" height="210" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1373" y="560" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">80</text><text x="1373" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Rates rise to 10%</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How a fixed ₹8 annual coupon reprices across different market yield environments (illustration only).</figcaption>
</figure>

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

---

## What the Bond Seesaw Cannot Tell You

- **Paper loss versus default.** A falling bond price does not mean the issuer stopped paying. If you hold a government bond until maturity, you still receive every promised coupon and the original principal.
- **Yield to maturity is not a locked return.** A published yield assumes every future coupon is reinvested at that exact same interest rate, which rarely occurs in practice.
- **Credit spreads can swamp rate cuts.** A corporate bond price can tumble even when national interest rates fall if the market suspects the borrowing company may fail to repay.
- **Short-term noise vs long-term reinvestment.** While rising rates cause immediate capital losses on existing bonds, they allow future coupons and new savings to be invested at higher rates.

---

## Back to Morning Tea

Priya empties her cup. "Your bond fund didn't lose cash. It holds older paper that had to be marked down so its yield matches today's new rates."

Vikram nods. "So higher rates hurt what I already own today, but pay more on the money I invest tomorrow."

---

## One Question to Keep

*When yields change on the screen, am I holding this paper to maturity or selling it into the market today?*

**Honest reflection:** While the bond seesaw explains daily fluctuations in debt portfolio values, it cannot predict which way the central bank will move policy rates next or tell you when yields have reached their cycle peak.

**See it on the terminal:** [Rates, Yield curve](/economy/)

---

## Check Yourself

**1. Why does an existing government bond paying a 7% coupon fall in price when newly issued bonds offer 8%?**

- **A.** The government reduces the coupon payment on the older bond.
- **B.** Buyers will only purchase the older bond at a discount that lifts its effective return to 8%.
- **C.** Higher market interest rates automatically cancel the bond principal.
- **D.** Trading in older bonds is suspended by the exchange.

<details><summary>Show answer</summary>

**B. Buyers will only purchase the older bond at a discount that lifts its effective return to 8%.** — The annual coupon payment is legally fixed. To match the higher return available on new bonds, the older bond's market price must fall until its fixed payment equals an 8% yield to the new buyer.

</details>

**2. If market interest rates rise by 1 percentage point across all maturities, which bond will experience the largest percentage decline in market price?**

- **A.** A 10-year fixed-coupon government bond.
- **B.** A 91-day treasury bill.
- **C.** A 1-year government bond.
- **D.** A 2-year public sector corporate bond.

<details><summary>Show answer</summary>

**A. A 10-year fixed-coupon government bond.** — Longer-maturity bonds have higher duration. Because their fixed coupons are locked in for a much longer horizon, their market prices must drop far more to align with new market yields.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Bond Yield](/glossary/#bond-yield) · [Coupon Rate](/glossary/#coupon-rate) · [Face Value](/glossary/#face-value) · [Mark-to-Market](/glossary/#mark-to-market) · [Duration](/glossary/#duration) · [Yield to Maturity](/glossary/#yield-to-maturity)
