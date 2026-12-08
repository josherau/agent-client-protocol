---
name: year-end-tax-close
description: >-
  Runs the year-end tax close for tax year 2026: Oct to Dec timing levers, Dec 31 placed-in-service cutoff,
  January book cutoff and payroll/1099 reconciliation, tax adjusting entries, owner basis items, book-to-tax
  (Schedule M-1/M-3) workpaper package for the CPA, and the section 163(j) interest limitation calculation on the
  restored EBITDA basis. Use when a user says "year-end tax checklist", "close the books for tax", "CPA package",
  "M-1", "book-to-tax", "163(j)", "what do I need to do before December 31". Not for the tax provision (income-tax-provision),
  entity-level strategy (tax-planning-meeting), depreciation elections (fixed-asset-tax-depreciation) or notices.
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, tax-compliance-calendar, close:close, small-business:tax-season-organizer, small-business:tax-prep, fixed-asset-tax-depreciation, rd-expensing-and-credit, ptet-salt-planning]
  feeds: [income-tax-provision, tax-planning-meeting, small-business:tax-prep, deliverable-tieout-review, audit-readiness]
---

# Year-End Tax Close

Produces the year-end tax close for each entity: a dated checklist, the tax adjusting entries, a reconciled book-to-tax bridge, the section 163(j) computation, and a CPA-ready workpaper package. Audience: the outside CPA (who files), the CFO (who approves positions) and the owners (who need basis and distribution data). It covers the work between "books are closed for GAAP" and "CPA starts the return".

Governing principle: **the tax return is built from the closed books plus a documented bridge.** Every difference between book and tax has an owner, an authority and a tie-out to a ledger balance. Anything that cannot be tied out is listed as open, never netted.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the year-end tax close. The skill is tax accounting, so the bullets give timing, cash and control consequences. No pricing bullet: this skill sets year-end process and the bridge, not commercial terms. Lenses firing by default: tax, cash, risk and controls.

- **Treat the close as a bigger month-end and spend precision where taxable income moves.** Put reviewer hours on items that change taxable income, the §163(j) limit or an election, and accept estimates on book-only reconciling items; a perfectly tied immaterial account does not help the CPA. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#year-end-as-a-bigger-month-end); [FW](../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target))
- **Test distributions against basis before December 31.** The failure mode is a distribution above stock basis or capital found at the CPA hand-off, when the fix (a contribution or a documented loan) is no longer available in the year; run the basis check in the lever window. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#owner-distributions-that-outrun-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **Carry the interest limit into the next debt decision.** Disallowed interest raises the after-tax cost of the next draw and builds a carryforward the buyer will discount; give `debt-financing-selector` and `cost-of-capital` the after-limit cost, not the coupon. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#debt-capacity-by-four-credit-ratios); [doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Label each book-to-tax difference temporary or permanent.** Temporary items reverse and permanent ones move the effective rate; showing the split in the bridge keeps the board from reading a tax-rate swing as operating performance. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf))
- **Evidence is created when the lever executes.** A placed-in-service record, a signed approval and a payment confirmation made in December are the position; produced in February they are an argument. The approver of each lever owns that file. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#audit-relationship-rule); [FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules))

## When to use / when not

| Use | Route instead |
|---|---|
| October kickoff and the December 31 action list | Strategy choices (S vs C, PTET, QBI, retirement design) → `tax-planning-meeting`, `ptet-salt-planning`, `qbi-199a-planning`, `retirement-plan-tax-design` |
| January: payroll, 1099, cutoff, tax entries, basis | Quarterly or annual ASC 740 provision → `income-tax-provision` |
| Book-to-tax bridge and CPA package | Bonus/179/cost segregation elections → `fixed-asset-tax-depreciation` |
| 163(j) limitation and carryforward | R&E capitalization and §41 credit → `rd-expensing-and-credit` |
| Hand-off to preparer | Individual packet, receipts, 1099 vendor list → `small-business:tax-season-organizer` then `small-business:tax-prep` |

**Chain.** Step 9 hands the package to `small-business:tax-season-organizer` (collects owner/individual documents, receipts, 1099 vendor list, mileage) and then `small-business:tax-prep` (prepares the return from the package). This skill never files.

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Entity list, federal classification, tax year-end, state list | `client-context-setup`, `tax-compliance-calendar` | Yes | STOP. |
| Closed trial balance and GL for the year (pre-tax-adjustment) | `close:close`, QBO/NetSuite/Xero | Yes | STOP. The tax package cannot start on unclosed books. |
| Fixed-asset register with in-service dates, tax basis, vehicle logs | Fixed-asset subledger | Yes | STOP for the depreciation schedule; list assets missing in-service dates. |
| Payroll registers, 941s, W-3, state quarterlies | Gusto, QBO Payroll, ADP | Yes if payroll | STOP for payroll reconciliation. |
| 1099 vendor file: TIN, W-9, payments by vendor | AP, `small-business:tax-season-organizer` | Yes | List vendors without W-9; do not file without TIN. |
| Owner basis data: stock/debt basis (S-corp), tax-basis capital (partnership), distributions, shareholder loans | Prior returns, Carta, owner ledger | Yes for pass-throughs | List as open; do not estimate basis. |
| Prior-year return and workpapers (carryforwards: 163(j), NOL, credits, §179, charitable) | CPA | Yes | STOP for carryforward schedules. |
| Average gross receipts for the prior 3 years (all controlled-group members) | Returns | Yes for §163(j) and §448(c) tests | STOP on the exemption test. |

## Procedure

**Model routing:** Steps 3, 4 and 8 (cutoff pulls, reconciliations, schedule assembly) are mechanical: Haiku subagent or script writing to disk. Steps 1, 2, 5, 6, 7 and 9 need judgment (levers, positions, 163(j) elections) and stay with the top model.

1. **Oct 15 to Nov 30: projection and lever list.** Project 2026 taxable income per entity and per owner. List levers with the cash cost and the legal test. A lever list is frozen by Dec 1. *Check:* each lever has a statutory trigger (placed in service, paid, accrued, elected) and a date.
   - Equipment: bonus (100% for property acquired after Jan 19, 2025) and §179 (2026 limit USD 2,560,000, phase-out begins USD 4,090,000) require **placed in service by Dec 31**, not ordered or invoiced (Reg. §1.168(k)-2(b)(2); Rev. Proc. 2025-32 §4.24; OBBBA §70301).
   - Prepaids: 12-month rule (Reg. §1.263(a)-4(f)(1)); bonus accruals: all-events test and 2.5-month rule (Reg. §1.461-1(a)(2); Reg. §1.404(b)-1T for deferred comp; §404(a)(5)/§267(a)(2) for related-party/owner comp: paid by year-end).
   - PTET payment inside the year in states that require it (see `ptet-salt-planning`).
   - Retirement contributions and plan adoption: route to `retirement-plan-tax-design`.
2. **Dec: execute and document.** Execute only approved levers. Keep a lever log: approver, date, document, amount. *Check:* every executed lever has a placed-in-service record, invoice, payment proof or board/owner approval.
3. **Jan 1 to 15: cutoff and reconciliations.** Bank recs for every account through Dec 31; AR/AP cutoff; inventory count roll-back; payroll year-end. Reconcile 4 quarterly 941s to W-3 to GL wages and payroll taxes: tolerance USD 0 on tax, under USD 50 on rounding (route to `payroll-tax-compliance`). *Check:* signed reconciliation per account.
4. **Jan: 1099 and W-2.** 1099-NEC/MISC threshold for payments made after 2025 is **USD 2,000** (§6041(a), (h); OBBBA §70433), indexed after 2026; collect W-9s from every payee above USD 600 as a buffer. Attorneys' gross proceeds are reportable even to corporations (§6045(f)(1); Reg. §1.6045-5(a)(1), (d)(1)). Payments by credit card/PayPal are excluded (reported on 1099-K; §6050W(e) threshold USD 20,000 and 200 transactions, OBBBA §70432; Reg. §1.6041-1). TIN-match before filing. Due **Feb 1, 2027** (Jan 31 is a Sunday; §6071(b), §7503). *Check:* vendor total per 1099 ties to AP vendor ledger less card payments.
5. **Jan 15 to 31: tax adjusting entries** (proposed, never posted without approval; route postings to `close:je`). Typical entries: tax depreciation true-up on the tax register; accrued bonus and vacation (§461(h), §404); inventory §263A and lower-of-cost/NRV; bad debts (specific charge-off only, §166); meals 50% and entertainment 0% (§274(n)(1), (a)(1)); fines and penalties (§162(f)); life insurance; related-party transactions; capitalized costs (§263(a), §174A for domestic R&E now currently deductible; foreign R&E 15-year). *Check:* each entry cites the Code section and the supporting document.
6. **Owner and entity items.**
   - S-corp: stock and debt basis (Form 7203), distributions vs AAA and basis, shareholder loans, >2% shareholder health insurance in W-2 Box 1 (Notice 2008-1), reasonable compensation (route `s-corp-owner-compensation`).
   - Partnership: tax-basis capital accounts (required on Schedule K-1; start year [unverified at primary source: cached 1065 instructions are the 2025 version]), guaranteed payments, §704(c), outside basis.
   - Entity: intercompany eliminations and due-to/due-from tie out (route `intercompany-transfer-pricing`), sales/payroll/property by state for apportionment, nexus changes (`state-income-tax-nexus`).
7. **§163(j) interest limitation.**
   - Exemption: average annual gross receipts of the prior 3 tax years (aggregated across the controlled group, §448(c)/§52) at or below the inflation-adjusted threshold (USD 31M for 2025, Rev. Proc. 2025-28 §3.02; **USD 32M for 2026**, Rev. Proc. 2025-32 §4.30; §163(j)(3), §448(c)) and not a tax shelter. Small business taxpayers generally do not file Form 8990 (exception: excess business interest from a partnership; Form 8990 instructions).
   - If not exempt: **ATI is EBITDA-based** for tax years beginning after Dec 31, 2024 (§163(j)(8)(A)(v), OBBBA §70303). Compute ATI = tentative taxable income without business interest expense (BIE), business interest income (BII), NOL, §199A, **plus depreciation, amortization and depletion**; exclude §951(a), §951A and §78 inclusions and related deductions (§163(j)(8)(A)(vi)).
   - Limit = BII + 30% x ATI + floor plan financing interest (§163(j)(1)). Excess BIE carries forward indefinitely (§163(j)(2); partnership: at partner level via §163(j)(4)).
   - Elections: real property trade or business and farming elect-out (permanent ADS, loses bonus on those assets); Rev. Proc. 2026-17 allowed withdrawal of §163(j)(7) elections for tax years beginning in 2022-2024 by an amended return or AAR due by the earlier of Oct 15, 2026 or the end of the limitations period (§4.01(3)(a)); that window has closed.
   - *Check:* ATI reconciles to taxable income on the tax return draft; carryforward rolls from the prior Form 8990.
8. **Build the book-to-tax package.** Schedule M-1 (assets < USD 10M) or M-3 (>= USD 10M total assets); Schedules L, M-1 and M-2 are not required when total receipts and total assets are both under USD 250,000 (Form 1120 instructions, 2025 version; confirm on the 2026 instructions). Each M-1 line: book amount, tax amount, difference, type (permanent/temporary), ledger reference, authority. PTET payments and state taxes are not double-counted. *Check:* net book income + M-1 adjustments = taxable income to the dollar; unreconciled difference shown, never plugged.
9. **Hand off.** Send the package to the CPA by **Feb 15** (pass-throughs) and **Mar 15** (C-corp provision), 30-minute hand-off call, CPA open-items list cleared by the CFO within 3 business days. Chain: run `small-business:tax-season-organizer` for owner documents and the vendor list, then `small-business:tax-prep` once the CPA confirms the package. Decision rule: if book close is not final by **Feb 10**, file Form 7004 on Feb 25 and do not rush K-1s. *Check:* `deliverable-tieout-review` passes on the package.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Asset ordered before Dec 31 but not in service | No 2026 bonus or §179 (both require placement in service: §168(k)(1)(A), §179(a)). Move to 2027 or accelerate delivery and use. |
| Average gross receipts <= USD 32M (2026, Rev. Proc. 2025-32 §4.30) | §163(j) exempt; cash method permitted; §263A/inventory relief (route `accounting-method-changes`). |
| Controlled group aggregates above threshold | Test on the aggregate; a holdco with three clients can cross it. |
| Payroll variance (941 vs GL) > USD 0 on tax | Open item; resolve before W-2. |
| Vendor paid >= USD 2,000 in 2026, no W-9 | Backup withholding 24% on subsequent payments (§3406(a)(1)); file 1099 with "TIN missing". |
| Owner basis unknown | No distribution in excess of AAA; flag potential §1368(b)(2) (S corp) or §731(a)(1) (partnership) gain. |
| Prior-year safe-harbor shortfall | Compute Form 2220 (C-corp; §6655) or Form 2210 (owner; §6654) before filing. |
| Provision not final by Mar 15 (C-corp) | Extend (Form 7004), pay estimated balance by Apr 15. |

## Formulas

- **ATI (post-2024)** = tentative taxable income (before BIE, BII, NOL, §199A) + depreciation + amortization + depletion.
- **§163(j) limit** = BII + 0.30 x ATI + floor plan interest. **Deductible BIE** = min(BIE + carryforward, limit). **New carryforward** = BIE + prior carryforward - deductible BIE.
- **Tax value of EBITDA basis** = (limit under EBITDA - limit under EBIT) x tax rate.
- **M-1:** taxable income = book income + non-deductible expenses + book depreciation - tax depreciation +/- timing items.

**Worked example** (C-corp, USD M, tax year 2026) [Calc]:

| Item | Amount |
|---|---|
| Tentative taxable income before BIE, BII, NOL | 10.00 |
| Depreciation and amortization deducted | 3.00 |
| **ATI (EBITDA basis)** | 10.00 + 3.00 = **13.00** |
| BII / BIE | 0.20 / 5.00 |
| Limit = 0.20 + 0.30 x 13.00 | **4.10** |
| Deductible BIE = min(5.00, 4.10); carryforward | 4.10; **0.90** |
| Old EBIT basis: ATI 10.00; limit = 0.20 + 3.00 | 3.20; carryforward 1.80 |
| Extra deduction from EBITDA basis | 4.10 - 3.20 = 0.90 |
| Tax value at 21% federal | 0.90 x 0.21 = **USD 0.189M** |

State conformity differs: some states decouple from the OBBBA §163(j) change (Michigan, Pennsylvania [unverified at primary source: state statutes not retrieved]), creating a state add-back and a separate state carryforward.

## Meals policy and account mapping (IRC §274 as changed by OBBBA §70305)

Added 2026-12-08 from the tax strategy atlas (entry 7); quotes verified and logged in `verification/wealth-results.jsonl`.

- **Entertainment.** No deduction for an item "with respect to an activity which is of a type generally considered to constitute entertainment, amusement, or recreation" (§274(a)(1)(A)), whatever the business purpose. Client sports and theater tickets are zero.
- **Business meals.** The deduction "shall not exceed 50 percent of the amount of such expense" (§274(n)(1)).
- **Employee events.** "Expenses for recreational, social, or similar activities (including facilities therefor) primarily for the benefit of employees" are excepted from the entertainment disallowance (§274(e)(4)); the exception covers events for employees other than highly compensated employees (§414(q)), so open holiday parties and picnics to all employees and keep an eligibility list.
- **Employer-convenience meals.** After OBBBA, "any expense for meals described in section 119(a)" is nondeductible (§274(o)(2)) for amounts paid or incurred after December 31, 2025 (P.L. 119-21 §70305). Office cafeterias, free lunches and snacks therefore lose the deduction for 2026 and later (previously partly deductible). A new exception covers remote-site food for workers on fishing vessels and processing facilities (§274(n)(2)(C)(v)).
- **Substantiation.** Amount, time and place, business purpose and business relationship, supported by "adequate records or by sufficient evidence corroborating the taxpayer's own statement" (§274(d)). Where a meal and an entertainment event are billed together, the costs must be separately stated [unverified at primary source: separate-statement rule is in Reg. §1.274-12, not quoted].
- **Account mapping.** Four GL accounts: (1) meals 50%, (2) meals 100% (§274(e) exceptions, such as items sold to customers), (3) employee events 100%, (4) nondeductible entertainment and employer-convenience meals. Capture attendees and purpose on the receipt or card memo.
- **Worked example [Calc].** USD 20,000 of client meals (50%) = USD 10,000; USD 8,000 holiday party (100%) = USD 8,000; USD 5,000 client sports tickets = USD 0. Deduction USD 18,000; at 37%, USD 6,660 saved. An office cafeteria subsidy of USD 30,000 that was 50% deductible [Est] now adds USD 15,000 of taxable income for 2026 (about USD 5,550 of tax at 37%).
- **Tier.** CORE. State conformity varies (`state-income-tax-nexus`).
- *Check:* the GL maps to the four accounts; M-1 adjustments for meals and entertainment tie to the accounts; the 2026 cafeteria and snack spend is moved to nondeductible.

## Deliverable

1. **Verdict line:** `Year-end tax close, TY2026, 4 entities: 3 ready for CPA, 1 open (basis data). 163(j): limit USD 4.10M vs BIE USD 5.00M, carryforward USD 0.90M. Dec 31 actions open: 2 (PTET payment, equipment in service).`
2. **Checklist** with date, owner, status, evidence.
3. **Tax adjusting entries** (proposed) table: entry, Code/Reg., amount, support, approver.
4. **Workpaper package** (`YE-Tax-Package-TY2026/`): TB to tax bridge; M-1/M-3; depreciation tax register; payroll reconciliation; 1099 file; basis schedules; 163(j) (Form 8990 workings); carryforward roll; open-items list.
5. **Not checked** list (basis estimates, state conformity, items waiting on third parties).
All items labeled `proposed`; nothing posted, filed or signed.

## Red flags

- Owner personal expenses booked to COGS or professional fees.
- Assets capitalized by invoice date rather than in-service date; bonus claimed on property in transit.
- Missing 1099 for attorneys; 1099s filed without TINs.
- 941s that do not tie to W-3 or GL wages.
- Distributions exceeding S-corp basis; partner capital negative without a plan.
- §163(j) exemption claimed without aggregating the controlled group (§163(j)(3); §448(c)(2)).
- PTET payment booked as a deductible tax at the entity and again as a state-tax add-back on M-1.
- Provision not final but no extension filed.

## Common mistakes

- Treating the tax package as a GAAP close output: M-1 items are not reversing entries.
- Applying the old EBIT-basis ATI to 2025 or 2026 years from habit.
- Forgetting the Jan 15 owner estimate and the Feb 1 information return deadline in the same two weeks.
- Moving a lever late (Dec 28) without cash approval.
- Not rolling forward the prior 8990 carryforward.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Oct 15 | Kickoff, projection | CFO |
| Dec 1 | Lever list frozen | CFO and owners approve |
| Dec 31 | Execution deadline | Controller |
| Jan 15 to Feb 1 | Reconciliations, W-2/1099 | Controller; payroll provider |
| Feb 15 / Mar 15 | Package to CPA | Controller sends; CFO signs transmittal |

## Sources

- IRC §163(j), §168(k), §179, §174A, §448(c), §461(h), §404; Reg. §1.263(a)-4(f); Form 8990 instructions; Rev. Proc. 2025-32 (2026 inflation adjustments); Rev. Proc. 2026-17 (§163(j)(7) election withdrawal).
- Primary: 26 USC §163(j)(3), (8)(A)(v); OBBBA P.L. 119-21 §70303, §70301, §70432, §70433; Rev. Proc. 2025-32 §§4.24, 4.30; Rev. Proc. 2025-28 §3.02; Rev. Proc. 2026-17 §4.01; Form 8990 and Form 1120 instructions. Verified at primary source 2026-12-08.
- `references/rates-2026.md`; research `02-tax.md` §0, §2.2, §2.6.
