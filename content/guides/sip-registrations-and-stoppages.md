---
title: "SIP Registrations and Stoppages: Reading the Churn Behind the Headline"
slug: "sip-registrations-and-stoppages"
description: "How new registrations, closures and active accounts fit together, what the SIP stoppage ratio measures, and how to read churn behind monthly headlines."
canonical: "https://markets.fundyourfreedom.in/guides/sip-registrations-and-stoppages/"
domain: "data"
track: "Mutual Fund Industry Data"
level: "applied"
prerequisites: []
also_covers: ["SIP Stoppage Ratio Explained", "New SIP Registrations vs Discontinuations", "SIP Churn in Mutual Funds"]
terminal_section: "SIP and AUM"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# SIP Registrations and Stoppages: Reading the Churn Behind the Headline

*By the end of this guide, you will know how new registrations, closures, and active SIP accounts fit together, and how to read the churn behind monthly inflows.*

On Sunday morning, Dev looks up from his tablet. "Another record month for mutual funds—50 lakh new SIP accounts registered." Priya sips her tea. "And how many stopped?"

Dev pauses. A headline that only celebrates new additions tells you the water flowing in, while ignoring whether the tub has a leak.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="The Monthly SIP Account Ledger">
  <title>The Monthly SIP Account Ledger</title>
  <desc>The monthly lifecycle of active SIP accounts across the mutual fund industry.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="sip-registrations-and-stoppages-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="sip-registrations-and-stoppages-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="sip-registrations-and-stoppages-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="sip-registrations-and-stoppages-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="sip-registrations-and-stoppages-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="sip-registrations-and-stoppages-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#sip-registrations-and-stoppages-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#sip-registrations-and-stoppages-en__blurShadow)"/>
  </g>

  <g id="sip-registrations-and-stoppages-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">The Monthly SIP Account Ledger</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Opening Active</text><text x="375" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Base</text><text x="375" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Active SIP mandates live</text><text x="375" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">at the start of the</text><text x="375" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">calendar month</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Fresh</text><text x="765" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Registrations (+)</text><text x="765" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Gross new SIP mandates</text><text x="765" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">authorized by retail and</text><text x="765" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">institutional savers</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Discontinuations</text><text x="1155" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">(−)</text><text x="1155" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Mandates halted, matured</text><text x="1155" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">at end of term, or</text><text x="1155" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">cancelled after 3 failed</text><text x="1155" y="645" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">debits</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Closing Active</text><text x="1545" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Base</text><text x="1545" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Net remaining active</text><text x="1545" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">accounts continuing into</text><text x="1545" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">the next monthly debit</text><text x="1545" y="645" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">cycle</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">The monthly lifecycle of active SIP accounts across the mutual fund industry.</figcaption>
</figure>

## The Bathtub Equation

**Total active SIP accounts change through a simple balance: accounts registered minus accounts discontinued.** When you only look at new registrations, you see gross additions. The net change tells you whether the mutual fund investor base is genuinely expanding or merely cycling through fresh accounts.

Think of the mutual fund industry as a large water tank (*illustration only*):

- **Opening balance:** Active accounts at the start of the month.
- **Inflow (Registrations):** Fresh SIP mandates created by investors.
- **Outflow (Discontinuations):** Mandates that ended, were manually stopped, or lapsed after missed debits.
- **Closing balance:** Active accounts at the month's end.

Consider an illustrative month. Suppose an industry starts with 800 lakh active SIP accounts. During the month, investors register 50 lakh new SIP accounts, while 25 lakh accounts discontinue. The net addition is 50 lakh − 25 lakh = 25 lakh accounts. The active tally finishes at 825 lakh. Half of the fresh registrations simply replaced accounts that walked out the door.

---

## Reading the Stoppage Ratio

**The SIP stoppage ratio divides monthly discontinuations by monthly registrations to measure account churn.** Analysts track this single percentage to assess investor persistence across different market environments.

$$\text{SIP Stoppage Ratio} = \frac{\text{Discontinued or Matured SIP Accounts}}{\text{New Registered SIP Accounts}} \times 100$$

Here is how three hypothetical months compare (*illustration only*):

| Scenario | New Registrations | Discontinuations | Net Addition | Stoppage Ratio |
| :--- | :--- | :--- | :--- | :--- |
| Expanding (Calm market) | 50 lakh | 20 lakh | +30 lakh | 40% |
| Churning (Volatile market) | 50 lakh | 35 lakh | +15 lakh | 70% |
| Contracting (Prolonged slump) | 40 lakh | 48 lakh | −8 lakh | 120% |

When the stoppage ratio sits well below 50%, the industry retains the majority of its gross momentum. A ratio creeping toward 70% or 80% signals heavy friction: asset managers must run twice as fast just to keep the active pool steady. If the ratio crosses 100%, more accounts close than open, shrinking the overall active base despite millions of splashy new sign-ups.

---

## How the Number Is Made

**The Association of Mutual Funds in India (AMFI) compiles and publishes national SIP registration and stoppage metrics every month.** AMFI gathers transaction reports directly from registrar and transfer agents (RTAs) who service mutual fund houses across India.

These monthly releases separate gross contributions (total rupee amount collected), new SIP accounts registered, and discontinuations. Under industry reporting rules, an account discontinuance includes three distinct events: an explicit investor cancellation, an expired fixed tenure that was not renewed, and an automatic termination triggered when an account fails three consecutive monthly bank debit cycles. AMFI publishes these aggregate tables around the tenth of each month, presenting completed calendar-month figures without routine retroactive revisions.

---

## Rupee Inflows vs Account Counts

**A stable account count does not automatically guarantee steady monthly rupee collections.** An investor can stop a ₹10,000 monthly SIP while two new investors register ₹1,000 SIPs each. In that scenario, the active count grows by one net account, but monthly rupee collection drops by ₹8,000.

Conversely, when existing long-term investors run periodic step-up SIPs that raise contributions by 10% each year, total rupee inflows can climb even while the stoppage ratio remains elevated. Checking both account churn and gross monthly contribution prevents one metric from distorting your view of overall industry momentum.

---

## What Stoppage Numbers Cannot Tell You

- **Folio counts are not unique investors.** An individual investor often runs five separate monthly SIPs across different schemes or fund houses. If they cancel three and start two, the data logs three discontinuations and two registrations, even though zero new people entered or left the market.
- **Maturities are mixed with panic exits.** AMFI categorises scheduled mandate expirations together with voluntary early cancellations. A ten-year disciplined SIP reaching its planned finish date looks identical on the ledger to an anxious saver pulling the plug after two months.
- **Pause features distort the cycle.** Many fund platforms offer temporary pause facilities lasting two to three months. A paused SIP does not show up as a formal discontinuation immediately, postponing the true reflection of investor hesitance until automatic cancellation rules bite.
- **Ticket size shifts remain invisible.** Account counts treat a ₹500 monthly registration identically to a ₹50,000 registration. Large institutional or high-net-worth individual withdrawals can alter rupee liquidity while headline account tallies show continued expansion.

---

## Back to the Balcony

Dev glances back down at the news bulletin. "So 50 lakh gross registrations only tells half the story. If 35 lakh accounts closed in the background, our net gain is just 15 lakh."
Priya smiles. "The faucet looks impressive, but you always have to check the drain."

---

## One Question to Keep

*When a headline highlights record new SIP registrations, what proportion of those additions merely replaced closed or expired mandates?*

**Honest reflection:** While tracking the stoppage ratio reveals whether mutual fund momentum stems from sticky habits or constant marketing turnover, these aggregate account flows cannot tell you whether individual investors stopped to book profits, rebalance portfolios, or cut losses in panic.

**See it on the terminal:** [SIP and AUM](/economy/)

---

## Check Yourself

**1. If the mutual fund industry reports 60 lakh new SIP registrations and 30 lakh discontinuations in a month, what is the SIP stoppage ratio?**

- **A.** 25%
- **B.** 50%
- **C.** 75%
- **D.** 100%

<details><summary>Show answer</summary>

**B. 50%** — The SIP stoppage ratio is calculated as discontinuations divided by new registrations: (30 lakh ÷ 60 lakh) × 100 = 50%.

</details>

**2. Which of the following events triggers an official SIP discontinuation in AMFI reporting?**

- **A.** A single missed monthly bank debit due to insufficient balance
- **B.** A temporary portfolio switch between two equity funds
- **C.** Three consecutive failed monthly debit cycles
- **D.** An investor viewing their portfolio without transacting

<details><summary>Show answer</summary>

**C. Three consecutive failed monthly debit cycles** — Under industry standard practices, an SIP mandate is automatically cancelled and counted as discontinued when bank debits fail for three consecutive months.

</details>

**3. Why might total monthly SIP rupee collections rise even if the SIP stoppage ratio increases?**

- **A.** New registrations always contribute less than older registrations
- **B.** Existing accounts may step up their monthly contribution amounts or new accounts may carry higher average ticket sizes
- **C.** Discontinued accounts continue to generate fresh monthly debits
- **D.** Mutual funds legally convert stopped SIP accounts into lump-sum investments

<details><summary>Show answer</summary>

**B. Existing accounts may step up their monthly contribution amounts or new accounts may carry higher average ticket sizes** — Account counts do not reflect ticket sizes. If surviving investors increase their contributions via step-up facilities or new registrations bring larger rupee amounts, collections can climb despite higher account churn.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Systematic Investment Plan (SIP)](/glossary/#systematic-investment-plan) · [SIP Stoppage Ratio](/glossary/#sip-stoppage-ratio) · [Association of Mutual Funds in India (AMFI)](/glossary/#association-of-mutual-funds-in-india) · [Registrar and Transfer Agent (RTA)](/glossary/#registrar-and-transfer-agent) · [Mandate](/glossary/#mandate) · [Folio](/glossary/#folio)
