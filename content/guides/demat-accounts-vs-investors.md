---
title: "Demat Accounts Are Not Investors: Duplicates, Dormant Accounts and Active Users"
slug: "demat-accounts-vs-investors"
description: "Why demat counts rise faster than the number of individual investors, how duplicates and dormancy distort headlines, and how to measure real market participation."
canonical: "https://markets.fundyourfreedom.in/guides/demat-accounts-vs-investors/"
domain: "data"
track: "Mutual Fund Industry Data"
level: "applied"
prerequisites: []
also_covers: ["NSDL & CDSL Demat Account Counts", "Duplicate & Dormant Demat Accounts", "Active vs Total Demat Users"]
terminal_section: "Investor participation"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# Demat Accounts Are Not Investors: Duplicates, Dormant Accounts and Active Users

*By the end of this guide, you will know why demat account counts are not unique investors, how duplicates and dormancy arise, and which numbers reveal genuine participation.*

Dev glances at the morning financial paper. "Another massive milestone: demat accounts crossed a huge round number this month." His colleague Meera sips her cutting chai. "That sounds impressive, Dev, but how many distinct human beings actually opened them?"

A demat account is an electronic ledger entry, not a person. When one individual opens three discount broker apps, three accounts appear in the headline.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="The Investor Participation Funnel">
  <title>The Investor Participation Funnel</title>
  <desc>How gross demat accounts narrow down to genuine active market participants.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="demat-accounts-vs-investors-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="demat-accounts-vs-investors-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="demat-accounts-vs-investors-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="demat-accounts-vs-investors-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="demat-accounts-vs-investors-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="demat-accounts-vs-investors-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#demat-accounts-vs-investors-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#demat-accounts-vs-investors-en__blurShadow)"/>
  </g>

  <g id="demat-accounts-vs-investors-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">The Investor Participation Funnel</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Gross Demat</text><text x="375" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Accounts</text><text x="375" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Every account registered</text><text x="375" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">with NSDL or CDSL across</text><text x="375" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">all brokers.</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Unique PANs</text><text x="765" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Duplicates stripped out</text><text x="765" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">when one individual holds</text><text x="765" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">accounts at multiple</text><text x="765" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">brokers.</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Funded Accounts</text><text x="1155" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Accounts holding non-zero</text><text x="1155" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">balances of shares, ETFs,</text><text x="1155" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">or bonds.</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Active Traded</text><text x="1545" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Accounts (NSE/BSE…</text><text x="1545" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Accounts with at least</text><text x="1545" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">one transaction executed</text><text x="1545" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">in the trailing 12</text><text x="1545" y="645" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">months.</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How gross demat accounts narrow down to genuine active market participants.</figcaption>
</figure>

## One Person, Multiple Passbooks

**A demat account holds securities in electronic form, but a single investor can open as many demat accounts as they like across different depository participants.** Just as you might hold savings accounts in three different banks, an investor often opens multiple demat accounts to test different brokers, separate trading from long-term investing, or chase introductory offers.

Each account gets counted by the depositories. The total tally tracks accounts, not unique Permanent Account Numbers (PANs). When an individual with one account opens two new broker accounts to access different charting tools, the national tally climbs by two, while the count of citizens participating in capital markets remains unchanged.

---

## The Leaky Funnel: From Total to Active

**Every registry follows a steep drop-off between registered accounts, funded accounts, and active users.** Looking only at the top headline creates an illusion of widespread everyday activity.

Consider an illustrative pool of 100 opened demat accounts (*illustration only*):

| Funnel Stage | Count | Description |
| --- | --- | --- |
| Total accounts created | 100 | Every account ever opened and not formally closed |
| Unique PANs | 60 | Distinct individuals after deduplicating accounts |
| Funded holdings | 40 | Accounts with at least one share or mutual fund unit |
| Active in last 12 months | 25 | Traded or transacted at least once during the year |
| Monthly active participants | 12 | Regular users participating in any given month |

In this example, 100 headline accounts boil down to roughly 60 distinct people, and barely 12 transacting regularly. The headline figure exaggerates regular market participation by several multiples.

---

## Demat vs Folio: A Crucial Distinction

**A demat account is a centralized vault for stocks, bonds, and ETFs, whereas a mutual fund folio is an account number managed directly by an asset management company.** Mutual fund investors who buy units directly through fund houses often hold multiple folios without having a demat account at all.

When mutual fund industry releases announce record folio additions, the same duplication math applies. One investor doing five monthly systematic investment plans across three fund houses holds at least three distinct folios, and often five. Adding demat totals to folio totals creates severe double-counting, because millions of investors hold both.

---

## How the Number Is Made

**National demat account counts are aggregated monthly from two central depositories: National Securities Depository Limited (NSDL) and Central Depository Services (India) Limited (CDSL).** Both depositories report gross account tallies to the Securities and Exchange Board of India (SEBI), which publishes monthly bulletins.

These monthly releases report gross openings and cumulative totals. Closures are subtracted, but inactive or zero-balance accounts remain on the ledger indefinitely until an investor explicitly pays fees or files a formal closure request. Separately, stock exchanges report active client counts based on Unique Client Codes (UCC) that traded at least once in the trailing twelve months, providing a truer snapshot of active retail engagement.

---

## What Account Counts Cannot Tell You

- **Cumulative inertia.** Demat numbers almost never shrink rapidly because opening an account takes five minutes on an app, but formally closing one requires clearing balances and submitting signed requests.
- **App-switching inflation.** An active investor moving from an older full-service broker to a low-cost discount broker adds a new account without adding a new investor to the country.
- **Zero-balance dormancy.** Millions of accounts opened for single initial public offerings (IPOs) sit entirely empty once shares are sold or allotment fails.
- **The demographic leap.** Assuming that high account growth means household financialization has doubled confuses friction-free digital onboarding with permanent shifts in household savings.

---

## Back to the Office

Meera points at the headline on Dev's phone. "If you have two broker apps and I have three, that headline counts us as five investors." Dev laughs. "And if we don't place a trade this month, we are counted as active growth anyway."

---

## One Question to Keep

*When a headline celebrates record demat growth, are you looking at accounts, unique citizens, or active traders?*

**Honest reflection:** While demat account counts show how easily platforms can onboard users, they cannot reveal how many households hold meaningful wealth in the market or whether new users will stay after their first downturn.

**See it on the terminal:** [Investor participation](/economy/)

---

## Check Yourself

**1. If an investor opens accounts with two different online brokers using the same PAN, how is this reflected in depository data?**

- **A.** As one single demat account because the PAN is unique
- **B.** As two distinct demat accounts
- **C.** The second account is rejected by the depository
- **D.** As a joint folio

<details><summary>Show answer</summary>

**B. As two distinct demat accounts** — Depositories count total accounts registered with depository participants. A single PAN can be associated with multiple demat accounts across different brokers.

</details>

**2. What metric provides the best gauge of regular stock market participation rather than mere account openings?**

- **A.** Cumulative demat accounts reported by depositories
- **B.** Total folio count reported by asset management companies
- **C.** Active client count with trades in the trailing 12 months reported by exchanges
- **D.** Gross new accounts opened in the latest calendar quarter

<details><summary>Show answer</summary>

**C. Active client count with trades in the trailing 12 months reported by exchanges** — Active client counts (tracked via Unique Client Codes with transactions in the trailing twelve months) filter out dormant, duplicate, and zero-balance accounts.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Demat Account](/glossary/#demat-account) · [NSDL](/glossary/#nsdl) · [CDSL](/glossary/#cdsl) · [Depository Participant](/glossary/#depository-participant) · [Folio](/glossary/#folio) · [Unique Client Code](/glossary/#unique-client-code)
