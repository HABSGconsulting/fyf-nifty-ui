# Fund Your Freedom: shared login, report kit and compliance notes

Status: design note, 13 Dec 2026. Nothing in section 1 or 4 is built yet. Section 2 is built. Section 5 is **not legal advice**; confirm with your compliance adviser or a lawyer.

## 1. One login for every subdomain (planned)

**Goal:** one account for `*.fundyourfreedom.in` (markets, news, learn, learn09, storybooks, blog, library, MFG calculator and later ones), added to a site with one script tag.

| Piece | Decision |
|---|---|
| Identity provider | One **production** Clerk instance for `fundyourfreedom.in`. Its session cookie is set on the parent domain, so every subdomain sees the same sign-in. Development keys (`pk_test_`) are never used on live sites. |
| Client module | `fyf-auth.js` in `public/fyf-ui/`, next to `fyf-chrome.js`. API: `FYF.auth.user()`, `FYF.auth.requireLogin(action)`, `FYF.auth.signOut()`. `requireLogin` stores the pending action, sends the visitor to sign-in, then resumes it. |
| Server check | Anything valuable is checked on the server: a Cloudflare Pages Function verifies the Clerk token. A button hidden in the browser is not protection. |
| Storage | Minimum: name and email, held by Clerk. Leads go to our own server function (not a public webhook URL) and from there to a sheet or CRM. |
| Paid stage (later) | Razorpay webhook sets `plan: "paid"` in Clerk metadata; the same server check reads it. |

**Rollout order:** markets (PDF download) and the MFG calculator first, then learn and learn09. Each site only adds the script and calls `requireLogin`.

**Needs from the owner:** production Clerk publishable key, and the secret key added as a Cloudflare secret (never pasted in chat or committed); the first subdomains to switch on; where leads should land.

## 2. Report kit (built)

Reports are made from data, not captured from web pages.

```
data files -> model (numbers and sentences) -> pages (kit.py) -> HTML -> Chromium -> PDF
```

- `scripts/report/kit.py`: the design system. Paper `#FAF7F2`, one type scale (Fraunces and Noto Sans, embedded), KPI cards, tables, native SVG charts (line, bars, scatter, range bars, month grid), the "In plain words" insight note, QR codes, header and footer with the ARN and EUIN.
- `market_report.py` (19 pages) and `economy_report.py` (9 pages) are the two reports. Both end with guides (link plus QR code) and disclosures. The cover always carries a clickable link and QR code to the site.
- `render_pdf.js` writes the PDF and prints a warning if any page's content overflows.
- The Data Runner builds both after the close and replaces two assets on the `booklet-latest` release. Nothing is committed, so the repository does not grow.

**Adding a new website panel to the PDF:** build its page in `market_report.py` (data, sentences, kit parts, `K.insight`) and list its key in `COVERS`. `tests/test_report.py` fails, naming the panel, when a drawer or card on the site has no entry. Economy indicators need no work: any live indicator appears automatically.

**Reuse by other sites (MFG, learn):** import the kit, write one function that returns pages. Personalised reports (MFG) are rendered at click time and never stored; fixed daily reports are prebuilt and replaced.

## 3. Documents by type

| Type | How | Stored? |
|---|---|---|
| Daily market and economy reports | Built by the runner | One replaced file each |
| Personalised calculator report | Rendered when the user clicks; the user's browser or a server function | Never stored |
| Library posts (parked) | On demand, optionally cached | Not now |

Gated documents carry a visible "Prepared for <email> on <date>" mark, the practical deterrent against redistribution.

## 4. Paid stage checklist (not a priority; keep ready)

- Terms of service and a refund and cancellation policy, written before the first rupee is taken.
- Razorpay account and webhook, with GST invoices (GSTIN, SAC code, invoice numbering).
- Confirm with the adviser whether an AMFI-registered distributor may sell a paid information product under the same brand, and the exact disclaimers.
- Check NSE data redistribution terms before charging for NSE-derived data.
- Data-erasure and support routes working before launch.

## 5. Compliance checklist for login and stored emails

Based on public sources read on 13 Dec 2026 (sources not fully retrievable are marked). Not legal advice.

**Data protection (DPDP Act and Rules 2025).** Rules notified 14 Nov 2025 and phased in over 12 to 18 months, so the main duties are expected to start around mid-2027; check the exact dates. Build now:
- a clear notice at sign-up: what is collected, why, how long it is kept, how to withdraw consent or delete, and a grievance contact;
- consent that is separate, unticked by default and withdrawable;
- collect only name and email; no phone or date of birth unless a feature needs it;
- working access, correction and erasure routes, answered within the stated period;
- reasonable security safeguards and a breach-reporting procedure (penalties for failing to keep safeguards are the largest in the Act);
- no data of children without verifiable parental consent (sign-up for adults only).

**AMFI rules for distributors (FAQs on MFD advertising).**
- Show your registered name and ARN on the website (the report footer and site do).
- No gifts, rebates or inducements to invest; no "free advice" or "free portfolio review". A free report in exchange for login needs the adviser's view.
- No scheme-specific recommendations or performance claims in public material; no AMC or fund names or logos without the AMC's written approval.
- Keep records of consents and client correspondence.
- Calculator output (MFG) must use descriptive wording; phrases like "action required" or "you must shift" are advice and are to be removed in the rebuild.
- The full AMFI Code of Conduct for distributors and AMFI best practice circular 99 (data sharing) could not be opened; the adviser should check them.

**SEBI.** No distributor-specific rule on collecting emails through a website was found. The general restriction on investment advice by non-registered persons applies: stay descriptive.

**Open questions for the adviser:** (1) is a free report for login acceptable; (2) is the MFG report wording acceptable; (3) what is needed before a paid stage; (4) NSE data redistribution; (5) selling a paid product under an MFD brand.

## 6. What is done and what is next

Done: both reports, the coverage test, the runner steps, the economy feeds. Next: economy page PDF button, weekly review report, MFG rebuild on the kit, then login once the Clerk setup exists.
