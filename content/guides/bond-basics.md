---
title: "Bond Basics: Face Value, Coupon, Maturity and Yield"
slug: "bond-basics"
description: "The four fundamental numbers on every bond, how market prices shift yields, and why coupon rate and realized return are not the same thing."
canonical: "https://markets.fundyourfreedom.in/guides/bond-basics/"
domain: "concepts"
track: "Banking, Rates and Bonds"
level: "foundation"
prerequisites: []
also_covers: ["Face Value, Coupon and Maturity", "Yield to Maturity (YTM) Basics", "How Fixed-Income Bonds Work"]
terminal_section: "Guides Hub"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# Bond Basics: Face Value, Coupon, Maturity and Yield

*By the end of this guide, you will know the four core numbers stamped on every bond, how market prices move yields in the opposite direction, and why coupon is rarely your final return.*

Priya scrolls through a bond platform over Sunday chai. "Look at this corporate bond," she says to her brother Varun. "It has an 8% coupon, but the screen says the yield is 7.4%." Varun peers over her shoulder. "If the company pays 8%, shouldn't your return be 8%?"

The percentage printed on a bond certificate is only one piece of the arithmetic. When bonds trade between buyers and sellers, market prices move while the promised cash payments stay locked.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Bond Price vs Yield Relationship">
  <title>Bond Price vs Yield Relationship</title>
  <desc>How bond market price movements alter current yield relative to a fixed coupon.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="bond-basics-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="bond-basics-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bond-basics-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="bond-basics-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="bond-basics-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="bond-basics-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#bond-basics-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#bond-basics-en__blurShadow)"/>
  </g>

  <g id="bond-basics-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Bond Price vs Yield Relationship</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.45s;"><rect x="210" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><rect x="210" y="290" width="710" height="82" rx="24" fill="#0F766E" fill-opacity="0.14"/><text x="565" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#0F766E"></text></g>
    <g class="svga-btn" style="animation-delay:0.80s;"><rect x="1000" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><rect x="1000" y="290" width="710" height="82" rx="24" fill="#C2410C" fill-opacity="0.14"/><text x="1355" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#C2410C"></text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How bond market price movements alter current yield relative to a fixed coupon.</figcaption>
</figure>

## The Three Promises of the Contract

**A bond is a loan where you are the lender, governed by three fixed terms that never change once issued.** When an entity borrows money from the public—whether a government or a corporation—it writes an IOU with concrete specifications:

- **Face value (par value):** The formal amount borrowed per unit, typically ₹1,000 or ₹100 (*illustration only*). This is the base upon which interest is calculated, and it is the principal returned when the loan ends.
- **Coupon rate:** The fixed annual interest rate stamped onto the bond. A 7% coupon on a ₹1,000 face value bond means the issuer pays exactly ₹70 each year, often divided into semi-annual or annual installments.
- **Maturity date:** The exact date the borrower must repay the original face value and close the loan.

These three numbers are contractual. If you hold a 10-year bond with a ₹1,000 face value and a 7% coupon, the issuer owes you ₹70 every single year, followed by your ₹1,000 principal at year ten. The borrower cannot change these terms simply because the economy shifted.

---

## The Fourth Number: Market Price

**Once issued, a bond does not stay frozen in a vault; it trades on an exchange where its price moves daily.** While the issuer's promise remains ₹70 per year on a ₹1,000 face value, you do not have to pay exactly ₹1,000 to buy that contract from another investor.

Depending on interest rates in the wider economy, a bond trades at one of three positions:

- **At par:** The market price equals face value (₹1,000).
- **At a premium:** The market price sits above face value (for example, ₹1,050).
- **At a discount:** The market price sits below face value (for example, ₹950).

Why would anyone pay ₹1,050 for a bond that will only return ₹1,000 at maturity? Because if prevailing new bonds are only offering 5%, an older bond paying 7% looks extraordinarily attractive. Buyers compete for that higher cash flow, bidding its market price upward until its advantage balances out.

---

## Yield: The Return You Actually Get

**Yield measures the cash flow you receive relative to the price you actually paid.** Because you might pay more or less than the face value, your return diverges from the coupon rate immediately.

The simplest lens is **current yield**, which looks only at the annual cash flow relative to the current purchase price:

$$\text{Current Yield} = \frac{\text{Annual Coupon Payment}}{\text{Market Price}}$$

Consider a bond with a face value of ₹1,000 and an 8% coupon (₹80 annual payout):

| Purchase Price | Annual Coupon | Current Yield |
| --- | --- | --- |
| ₹800 (Discount) | ₹80 | 10.0% |
| ₹1,000 (At Par) | ₹80 | 8.0% |
| ₹1,050 (Premium) | ₹80 | about 7.62% |

When price rises, yield falls. When price falls, yield rises. This seesaw is the fundamental rule of fixed income.

*For the curious:* Current yield ignores the capital gain or loss you experience when the bond matures at par. A broader measure, **Yield to Maturity (YTM)**, accounts for all remaining coupon payments plus the eventual return of the ₹1,000 face value, assuming you hold the bond until its final day.

---

## Where the Four Numbers Mislead

- **Coupon is not yield.** Advertising an 8% coupon tells you only what the certificate pays on its face value, not what return you pocket if you pay ₹1,050 for it in the secondary market.
- **Yield to Maturity assumes full reinvestment.** YTM calculations mathematically assume every interim coupon payment is reinvested at that exact same YTM rate until maturity. If interest rates drop in the interim, your actual realized return from reinvesting coupons will be lower.
- **Face value is not market value.** Seeing ₹1,000 face value on your statement does not mean you can cash out at ₹1,000 tomorrow. If prevailing rates have risen since you purchased, your bond's current selling value will sit at a discount.
- **Credit risk alters the promise.** A high yield often reflects a borrower that the market distrusts. If the issuer defaults, the scheduled coupons and principal repayment will not arrive.

---

## Back to the Tea Table

Priya taps the app details. "The bond trades at ₹1,040, which is above its ₹1,000 face value. Because buyers pay a premium, the 8% coupon stretches out to a 7.4% yield."

Varun nods. "So the coupon is what the issuer promised at the start, but the yield is what the math gives me at today's price."

---

## One Question to Keep

*When looking at a bond, am I quoting the interest rate printed on the paper or the yield dictated by the price I am paying?*

**Honest reflection:** While these four numbers describe the mechanics of a debt contract and its current market quote, they cannot guarantee an issuer will never default nor predict where broader interest rates will move next.

---

## Check Yourself

**1. If you buy a bond with a ₹1,000 face value and an 8% coupon at a premium price of ₹1,050, what happens to your current yield?**

- **A.** It stays exactly 8.0%.
- **B.** It drops below 8.0%.
- **C.** It rises above 8.0%.
- **D.** It doubles to 16.0%.

<details><summary>Show answer</summary>

**B. It drops below 8.0%.** — Because you are paying ₹1,050 to receive the same ₹80 annual coupon, your return on the invested capital is ₹80 ÷ ₹1,050, which is roughly 7.62%, falling below the 8% coupon rate.

</details>

**2. Which of the following numbers on a standard fixed-rate bond changes daily once it is traded in the market?**

- **A.** Face value
- **B.** Coupon rate
- **C.** Market price
- **D.** Maturity date

<details><summary>Show answer</summary>

**C. Market price** — Face value, coupon rate, and maturity date are fixed terms of the legal contract. Market price fluctuates constantly based on interest rate shifts and supply and demand.

</details>

**3. Why does a bond's price typically fall when prevailing interest rates across the economy rise?**

- **A.** The issuer legally reduces the coupon payment on existing bonds.
- **B.** The bond's maturity date is automatically extended.
- **C.** Existing bonds paying older, lower coupons become less attractive than newly issued bonds.
- **D.** The face value is permanently written down by the exchange.

<details><summary>Show answer</summary>

**C. Existing bonds paying older, lower coupons become less attractive than newly issued bonds.** — When new bonds offer higher coupons, older bonds with lower fixed payouts must become cheaper in the secondary market so their effective yield matches new prevailing market rates.

</details>

**4. What key component does Yield to Maturity (YTM) include that Current Yield ignores?**

- **A.** The annual coupon payment.
- **B.** The current market purchase price.
- **C.** The difference between the purchase price and the face value paid back at maturity.
- **D.** The tax rate of the individual bondholder.

<details><summary>Show answer</summary>

**C. The difference between the purchase price and the face value paid back at maturity.** — Current yield looks only at the annual coupon divided by the market price. YTM accounts for all future coupon streams and the eventual capital gain or loss realized when the bond redeems at par upon maturity.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Face Value](/glossary/#face-value) · [Coupon Rate](/glossary/#coupon-rate) · [Maturity Date](/glossary/#maturity-date) · [Current Yield](/glossary/#current-yield) · [Yield to Maturity](/glossary/#yield-to-maturity) · [Bond Premium](/glossary/#bond-premium)
