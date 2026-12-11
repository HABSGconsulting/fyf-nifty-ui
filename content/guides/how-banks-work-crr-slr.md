---
title: "How Banks Work: Deposits, Loans, CRR and SLR"
slug: "how-banks-work-crr-slr"
description: "How banks turn deposits into loans, why reserve requirements like CRR and SLR exist, and how liquidity keeps the banking system moving."
canonical: "https://markets.fundyourfreedom.in/guides/how-banks-work-crr-slr/"
domain: "concepts"
track: "Banking, Rates and Bonds"
level: "foundation"
prerequisites: []
also_covers: ["Cash Reserve Ratio (CRR)", "Statutory Liquidity Ratio (SLR)", "Bank Deposits, Credit and Liquidity"]
terminal_section: "Guides Hub"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# How Banks Work: Deposits, Loans, CRR and SLR

*By the end of this guide, you will know how commercial banks turn deposits into loans, why reserve buffers like CRR and SLR exist, and how liquidity keeps the entire system standing.*

At an office tea stall, Dev finishes transferring ₹50,000 to his savings account. "It feels good knowing that money sits safely in the vault," he says. His colleague Meera laughs. "Dev, that cash was probably lent out to a homebuyer before your screen refreshed."

If the bank lends out the money you just deposited, how can it promise you instant access to your balance whenever you swipe your card?

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Where ₹100 of Bank Deposits Actually Goes">
  <title>Where ₹100 of Bank Deposits Actually Goes</title>
  <desc>How a ₹100 deposit splits into central bank reserves, liquid government bonds, and commercial credit.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="how-banks-work-crr-slr-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="how-banks-work-crr-slr-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="how-banks-work-crr-slr-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="how-banks-work-crr-slr-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="how-banks-work-crr-slr-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="how-banks-work-crr-slr-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#how-banks-work-crr-slr-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#how-banks-work-crr-slr-en__blurShadow)"/>
  </g>

  <g id="how-banks-work-crr-slr-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Where ₹100 of Bank Deposits Actually Goes</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Customer Deposit</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">₹100 arrives into the</text><text x="375" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">bank as a demand or time</text><text x="375" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">liability.</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">CRR Allocation</text><text x="765" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">₹4 (4%) is locked in pure</text><text x="765" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">cash at the central bank</text><text x="765" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">earning zero interest.</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">SLR Allocation</text><text x="1155" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">₹18 (18%) is invested in</text><text x="1155" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">secure sovereign bonds</text><text x="1155" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">that yield interest.</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Lendable Pool</text><text x="1545" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">₹78 (78%) is deployed</text><text x="1545" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">into consumer loans,</text><text x="1545" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">mortgages, and commercial</text><text x="1545" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">credit.</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How a ₹100 deposit splits into central bank reserves, liquid government bonds, and commercial credit.</figcaption>
</figure>

## Not a Safe-Deposit Locker

**A bank is not a warehouse where your specific rupee notes sit in an iron drawer; it is a financial intermediary that borrows short and lends long.** When you deposit money into a savings or current account, you are effectively lending that money to the bank. The bank owes you that money on demand, which makes your deposit a liability on the bank's books.

The bank earns its living by deploying those deposits into productive assets: home loans, business working capital, auto loans, and government securities. Because borrowers pay a higher interest rate on loans than the bank pays to depositors, the bank earns a spread. But this structure creates a timing puzzle. Depositors can ask for their cash back at any second, while borrowers might take ten, fifteen, or twenty years to repay their loans. This timing difference is known as an asset-liability mismatch.

---

## The Dual Brakes: CRR and SLR

**To ensure a bank never lends out every rupee it takes in, the central bank mandates two mandatory liquidity cushions.** Without rules, an aggressive bank might lend out 100% of customer deposits to maximise interest income, leaving nothing behind if ten people visit an ATM at the same time. The two tools used to enforce discipline are the Cash Reserve Ratio (CRR) and the Statutory Liquidity Ratio (SLR).

- **Cash Reserve Ratio (CRR):** This is the fraction of total customer deposits that the bank must hold in pure cash with the central bank. It cannot be lent out to corporate borrowers, it cannot be invested in stocks, and the central bank generally pays zero interest on it. It exists purely as a hard reserve.
- **Statutory Liquidity Ratio (SLR):** This is the fraction of deposits that the bank must invest in approved, ultra-safe, liquid domestic assets—predominantly central and state government bonds. Unlike CRR, the bank earns interest on these bonds, but the money is still locked away from private lending.

Together, these two ratios ensure that a guaranteed slice of all banking money remains parked in immediate cash or liquid sovereign paper at all times.

---

## A Worked Example on ₹100

**Here is how ₹100 in fresh deposits splits across the banking engine (*illustration only*).**

Suppose the central bank sets the Cash Reserve Ratio at 4% and the Statutory Liquidity Ratio at 18%.

| Deposit Step | Amount | Where It Goes | Purpose |
| --- | --- | --- | --- |
| Total Customer Deposit | ₹100 | Bank balance sheet | Bank's liability to you |
| Cash Reserve Ratio (4%) | ₹4 | Central bank cash vault | Untouchable safety buffer |
| Statutory Liquidity Ratio (18%) | ₹18 | Central and state government bonds | Safe, liquid reserve assets |
| Combined Reserves | ₹22 | Total mandatory liquidity | System defence against runs |
| Lendable Balance | ₹78 | Mortgages, business loans, retail credit | Bank's primary earning assets |

From that single ₹100 deposit, the bank can lend out exactly ₹78. The remaining ₹22 sits in cash and government debt. If one depositor comes back tomorrow wanting their ₹10 back, the bank does not have to recall someone's twenty-year housing loan; it pays out from its daily liquid pool.

*For the curious: the deposit base used for these calculations is known as Net Demand and Time Liabilities (NDTL), which covers both instant-access demand deposits and fixed-term deposits.*

---

## What Reserve Rules Cannot Prevent

- **Solvency versus liquidity.** A bank can have valuable long-term assets that exceed all its liabilities, making it completely solvent on paper. Yet if too many depositors demand immediate cash on the same afternoon and the bank runs out of liquid reserves before it can sell those assets, it faces a liquidity crisis.
- **The fixed multiplier assumption.** Textbooks often claim that reserves mechanically multiply money through a rigid formula. In reality, modern commercial banks create credit based on creditworthy borrower demand and capital adequacy requirements, not merely by multiplying excess reserve cash.
- **Zero risk in SLR.** While government bonds in the SLR bucket have virtually zero credit default risk, their market prices rise and fall as prevailing interest rates change. Holding long-duration bonds still exposes a bank to bond price fluctuations.

---

## Back to the Branch

Meera taps the tea cup. "So when you put ₹50,000 in, a slice stays in cash at the central bank, another slice buys government bonds, and the rest goes out as loans."

Dev nods slowly. "So my balance is safe not because the cash is locked in a box, but because thousands of depositors rarely ask for it all at once."

---

## One Question to Keep

*When assessing a banking system, is the danger that borrowers cannot repay over years, or that depositors want their cash within minutes?*

**Honest reflection:** CRR and SLR provide vital everyday liquidity buffers, but no reserve ratio can protect a bank if depositors lose confidence entirely and demand all their money at once.

---

## Check Yourself

**1. Why does a commercial bank experience an asset-liability mismatch in its normal course of business?**

- **A.** Because it borrows short term from depositors who can withdraw anytime, but lends long term to borrowers.
- **B.** Because its total liabilities are always required by law to exceed its total assets.
- **C.** Because customer deposits earn significantly higher interest rates than corporate loans.
- **D.** Because commercial banks are prohibited from investing in government bonds.

<details><summary>Show answer</summary>

**A. Because it borrows short term from depositors who can withdraw anytime, but lends long term to borrowers.** — Banks experience an asset-liability mismatch because customer deposits can be withdrawn on demand or over short windows, while loans given out to businesses and homebuyers take years to be repaid.

</details>

**2. What is the primary operational difference between the Cash Reserve Ratio (CRR) and the Statutory Liquidity Ratio (SLR)?**

- **A.** CRR funds are held in private company shares, while SLR funds are stored in gold.
- **B.** CRR is held as unremunerated cash with the central bank, while SLR is held in liquid assets like government bonds.
- **C.** CRR applies only to fixed deposits, whereas SLR applies exclusively to current accounts.
- **D.** CRR is voluntary for private banks, whereas SLR is mandatory only for state-owned banks.

<details><summary>Show answer</summary>

**B. CRR is held as unremunerated cash with the central bank, while SLR is held in liquid assets like government bonds.** — CRR requires holding pure cash balances with the central bank earning zero interest, whereas SLR requires investing in eligible liquid securities like central and state government bonds that earn interest.

</details>

**3. Under illustrative regulatory requirements of 4% CRR and 18% SLR, how much of a fresh ₹100 deposit can a bank legally lend out to borrowers?**

- **A.** ₹100
- **B.** ₹96
- **C.** ₹78
- **D.** ₹22

<details><summary>Show answer</summary>

**C. ₹78** — Mandatory reserves total ₹22 (₹4 CRR + ₹18 SLR), leaving ₹78 out of the ₹100 deposit available for the bank to lend out as credit.

</details>

**4. How does a liquidity crisis differ from an insolvency crisis at a commercial bank?**

- **A.** An insolvent bank has excess cash, while an illiquid bank has no long-term assets.
- **B.** A bank can be solvent if its assets exceed its debts, but still fail if it cannot generate immediate cash to meet customer withdrawals.
- **C.** Insolvency only impacts government accounts, while liquidity only impacts retail ATMs.
- **D.** There is no difference; both terms mean a bank's total loan losses have wiped out its equity.

<details><summary>Show answer</summary>

**B. A bank can be solvent if its assets exceed its debts, but still fail if it cannot generate immediate cash to meet customer withdrawals.** — A bank is solvent when the total value of its assets exceeds its total liabilities. However, if those assets are locked up in long-term loans and cannot be quickly converted into cash when depositors rush to withdraw, it faces an immediate liquidity crisis.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Cash Reserve Ratio (CRR)](/glossary/#cash-reserve-ratio) · [Statutory Liquidity Ratio (SLR)](/glossary/#statutory-liquidity-ratio) · [Asset-Liability Mismatch](/glossary/#asset-liability-mismatch) · [Net Demand and Time Liabilities (NDTL)](/glossary/#net-demand-and-time-liabilities) · [Liquidity vs Solvency](/glossary/#liquidity-vs-solvency)
