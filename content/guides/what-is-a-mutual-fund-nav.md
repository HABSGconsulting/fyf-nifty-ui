---
title: "What a Mutual Fund Is: Units, NAV and the Structure"
slug: "what-is-a-mutual-fund-nav"
description: "How a mutual fund pools money, divides ownership into units, calculates Net Asset Value, and separates custody from management."
canonical: "https://markets.fundyourfreedom.in/guides/what-is-a-mutual-fund-nav/"
domain: "concepts"
track: "Mutual Fund Basics"
level: "foundation"
prerequisites: []
also_covers: ["Net Asset Value (NAV) Explained", "Mutual Fund Units & AUM", "AMC, Trustee and Custodian Structure"]
terminal_section: "Guides Hub"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# What a Mutual Fund Is: Units, NAV and the Structure

*By the end of this guide, you will know how a mutual fund pools capital into units, how NAV is calculated, and how the trust structure protects your ownership.*

Over morning tea, Tushar looks at an account statement. "This mutual fund has an NAV of ₹20, while another fund is at ₹200," he says. "The ₹20 fund is much cheaper, so it must have more room to grow." Ritu pauses with her cup. "A fund is not a company stock, Tushar. ₹20 just tells you what a single slice is worth today, not whether it is a bargain."

A mutual fund does not trade like a discounted commodity. Treating its price per unit like a company share price confuses a fund's accounting slice with its underlying value.

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="The Lifecycle of Mutual Fund Capital">
  <title>The Lifecycle of Mutual Fund Capital</title>
  <desc>How investor capital moves through the mutual fund trust structure to generate units and NAV.</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="what-is-a-mutual-fund-nav-en__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="what-is-a-mutual-fund-nav-en__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="what-is-a-mutual-fund-nav-en__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="what-is-a-mutual-fund-nav-en__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="what-is-a-mutual-fund-nav-en__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="what-is-a-mutual-fund-nav-en__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#what-is-a-mutual-fund-nav-en__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#what-is-a-mutual-fund-nav-en__blurShadow)"/>
  </g>

  <g id="what-is-a-mutual-fund-nav-en__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">The Lifecycle of Mutual Fund Capital</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Pooling</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">Investors pool money into</text><text x="375" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">a common trust scheme,</text><text x="375" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">receiving units</text><text x="375" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">proportionate to their</text><text x="375" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">capital.</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Independent</text><text x="765" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Custody</text><text x="765" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Securities are held by an</text><text x="765" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">independent custodian,</text><text x="765" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">while the AMC manages</text><text x="765" y="645" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">investment choices.</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Portfolio</text><text x="1155" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">Valuation</text><text x="1155" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">At market close, total</text><text x="1155" y="573" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">assets are valued and</text><text x="1155" y="603" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">operational liabilities</text><text x="1155" y="633" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">are deducted to find net</text><text x="1155" y="663" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">assets.</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">NAV Striking</text><text x="1545" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Net assets are divided by</text><text x="1545" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">total units outstanding</text><text x="1545" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">to establish the day&#x27;s</text><text x="1545" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">official per-unit price.</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">How investor capital moves through the mutual fund trust structure to generate units and NAV.</figcaption>
</figure>

## Pooling Capital and Issuing Units

**A mutual fund is an investment trust that collects money from thousands of individuals to purchase a shared basket of securities.** When you invest ₹10,000, you are not buying a separate miniature basket of shares or bonds. Instead, your money joins a single, massive pool called Assets Under Management (AUM).

To track who owns what, the fund divides this collective pool into identical portions called **units**. Every unit holds an equal claim on every asset and cash balance inside the scheme. If you own 500 units out of a fund that has issued 5,000 units in total, your ownership stake is exactly one-tenth of the entire collective basket (*illustration only*).

---

## How Net Asset Value (NAV) Is Calculated

**Net Asset Value is the exact market value of one unit after settling all operational dues and management fees.** Unlike stocks that fluctuate minute by minute on an exchange, an open-ended mutual fund calculates one single NAV at the end of every business day after markets close.

The accounting arithmetic follows three steps (*illustration only*):

| Item | Value in Pool |
| --- | --- |
| Total market value of portfolio assets | ₹1,05,000 |
| Liabilities, audit fees, and operational expenses | ₹5,000 |
| Net Assets of the Fund | **₹1,00,000** |
| Total units issued to investors | 5,000 units |
| **Net Asset Value per unit (₹1,00,000 ÷ 5,000)** | **₹20** |

If you invest ₹10,000 on this day, the fund divides your capital by the ₹20 NAV to allot you 500 units. If the value of the portfolio shares rises to ₹1,20,000 tomorrow while liabilities remain steady, the NAV expands, lifting the market value of your 500 units without you needing to do anything.

*For the curious: NAV does not rise because more buyers show up to purchase fund units. New purchases simply add fresh cash and create new units at the existing NAV, keeping per-unit value unchanged.*

---

## The Three-Tier Trust Structure

**Mutual funds in India are built as trusts to ensure that the people managing your money never physically hold your money.** This ring-fences your wealth through a legal division of responsibilities:

- **The Sponsor and Board of Trustees.** The sponsor creates the trust. The trustees hold fiduciary duty; their sole legal job is to ensure the scheme operates strictly in the unitholders' best interest.
- **The Asset Management Company (AMC).** This is the operational firm hired by the trustees. Portfolio managers and analysts work here to make day-to-day buy and sell decisions.
- **The Custodian.** An independent entity registered with the market regulator that physically or electronically holds all securities and cash. The AMC tells the custodian what to buy or sell, but the AMC cannot reach into the vault and withdraw your assets.

---

## Where NAV and Fund Mechanics Mislead

- **NAV is not a valuation metric.** A fund with an NAV of ₹10 is not cheaper than a fund with an NAV of ₹100. If both funds hold identical portfolios that gain 10%, a ₹10,000 investment in either fund earns exactly ₹1,000 in gain.
- **AUM does not dictate manager skill.** A fund managing ₹50,000 crore has gathered immense investor trust, but larger size can make buying and selling small-company shares without moving market prices harder.
- **NAV fluctuates from market value, not supply and demand for fund units.** If 100,000 people invest in a mutual fund on the same afternoon, the NAV does not increase by a single paisa. The fund simply issues proportionate new units against the fresh cash deposited.
- **Daily NAV masks the path taken between closes.** Because NAV is declared once a day, it tells you where the fund's holdings closed. It tells you nothing about the sharp swings that occurred during morning trading.

---

## Back to the Chai Break

Tushar sets down his ledger. "So if I invest ₹10,000, getting 500 units at ₹20 delivers the exact same growth as getting 50 units at ₹200, assuming both portfolios perform identically." Ritu smiles. "Exactly. You are buying a fraction of the portfolio, not a bargain sticker."

---

## One Question to Keep

*When I look at a fund's NAV, am I evaluating the portfolio's underlying asset growth, or am I mistaking the unit slice size for investment value?*

**Honest reflection:** A mutual fund NAV simply measures the per-unit accounting worth of a shared portfolio at the close of a day, not how quickly that portfolio can grow tomorrow.

---

## Check Yourself

**1. If Fund A has an NAV of ₹15 and Fund B has an NAV of ₹150, which statement is mathematically correct?**

- **A.** Fund A is cheaper and has higher upside potential than Fund B.
- **B.** A ₹30,000 investment in both funds will grow by identical rupee amounts if their portfolios gain 8%.
- **C.** Fund B is overvalued and carries higher downside risk.
- **D.** Fund A will allot fewer units than Fund B for the same investment amount.

<details><summary>Show answer</summary>

**B. A ₹30,000 investment in both funds will grow by identical rupee amounts if their portfolios gain 8%.** — NAV is simply the per-unit accounting slice. A ₹30,000 investment in an 8% growing portfolio yields ₹2,400 in profit regardless of whether it is held as 2,000 units at ₹15 or 200 units at ₹150.

</details>

**2. What happens to a mutual fund's NAV when a massive wave of new investors deposits ₹500 crore into the scheme?**

- **A.** The NAV rises sharply due to heightened buyer demand.
- **B.** The NAV drops because the fund must dilute existing owners.
- **C.** The NAV remains unchanged because new units are issued in exact proportion to the incoming cash.
- **D.** The NAV is frozen until the market opens on the next business day.

<details><summary>Show answer</summary>

**C. The NAV remains unchanged because new units are issued in exact proportion to the incoming cash.** — Open-ended funds create fresh units at the current NAV in return for cash. Because both assets and unit counts rise proportionally, the per-unit value is completely unaffected by investor inflows.

</details>

**3. Why does a mutual fund use an independent custodian separate from the Asset Management Company (AMC)?**

- **A.** To ensure investment research is done by an external agency.
- **B.** To guarantee a minimum fixed rate of return to unitholders.
- **C.** To safeguard investor assets so the managers making decisions cannot directly withdraw securities or cash.
- **D.** To set the daily closing prices for stocks on the stock exchange.

<details><summary>Show answer</summary>

**C. To safeguard investor assets so the managers making decisions cannot directly withdraw securities or cash.** — The custodian holds the physical or electronic securities independently. This ring-fences investor capital so an AMC's executives cannot misappropriate portfolio funds.

</details>

**4. A fund holds assets worth ₹2,10,000 and has liabilities of ₹10,000. If there are 10,000 units outstanding, what is the NAV?**

- **A.** ₹21
- **B.** ₹20
- **C.** ₹22
- **D.** ₹19

<details><summary>Show answer</summary>

**B. ₹20** — Net Assets = Assets (₹2,10,000) − Liabilities (₹10,000) = ₹2,00,000. Dividing by 10,000 units yields an NAV of ₹20 per unit.

</details>

---

*This guide is for general educational purposes only. It explains how market and economic data work and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Glossary Terms:** [Net Asset Value (NAV)](/glossary/#net-asset-value) · [Assets Under Management (AUM)](/glossary/#assets-under-management) · [Asset Management Company (AMC)](/glossary/#asset-management-company) · [Trustee](/glossary/#trustee) · [Custodian](/glossary/#custodian) · [Mutual Fund Unit](/glossary/#mutual-fund-unit)
