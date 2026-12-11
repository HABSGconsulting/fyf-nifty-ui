---
title: "Money Market Instruments: T-Bills, CPs, CDs and Repos"
slug: "money-market-instruments"
description: "How governments, banks, and corporations borrow for days and months using T-Bills, Commercial Papers, Certificates of Deposit, and Repos."
canonical: "https://markets.fundyourfreedom.in/guides/money-market-instruments/"
domain: "concepts"
track: "Banking, Rates and Bonds"
level: "foundation"
prerequisites: []
also_covers: ["Commercial Paper (CP) & Certificate of Deposit (CD)", "Tri-Party Repo (TREPS)", "Short-Term Debt Instruments"]
terminal_section: "Guides Hub"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# Money Market Instruments: T-Bills, CPs, CDs and Repos

*By the end of this guide, you will know the four core money market instruments, who borrows through them, and how wholesale short-term cash actually moves.*

At a financial district tea counter, Meera checks her company's overnight balance. Her colleague Dev remarks, "A company with surplus crores must just leave it in a bank savings account for three days." Meera shakes her head. "No treasurer does that. Wholesale money earns its keep every single night."

Large institutions manage crores of surplus or deficit cash daily. Leaving funds idle loses money, while locking cash into long-term bonds creates severe liquidity risk.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Money Market Instruments Compared">
  <title>Money Market Instruments Compared</title>
  <desc>Comparing the four major Indian money market instruments by issuer credit type, security backing, and typical horizon.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="money-market-instruments-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="money-market-instruments-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="money-market-instruments-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="money-market-instruments-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="money-market-instruments-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="money-market-instruments-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#money-market-instruments-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#money-market-instruments-en__blurShadow)"/>
  </g>

  <g id="money-market-instruments-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Money Market Instruments Compared</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.45s;"><rect x="210" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><rect x="210" y="290" width="710" height="82" rx="24" fill="#0F766E" fill-opacity="0.14"/><text x="565" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#0F766E"></text><circle cx="258" cy="432" r="7" fill="#0F766E"/><text x="282" y="440" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">T-Bill</text><circle cx="258" cy="518" r="7" fill="#0F766E"/><text x="282" y="526" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">TREPS / Repo</text><circle cx="258" cy="604" r="7" fill="#0F766E"/><text x="282" y="612" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">CD</text><circle cx="258" cy="690" r="7" fill="#0F766E"/><text x="282" y="698" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">CP</text></g>
    <g class="svga-btn" style="animation-delay:0.80s;"><rect x="1000" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><rect x="1000" y="290" width="710" height="82" rx="24" fill="#C2410C" fill-opacity="0.14"/><text x="1355" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#C2410C"></text><circle cx="1048" cy="432" r="7" fill="#C2410C"/><text x="1072" y="440" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Central Government</text><circle cx="1048" cy="518" r="7" fill="#C2410C"/><text x="1072" y="526" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Market Participants</text><circle cx="1048" cy="604" r="7" fill="#C2410C"/><text x="1072" y="612" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Commercial Banks</text><circle cx="1048" cy="690" r="7" fill="#C2410C"/><text x="1072" y="698" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Corporates / NBFCs</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Comparing the four major Indian money market instruments by issuer credit type, security backing, and typical horizon.</figcaption>
</figure>

## Cash That Works in Days and Weeks

**The money market is the wholesale plumbing where governments, banks, and corporations lend and borrow funds for periods from overnight up to one year.**

Unlike the stock market or long-term bond market, participants here do not seek multi-year capital growth. They trade short-term liquidity. A factory may need funds to pay raw material vendors before receiving customer payments next month. A bank might face a temporary shortfall in reserve requirements by Friday afternoon. The money market matches entities with excess cash for 7, 30, or 90 days with those who require it for the exact same stretch.

Most retail investors encounter these instruments indirectly through liquid or overnight debt funds, where fund managers bundle thousands of institutional transactions into daily mutual fund units.

---

## The Four Core Instruments

**Every instrument in the money market is defined by who issues it and what backs the promise.**

| Instrument | Typical Issuer | What It Represents | Common Tenor |
| --- | --- | --- | --- |
| Treasury Bills (T-Bills) | Central Government | Sovereign zero-coupon discount paper | 91, 182, or 364 days |
| Commercial Paper (CP) | Highly rated companies | Unsecured short-term corporate promissory note | 7 days to 1 year |
| Certificate of Deposit (CD) | Commercial banks | Tradable high-value bank fixed deposit | 7 days to 1 year |
| Repo / TREPS | Banks, funds, primary dealers | Collateralised overnight or short borrowing | 1 day to 14 days |

---

## How Discount Paper Works

**Instruments like T-Bills and Commercial Papers do not pay regular interest coupons; they are issued at a discount and redeem at full face value.**

Suppose the government issues a 91-day T-Bill with a face value of ₹100 at a discounted price of ₹98 (*illustration only*). You pay ₹98 on day one. At the end of 91 days, the sovereign pays you ₹100. The ₹2 difference is your absolute return for providing short-term funding.

Corporate treasuries use Commercial Paper in the same discount format. Because a private company carries business risks that a sovereign government does not, investors demand a slightly higher discount (a lower buying price) for buying Commercial Paper compared to a T-Bill of the identical duration.

---

## Repos and TREPS: The Overnight Backbone

**A Repo—short for repurchase agreement—is a secured cash loan backed by government securities.**

In a standard repo, Party A needs cash for two days. Party A sells government bonds to Party B and promises to buy them back two days later at a marginally higher price. Party B holds the sovereign securities as collateral during those 48 hours. If Party A defaults, Party B keeps the bonds.

In India, Tri-Party Repo (TREPS) facilitates this on a clearing platform with an exchange intermediary acting as the third party. TREPS allows mutual funds and corporate treasuries to deploy billions of rupees safely overnight, keeping systemic default risk close to zero through central counterparty clearing.

---

## What the Money Market Does Not Solve

- **Credit risk in unsecured paper.** Commercial Paper is an unsecured promissory note. Even highly rated corporates can encounter sudden liquidity crises, meaning higher yield on CP reflects genuine credit exposure.
- **Face value vs trading price.** Money market instruments trade daily in secondary markets. If market yields rise sharply, prices of existing 90-day or 180-day papers drop slightly, which can produce brief mark-to-market fluctuations.
- **Not an ordinary fixed deposit.** Certificates of Deposit are wholesale, tradable instruments issued in substantial lot sizes to institutions, unlike standard retail bank deposits that carry deposit insurance up to statutory thresholds.
- **Tenor mismatch illusions.** Rolling over short-term 30-day CP to finance multi-year physical factories creates liquidity peril if market conditions tighten and lenders refuse to renew maturing notes.

---

## Back to the Tea Counter

Meera points to her laptop screen. "Our idle surplus went into an overnight repo backed by central government bonds yesterday, and returned to our working account with interest this morning." Dev laughs. "So ₹10 crore never sleeps for even eight hours." "Not even for eight," Meera replies.

---

## One Question to Keep

*When a short-term fund offers an extra fraction of yield, is it lending to the sovereign, a bank, or an unsecured corporate borrower?*

**Honest reflection:** While money market instruments excel at providing liquidity and preserving principal over brief horizons, they cannot protect purchasing power against multi-year inflation or eliminate borrower credit risk on unsecured debt.

---

## Check Yourself

**1. Which money market instrument represents an unsecured promissory note issued by a corporation?**

- **A.** Treasury Bill (T-Bill)
- **B.** Commercial Paper (CP)
- **C.** Certificate of Deposit (CD)
- **D.** Tri-Party Repo (TREPS)

<details><summary>Show answer</summary>

**B. Commercial Paper (CP)** — Commercial Paper is an unsecured, short-term debt instrument issued by corporations to meet immediate working capital needs.

</details>

**2. How does an investor earn a return on a zero-coupon Treasury Bill?**

- **A.** By receiving monthly cash dividends
- **B.** By buying at a discount to face value and redeeming at par
- **C.** By adjusting principal value to the consumer price index
- **D.** By receiving bi-annual fixed coupon checks

<details><summary>Show answer</summary>

**B. By buying at a discount to face value and redeeming at par** — T-Bills do not pay explicit periodic coupons; they are sold at a discount to their face value and redeemed at full face value at maturity.

</details>

**3. What protects the cash lender against default in a standard repo transaction?**

- **A.** Government securities pledged as collateral
- **B.** Retail deposit insurance guarantee
- **C.** Corporate equity shares held in escrow
- **D.** Unconditional third-party bank letters of credit

<details><summary>Show answer</summary>

**A. Government securities pledged as collateral** — In a repo or TREPS agreement, the borrower pledges approved government securities to back the loan, protecting the lender if the borrower fails to repay.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Treasury Bills](/glossary/#treasury-bills) · [Commercial Paper](/glossary/#commercial-paper) · [Certificate of Deposit](/glossary/#certificate-of-deposit) · [Repo](/glossary/#repo) · [TREPS](/glossary/#treps) · [Liquidity](/glossary/#liquidity)
