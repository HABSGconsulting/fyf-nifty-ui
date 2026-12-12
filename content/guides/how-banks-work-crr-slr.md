---
title: "How Banks Work: Deposits, Loans, CRR and SLR"
slug: "how-banks-work-crr-slr"
description: "How banks turn deposits into loans, why reserve requirements like CRR and SLR exist, and how liquidity keeps the banking system moving."
lang: "en"
track: "Banking, Rates and Bonds"
domain: "concepts"
level: "foundation"
last_reviewed: "2026-12-10"
also_covers: ["Cash Reserve Ratio (CRR)", "Statutory Liquidity Ratio (SLR)", "Bank Deposits, Credit and Liquidity"]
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

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/how-banks-work-crr-slr.en.svg" alt="Breakdown of a 100 rupee deposit showing 4 rupees to CRR, 18 rupees to SLR, and 78 rupees available for loans." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Mandatory reserves split deposits before any private lending occurs</figcaption>
</figure>

- **Solvency versus liquidity.** A bank can have valuable long-term assets that exceed all its liabilities, making it completely solvent on paper. Yet if too many depositors demand immediate cash on the same afternoon and the bank runs out of liquid reserves before it can sell those assets, it faces a liquidity crisis.
- **The fixed multiplier assumption.** Textbooks often claim that reserves mechanically multiply money through a rigid formula. In reality, modern commercial banks create credit based on creditworthy borrower demand and capital adequacy requirements, not merely by multiplying excess reserve cash.
- **Zero risk in SLR.** While government bonds in the SLR bucket have virtually zero credit default risk, their market prices rise and fall as prevailing interest rates change. Holding long-duration bonds still exposes a bank to bond price fluctuations.

Meera taps the tea cup. "So when you put ₹50,000 in, a slice stays in cash at the central bank, another slice buys government bonds, and the rest goes out as loans."

Dev nods slowly. "So my balance is safe not because the cash is locked in a box, but because thousands of depositors rarely ask for it all at once."

When assessing a banking system, is the danger that borrowers cannot repay over years, or that depositors want their cash within minutes?

CRR and SLR provide vital everyday liquidity buffers, but no reserve ratio can protect a bank if depositors lose confidence entirely and demand all their money at once.
