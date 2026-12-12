---
title: "Time Value of Money: Present and Future Value"
slug: "time-value-of-money"
description: "Why ₹1 today and ₹1 later differ, the arithmetic of compounding and discounting, and how present value underpins CAGR, XIRR, and real returns."
lang: "en"
---

# Time Value of Money: Present and Future Value

*By the end of this guide, you will know why ₹1 today and ₹1 later differ, how compounding and discounting connect present and future value, and how this idea underpins metrics like CAGR, XIRR, and real returns.*

Over Sunday tea, Meera offers her brother Arjun a choice: ₹10,000 today or ₹10,000 next year.

Arjun laughs. "Give it today, of course."

Meera asks, "Why? It is the exact same ₹10,000 note."

A rupee received today is not worth the same as a rupee received a year from now. Time changes what money can do, even when the number on the note stays identical.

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

- **Assuming a flat rate.** Real-world interest rates, market returns, and inflation fluctuate constantly over time rather than remaining constant.
- **Ignoring taxes and fees.** Investment costs, fund expense ratios, and taxes reduce the net returns that compound over time.
- **Treating cash flow timing as certain.** Discounting formulas assume scheduled cash flows will arrive exactly on time, but real-world payments can be delayed or defaulted on.
- **Confusing nominal growth with purchasing power.** A future value figure might look large in total rupees, but if inflation surges faster than your growth rate, its real purchasing power will shrink.

Meera hands Arjun his cup of tea. "So if I offer you ₹10,000 today or next year, what is the real question?"

Arjun smiles. "The real question is: what return can I earn on that ₹10,000 over the next 12 months, and how much purchasing power will inflation eat up if I wait?"

What rate of return or inflation rate am I assuming when I compare money today with money in the future?

Understanding the time value of money clarifies why timing matters as much as amount, though it cannot predict future inflation or market interest rates perfectly.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" style="width:100%;height:auto;display:block;border-radius:14px;">
<rect x="16" y="16" width="928" height="508" rx="18" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="1.5"/>
  <text x="480.0" y="58.0" fill="#1E293B" font-size="24" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="title"><tspan x="480.0" dy="0.0">Time Value of Money Mechanics</tspan></text>
  
<rect x="52.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#0F766E" stroke-width="2"/>
  <circle cx="148.5" cy="182.0" r="18" fill="#0F766E"/>
  <text x="148.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="148.5" dy="0.0">1</tspan></text>
  <text x="148.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="148.5" dy="0.0">Step 1</tspan></text>
  <text x="148.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="148.5" dy="0.0">Money available today</tspan><tspan x="148.5" dy="17.6">(e.g. ₹1,00,000)</tspan></text>
  <line x1="249.0" y1="299.0" x2="259.0" y2="299.0" stroke="#64748B" stroke-width="2.2" stroke-linecap="round"/><path d="M 259.0,293.0 L 269.0,299.0 L 259.0,305.0 Z" fill="#64748B"/>
  <rect x="273.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#C2410C" stroke-width="2"/>
  <circle cx="369.5" cy="182.0" r="18" fill="#C2410C"/>
  <text x="369.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="369.5" dy="0.0">2</tspan></text>
  <text x="369.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="369.5" dy="0.0">Step 2</tspan></text>
  <text x="369.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="369.5" dy="0.0">Multiplies PV forward over</tspan><tspan x="369.5" dy="17.6">time by (1 + r)^n to</tspan><tspan x="369.5" dy="17.6">calculate Future Value</tspan></text>
  <line x1="470.0" y1="299.0" x2="480.0" y2="299.0" stroke="#64748B" stroke-width="2.2" stroke-linecap="round"/><path d="M 480.0,293.0 L 490.0,299.0 L 480.0,305.0 Z" fill="#64748B"/>
  <rect x="494.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#3730A3" stroke-width="2"/>
  <circle cx="590.5" cy="182.0" r="18" fill="#3730A3"/>
  <text x="590.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="590.5" dy="0.0">3</tspan></text>
  <text x="590.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="590.5" dy="0.0">Step 3</tspan></text>
  <text x="590.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="590.5" dy="0.0">Total nominal balance in</tspan><tspan x="590.5" dy="17.6">future (e.g. ₹1,21,000 at</tspan><tspan x="590.5" dy="17.6">10% after 2 years)</tspan></text>
  <line x1="691.0" y1="299.0" x2="701.0" y2="299.0" stroke="#64748B" stroke-width="2.2" stroke-linecap="round"/><path d="M 701.0,293.0 L 711.0,299.0 L 701.0,305.0 Z" fill="#64748B"/>
  <rect x="715.0" y="144.0" width="193.0" height="310.0" rx="14" fill="#FBF8F3" stroke="#DC2626" stroke-width="2"/>
  <circle cx="811.5" cy="182.0" r="18" fill="#DC2626"/>
  <text x="811.5" y="183.0" fill="#FFFFFF" font-size="16" font-weight="800" text-anchor="middle" font-family="Inter, 'Noto Sans Devanagari', 'Nirmala UI', system-ui, sans-serif"><tspan x="811.5" dy="0.0">4</tspan></text>
  <text x="811.5" y="226.0" fill="#1E293B" font-size="16" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="811.5" dy="0.0">Step 4</tspan></text>
  <text x="811.5" y="260.0" fill="#64748B" font-size="13" font-weight="500" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-detail"><tspan x="811.5" dy="0.0">Divides FV backward by (1</tspan><tspan x="811.5" dy="17.6">+ r)^n to measure today&#x27;s</tspan><tspan x="811.5" dy="17.6">equivalent worth</tspan></text>
</svg>

*How compounding moves present value forward into future value, while discounting pulls future cash flows back to today.*

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/time-value-of-money.en.svg" alt="Step-by-step calculation showing ₹1,00,000 growing to ₹1,21,000 over two years through compounding, then discounting back to ₹1,00,000." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>How money moves across time at a 10% annual rate</figcaption>
</figure>
