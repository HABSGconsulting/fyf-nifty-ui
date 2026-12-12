---
title: "Passive Funds and ETFs: Tracking an Index"
slug: "passive-funds-and-etfs"
description: "How index funds and ETFs mirror a benchmark, how they differ in trading and structure, and what tracking error reveals about replication quality."
lang: "en"
---

# Passive Funds and ETFs: Tracking an Index

*By the end of this guide, you will understand how index funds and ETFs mirror the market, how they differ in day-to-day operation, and why tracking error matters.*

Dev looks at two products on his screen. "Both track the same fifty-stock index," he says to Priya, "yet one trades like a share with changing prices all day, while the other only gets one price at market close." Priya checks the performance column. "And neither gave the exact return of the index itself."

If both products merely mirror the exact same benchmark, why do their mechanics differ, and why does neither mirror it perfectly?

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

- **Zero tracking error is impossible.** Deducting even a minimal annual management fee guarantees that a passive fund will deliver less than its gross index over time.
- **ETF screen prices can detach from NAV.** In thinly traded ETFs, the real-time bid-ask quote on the exchange can sit above or below the actual value of underlying shares, creating unexpected entry or exit costs.
- **Low cost does not mean low volatility.** A low-cost index vehicle simply removes manager risk; it absorbs every single drop and spike of the broader equity market with zero shielding.

Dev glances back at his screen. "So the index fund gives me simple end-of-day NAV without a demat account, while the ETF lets me buy during the session but adds brokerage and spread costs." Priya nods. "And neither will equal the benchmark exactly, because fees, cash buffers, and friction always leave a small footprint."

When picking a passive vehicle, is the real drag coming from the stated expense ratio or from the invisible friction of tracking difference and trading spreads?

Passive funds replicate the broad market cheaply and transparently, but they leave your capital fully exposed to systemic downturns while steadily lagging the benchmark by the cost of running the fund.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" style="width:100%;height:auto;display:block;border-radius:14px;">
<rect x="16" y="16" width="928" height="508" rx="18" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="1.5"/>
  <text x="480.0" y="58.0" fill="#1E293B" font-size="24" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="title"><tspan x="480.0" dy="0.0">Index Funds vs ETFs Comparison</tspan></text>
  
<rect x="52.0" y="102.0" width="416.0" height="394.0" rx="14" fill="#FBF8F3" stroke="#0F766E" stroke-width="2"/>
  <rect x="52.0" y="102.0" width="416.0" height="52" rx="14" fill="#0F766E" fill-opacity="0.13"/>
  <text x="260.0" y="130.0" fill="#0F766E" font-size="17" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="260.0" dy="0.0">Side A</tspan></text>
  <circle cx="76.0" cy="179.0" r="4" fill="#0F766E"/>
  <text x="90.0" y="184.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="90.0" dy="0.0">Trading Mechanism: End-of-day single NAV</tspan><tspan x="90.0" dy="18.9">from fund house</tspan></text>
  <circle cx="76.0" cy="237.0" r="4" fill="#0F766E"/>
  <text x="90.0" y="242.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="90.0" dy="0.0">Account Requirement: Standard mutual fund</tspan><tspan x="90.0" dy="18.9">folio (no demat needed)</tspan></text>
  <circle cx="76.0" cy="295.0" r="4" fill="#0F766E"/>
  <text x="90.0" y="300.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="90.0" dy="0.0">Hidden Friction: Cash buffer drag and</tspan><tspan x="90.0" dy="18.9">standard exit loads</tspan></text>
  <circle cx="76.0" cy="353.0" r="4" fill="#0F766E"/>
  <text x="90.0" y="358.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="90.0" dy="0.0">Systematic SIP: Seamless rupee-based</tspan><tspan x="90.0" dy="18.9">recurring debits</tspan></text>
  <rect x="492.0" y="102.0" width="416.0" height="394.0" rx="14" fill="#FBF8F3" stroke="#C2410C" stroke-width="2"/>
  <rect x="492.0" y="102.0" width="416.0" height="52" rx="14" fill="#C2410C" fill-opacity="0.13"/>
  <text x="700.0" y="130.0" fill="#C2410C" font-size="17" font-weight="800" text-anchor="middle" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-heading"><tspan x="700.0" dy="0.0">Side B</tspan></text>
  <circle cx="516.0" cy="179.0" r="4" fill="#C2410C"/>
  <text x="530.0" y="184.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="530.0" dy="0.0">Trading Mechanism: Intraday exchange</tspan><tspan x="530.0" dy="18.9">trading at market price</tspan></text>
  <circle cx="516.0" cy="237.0" r="4" fill="#C2410C"/>
  <text x="530.0" y="242.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="530.0" dy="0.0">Account Requirement: Demat and trading</tspan><tspan x="530.0" dy="18.9">account required</tspan></text>
  <circle cx="516.0" cy="295.0" r="4" fill="#C2410C"/>
  <text x="530.0" y="300.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="530.0" dy="0.0">Hidden Friction: Bid-ask spread and broker</tspan><tspan x="530.0" dy="18.9">commissions</tspan></text>
  <circle cx="516.0" cy="353.0" r="4" fill="#C2410C"/>
  <text x="530.0" y="358.0" fill="#1E293B" font-size="14" font-weight="600" text-anchor="start" font-family="'Noto Sans Devanagari', 'Nirmala UI', Inter, system-ui, -apple-system, sans-serif" data-role="card-bullet"><tspan x="530.0" dy="0.0">Systematic SIP: Requires broker-specific</tspan><tspan x="530.0" dy="18.9">stock SIPs in whole units</tspan></text>
</svg>

*Comparing structural mechanics between Index Funds and ETFs.*
