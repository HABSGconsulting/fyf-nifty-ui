---
title: "How Banks Work: Deposits, Loans, CRR and SLR"
slug: "how-banks-work-crr-slr"
description: "How banks turn deposits into loans, why reserve requirements like CRR and SLR exist, and how liquidity keeps the banking system moving."
lang: "en"
---

# How Banks Work: Deposits, Loans, CRR and SLR

*By the end of this guide, you will know how commercial banks turn deposits into loans, why reserve buffers like CRR and SLR exist, and how liquidity keeps the entire system standing.*

At an office tea stall, Dev finishes transferring ₹50,000 to his savings account. "It feels good knowing that money sits safely in the vault," he says. His colleague Meera laughs. "Dev, that cash was probably lent out to a homebuyer before your screen refreshed."

If the bank lends out the money you just deposited, how can it promise you instant access to your balance whenever you swipe your card?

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

- **Solvency versus liquidity.** A bank can have valuable long-term assets that exceed all its liabilities, making it completely solvent on paper. Yet if too many depositors demand immediate cash on the same afternoon and the bank runs out of liquid reserves before it can sell those assets, it faces a liquidity crisis.
- **The fixed multiplier assumption.** Textbooks often claim that reserves mechanically multiply money through a rigid formula. In reality, modern commercial banks create credit based on creditworthy borrower demand and capital adequacy requirements, not merely by multiplying excess reserve cash.
- **Zero risk in SLR.** While government bonds in the SLR bucket have virtually zero credit default risk, their market prices rise and fall as prevailing interest rates change. Holding long-duration bonds still exposes a bank to bond price fluctuations.

Meera taps the tea cup. "So when you put ₹50,000 in, a slice stays in cash at the central bank, another slice buys government bonds, and the rest goes out as loans."

Dev nods slowly. "So my balance is safe not because the cash is locked in a box, but because thousands of depositors rarely ask for it all at once."

When assessing a banking system, is the danger that borrowers cannot repay over years, or that depositors want their cash within minutes?

CRR and SLR provide vital everyday liquidity buffers, but no reserve ratio can protect a bank if depositors lose confidence entirely and demand all their money at once.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" style="width:100%;height:auto;display:block;border-radius:14px;">
<rect x="16" y="16" width="928" height="508" rx="18" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="1.5"/>
  <text x="480.0" y="58.0" fill="#1E293B" font-size="24" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="title"><tspan x="480.0" dy="0.0">Where ₹100 of Bank Deposits Actually Goes</tspan></text>
  
<rect x="52.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#0F766E" stroke-width="2"/>
  <circle cx="148.5" cy="182.0" r="18" fill="#0F766E"/>
  <text x="148.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="148.5" dy="0.0">1</tspan></text>
  <text x="148.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="148.5" dy="0.0">Customer Deposit</tspan></text>
  <text x="148.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="148.5" dy="0.0">₹100 arrives into the bank</tspan><tspan x="148.5" dy="17.6">as a demand or time</tspan><tspan x="148.5" dy="17.6">liability.</tspan></text>
  <line x1="249.0" y1="299.0" x2="259.0" y2="299.0" stroke="#64748B" stroke-width="2.2" stroke-linecap="round"/><path d="M 259.0,293.0 L 269.0,299.0 L 259.0,305.0 Z" fill="#64748B"/>
  <rect x="273.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#C2410C" stroke-width="2"/>
  <circle cx="369.5" cy="182.0" r="18" fill="#C2410C"/>
  <text x="369.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="369.5" dy="0.0">2</tspan></text>
  <text x="369.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="369.5" dy="0.0">CRR Allocation</tspan></text>
  <text x="369.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="369.5" dy="0.0">₹4 (4%) is locked in pure</tspan><tspan x="369.5" dy="17.6">cash at the central bank</tspan><tspan x="369.5" dy="17.6">earning zero interest.</tspan></text>
  <line x1="470.0" y1="299.0" x2="480.0" y2="299.0" stroke="#64748B" stroke-width="2.2" stroke-linecap="round"/><path d="M 480.0,293.0 L 490.0,299.0 L 480.0,305.0 Z" fill="#64748B"/>
  <rect x="494.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#3730A3" stroke-width="2"/>
  <circle cx="590.5" cy="182.0" r="18" fill="#3730A3"/>
  <text x="590.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="590.5" dy="0.0">3</tspan></text>
  <text x="590.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="590.5" dy="0.0">SLR Allocation</tspan></text>
  <text x="590.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="590.5" dy="0.0">₹18 (18%) is invested in</tspan><tspan x="590.5" dy="17.6">secure sovereign bonds</tspan><tspan x="590.5" dy="17.6">that yield interest.</tspan></text>
  <line x1="691.0" y1="299.0" x2="701.0" y2="299.0" stroke="#64748B" stroke-width="2.2" stroke-linecap="round"/><path d="M 701.0,293.0 L 711.0,299.0 L 701.0,305.0 Z" fill="#64748B"/>
  <rect x="715.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#DC2626" stroke-width="2"/>
  <circle cx="811.5" cy="182.0" r="18" fill="#DC2626"/>
  <text x="811.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="811.5" dy="0.0">4</tspan></text>
  <text x="811.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="811.5" dy="0.0">Lendable Pool</tspan></text>
  <text x="811.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="811.5" dy="0.0">₹78 (78%) is deployed into</tspan><tspan x="811.5" dy="17.6">consumer loans,</tspan><tspan x="811.5" dy="17.6">mortgages, and commercial</tspan><tspan x="811.5" dy="17.6">credit.</tspan></text>
</svg>

*How a ₹100 deposit splits into central bank reserves, liquid government bonds, and commercial credit.*

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/how-banks-work-crr-slr.en.svg" alt="Breakdown of a 100 rupee deposit showing 4 rupees to CRR, 18 rupees to SLR, and 78 rupees available for loans." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Mandatory reserves split deposits before any private lending occurs</figcaption>
</figure>
