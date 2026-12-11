---
title: "The Repo Rate: What It Is and How It Reaches Loans and Deposits"
slug: "repo-rate-explained"
description: "What the RBI repo rate means in plain English, how banks transmit policy rate changes to loans and fixed deposits, and why transmission takes time."
canonical: "https://markets.fundyourfreedom.in/guides/repo-rate-explained/"
domain: "data"
track: "Interest Rates and Bonds"
level: "applied"
prerequisites: []
also_covers: ["RBI Policy Repo Rate", "Monetary Transmission to Home Loans & FDs", "External Benchmark Linked Rates (EBLR)"]
terminal_section: "Rates and liquidity"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# The Repo Rate: What It Is and How It Reaches Loans and Deposits

*By the end of this guide, you will understand what the repo rate measures, how it flows from the central bank into your loans and fixed deposits, and why that journey is rarely instantaneous.*

Dev glances up from his tablet on Sunday morning. "The RBI cut the repo rate by 0.25 percentage points yesterday," he says. "So my home loan EMI should drop tomorrow, right?"

Meera pauses her tea. "And my fixed deposit renewal next week will earn less? Or does the bank take its own sweet time?"

A headline announcement sounds immediate. Real bank balances, however, move on separate clocks through layered plumbing.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="The Transmission Pathway">
  <title>The Transmission Pathway</title>
  <desc>How policy repo rate adjustments travel through the banking system to retail borrowers and depositors.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="repo-rate-explained-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="repo-rate-explained-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="repo-rate-explained-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="repo-rate-explained-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="repo-rate-explained-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="repo-rate-explained-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#repo-rate-explained-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#repo-rate-explained-en__blurShadow)"/>
  </g>

  <g id="repo-rate-explained-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">The Transmission Pathway</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Central Bank</text><text x="375" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Decision</text><text x="375" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">RBI MPC alters wholesale</text><text x="375" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">repo rate</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Overnight Money</text><text x="765" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Market</text><text x="765" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Interbank borrowing costs</text><text x="765" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">shift within the corridor</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">External Benchmark</text><text x="1155" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Reset</text><text x="1155" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Floating retail loan</text><text x="1155" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">rates adjust at quarterly</text><text x="1155" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">dates</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Fresh Deposit</text><text x="1545" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Repricing</text><text x="1545" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Banks adjust new FD rates</text><text x="1545" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">as liquidity conditions</text><text x="1545" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">dictate</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How policy repo rate adjustments travel through the banking system to retail borrowers and depositors.</figcaption>
</figure>

## The Overnight Price of Cash

**The repo rate is the interest rate at which the Reserve Bank of India lends short-term money to commercial banks against government securities.** "Repo" stands for repurchase agreement. Commercial banks facing brief liquidity shortages pledge sovereign paper to the central bank, receive cash today, and agree to buy those securities back tomorrow at an agreed rate.

When the central bank adjusts this rate, it changes the base cost of wholesale money across the entire banking system. If wholesale funding becomes dearer, banks protect their margins by lifting retail loan rates. If wholesale funds become cheaper, competitive pressures push lending rates down. The policy rate is not a consumer price; it is the master tap controlling the system's wholesale plumbing.

---

## How the Number Is Made

**The repo rate is set by the Monetary Policy Committee (MPC) of the Reserve Bank of India and announced every two months.** The MPC convenes bi-monthly to review inflation readings, economic growth signals, and global financial conditions. The six-member committee votes on policy adjustments, and the decision takes effect immediately upon publication.

While the target rate changes in discrete steps following scheduled meetings, the actual day-to-day rate at which banks borrow and lend overnight fluctuates within an operating band around it. The RBI conducts daily liquidity management operations to keep weighted-average overnight call money rates tightly anchored near the published benchmark.

---

## From Central Bank to Retail Wallets

**The journey from an RBI resolution to your passbook is called monetary transmission, and it travels at different speeds across products.** Floating-rate retail loans—such as personal home loans—are anchored to external benchmarks like the repo rate itself under rules designed to enforce fast, transparent resets.

Fixed deposits, by contrast, adjust along a different curve. Banks hold existing pools of deposits locked at previously contracted rates. A bank cannot cut interest payments on money it already took in for three years; it can only adjust the rack rate for fresh inflows. Because a bank's total cost of funds shifts gradually, deposit pricing often lags the policy announcement.

| Product | Typical Benchmark Link | Typical Transmission Speed (*illustration only*) | Impact of Rate Cut |
| --- | --- | --- | --- |
| Floating Home Loan | Direct External Benchmark | Fast (usually within 3 months) | EMI or tenure decreases |
| Fresh Fixed Deposit | Bank Asset-Liability Committee | Moderate (weeks to months) | New contracts yield lower returns |
| Existing Fixed Deposit | Contractual Fixed Rate | Zero | No change until maturity |

Consider an illustrative floating home loan of ₹50 lakh (*illustration only*). If the external benchmark drops by 0.50 percentage points, the reset clause adjusts the borrower's nominal rate downwards at the next quarterly reset date. The borrower either sees their monthly repayment drop or, more commonly, their loan tenure shorten.

*For the curious: Transmission speed also depends on systemic liquidity. When banks sit on surplus liquidity, rate cuts travel swiftly; when deposits are scarce, banks keep fixed deposit yields elevated even after policy rate reductions.*

---

## What the Repo Rate Does Not Control

- **Immediate resets.** A policy rate move does not reset your home loan the next morning. Most retail loan agreements schedule resets quarterly, meaning your rate changes on a predefined calendar cycle.
- **Symmetric speed.** Banks historically pass on rate hikes to borrowers faster than they pass on rate cuts, while doing the reverse for depositors to protect net interest margins.
- **All loans follow the repo rate.** Older floating loans tied to internal benchmarks like the Marginal Cost of Funds Based Lending Rate (MCLR) or Base Rate adjust much slower than modern externally benchmarked loans.
- **Fixed deposits change midway.** A fixed deposit locked for three years is entirely insulated from repo movements during its term. Only fresh deposits or rollovers take the new rate.

---

## Back to the Balcony

Meera checks her deposit receipt. "So my existing fixed deposit keeps earning its agreed rate until maturity next year. Only fresh renewals face whatever the prevailing rate is then."

Dev opens his loan dashboard. "And my home loan will reset on the next scheduled quarterly date, not this Monday."

"The central bank turns the master valve," Meera smiles, "but the pipes have their own length."

---

## One Question to Keep

*Is my borrowing or saving tied directly to an external benchmark, and when is its next scheduled reset date?*

**Honest reflection:** Tracking the repo rate clarifies why the price of credit changes across the economy, but it cannot predict future inflation, future committee decisions, or the exact pricing strategy of your individual bank.

**See it on the terminal:** [Rates and liquidity](/economy/)

---

## Check Yourself

**1. What directly happens to an active 3-year fixed deposit booked 6 months ago when the RBI cuts the repo rate?**

- **A.** The interest rate drops immediately the next day.
- **B.** The tenure of the deposit automatically extends.
- **C.** Nothing happens to its contracted interest rate until maturity.
- **D.** The bank refunds the difference in interest accrued.

<details><summary>Show answer</summary>

**C. Nothing happens to its contracted interest rate until maturity.** — Existing fixed deposits are contractual arrangements with a locked interest rate. Changes in the repo rate affect fresh deposits and renewals, not active fixed-rate contracts.

</details>

**2. What is the primary collateral commercial banks provide to the RBI when borrowing at the repo rate?**

- **A.** Corporate real estate
- **B.** Government securities
- **C.** Commercial paper
- **D.** Retail loan receivables

<details><summary>Show answer</summary>

**B. Government securities** — In a repurchase agreement (repo), commercial banks pledge eligible sovereign government securities to the central bank in exchange for short-term liquidity.

</details>

**3. Why does a home loan tied to an external benchmark not reduce its interest rate the very morning of an RBI rate cut?**

- **A.** Banks are legally prohibited from lowering interest rates.
- **B.** External benchmark loans reset on specific scheduled cycles, usually quarterly.
- **C.** The RBI must approve each individual borrower's rate decrease.
- **D.** Home loan rates only adjust when property market valuations fall.

<details><summary>Show answer</summary>

**B. External benchmark loans reset on specific scheduled cycles, usually quarterly.** — Retail loans linked to external benchmarks specify a periodic reset frequency (commonly at least once every three months), meaning rate changes apply on the next contracted reset date.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Repo Rate](/glossary/#repo-rate) · [Monetary Policy Committee](/glossary/#monetary-policy-committee) · [Monetary Transmission](/glossary/#monetary-transmission) · [External Benchmark Linked Rate](/glossary/#external-benchmark-linked-rate) · [Fixed Deposit](/glossary/#fixed-deposit) · [Net Interest Margin](/glossary/#net-interest-margin)
