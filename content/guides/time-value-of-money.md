---
title: "Time Value of Money: Present and Future Value"
slug: "time-value-of-money"
description: "Why ₹1 today and ₹1 later differ, the arithmetic of compounding and discounting, and how present value underpins CAGR, XIRR, and real returns."
canonical: "https://markets.fundyourfreedom.in/guides/time-value-of-money/"
domain: "concepts"
track: "Numbers and the Maths of Money"
level: "foundation"
prerequisites: []
also_covers: ["Present Value vs Future Value", "Discounting Future Cash Flows", "Why ₹1 Today Beats ₹1 Tomorrow"]
terminal_section: "Guides Hub"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# Time Value of Money: Present and Future Value

*By the end of this guide, you will know why ₹1 today and ₹1 later differ, how compounding and discounting connect present and future value, and how this idea underpins metrics like CAGR, XIRR, and real returns.*

Over Sunday tea, Meera offers her brother Arjun a choice: ₹10,000 today or ₹10,000 next year.

Arjun laughs. "Give it today, of course."

Meera asks, "Why? It is the exact same ₹10,000 note."

A rupee received today is not worth the same as a rupee received a year from now. Time changes what money can do, even when the number on the note stays identical.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Time Value of Money Mechanics">
  <title>Time Value of Money Mechanics</title>
  <desc>How compounding moves present value forward into future value, while discounting pulls future cash flows back to today.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="time-value-of-money-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="time-value-of-money-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="time-value-of-money-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="time-value-of-money-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="time-value-of-money-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="time-value-of-money-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#time-value-of-money-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#time-value-of-money-en__blurShadow)"/>
  </g>

  <g id="time-value-of-money-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Time Value of Money Mechanics</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Present Value (PV)</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Money available today</text><text x="375" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">(e.g. ₹1,00,000)</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Compounding</text><text x="765" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">(Forward)</text><text x="765" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Multiplies PV forward</text><text x="765" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">over time by (1 + r)^n to</text><text x="765" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">calculate Future Value</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Future Value (FV)</text><text x="1155" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Total nominal balance in</text><text x="1155" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">future (e.g. ₹1,21,000 at</text><text x="1155" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">10% after 2 years)</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Discounting</text><text x="1545" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">(Backward)</text><text x="1545" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Divides FV backward by (1</text><text x="1545" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">+ r)^n to measure today&#x27;s</text><text x="1545" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">equivalent worth</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How compounding moves present value forward into future value, while discounting pulls future cash flows back to today.</figcaption>
</figure>

## The Three Reasons ₹1 Today Beats ₹1 Tomorrow

**A rupee in hand today is worth more than the same rupee in the future for three simple reasons.**

First, money available today can earn an investment return right away—even placing ₹10,000 into a basic savings channel starts earning interest by evening. Second, inflation reduces what that rupee can buy over time. A basket of groceries that costs ₹1,000 today will inevitably demand more notes years from now. Third, future cash carries uncertainty—there is always a chance a promised payment arrives late or not at all.

Together, these three forces create the **time value of money**. Receiving money sooner lets you put it to work earlier and protects you against lost purchasing power.

---

## Compounding: Moving Money Forward

**Future value measures what today's money grows into after earning a rate of return over time.**

Suppose you put ₹1,00,000 into an account earning 10% per year (*illustration only*). After one year, it grows to ₹1,10,000. In the second year, you do not just earn 10% on your starting capital; that entire ₹1,10,000 earns 10%, adding another ₹11,000 to reach ₹1,21,000.

Compounding multiplies your initial amount by the growth factor each year. Because you earn returns on past returns, the total balance grows faster the longer it sits, turning small annual gains into significant long-term sums.

*For the curious: Future Value = Present Value × (1 + r)^n. Here, ₹1,00,000 × (1.10)^2 = ₹1,21,000.*

---

## Discounting: Pulling Future Money Back

**Discounting is compounding in reverse: it shrinks a future cash flow back to what it is worth today.**

If someone promises to pay you ₹1,21,000 two years from today, and your expected return rate is 10% per year, what is that future promise worth right now? To find out, you divide the future payment by the compounding factor.

Dividing ₹1,21,000 by (1.10)^2 gives exactly ₹1,00,000. So ₹1,21,000 received two years from now has a **present value** of ₹1,00,000 today at a 10% discount rate. If someone offers you ₹95,000 upfront instead of waiting two years for ₹1,21,000, discounting tells you that the delayed ₹1,21,000 is the mathematically larger sum at that discount rate.

| Step (*illustration only*) | Calculation | Amount |
| --- | --- | --- |
| Present Value (Today) | Starting balance | ₹1,00,000 |
| Year 1 (Compounded at 10%) | ₹1,00,000 × 1.10 | ₹1,10,000 |
| Year 2 (Compounded at 10%) | ₹1,10,000 × 1.10 | **₹1,21,000** |
| Discounted Back to Today | ₹1,21,000 ÷ (1.10)^2 | **₹1,00,000** |

---

## How This Drives CAGR, XIRR, and Real Returns

**Every major return metric is built on adjusting cash flows for the time spent in the market.**

Compounded Annual Growth Rate (CAGR) converts a multi-year point-to-point gain into a single annual rate. Extended Internal Rate of Return (XIRR) applies discounting to multiple cash inflows and outflows, weighting each payment by its exact date—essential for evaluating monthly SIP contributions.

Real returns take the time value idea one step further by adjusting nominal growth for inflation. All these tools solve the same core problem: comparing money across different points in time on a fair, equal footing.

---

## Where Time Value Calculations Mislead

- **Assuming a flat rate.** Real-world interest rates, market returns, and inflation fluctuate constantly over time rather than remaining constant.
- **Ignoring taxes and fees.** Investment costs, fund expense ratios, and taxes reduce the net returns that compound over time.
- **Treating cash flow timing as certain.** Discounting formulas assume scheduled cash flows will arrive exactly on time, but real-world payments can be delayed or defaulted on.
- **Confusing nominal growth with purchasing power.** A future value figure might look large in total rupees, but if inflation surges faster than your growth rate, its real purchasing power will shrink.

---

## Back to the Tea Table

Meera hands Arjun his cup of tea. "So if I offer you ₹10,000 today or next year, what is the real question?"

Arjun smiles. "The real question is: what return can I earn on that ₹10,000 over the next 12 months, and how much purchasing power will inflation eat up if I wait?"

---

## One Question to Keep

*What rate of return or inflation rate am I assuming when I compare money today with money in the future?*

**Honest reflection:** Understanding the time value of money clarifies why timing matters as much as amount, though it cannot predict future inflation or market interest rates perfectly.

---

## Check Yourself

**1. Why is ₹10,000 received today generally preferred over ₹10,000 received three years from now?**

- **A.** Money today can be invested to earn returns and avoids inflation erosion over those 3 years.
- **B.** Currency notes are legally invalidated after two years.
- **C.** Future rupees automatically lose half their face value by law.
- **D.** Inflation increases the purchasing power of cash sitting idle.

<details><summary>Show answer</summary>

**A. Money today can be invested to earn returns and avoids inflation erosion over those 3 years.** — Money today has time value: it can earn returns immediately, and it avoids the risk of inflation eroding purchasing power over time.

</details>

**2. What is discounting in financial mathematics?**

- **A.** Adding a promotional cashback bonus to an investment balance.
- **B.** Calculating the present value of a future cash flow by dividing by a growth factor.
- **C.** Subtracting retail discounts during seasonal sales.
- **D.** Multiplying present money by historical returns to predict future taxes.

<details><summary>Show answer</summary>

**B. Calculating the present value of a future cash flow by dividing by a growth factor.** — Discounting reverses compounding by dividing a future cash amount by (1 + r)^n to find its present value today.

</details>

**3. If ₹1,00,000 grows at 10% per year compounded annually (*illustration only*), what is its future value after 2 years?**

- **A.** ₹1,10,000
- **B.** ₹1,20,000
- **C.** ₹1,21,000
- **D.** ₹1,33,100

<details><summary>Show answer</summary>

**C. ₹1,21,000** — Year 1 grows ₹1,00,000 to ₹1,10,000. Year 2 earns 10% on ₹1,10,000 (+₹11,000), giving ₹1,21,000 total.

</details>

**4. Which return metric uses discounting to evaluate irregular cash inflows and outflows over exact dates?**

- **A.** Simple Interest Rate
- **B.** Dividend Yield
- **C.** Trailing Price Return
- **D.** Extended Internal Rate of Return (XIRR)

<details><summary>Show answer</summary>

**D. Extended Internal Rate of Return (XIRR)** — XIRR calculates the single discount rate that equates the present value of all cash inflows and outflows to zero across irregular dates.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [How to Read a Return: Absolute, CAGR, and XIRR](/guides/absolute-cagr-xirr/) · [Real Returns: What Inflation Does to ₹1 Lakh](/guides/real-returns-inflation/) · [Why Rolling Returns and SIP XIRR Give a Fuller Picture](/guides/rolling-returns-and-sip-xirr/)
- **Glossary Terms:** [Time Value of Money](/glossary/#time-value-of-money) · [Present Value](/glossary/#present-value) · [Future Value](/glossary/#future-value) · [Compounding](/glossary/#compounding) · [Discounting](/glossary/#discounting) · [CAGR](/glossary/#cagr)
