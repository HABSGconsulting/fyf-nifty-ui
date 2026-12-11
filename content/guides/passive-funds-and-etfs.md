---
title: "Passive Funds and ETFs: Tracking an Index"
slug: "passive-funds-and-etfs"
description: "How index funds and ETFs mirror a benchmark, how they differ in trading and structure, and what tracking error reveals about replication quality."
canonical: "https://markets.fundyourfreedom.in/guides/passive-funds-and-etfs/"
domain: "concepts"
track: "Mutual Fund Basics"
level: "foundation"
prerequisites: []
also_covers: ["Index Funds vs ETFs in India", "Tracking Error and Tracking Difference", "Low-Cost Passive Investing"]
terminal_section: "Guides Hub"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# Passive Funds and ETFs: Tracking an Index

*By the end of this guide, you will understand how index funds and ETFs mirror the market, how they differ in day-to-day operation, and why tracking error matters.*

Dev looks at two products on his screen. "Both track the same fifty-stock index," he says to Priya, "yet one trades like a share with changing prices all day, while the other only gets one price at market close." Priya checks the performance column. "And neither gave the exact return of the index itself."

If both products merely mirror the exact same benchmark, why do their mechanics differ, and why does neither mirror it perfectly?

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Index Funds vs ETFs Comparison">
  <title>Index Funds vs ETFs Comparison</title>
  <desc>Comparing structural mechanics between Index Funds and ETFs.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="passive-funds-and-etfs-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="passive-funds-and-etfs-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="passive-funds-and-etfs-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="passive-funds-and-etfs-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="passive-funds-and-etfs-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="passive-funds-and-etfs-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#passive-funds-and-etfs-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#passive-funds-and-etfs-en__blurShadow)"/>
  </g>

  <g id="passive-funds-and-etfs-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Index Funds vs ETFs Comparison</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.45s;"><rect x="210" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><rect x="210" y="290" width="710" height="82" rx="24" fill="#0F766E" fill-opacity="0.14"/><text x="565" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#0F766E"></text><circle cx="258" cy="432" r="7" fill="#0F766E"/><text x="282" y="440" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Trading Mechanism: End-of-day single NAV fro</text><circle cx="258" cy="518" r="7" fill="#0F766E"/><text x="282" y="526" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Account Requirement: Standard mutual fund fo</text><circle cx="258" cy="604" r="7" fill="#0F766E"/><text x="282" y="612" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Hidden Friction: Cash buffer drag and standa</text><circle cx="258" cy="690" r="7" fill="#0F766E"/><text x="282" y="698" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Systematic SIP: Seamless rupee-based recurri</text></g>
    <g class="svga-btn" style="animation-delay:0.80s;"><rect x="1000" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><rect x="1000" y="290" width="710" height="82" rx="24" fill="#C2410C" fill-opacity="0.14"/><text x="1355" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#C2410C"></text><circle cx="1048" cy="432" r="7" fill="#C2410C"/><text x="1072" y="440" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Trading Mechanism: Intraday exchange trading</text><circle cx="1048" cy="518" r="7" fill="#C2410C"/><text x="1072" y="526" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Account Requirement: Demat and trading accou</text><circle cx="1048" cy="604" r="7" fill="#C2410C"/><text x="1072" y="612" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Hidden Friction: Bid-ask spread and broker c</text><circle cx="1048" cy="690" r="7" fill="#C2410C"/><text x="1072" y="698" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="700" fill="#1E293B">Systematic SIP: Requires broker-specific sto</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">Comparing structural mechanics between Index Funds and ETFs.</figcaption>
</figure>

## Replicating the Basket

**Passive investing does not try to outsmart the market; it buys the basket that defines it.** An active manager picks winning companies and drops lagging ones. A passive fund simply holds the constituents of an index in their exact proportions. If a company carries an 8% weight in the index, the fund allocates 8% of its assets to that company.

Because no research team is paid to forecast earnings or select individual winners, passive vehicles charge substantially lower management fees than active funds. The objective is never outperformance. Success means matching the index as closely and cheaply as possible.

---

## Two Vehicles, One Destination

**Index funds and Exchange-Traded Funds (ETFs) follow identical rules inside, but they meet investors through different doors.** An index fund is a standard mutual fund. You purchase units directly from the fund house at the single Net Asset Value (NAV) declared at the end of the trading day. You do not need a demat account to hold standard index fund units.

An ETF trades on the stock exchange during market hours just like an individual stock. You buy and sell ETF units through a broker at real-time market prices, which requires a demat and trading account.

| Feature | Index Fund | Exchange-Traded Fund (ETF) | 
| --- | --- | --- |
| Where bought | Fund house or mutual fund platform | Stock exchange via broker |
| Account needed | Standard mutual fund account | Demat and trading account |
| Pricing | Single NAV set at market close | Real-time price throughout the day |
| Execution cost | Expense ratio only | Expense ratio + brokerage + bid-ask spread |
| Minimum purchase | Rupee amount (e.g. ₹500) | Whole units at prevailing market price |

*For the curious: ETFs rely on market makers called Authorised Participants who create and redeem large unit blocks directly with the fund house to keep the trading price aligned with actual portfolio value.*

---

## Tracking Difference vs Tracking Error

**A passive fund never delivers the exact return of its underlying index.** Two separate metrics measure this gap:

- **Tracking Difference.** The simple point-to-point gap between the fund's return and the benchmark's return over a chosen period. If an index rises 12.0% in an illustrative year and a fund delivers 11.6%, the tracking difference is −0.4 percentage points.
- **Tracking Error.** The consistency of that gap day by day, measured as the standard deviation of daily return differences. A fund could end the year with a tiny tracking difference while swinging wildly around the index on individual days, producing a high tracking error.

Three structural forces cause these gaps. First, the total expense ratio deducted daily by the fund house creates a steady drag. Second, funds must hold a small cushion of cash to handle sudden investor redemptions, leaving a tiny fraction uninvested during market rallies. Third, when the underlying index rebalances, buying and selling constituent shares incurs unavoidable transaction costs and price friction.

---

## Where the Mirror Distorts

- **Zero tracking error is impossible.** Deducting even a minimal annual management fee guarantees that a passive fund will deliver less than its gross index over time.
- **ETF screen prices can detach from NAV.** In thinly traded ETFs, the real-time bid-ask quote on the exchange can sit above or below the actual value of underlying shares, creating unexpected entry or exit costs.
- **Low cost does not mean low volatility.** A low-cost index vehicle simply removes manager risk; it absorbs every single drop and spike of the broader equity market with zero shielding.

---

## Back to the Screen

Dev glances back at his screen. "So the index fund gives me simple end-of-day NAV without a demat account, while the ETF lets me buy during the session but adds brokerage and spread costs." Priya nods. "And neither will equal the benchmark exactly, because fees, cash buffers, and friction always leave a small footprint."

---

## One Question to Keep

*When picking a passive vehicle, is the real drag coming from the stated expense ratio or from the invisible friction of tracking difference and trading spreads?*

**Honest reflection:** Passive funds replicate the broad market cheaply and transparently, but they leave your capital fully exposed to systemic downturns while steadily lagging the benchmark by the cost of running the fund.

---

## Check Yourself

**1. What is the primary difference between tracking difference and tracking error?**

- **A.** Tracking difference measures the net return gap over a period, whereas tracking error measures the volatility of daily return gaps.
- **B.** Tracking difference applies only to ETFs, whereas tracking error applies only to index mutual funds.
- **C.** Tracking difference includes management fees, whereas tracking error ignores all fund expenses entirely.
- **D.** Tracking difference predicts future gains, whereas tracking error reflects past manager skill.

<details><summary>Show answer</summary>

**A. Tracking difference measures the net return gap over a period, whereas tracking error measures the volatility of daily return gaps.** — Tracking difference is the total net return gap over a specific window, while tracking error measures the day-to-day volatility or standard deviation of that divergence.

</details>

**2. Why does a passive fund naturally deliver a return lower than its benchmark index over a multi-year period?**

- **A.** Fund houses are legally mandated to keep half their assets in government debt securities.
- **B.** Unavoidable management fees, cash drag, and trading friction create a steady subtractive drag against the gross index.
- **C.** Passive fund managers deliberately sell shares early to avoid benchmark volatility.
- **D.** Index providers charge an annual intellectual property fine directly against the fund NAV.

<details><summary>Show answer</summary>

**B. Unavoidable management fees, cash drag, and trading friction create a steady subtractive drag against the gross index.** — A gross benchmark index has zero costs, zero cash drag, and zero friction. A real-world fund incurs ongoing expenses, holds minor cash buffers for redemptions, and pays trading costs when rebalancing.

</details>

**3. Which investor setup is strictly necessary to purchase units of an Exchange-Traded Fund (ETF)?**

- **A.** A physical application submitted at an exchange counter.
- **B.** A demat and trading account with a registered stockbroker.
- **C.** A special institutional registration with market regulators.
- **D.** A separate banking mandate dedicated exclusively to exchange derivatives.

<details><summary>Show answer</summary>

**B. A demat and trading account with a registered stockbroker.** — Because ETFs trade on the stock exchange during market hours, investors must hold an active demat and trading account to buy or sell units.

</details>

**4. An investor sees an ETF quoting a price higher than its underlying real-time NAV on the exchange screen. What does this gap represent?**

- **A.** A dividend distribution scheduled for the next business morning.
- **B.** A trading premium caused by supply and demand imbalances and bid-ask spreads on the exchange.
- **C.** An automatic reduction in the fund house's annual expense ratio.
- **D.** A regulatory penalty charged to the underlying index constituents.

<details><summary>Show answer</summary>

**B. A trading premium caused by supply and demand imbalances and bid-ask spreads on the exchange.** — When an ETF trades at a price different from its underlying net asset value, it is trading at a premium or discount driven by exchange liquidity and bid-ask friction.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Index Fund](/glossary/#index-fund) · [Exchange-Traded Fund](/glossary/#exchange-traded-fund) · [Net Asset Value](/glossary/#net-asset-value) · [Tracking Error](/glossary/#tracking-error) · [Tracking Difference](/glossary/#tracking-difference) · [Expense Ratio](/glossary/#expense-ratio)
