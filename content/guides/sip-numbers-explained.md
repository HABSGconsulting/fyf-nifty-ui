---
title: "The Four ‘SIP Numbers’: Contributions, Accounts, Registrations and SIP AUM"
slug: "sip-numbers-explained"
description: "Why 'SIP data' combines four distinct metrics—contributions, accounts, registrations, and AUM—and how to identify which number answers which question."
canonical: "https://markets.fundyourfreedom.in/guides/sip-numbers-explained/"
domain: "data"
track: "Mutual Fund Industry Data"
level: "applied"
prerequisites: []
also_covers: ["Monthly SIP Inflows vs SIP AUM", "Contributing vs Outstanding SIP Accounts", "Decoding AMFI SIP Headlines"]
terminal_section: "SIP and AUM"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# The Four ‘SIP Numbers’: Contributions, Accounts, Registrations and SIP AUM

*By the end of this guide, you will know the four distinct metrics published in monthly SIP reports, how to tell fresh cash flow apart from accumulated assets, and which number answers your specific question.*

Dev reads the business paper over morning filter coffee: "SIP collections hit another record." His colleague Meera leans over. "Does that mean more people joined, or the market went up, or existing investors just put in more?"

Dev pauses. "The headline only gives one rupee number."

Financial headlines treat "SIP" as a single trend, but industry releases report four completely different metrics that answer four separate questions.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="The Four SIP Metrics at a Glance">
  <title>The Four SIP Metrics at a Glance</title>
  <desc>How the four published monthly SIP metrics capture different aspects of mutual fund activity.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="sip-numbers-explained-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="sip-numbers-explained-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="sip-numbers-explained-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="sip-numbers-explained-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="sip-numbers-explained-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="sip-numbers-explained-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#sip-numbers-explained-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#sip-numbers-explained-en__blurShadow)"/>
  </g>

  <g id="sip-numbers-explained-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">The Four SIP Metrics at a Glance</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.45s;"><rect x="210" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><rect x="210" y="290" width="710" height="82" rx="24" fill="#0F766E" fill-opacity="0.14"/><text x="565" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#0F766E"></text><circle cx="258" cy="432" r="7" fill="#0F766E"/><text x="282" y="440" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Monthly Contribution: Measures fresh monthly</text><circle cx="258" cy="518" r="7" fill="#0F766E"/><text x="282" y="526" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">SIP AUM: Measures total accumulated investor</text><circle cx="258" cy="604" r="7" fill="#0F766E"/><text x="282" y="612" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Outstanding Accounts: Shows the total pool o</text><circle cx="258" cy="690" r="7" fill="#0F766E"/><text x="282" y="698" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Registrations vs Stoppages: Reveals underlyi</text></g>
    <g class="svga-btn" style="animation-delay:0.80s;"><rect x="1000" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><rect x="1000" y="290" width="710" height="82" rx="24" fill="#C2410C" fill-opacity="0.14"/><text x="1355" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#C2410C"></text><circle cx="1048" cy="432" r="7" fill="#C2410C"/><text x="1072" y="440" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Monthly Contribution: Ignores redemptions an</text><circle cx="1048" cy="518" r="7" fill="#C2410C"/><text x="1072" y="526" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">SIP AUM: Dominated by broad stock market pri</text><circle cx="1048" cy="604" r="7" fill="#C2410C"/><text x="1072" y="612" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Outstanding Accounts: Counts mutual fund fol</text><circle cx="1048" cy="690" r="7" fill="#C2410C"/><text x="1072" y="698" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Registrations vs Stoppages: Does not show wh</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How the four published monthly SIP metrics capture different aspects of mutual fund activity.</figcaption>
</figure>

## The Four Lenses: Flow, Count, Churn, and Stock

**A regular investing habit creates four distinct measurements that answer different questions.** When investors use a Systematic Investment Plan (SIP), they invest a fixed amount at set intervals. Mutual fund industry summaries track four separate metrics:

- **Monthly SIP Contributions (Flow):** The fresh cash deposited through active SIP mandates during that calendar month.
- **Outstanding SIP Accounts (Count):** The total number of active SIP folios registered to deduct money.
- **New vs Discontinued Registrations (Churn):** How many new mandates started during the month versus how many ended or were stopped.
- **SIP AUM (Stock):** The total accumulated market value of all investments built through SIPs over time.

Confusing a flow (monthly cash) with a stock (total assets) is the most common reading mistake.

---

## Reading Flows vs Stock: Contributions and AUM

**Monthly contributions measure fresh savings coming through the door, while SIP AUM measures the wealth currently sitting in the room.** Think of a water tank. Monthly contribution is the tap adding water each month. SIP Assets Under Management (AUM) is the total water level inside the tank.

Suppose investors contribute ₹20,000 crore in fresh SIP instalments in a month (*illustration only*). That is a flow. Meanwhile, the total value of all past SIP holdings might stand at ₹12,00,000 crore. If market prices drop 5% that month, the total SIP AUM can shrink by ₹60,000 crore even while monthly contributions reach a record high.

| Metric | Type | What It Answers | Example (*illustration only*) |
| --- | --- | --- | --- |
| Monthly Contribution | Flow (₹) | How much fresh money arrived this month? | ₹20,000 crore |
| SIP AUM | Stock (₹) | What is the total market value of all past units? | ₹12,00,000 crore |

A record monthly contribution does not mean investor wealth grew, because market movements affect existing assets far more than thirty days of fresh savings.

---

## Accounts vs Churn: Active Folios and Registrations

**The number of SIP accounts does not equal the number of individual investors, and net growth depends on cancellations.** Fund records count folios, not unique individuals. One person might run three separate SIPs across different schemes. That registers as three accounts, not three investors.

Furthermore, total account numbers only climb if new sign-ups exceed cancellations. In any given month (*illustration only*):

- **New registrations:** Suppose 40 lakh new mandates are registered.
- **Discontinued mandates:** Suppose 25 lakh mandates end or are stopped.
- **Net addition:** 40 lakh − 25 lakh = 15 lakh net new active accounts.

Tracking both additions and discontinuations reveals investor behavior. A strong headline for new registrations can hide rising cancellations during volatile periods.

---

## How the Number Is Made

**The Association of Mutual Funds in India (AMFI) compiles and releases these figures every month from reports submitted by all registered Asset Management Companies (AMCs).**

AMFI releases this data within the first ten business days of each month. Because the figures are aggregated from official registrar logs (such as CAMS and KFintech), top-line monthly contribution revisions are rare and minor. Industry standards define when a failed debit becomes a discontinued mandate.

---

## What the SIP Numbers Cannot Tell You

- **Unique human participation.** SIP accounts track folios, not unique tax identifiers. A surge in accounts often means existing investors added schemes, not that millions of new citizens began investing.
- **Net cash retention.** Monthly contributions measure gross money coming in. They do not show redemptions withdrawn from those same SIP folios during the month.
- **Investor discipline versus market prices.** A rising SIP AUM can simply reflect an equity market rally rather than disciplined investor habits, while falling AUM can conceal aggressive dip buying.
- **Future mandate reliability.** Registering an SIP shows intention; it does not ensure future monthly debits will clear without bank rejections or pauses.

---

## Back to the Filter Coffee

Dev traces the table on his phone. "So the record headline was just the monthly inflow tap," he says.

Meera nods. "It tells us fresh cash arrived this month. To see if total wealth grew or if investors are cancelling, we have to check AUM and discontinuations."

Dev folds the paper. "One term, four different dials."

---

## One Question to Keep

*When an SIP headline announces a record, is it measuring fresh cash entering the door, or the market value of what is already inside?*

**Honest reflection:** While SIP figures describe industry-wide volumes, registrations, and aggregate asset values, they cannot predict individual fund performance or determine whether an SIP fits your personal financial situation.

**See it on the terminal:** [SIP and AUM](/economy/)

---

## Check Yourself

**1. What does the monthly 'SIP Contribution' figure published by AMFI represent?**

- **A.** The total market value of all mutual fund holdings owned through SIPs
- **B.** The gross fresh money invested via SIP mandates during that specific month
- **C.** The net money left after deducting all monthly mutual fund redemptions
- **D.** The total number of individual investors who own an active mutual fund folio

<details><summary>Show answer</summary>

**B. The gross fresh money invested via SIP mandates during that specific month** — Monthly SIP contributions measure the gross fresh cash flow coming into schemes through active SIP mandates during that calendar month. It does not deduct redemptions or measure total accumulated wealth.

</details>

**2. Why can total SIP AUM decline in a month where monthly SIP contributions hit a record high?**

- **A.** AMFI excludes equity funds whenever monthly inflows exceed expectations
- **B.** Banks cancel all registered mandates when contribution amounts increase
- **C.** A market decline can reduce the value of existing assets far more than fresh monthly inflows add
- **D.** A single investor is legally barred from running more than one active folio at a time

<details><summary>Show answer</summary>

**C. A market decline can reduce the value of existing assets far more than fresh monthly inflows add** — SIP AUM is the total accumulated stock of wealth. Because the total stock is vastly larger than thirty days of fresh contributions, an overall drop in market prices reduces total AUM by more than fresh monthly inflows can add.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Systematic Investment Plan](/glossary/#systematic-investment-plan) · [SIP Inflow](/glossary/#sip-inflow) · [SIP AUM](/glossary/#sip-aum) · [Folio](/glossary/#folio) · [AMFI](/glossary/#amfi)
