---
name: abl-borrowing-base
description: >-
  Builds and checks the borrowing base certificate for an asset-based revolver. Applies the loan agreement's own
  eligibility definitions, advance rates, reserves and dilution tests to the AR aging and inventory report, ties
  collateral to the GL, computes excess availability against springing-covenant triggers, forecasts availability
  13 weeks, and prepares for field exams. Use when a user says "borrowing base", "BBC", "availability", "eligible AR",
  "ineligibles", "dilution reserve", "overadvance", "field exam", "NOLV", or "springing covenant". Not for choosing
  a facility (debt-financing-selector), financial covenant tests (covenant-compliance-tracker), or the full lender
  package (lender-reporting-package).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, cash-flow-model-builder, ar-credit-collections, close:reconcile, working-capital-diagnostic]
  feeds: [lender-reporting-package, covenant-compliance-tracker, cash-flow-model-builder, board-pack-builder, deliverable-tieout-review]
---

# ABL Borrowing Base

Produces the borrowing base certificate (BBC) draft, the collateral roll-forward, excess availability, and a 13-week availability forecast. The BBC is a signed representation to the lender: an overstated base is a misrepresentation and an overadvance is a default. Audience: Responsible Officer (signs), lender's collateral analyst, field examiner, and the CFO.

Governing principle: **the loan agreement's definitions of Eligible Accounts, Eligible Inventory and Reserves control. The generic rules below are the fallback and a sense-check, and using one is a finding.**

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the borrowing base certificate. Lenses firing by default: cash and capital, risk and controls. No tax or pricing bullet: this skill certifies collateral, it does not set commercial terms.

- **Availability is not usable liquidity.** Report availability net of the springing trigger, any reserve the lender can add at discretion, and the minimum operating cash, then add unrestricted cash on top; the number the owner can actually spend is that residual at the 13-week low point, not the month-end figure on the certificate. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#liquidity-sizing-the-18--95-rule-and-armageddon-buffer))
- **Forecast the trigger, not the base.** Express the springing-covenant breakpoint as the sales decline, dilution rise or inventory build that takes availability to the trigger, and say how many weeks away that is; the lender reacts to the trigger, so the revisit date is the week headroom crosses the Watch band, not the next month-end. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))
- **Size the correlated downside together.** A sales slowdown raises dilution, pushes aged AR into ineligibles, and strands inventory at a lower NOLV-based advance in the same weeks; run the downside forecast with all three moving, not one at a time, and show the combined availability low point. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing))
- **Each new USD 1 of sales is only partly financed.** Growth funds only the eligible share of the new receivable at the advance rate, and inventory ahead of it at a lower rate; the gap is cash the owner must find. Quote that gap per USD 1 of planned sales before approving a growth plan on this line. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#marginal-working-capital-per-1-of-sales))
- **The signer's incentive is a bigger base.** Test where an inflated base would come from: invoices raised before delivery, credit memos booked after the period, contra balances not netted. Compare credit memos dated in the first ten days after period end to the certificate, and keep the preparer, the reconciler and the signer as three different people. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#balance-sheet-fraud-scan))

## When to use / when not

| Use | Route instead |
|---|---|
| Weekly or monthly BBC | Selecting ABL vs cash-flow loan vs factoring → `debt-financing-selector` |
| "How much can we draw?" and forward availability | Leverage, FCCR, DSCR tests → `covenant-compliance-tracker` |
| Springing-covenant trigger monitoring | Assembling the monthly lender package → `lender-reporting-package` |
| Field-exam or appraisal preparation | Collections and credit policy fixes behind high ineligibles → `ar-credit-collections` |
| Dilution or ineligible spike diagnosis | Inventory excess/obsolete program → `inventory-optimization` |
| Liquidity gap with no availability | 13-week cash build → `cash-flow-model-builder`; distress → `turnaround-cfo-playbook` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Credit agreement: definitions of Eligible Accounts, Eligible Inventory, Reserves, Dilution, Borrowing Base, minimum availability, springing trigger, cash dominion, BBC form and frequency | Data room, lender | Yes | STOP. Do not compute from generic rules. |
| AR aging by invoice (customer, invoice date, due date, terms, country, amount, credit memos) tied to GL control | QBO/NetSuite/Xero, `close:reconcile` | Yes | STOP and list the gap. |
| Inventory perpetual by location and category (raw, WIP, finished) at lower of cost or market; NOLV appraisal % | ERP, appraiser | Yes if inventory is in the base | Exclude inventory from the base and say so. |
| Credit memo log, returns, discounts, 12-month and 3-month sales | AR subledger | Yes (dilution) | STOP for the dilution reserve; do not assume 0. |
| AP aging by vendor, customer-vendor contra list | AP | Yes (contras, priority payables) | Flag contra test "Not run"; treat unknown contra as ineligible. |
| Revolver balance, LCs, bank-product exposure, other reserves notified by lender | Lender portal | Yes | STOP. |
| Prior BBC and field exam report | Lender | Optional | Note that consistency could not be checked. |
| 13-week cash forecast | `cash-flow-model-builder` | Yes for the forward view | Deliver the current BBC and mark forward view "Not produced". |

## Procedure

**Model routing:** steps 1, 3, 4 and 8 (tie-outs, ineligible tagging by rule, roll-forward) are mechanical: script or Haiku subagent writing to disk. Steps 2, 5, 6, 7 and 9 need judgment (definition interpretation, reserve disputes, forecast, exam strategy) and stay with the top model.

1. **Tie collateral to the books.** AR aging total to GL AR control; inventory subledger to GL inventory; unapplied cash and credit balances shown separately. *Check:* variance ≤USD 1 or an itemized reconciling list with dates; no plug (STANDARDS: show unreconciled difference).
2. **Build the definition table (once per agreement, redo on amendment).** For each eligibility test and reserve, quote the clause number and the parameter (days, percentages, caps). Generic defaults for the sense-check `[Est]`:
   - invoices >90 days from invoice date or >60 days past due;
   - cross-aging at 50% (sometimes 25%) of a debtor's balance ineligible;
   - concentration cap 20-25% of eligible AR per debtor (investment-grade up to 30-50%);
   - contra, affiliate, employee, foreign (unless insured/LC), government (Assignment of Claims Act), bill-and-hold, progress billings, retainage, consigned, bankrupt, disputed, finance-charge invoices.
   *Check:* every ineligible bucket in the BBC maps to a clause.
3. **Compute eligible AR** in this order, so nothing is double-counted: gross AR → remove aged → apply cross-aging at the debtor level → remove contra/affiliate/foreign/government/other category exclusions → apply concentration cap on what remains. *Check:* gross − each ineligible = eligible, with each ineligible shown once per invoice (an invoice excluded for age is not excluded again for cross-aging).
4. **Compute eligible inventory.** Exclude WIP (often), obsolete or no sales >12 months, in-transit without documents, consigned, damaged, third-party locations without bailee waivers, supplies. Advance = min(advance rate × cost, 85% × NOLV% × cost); apply any inventory sublimit (often 50% of base or a fixed amount). *Check:* each category's NOLV% is from the current appraisal date; appraisal older than the agreement allows is a finding.
5. **Dilution and reserves.**
   - Dilution % = (credit memos + discounts + returns + write-offs not bad-debt) ÷ gross sales, trailing 12 and 3 months, per the agreement.
   - Dilution reserve = (dilution % − 5%) × eligible AR when dilution >5% (or reduce advance rate 1 point per point over 5%, per the clause).
   - Rent reserve: 3 months for off-site locations without landlord waiver. Priority payables: payroll taxes, PACA/PASA. Bank-product reserve: swaps, cards, ACH. Customs/duties.
   *Check:* each reserve cites the clause; lender-imposed reserves are listed as notified, with date.
6. **Borrowing base and availability.**
   - BB = advance % × eligible AR + eligible inventory advance − reserves, subject to the inventory sublimit.
   - Availability = min(Commitment, BB) − revolver − LCs − minimum availability block.
   - **Overadvance test:** revolver + LCs > min(Commitment, BB) → mandatory prepayment notice. Never certify an overadvance as "temporarily acceptable".
   *Check:* BB and availability recompute from the schedules; cross-foot columns.
7. **Springing covenant monitor.** Trigger = availability < greater of x% of line cap (typically 10-12.5%) and a USD floor. Headroom to trigger = (availability − trigger) ÷ availability. Use the same status ladder as `covenant-compliance-tracker`: **Watch <15%, Alert <8%**, Breach = trigger tripped (FCCR ≥1.0x then tested, and dominion may spring). *Check:* trigger quoted from the clause; FCCR pre-computed so the team knows the result if the trigger trips.
8. **Roll-forward.** Beginning eligible + sales − collections − credits ± adjustments = ending eligible; reconcile to the aging. Flag days dilution, DSO, top-10 concentration, and ineligible % of gross AR vs prior 3 months. *Check:* roll-forward ties to the BBC within USD 1; a rise of ineligibles >3 points in a month gets a cause (aging slippage, one-customer cross-age, concentration).
9. **13-week availability forecast.** From `cash-flow-model-builder`: forecast sales, collections, aging roll, inventory build and purchases; recompute BB weekly (not month-end). Show the low point and the first week below trigger. *Check:* the same eligible rules as the BBC; downside case with collections −10% and a top-3 customer slipping 30 days.
10. **Draft the BBC** in the lender's form: collateral schedules attached (aging, inventory, AP/contra), officer certificate language per agreement, and "no Default" representation. **Never sign or submit.** Label `proposed`. Route to `deliverable-tieout-review`.
11. **Field exam and appraisal readiness** (annual; semi-annual if availability <20% or lender watch list; 1-3 weeks on site): reconciled AR roll-forward, dilution analysis, credit memo log, cut-off tests, concentration and credit insurance, cycle-count results, current NOLV appraisal, lender-approved inventory categories, AP aging and stretch analysis, payroll-tax compliance proof. *Check:* the pre-exam list from `references/field-exam-checklist.md` is complete with owners.

## Decision rules & thresholds

| Condition | Status | Action |
|---|---|---|
| Headroom to springing trigger ≥15% | Green | Deliver BBC on schedule |
| Headroom 8-15%, or forecast <15% within 13 weeks | **Watch** | Accelerate collections, slow inventory purchases, defer capex; call lender analyst informally |
| Headroom <8%, or forecast to cross trigger within 4 weeks | **Alert** | Weekly BBC if allowed; lender conversation with 13-week plan; hold distributions |
| Trigger tripped, or overadvance | **Breach** | Notice per agreement; FCCR test; dominion plan; `turnaround-cfo-playbook` if FCCR <1.0x |
| Ineligibles >25-30% of gross AR | Review | Diagnose by bucket; `ar-credit-collections` |
| Dilution >5% | Reserve | Reserve per clause; root-cause credits and returns |
| Top debtor >20-25% of eligible AR | Concentration | Excess ineligible; consider credit insurance to lift cap |
| Refinance trigger | — | Maturity <12-18 months, headroom <15% for 2 quarters, or rate spread tightening >50 bps → `debt-financing-selector` (same triggers as covenant tracker) |
| BBC late | Process red | A late BBC can be an Event of Default or trigger weekly reporting; escalate at BD−3 |
| Field exam cadence | — | Annual; semi-annual if availability <20% of line |

### Secret CFO playbook additions
- **Draw policy.** Plan to use about 60% when the lender offers an 80% advance; needing the full advance all the time signals an underlying problem. Lender discretion can raise reserves exactly when dilution rises. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#receivables-finance-fit-guardrails-and-exit)
- **Controls and exit.** One compliance owner; separate whoever prepares the eligibility certificate from whoever reconciles it to ledger and cash; written invoice-raising rules (no early invoicing to pump the base); send lender reports about five days early; never stack facilities; plan the exit to a conventional bank line from day one. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#receivables-finance-fit-guardrails-and-exit)

## Formulas

- Eligible AR = gross AR − aged − cross-aged − category exclusions − concentration excess.
- Inventory advance = min(adv% × eligible cost, 85% × NOLV% × eligible cost), then ≤ sublimit.
- BB = adv% × eligible AR + inventory advance − reserves.
- Availability = min(Commitment, BB) − revolver − LCs − block.
- Excess availability % = availability ÷ min(Commitment, BB).
- Headroom to trigger = (availability − trigger) ÷ availability; trigger = max(x% × line cap, USD floor).
- Dilution % = (credits + discounts + returns) ÷ gross sales; reserve = max(0, dilution% − 5%) × eligible AR.
- DSO (countback) and ineligible % of gross AR for trend.
- Sensitivity: ΔAvailability = ΔEligible AR × AR advance rate (inventory unaffected).

**Worked example** (USD M, 2026-11-30) [Calc]:

| Line | Amount |
|---|---|
| Gross AR | 5.50 |
| Ineligibles: >90 days 0.70; cross-aged 0.20; concentration excess 0.30; contra 0.10; foreign 0.10; government 0.10 | (1.50) |
| **Eligible AR** | **4.00** |
| AR advance 85% | 3.400 |
| Eligible inventory at cost 3.00 × min(60%, 85% × 70% NOLV = 59.5%) | 1.785 (sublimit 2.00 OK) |
| Reserves: rent 0.12; dilution (7.0% − 5%) × 4.00 = 0.08 | (0.20) |
| **Borrowing base** | **4.985** |
| Commitment | 6.000 → cap at BB 4.985 |
| Revolver 3.50 + LCs 0.25 | (3.75) |
| **Availability** | **1.235 = 24.8% of BB** |
| Springing trigger: max(10% × 6.00 = 0.60, floor 0.50) | 0.60 |
| Headroom to trigger | (1.235 − 0.60) ÷ 1.235 = **51.4%, Green** |
| Sensitivity: eligible AR falls USD 0.50M | availability −0.425 → 0.810; headroom 25.9%, Green |
| Same fall plus top debtor cross-aging 0.80 more | availability 0.130 → below trigger, **Breach** |

Binding risk: concentration and cross-aging of the top debtor, not total AR. Lead with it.

## Deliverable

1. **One-line verdict first:**
   > `Borrowing base USD 4.985M at 2026-11-30; availability USD 1.235M (24.8%); headroom to the USD 0.60M springing trigger 51.4% (Green). Binding risk: top-debtor cross-aging, where a further USD 0.8M ineligible would trip the trigger.`
2. **BBC draft** in the lender form (collateral summary, eligible AR, eligible inventory, reserves, availability), labeled `proposed`; not signed.
3. **Ineligible bridge** by bucket with clause cites and prior-month change.
4. **Roll-forward** and tie-outs (AR to GL, inventory to GL), dilution trailing 3 and 12 months, concentration top 10.
5. **13-week availability forecast** (base and downside) with low point and first week below trigger.
6. **Actions** per the status ladder with owner and date.
7. Files: `BBC-Workbook.xlsx` (definitions tab, schedules, formulas, forecast) and `BBC-DRAFT.pdf`/`.docx`.
8. **Not checked:** e.g. "Contra test not run: AP-by-customer not provided; those balances treated as ineligible".

House style applies: currency, units and period on every figure; [Data]/[Calc]/[Est]; conclusion first.

## Red flags

- Ineligibles falling while aging worsens: the aging or the cut-off was changed.
- Dilution trending up with an unchanged reserve.
- Concentration cap applied before cross-aging (wrong order, or double-counting).
- AR aging not tied to GL; credit memos posted after the cut-off date; unapplied cash netted against AR.
- Inventory included at cost above NOLV-based cap; stale appraisal; WIP included.
- Related-party, bill-and-hold, or pre-billing in AR; sales at period-end with unusual terms.
- Availability >50% of line while the company is also stretching AP beyond 60 days.
- Month-end BBC clean while intra-month availability dips below the trigger.
- Lender-imposed reserves that appear without explanation.

## Common mistakes

- Using generic eligibility rules instead of the agreement.
- Computing availability off the commitment instead of min(commitment, base).
- Forgetting LCs and bank-product exposure in the availability subtraction.
- Forecasting availability at month-end only; the trough is weekly.
- Treating a one-week trigger breach as immaterial; dominion and FCCR testing can spring.
- Letting field-exam prep start after the notice arrives.
- Signing the BBC from the controller's draft with no officer review.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Weekly or monthly per agreement (typically within 10-15 days of month end; weekly if availability tight) | BBC and collateral reports | Controller prepares; CFO reviews; Responsible Officer signs |
| Weekly | Availability forecast refresh | CFO |
| Monthly | Dilution, ineligible trend, headroom ladder | Controller |
| Annual (semi-annual if <20% availability) | Field exam; NOLV appraisal | CFO; lender and appraiser |
| On amendment | Rebuild definition table | CFO |

## Sources

- Loan and security agreement (definitions control). UCC Article 9 (security interests in accounts and inventory); Assignment of Claims Act, 31 U.S.C. §3727 (government receivables); PACA (7 U.S.C. §499e(c)) and PASA trust claims for produce and livestock payables.
- ABL conventions: ABL Advisor and LSTA documents; OCC Comptroller's Handbook, "Asset-Based Lending" `[Est]` for exam practice.
- Field exam and appraisal practice: lender collateral analyst checklists (`references/field-exam-checklist.md`).
- Research: `research/04-treasury-capital-risk.md` §2.5-2.6; status ladder from `skills/covenant-compliance-tracker/SKILL.md`.
