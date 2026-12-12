---
title: "How to Read a Return: Absolute, CAGR and XIRR"
slug: "absolute-cagr-xirr"
description: "Why the same rupee outcome can be quoted as Absolute Return, CAGR, or XIRR, and how to match the right return measure to the way your money went in."
canonical: "https://markets.fundyourfreedom.in/guides/absolute-cagr-xirr/"
track: "Foundations"
terminal_section: "Trailing returns"
terminal_anchor: "/#returnsGrid"
last_reviewed: "2026-12-09"
domain: "markets"
level: "core"
prerequisites: ["percent-percentage-points-basis-points", "simple-vs-compound-interest", "time-value-of-money"]
also_covers: ["Point-to-Point Return vs Annualised Return", "SIP Return Calculation (XIRR)", "Compounded Annual Growth Rate"]
---

# How to Read a Return: Absolute, CAGR and XIRR

*By the end of this guide, you will know which return number fits your situation, and when a percentage is quietly leaving out time.*

At a family function, Meera's cousin says, "My money doubled in seven years." Her friend says, "I made 12%." Her uncle adds, "I put in ₹50,000 a year for four years, and by year eight my money had doubled." Meera nods at all three, but she cannot tell who did best. Are they even talking about the same thing?

They are not, and the difference is time.

---

## Three Rulers for One Result

**A return can be measured in three ways, and each one answers a different question.**

- **Absolute return** is the total change, start to finish. ₹1,00,000 growing to ₹2,00,000 is +100%.
- **[CAGR](/glossary/#cagr)** (compound annual growth rate) is the steady yearly rate that would give the same result. It answers: "how fast did this grow, per year?"
- **[XIRR](/glossary/#xirr)** is the yearly rate when money goes in or out on different dates. It answers the same question as CAGR, but for messy cash flows.

Absolute return counts the distance. CAGR and XIRR check the watch.

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Choosing the Right Return Ruler">
  <title>Choosing the Right Return Ruler</title>
  <desc>Choosing the right return metric based on holding period and cash flow timing.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="absolute-cagr-xirr-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="absolute-cagr-xirr-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="absolute-cagr-xirr-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="absolute-cagr-xirr-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="absolute-cagr-xirr-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="absolute-cagr-xirr-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#absolute-cagr-xirr-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#absolute-cagr-xirr-en__blurShadow)"/>
  </g>

  <g id="absolute-cagr-xirr-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Choosing the Right Return Ruler</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="480" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="440" cy="362" r="32" fill="#0F766E"/><text x="440" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="440" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Single Cash Flow</text><text x="440" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">(&lt; 1 Year)</text><text x="440" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Absolute Return</text></g><line x1="686" y1="580" x2="714" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="714,580 702,571 702,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="720" y="300" width="480" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="960" cy="362" r="32" fill="#3730A3"/><text x="960" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="960" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Single Cash Flow</text><text x="960" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">(1+ Years)</text><text x="960" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">CAGR</text></g><line x1="1206" y1="580" x2="1234" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="1234,580 1222,571 1222,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="1240" y="300" width="480" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1480" cy="362" r="32" fill="#C2410C"/><text x="1480" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1480" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Multiple Cash</text><text x="1480" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Flows (SIP / STP)</text><text x="1480" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">XIRR</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Choosing the right return metric based on holding period and cash flow timing.</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## One Lump Sum

**Meera's cousin put ₹1,00,000 in once, and it became ₹2,00,000 in seven years.** That is +100% in absolute terms, but only about **10.4% a year**.

*For the curious: the formula is (end value ÷ start value) raised to the power 1 ÷ years, minus 1. Here, 2 raised to 1/7, minus 1, is 0.104.*

A handy shortcut is the **rule of 72**: divide 72 by the yearly rate to estimate the years needed to double. 72 ÷ 10.4 is about 7, and 12% a year doubles money in about six years. It is a rough guide, best for rates of about 6% to 12%.

So the friend's "12%" means little until we know the time. If it was 12% a year, that is faster than the cousin's 10.4%. If it was 12% in total, it is far slower.

---

## Money Going In Over Time

**The uncle's money went in over four years, so there is no single start date.** Say he put ₹50,000 in at the start of each of years one to four, which is ₹2,00,000 in total. At the end of year eight it was worth ₹4,00,000 (*illustration only; ignores costs and taxes*). That is +100% in absolute terms, the same as the cousin's.

A quick CAGR would say 2 raised to 1/8, minus 1, which is about **9.1%**. But that treats all ₹2,00,000 as if it sat there for eight years. The last ₹50,000 was in for only five. XIRR gives every payment its own clock, and it shows about **11.1% a year**.

So the uncle's money took longer to double, yet grew faster each year than the cousin's 10.4%. In a spreadsheet, the XIRR function does this for you: you list each date and amount.

For a single lump sum held for a year or more, **CAGR and XIRR give the same answer**. XIRR simply stretches CAGR to handle many dates.

| Your money went in... | Best ruler |
| --- | --- |
| Once, for less than a year | Absolute return |
| Once, for a year or more | CAGR |
| In several steps or with withdrawals | XIRR |

---

## Where It Misleads

**Each number has blind spots.**

- **CAGR smooths the road.** An index can rise 28%, fall 12%, stay flat, rise 25% and rise 14.4%, and still show a tidy 10% CAGR over five years (*invented numbers*). The number tells you where the journey ended, not how bumpy it was.
- **Short periods blow up when annualised.** A 5% gain in 30 days works out to about 81% "a year" if you stretch it. No one actually earned that over a year, so use absolute return for anything under a year.

---

## The Hidden Layer

**XIRR measures *your* timing as well as the investment.** Two people can hold the same stock and get different XIRRs, because one added more money just before a fall and the other just before a rise.

Also, none of these numbers include taxes, fees or inflation unless the source says so, so a "10.4%" before costs is not 10.4% in your pocket.

---

## Back to the Function

Meera turns to her cousin: "Seven years, doubled. That's about 10.4% a year." She asks her friend: "Is that 12% per year, or 12% overall?"

Her friend pauses. "Good question. I'd have to check my statement." The gap matters: 12% a year doubles money in about six years, while 12% overall turns ₹1,00,000 into just ₹1,12,000.

Then Meera asks her uncle: "Did it all go in at once?" "Over four years," he says. "Then your yearly rate is closer to 11%," Meera smiles, "which is better than 'doubled' sounds."

---

## One Question to Keep

*When someone quotes a return, did they say how long the money stayed in, and whether it went in all at once?*

**Honest reflection:** Absolute return, CAGR and XIRR describe what already happened. They cannot tell you what a return will be, or whether it was good for your goals.

**See it on the terminal:** [Trailing Returns](/#returnsGrid)

---

*This guide is for general educational purposes only. It explains how return measures are calculated and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [Rolling Returns and SIP XIRR](/guides/rolling-returns-and-sip-xirr/) · [Real Returns: What Inflation Does to ₹1 Lakh](/guides/real-returns-inflation/)
- **Glossary Terms:** [Absolute Return](/glossary/#absolute-return) · [CAGR](/glossary/#cagr) · [XIRR](/glossary/#xirr)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/absolute-cagr-xirr.en.svg" alt="Comparison of when to use Absolute Return, CAGR, and XIRR based on holding period and cash flow timing." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Match your return metric to cash flows and time horizon</figcaption>
</figure>
