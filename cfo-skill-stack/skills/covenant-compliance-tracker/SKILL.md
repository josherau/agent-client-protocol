---
name: covenant-compliance-tracker
description: >-
  Computes debt covenant tests (DSCR, FCCR, senior and total leverage, interest coverage, minimum liquidity, capex
  and distribution limits) strictly from the credit agreement's own definitions. Measures headroom as an EBITDA
  cushion, forecasts the next four test dates, and drafts the compliance certificate and lender escalation plan.
  Use when a user says "covenant test", "compliance certificate", "are we in compliance", "DSCR", "FCCR",
  "leverage ratio", "covenant headroom", "will we trip a covenant", "waiver", "equity cure", or "amendment".
  Not for borrowing base certificates (use abl-borrowing-base), the monthly lender package (lender-reporting-package),
  or choosing new debt (debt-financing-selector).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, cash-flow-model-builder, fpa-analyst, close:close]
  feeds: [lender-reporting-package, board-pack-builder, scenario-stress-test, turnaround-cfo-playbook, deliverable-tieout-review]
---

# Covenant Compliance Tracker

Produces the quarterly (or monthly) covenant test, measured against the credit agreement and not against management's EBITDA. It also produces a forward view showing which covenant binds first and when. Audience: CFO, lender, board, and the auditor, because covenant status drives debt classification under ASC 470-10-45 and the going-concern evaluation under ASC 205-40 [unverified at primary source: ASC text is login-only and fasb.org returned HTTP 403].

The governing principle: **the credit agreement's definitions control. Industry-standard formulas are only a fallback, and using one is itself a finding.**

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to covenant monitoring. Lenses firing by default: cash and capital, risk and controls, tax (distributions), stakeholders. No pricing bullet: this skill monitors terms, it does not set them.

- **Express headroom as the business decline that breaches.** An EBITDA cushion of 12% means little to an operator; state it as the revenue shortfall or margin point that trips the test, ask management how likely that level is, and let the answer set the status, not the colour of the ladder. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))
- **Add-backs are where the incentive bites.** The person who signs the certificate benefits from a larger EBITDA, so each add-back carries clause support, a named owner and the cap test; an add-back the agreement does not support is refused, not argued. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#refusing-fraudulent-addbacks); [FW](../../resources/secret-cfo/FRAMEWORKS.md#adjusted-ebitda-bridge-review-and-mfcf-build))
- **Each cure lever has a second-order cost.** Cutting capex defers maintenance to a worse quarter, accelerating collections by discount costs margin, holding hires hurts delivery, and holding distributions creates owner tax cash calls; rank levers by cost per point of cushion restored. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#early-cash-levers-buy-time))
- **Tax lens: a held distribution may be an owner's tax bill.** Before holding all distributions at Alert, separate the pass-through owners' tax distribution (usually carved out) from discretionary payouts, and check what the owners must fund personally; route to `distributions-and-payout-policy`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Map cross-defaults before the breach, not after.** One covenant breach can accelerate other facilities, change debt classification and open going-concern questions; size those together and brief the board with the downside forecast attached. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cfads-fork-financial-vs-operational-restructuring))
- **Go to the lender while it is still good news.** Engage 60 to 90 days before the test on an Alert, with the 13-week cash forecast and a four-quarter plan, and negotiate the amendment before a workout team has a say. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#seven-lessons-on-managing-banks); [FW](../../resources/secret-cfo/FRAMEWORKS.md#acquisition-financing-after-a-covenant-breach-six-steps))

## When to use / when not

| Use | Route instead |
|---|---|
| Quarter-end or month-end covenant test | Borrowing base / ABL availability → `abl-borrowing-base` |
| "Will we breach next quarter?" | Monthly lender package assembly → `lender-reporting-package` |
| Drafting the compliance certificate | Negotiating a new facility's covenant levels → `debt-financing-selector` |
| Waiver, amendment, equity-cure decision | Full distress playbook (forbearance, creditor hierarchy) → `turnaround-cfo-playbook` |
| Distribution test before an S-corp/LLC distribution | Distribution capacity across a holdco → `distributions-and-payout-policy` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Credit agreement + all amendments (definitions article, negative/financial covenants, reporting covenants, cure rights) | Client data room, lender | Yes | STOP. Do not compute from generic formulas. Ask for the agreement. |
| Closed financials for every test period in the TTM window (P&L, BS, CF) on the basis the agreement requires (GAAP vs tax basis) | `close:*` output, QBO/NetSuite/Xero/Intacct | Yes | STOP and list the missing months. |
| Debt schedule: every instrument, balance, scheduled principal, cash interest, capital/finance leases, seller notes, earnouts | Debt schedule, loan statements | Yes | STOP. |
| Add-back support (invoices, board approvals, deal costs) | GL detail, AP | Yes for each add-back claimed | Exclude the add-back and flag it. |
| Unrestricted cash and undrawn revolver availability at test date | Bank statements, lender portal | Yes for liquidity tests | STOP for liquidity tests only. |
| Forecast for the next 4 test dates (base/downside) | `fpa-analyst`, `cash-flow-model-builder` | Yes for the forward view | Deliver the historical test only and mark the forward view "Not produced". |
| Prior compliance certificates | Lender correspondence | Optional | Note that consistency with prior certificates could not be checked. |

## Procedure

**Model routing:** Steps 1, 3 and 4 (extracting definitions, TTM roll-up, schedule pulls) are mechanical. Delegate them to a Haiku subagent or a script that writes to disk. Steps 2, 5, 6, 7 and 8 need judgment and stay with the top model.

1. **Build the covenant map** (once per agreement, then on every amendment). For each financial covenant record:
   - the section reference;
   - the quoted defined terms (Consolidated EBITDA, Fixed Charges, Funded Debt, Unrestricted Cash, Permitted Add-backs, caps);
   - the test frequency and test dates;
   - the threshold, including step-downs and step-ups;
   - whether the test is on the borrower, the consolidated group, or the guarantor group;
   - the netting rules (cash netting cap);
   - the pro forma rules for acquisitions and dispositions;
   - the equity cure terms (number allowed, consecutive limit, cap on amount, whether it counts toward leverage);
   - the reporting deadline;
   - the consequence of breach (Event of Default, default interest, cross-default).

   Also list every *other* agreement that cross-defaults: leases, swaps, SBA, supplier credit, earnouts.
   *Check:* every covenant cell cites a section number, and no definition is paraphrased.
2. **Reconcile the starting point.** Tie TTM net income, interest, taxes and D&A to the closed trial balances for each of the 4 quarters (or 12 months). Confirm the reporting basis matches the agreement's accounting-terms clause (frozen GAAP, ASC 842 treatment). *Check:* the TTM figures recompute from the period TBs within USD 1.
3. **Compute covenant EBITDA** line by line from the definition:
   - Each add-back gets a definition clause reference, its amount, its support, and the cap test. Typical caps: non-recurring items ≤10–15% of EBITDA; run-rate synergies ≤15–25% with a 12–18 month realization window.
   - Apply pro forma adjustments for acquisitions and dispositions as the agreement allows.
   - Any add-back without both support and a clause reference is **excluded and reported as a finding**.
   *Check:* a bridge from GAAP net income → EBITDA → covenant EBITDA, where every line carries [Data] or [Calc] and a clause cite.
4. **Compute each test.** Use the agreement's numerator and denominator. Fallback forms are in Formulas. Debt includes the drawn revolver, finance leases, seller notes, and earnouts when the definition captures them. Cash netting applies only when allowed and only up to the cap.
5. **Measure headroom two ways:** ratio headroom %, and **EBITDA cushion** (how far EBITDA can fall before breach). The binding covenant is the one with the smallest EBITDA cushion. Rank all tests by cushion.
6. **Forward test.** Run base and downside forecasts through the next 4 test dates. Apply scheduled step-downs. Identify the first test date with cushion <15% (Watch) or <8% (Alert), or the first forecast breach. For the minimum-liquidity test, use the 13-week low point and not the month-end balance.
7. **Classify status and act** per the Decision rules ladder. If Alert or Breach, size the cure options:
   - equity cure amount needed;
   - EBITDA improvement needed;
   - debt paydown needed;
   - an amendment proposal (reset levels, covenant holiday, definition change), with an indicative fee of 10–50 bps plus legal and a margin step-up of 25–100 bps.
8. **Accounting consequence check.** If a breach exists or is probable at the balance sheet date:
   - Evaluate current vs non-current classification under ASC 470-10-45-11. A waiver must run >12 months from the balance sheet date, or the breach must be probable of cure within the grace period. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   - Evaluate the going-concern assessment under ASC 205-40. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   - Notify the auditor before the waiver is signed, not after.
9. **Draft the compliance certificate** in the agreement's exhibit form:
   - financial statements attached and a consistency statement;
   - computation schedules;
   - a no-Default/Event-of-Default statement, or a description of the default and the remedy;
   - other required certifications (subsidiaries, litigation, insurance);
   - signature block per the definition of "Responsible Officer".

   **Never sign or send.** Label the draft `proposed`.
10. **Tie-out.** Run `deliverable-tieout-review` on the workbook and certificate before anything goes to the lender.

## Decision rules & thresholds

| Condition | Status | Action |
|---|---|---|
| All cushions ≥25% at closing / ≥15% ongoing | Green | File on time; report in board pack |
| Any cushion 8–15%, or forecast cushion <15% within 4 quarters | **Watch** | Pre-emptive levers: cut discretionary capex, hold distributions, accelerate collections, defer hires. Informal lender check-in. |
| Any cushion <8%, or forecast breach within 2 test dates | **Alert** | Engage lender 60–90 days before the test date with an amendment/waiver proposal, a 4-quarter plan and a 13-week cash forecast. Brief the board. |
| Actual breach | **Breach** | Give notice within the agreement's window (often 5 business days from knowledge). Decide on equity cure vs waiver vs amendment. Run the ASC 470 / 205-40 check. Map cross-defaults. |
| Certificate deadline ≤10 days away and close not complete | Process red | Escalate. A late certificate is itself a default under many agreements. |
| Distribution requested | — | Allow only if no Default exists and pro forma FCCR is at or above the agreement's distribution threshold (commonly ≥1.25x) after the distribution. S-corp tax distributions are usually carved out; confirm the clause. |
| Refinance trigger | — | Maturity <12–18 months, cushion <15% for 2 quarters, or leverage ≥0.5x below closing level for 2 quarters (re-pricing opportunity) → route to `debt-financing-selector`. |

Typical market levels, used only to sense-check a draft term sheet and never to test compliance ([Est]; practitioner ranges, research `04` §2.7):

| Test | LMM bank | Non-bank / sponsor |
|---|---|---|
| Senior leverage max | 2.5–3.5x, stepping down 0.25x/yr | — |
| Total leverage max | 3.5–4.5x | 4.5–5.5x |
| FCCR / DSCR min | 1.10–1.25x (SBA 7(a) under SOP 50 10 8.1, loans numbered on/after 2026-10-01: reported 1.25x for change-of-ownership; verify SOP text [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, blocked by the egress proxy]) | 1.0–1.1x springing (ABL) |
| Interest coverage min | 2.0–3.0x | — |

## Formulas

Fallback forms only. The agreement overrides every one of these.

- **DSCR** = (EBITDA − unfinanced capex − cash taxes − distributions) ÷ (cash interest + scheduled principal)
- **FCCR** = (EBITDA − unfinanced capex − cash taxes − distributions) ÷ (cash interest + scheduled principal [+ finance lease payments, if defined])
- **Senior leverage** = (first-lien funded debt + drawn revolver + finance leases − permitted cash netting) ÷ TTM covenant EBITDA
- **Total leverage** = total funded debt (incl. sub debt, seller notes, debt-like earnouts) ÷ TTM covenant EBITDA
- **Interest coverage** = TTM covenant EBITDA ÷ TTM cash interest
- **Liquidity** = unrestricted cash + undrawn committed availability
- **Ratio headroom %**: minimum tests = (Actual − Required) ÷ Actual; maximum tests = (Required − Actual) ÷ Required
- **EBITDA cushion** = 1 − (EBITDA at breach ÷ current covenant EBITDA)
  - Coverage test: EBITDA at breach = Required × Denominator + non-EBITDA deductions
  - Leverage test: EBITDA at breach = Debt ÷ Max ratio
- **Equity cure needed** (when cures count as EBITDA) = EBITDA at breach − actual covenant EBITDA, subject to the agreement's cap

**Worked example** (USD M, TTM Q3 FY26) [Calc]:

| Item | Value |
|---|---|
| Covenant EBITDA | 4.00 |
| Unfinanced capex / cash taxes / distributions | 0.50 / 0.30 / 0.40 |
| Cash interest + scheduled principal | 0.60 + 0.80 = 1.40 |
| FCCR | (4.00 − 0.50 − 0.30 − 0.40) ÷ 1.40 = **2.00x** vs 1.25x min |
| FCCR EBITDA at breach | 1.25 × 1.40 + 1.20 = 2.95 → cushion 1 − 2.95/4.00 = **26.3%** |
| Total leverage | 12.00 ÷ 4.00 = **3.00x** vs 3.75x max |
| Leverage EBITDA at breach | 12.00 ÷ 3.75 = 3.20 → cushion 1 − 3.20/4.00 = **20.0%** |
| **Binding test** | **Total leverage (20.0% cushion)** |

The FCCR ratio headroom of 37.5% looks comfortable, but the leverage test binds first. Always lead with the cushion.

## Deliverable

1. **One-line verdict first:**
   > `In compliance, Q3 FY26. Binding test: total leverage 3.00x vs 3.75x max (USD 0.80M / 20.0% EBITDA cushion). Forecast: Watch from Q1 FY27 as the max steps down to 3.50x.`
2. **Covenant dashboard table:** test | agreement § | required | actual | ratio headroom | EBITDA cushion (USD and %) | status | next test date | forecast status.
3. **Covenant EBITDA bridge:** GAAP net income → EBITDA → each add-back (clause cite, support ref, cap test) → covenant EBITDA. Excluded add-backs are listed separately with the reason.
4. **Forward view:** next 4 test dates × base/downside, with the first Watch or Alert date.
5. **Actions:** the status ladder action with owner and date. If Alert or Breach, a cure-option table showing USD needed, cost, and lender consent required (Y/N).
6. **Drafts:** `Covenant-Compliance-Workbook.xlsx` (definitions tab quoting the agreement, TTM calc, tests, headroom, scenarios, cross-default map) and `Compliance-Certificate-DRAFT.docx`. Both are labeled `proposed`.
7. **Not checked:** an explicit list (e.g. "Pro forma acquisition EBITDA not provided — excluded").

House style applies: currency, units and period on every figure; [Data]/[Calc]/[Est] tags; conclusion first.

## Red flags

- Management EBITDA or bank-presentation EBITDA used in place of the defined term.
- Add-backs exceeding their caps, or "non-recurring" items that recur in 2+ of the last 4 quarters.
- Testing gross debt when the agreement nets cash, or the reverse. Netting cash above the cap.
- Pro forma acquisition EBITDA claimed without the required diligence support or lender consent.
- Step-downs not modeled: current compliance hides a breach at the next test date.
- Testing at the consolidated level when the borrower is a subsidiary, or the reverse.
- Earnouts and seller notes left out of funded debt when the definition captures them.
- Minimum liquidity measured at month-end while intra-month troughs go below the floor.
- Certificates delivered on a different accounting basis than the agreement specifies.
- Waiver obtained for <12 months while the auditor classifies the debt as non-current anyway.

## Common mistakes

- Computing the test once a year at audit instead of monthly with a forward view.
- Treating an equity cure as free. Most agreements cap cures at 2 consecutive and 4–5 total over the life, and cured amounts often do not reduce leverage debt.
- Approaching the lender after the breach instead of 60–90 days before. Fees and margin step-ups are materially lower pre-breach (practitioner experience, [Est]).
- Forgetting that a default under this agreement can trigger cross-defaults under swap ISDAs and equipment leases.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Monthly, BD12–15 | Recompute tests on TTM; refresh the forward view | Controller prepares; CFO reviews |
| Quarterly, ≥5 days before lender deadline | Compliance certificate draft | CFO reviews; Responsible Officer per the agreement signs |
| On amendment or new facility | Rebuild the covenant map | CFO |
| Annual audit | ASC 470 / 205-40 classification memo | CFO and auditor |
| Board meeting | Dashboard row in `board-pack-builder` | CFO |

## Sources

- FASB ASC 470-10-45-11 (callable obligations, waivers); ASC 205-40 (going concern) — verify current codification. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
- LSTA model credit agreement provisions (definitions, equity cure conventions).
- OCC Comptroller's Handbook, "Commercial Loans" and "Loan Portfolio Management".
- SBA SOP 50 10 8 (effective 2025-06-01; Procedural Notice 5000-872764 eff. 2025-09-30) and SOP 50 10 8.1 (Information Notice 5000-880695; loans numbered on/after 2026-10-01) — DSCR requirements for 7(a). **Verify the current SOP text before quoting any SBA threshold** [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, blocked by the egress proxy].
- Research corpus: `research/04-treasury-capital-risk.md` §2.7–2.8; `research/06-strategic-cfo-holdco.md` §2.9.
