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

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;">
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="fyf_visual__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="fyf_visual__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="fyf_visual__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="fyf_visual__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="fyf_visual__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="fyf_visual__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#fyf_visual__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#fyf_visual__blurShadow)"/>
  </g>

  <g id="fyf_visual__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Comparing Language for an 8% to 6% Shift</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.45s;"><rect x="210" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><rect x="210" y="290" width="710" height="82" rx="24" fill="#0F766E" fill-opacity="0.14"/><text x="565" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#0F766E"></text><circle cx="258" cy="432" r="7" fill="#0F766E"/><text x="282" y="440" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Percentage Points (pp): 2 pp</text><circle cx="258" cy="518" r="7" fill="#0F766E"/><text x="282" y="526" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Relative Percentage (%): −25%</text><circle cx="258" cy="604" r="7" fill="#0F766E"/><text x="282" y="612" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Basis Points (bps): 200 bps</text></g>
    <g class="svga-btn" style="animation-delay:0.80s;"><rect x="1000" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><rect x="1000" y="290" width="710" height="82" rx="24" fill="#C2410C" fill-opacity="0.14"/><text x="1355" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#C2410C"></text><circle cx="1048" cy="432" r="7" fill="#C2410C"/><text x="1072" y="440" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Percentage Points (pp): Arithmetic subtracti</text><circle cx="1048" cy="518" r="7" fill="#C2410C"/><text x="1072" y="526" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Relative Percentage (%): Proportional drop (</text><circle cx="1048" cy="604" r="7" fill="#C2410C"/><text x="1072" y="612" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Basis Points (bps): Financially unambiguous </text></g>
  </g>
</svg>

*Three ways to describe a drop from 8% to 6%: how the units and meanings differ.*
