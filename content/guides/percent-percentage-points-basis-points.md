---
title: "Percentages, Percentage Points and Basis Points"
slug: "percent-percentage-points-basis-points"
description: "Why a fall from 8% to 6% is 2 percentage points, 25% lower, and 200 basis points, and how keeping them distinct protects your calculations."
lang: "en"
---

# Percentages, Percentage Points and Basis Points

*By the end of this guide, you will know the vital difference between a percentage change and a percentage point shift, what basis points measure, and how mixing them up distorts financial math.*

On a Sunday morning, Meera sips her filter coffee and points to the business daily. "Look at this loan rate headline," she says. "Interest rates fell from 8% to 6%, so the reporter calls it a 2% drop." Her brother Dev pauses his laptop typing. "Wait. If your interest was ₹8,000 on ₹1 lakh and now it is ₹6,000, your interest bill actually dropped by a quarter, not 2%."

Both numbers describe the exact same event, yet one says 2% while the other says 25%. Confusing the two transforms small rate adjustments into massive miscalculations across loans, taxes, and portfolio returns.

## Absolute Gap vs Relative Change

**When a number that is already a percentage changes, two completely different measurements appear at once.** One measurement is the simple arithmetic difference between the two numbers. The other measurement is the relative shrinkage or growth compared against where you started.

Take the move from 8% to 6% (*illustration only*):

- **Percentage points (pp):** 8 − 6 = 2 percentage points. This is the simple arithmetic gap between the old rate and the new rate.
- **Percentage change (%):** (8 − 6) ÷ 8 = 2 ÷ 8 = 0.25, or a 25% relative fall. This measures how much the rate shrank relative to its starting base.

Calling the shift a "2% fall" is technically false. A true 2% reduction on an 8% interest rate would knock off just 0.16 percentage points (8 × 0.02 = 0.16), nudging the rate down to 7.84%, not 6.00%.

---

## The Rupee Reality

**Checking the math with actual rupees makes the distinction immediately obvious.** Imagine borrowing ₹1,00,000 on a simple annual interest agreement (*illustration only*).

| Stage | Rate | Annual Interest Due | Math |
| --- | --- | --- | --- |
| Starting point | 8% | ₹8,000 | ₹1,00,000 × 0.08 |
| True 2% cut | 7.84% | ₹7,840 | ₹8,000 − (₹8,000 × 0.02) |
| 2 percentage point cut | 6.00% | ₹6,000 | ₹1,00,000 × 0.06 |

Notice the difference between the second and third rows. A 2% cut saves you ₹160 in yearly interest. A 2 percentage point cut saves you ₹2,000 in yearly interest. The difference between ₹160 and ₹2,000 is more than twelvefold. When someone uses "%" when they mean "percentage points", they understate the scale of the change dramatically.

---

## Enter the Basis Point

**Financial markets invented basis points to eliminate this confusion entirely.** Because saying "point two five percent" easily gets tangled in conversation, traders and central banks slice 1 percentage point into 100 equal slices called **basis points**, abbreviated as **bps** and pronounced "bips".

- **100 bps = 1.00 percentage point = 1%**
- **50 bps = 0.50 percentage points = 0.5%**
- **25 bps = 0.25 percentage points = 0.25%**
- **1 bp = 0.01 percentage points = 0.01%**

Returning to Dev and Meera's loan: a drop of 2 percentage points equals exactly 200 basis points. When a policy announcement states that a benchmark lending rate is cut by "25 basis points", you know instantly that a 6.50% rate becomes 6.25% (6.50 − 0.25 = 6.25). There is no ambiguity about whether the cut was relative or absolute.

---

## Moving Upward: Asymmetry in Action

**Percentages also suffer from base asymmetry, whereas percentage points and basis points remain symmetrical.** If an interest rate climbs from 5% to 6%, it climbs by 1 percentage point (or 100 bps). In relative terms, that is a 20% jump ((6 − 5) ÷ 5 = 1 ÷ 5 = 0.20).

If it later falls back from 6% to 5%, it falls by that same 1 percentage point (100 bps). But in relative percentage terms, it dropped by only 16.67% ((6 − 5) ÷ 6 = 1 ÷ 6 = 0.1667). Basis points treat every step with absolute consistency regardless of direction, because they never change their baseline.

- **Expense ratios and fee drag.** An investment fee rising from 0.5% to 1.0% sounds minor if framed as "half a percent more", but the fee has actually surged by 100% (a doubling of fees) and 50 basis points.
- **Tax rate adjustments.** If a dividend distribution tax moves from 10% to 12%, that is a 2 percentage point increase, but your tax bill on those payouts has risen by 20%.
- **Small bases magnify relative changes.** A move from 0.10% to 0.20% is only 10 basis points, yet it represents a 100% doubling, which can create alarmist headlines if relative percentages are quoted without absolute context.
- **Conversational shorthand.** People often drop the word "points" when speaking, saying "rates rose 1%" when they mean rates went from 7% to 8%, confusing listeners who do precise calculations.

Dev taps the table with his pen. "So when the paper says 2%, they really meant 200 basis points or 2 percentage points." Meera smiles, checking her loan statement. "And calling it 2% made a 25% relief in my interest bill sound like pocket change."

When someone quotes a percentage move in an interest rate or fee, are they describing the arithmetic gap between the numbers, or the relative change from the baseline?

Knowing the arithmetic difference between percentage points and basis points clarifies past statements and invoices, but it cannot predict how rates or expenses will shift in the future.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" style="width:100%;height:auto;display:block;border-radius:14px;">
<rect x="16" y="16" width="928" height="508" rx="18" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="1.5"/>
  <text x="480.0" y="58.0" fill="#1E293B" font-size="24" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="title"><tspan x="480.0" dy="0.0">Comparing Language for an 8% to 6% Shift</tspan></text>
  
<rect x="52.0" y="102.0" width="416.0" height="394.0" rx="14" fill="#FBF8F3" stroke="#0F766E" stroke-width="2"/>
  <rect x="52.0" y="102.0" width="416.0" height="52" rx="14" fill="#0F766E" fill-opacity="0.13"/>
  <text x="260.0" y="130.0" fill="#0F766E" font-size="17" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="260.0" dy="0.0">Badge</tspan></text>
  <circle cx="76.0" cy="179.0" r="4" fill="#0F766E"/>
  <text x="90.0" y="184.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="90.0" dy="0.0">Percentage Points (pp): 2 pp</tspan></text>
  <circle cx="76.0" cy="217.0" r="4" fill="#0F766E"/>
  <text x="90.0" y="222.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="90.0" dy="0.0">Relative Percentage (%): −25%</tspan></text>
  <circle cx="76.0" cy="255.0" r="4" fill="#0F766E"/>
  <text x="90.0" y="260.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="90.0" dy="0.0">Basis Points (bps): 200 bps</tspan></text>
  <rect x="492.0" y="102.0" width="416.0" height="394.0" rx="14" fill="#FBF8F3" stroke="#C2410C" stroke-width="2"/>
  <rect x="492.0" y="102.0" width="416.0" height="52" rx="14" fill="#C2410C" fill-opacity="0.13"/>
  <text x="700.0" y="130.0" fill="#C2410C" font-size="17" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="700.0" dy="0.0">Detail</tspan></text>
  <circle cx="516.0" cy="179.0" r="4" fill="#C2410C"/>
  <text x="530.0" y="184.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="530.0" dy="0.0">Percentage Points (pp): Arithmetic</tspan><tspan x="530.0" dy="18.9">subtraction (8 − 6). Measures the absolute</tspan><tspan x="530.0" dy="18.9">gap on the perce…</tspan></text>
  <circle cx="516.0" cy="257.0" r="4" fill="#C2410C"/>
  <text x="530.0" y="262.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="530.0" dy="0.0">Relative Percentage (%): Proportional</tspan><tspan x="530.0" dy="18.9">drop ((8 − 6) ÷ 8). Measures how much the</tspan><tspan x="530.0" dy="18.9">initial burden…</tspan></text>
  <circle cx="516.0" cy="335.0" r="4" fill="#C2410C"/>
  <text x="530.0" y="340.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="530.0" dy="0.0">Basis Points (bps): Financially unambiguous</tspan><tspan x="530.0" dy="18.9">unit (2 × 100). 100 basis points equals 1</tspan><tspan x="530.0" dy="18.9">percenta…</tspan></text>
</svg>

*Three ways to describe a drop from 8% to 6%: how the units and meanings differ.*

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/percent-percentage-points-basis-points.en.svg" alt="Comparison table showing loan rate, annual interest, and interest savings between starting point, 2 percent cut, and 2 percentage point cut." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Comparing starting rate, true 2% cut, and 2 percentage point cut</figcaption>
</figure>
