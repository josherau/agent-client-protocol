---
name: accounting-method-changes
description: >-
  Identifies, classifies and stages federal tax accounting method changes on Form 3115: method inventory,
  automatic (Rev. Proc. 2025-23 as modified) vs non-automatic (Rev. Proc. 2015-13) classification, section 481(a)
  adjustment computation and spread, cash-method eligibility under section 448(c), section 263A, depreciation and
  capitalization, advance payments (section 451(c)), and section 174A. Use when a user says "Form 3115", "change
  accounting method", "switch to cash method", "481(a) adjustment", "impermissible method", "de minimis safe
  harbor", "cost segregation catch-up". Not for ASC accounting policy changes (technical-accounting-memo), elections
  such as bonus/179 (fixed-asset-tax-depreciation) or the R&E credit (rd-expensing-and-credit).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, year-end-tax-close, fixed-asset-tax-depreciation, rd-expensing-and-credit]
  feeds: [income-tax-provision, tax-compliance-calendar, tax-planning-meeting, quality-of-earnings]
---

# Accounting Method Changes

Produces a method inventory, a ranked list of method change opportunities and corrections with the §481(a) adjustment and cash tax effect by year, and a staged Form 3115 package for the CPA to sign and file with the timely filed return. Audience: CFO, CPA, and diligence teams who ask whether the company's tax methods are permissible (QoE and tax diligence).

Governing principle: **a taxpayer adopts a method by using it on two consecutive returns (or one return for a permissible method plus a posted decision), and cannot change it without IRS consent (§446(e)).** Consent is automatic for listed changes if all conditions are met, and non-automatic otherwise. Changing without consent is an impermissible change, not an election. Filing before the IRS contacts the taxpayer about the method gives audit protection (Rev. Proc. 2015-13 §8.01, with the exceptions in §8.02(1)). Parameters: `references/rates-2026.md`.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to tax method changes. Lenses firing by default: tax (this skill is the tax lens, so bullets state the cash and value consequence of each choice), cash, risk. No pricing bullet: a method change does not set price.

- **Rank on cash tax by year, not on the adjustment.** A positive §481(a) spread and a negative one taken in full are opposite cash events; show cash tax by year with and without each change, and decide on the cash timing at the client's cost of funds, not on the size of the adjustment. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#what-about-cashflow-wac-question-and-cashflow-culture-drivers); [FW](../../resources/secret-cfo/FRAMEWORKS.md#profit-versus-cash-worked-example-ccc-maths))
- **Cash-method deferral is borrowed, and it reverses.** The deferral grows with receivables, so it funds growth and unwinds when growth stops, when the business is sold or when it falls out of eligibility; state the unwind year and size next to the saving. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#negative-working-capital-and-marginal-cash-economics); [FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **An impermissible method is a price lever for a buyer.** Found in diligence, it converts a planning item into an escrow, a price cut or a debt-like claim in the equity bridge; found first by the client, it is filed before IRS contact for audit protection. Ask whether a buyer would count the unreversed adjustment against price. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#ev-to-equity-bridge-and-working-capital-peg); [FW](../../resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging))
- **Put precision on items that move cash tax.** Inventory every method but write one-line dispositions for those whose adjustment is below materiality; spend workpaper time on the two or three items with the largest year-one and spread-year effects. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target))
- **Keep tax method and book policy on separate calendars.** A method change creates a deferred tax item, not a book restatement; confirm covenant EBITDA and reported earnings do not move, and do not let the filing date drag a book policy change into mid-year. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accounting-policy-changes-not-mid-year))

## When to use / when not

| Use | Route instead |
|---|---|
| Considering cash method, completed-contract, UNICAP relief | GAAP policy change or restatement → `technical-accounting-memo` |
| Found an impermissible method in a diligence or audit | IRS exam or notice → `tax-controversy-and-risk` |
| Capitalization policy, de minimis safe harbor, repairs vs improvements | Bonus, §179 and in-service dates → `fixed-asset-tax-depreciation` |
| Domestic R&E under §174A, retroactive small-business election | R&E credit calculations → `rd-expensing-and-credit` |
| Advance payments and deferred revenue tax treatment | Book revenue → `revenue-recognition-606` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Last 3 filed returns with method elections and Forms 3115 filed | CPA | Yes | STOP. Methods cannot be classified without the returns. |
| Average annual gross receipts, prior 3 years, controlled-group aggregated | Returns | Yes | STOP on the cash/UNICAP/§163(j) eligibility. |
| Balance sheet at the beginning of the year of change: AR, AP, inventory, prepaids, deferred revenue, accrued liabilities, fixed assets | Closed TB | Yes | STOP for the §481(a) computation. |
| Method inventory interview: revenue, inventory, depreciation, capitalization, bad debt, bonuses, UNICAP | CFO, CPA | Yes | List unknown methods as open. |
| Whether the taxpayer is under exam, or has a pending or prior-5-year Form 3115 for the same item | CPA | Yes | Exam removes audit protection (Rev. Proc. 2015-13 §8.02(1)); a same-item request bars automatic treatment (§5.05(1)). Hold until confirmed. |
| Cost segregation study, if depreciation catch-up | Engineer | Optional | Defer that item. |

## Procedure

**Model routing:** Steps 1 and 6 (extracting methods from returns, drafting schedules) are mechanical: Haiku/script. Steps 2 to 5 and 7 need judgment (consent, eligibility, spread, timing) and stay with the top model.

1. **Method inventory.** For each item in scope list: current method, first year used, whether used on 2+ returns, authority. Items: revenue (advance payments §451(c), long-term contracts §460), inventory (§471, §471(c) for small taxpayers), UNICAP (§263A), depreciation (MACRS class, bonus, §179, QIP, cost segregation), capitalization (§263(a), de minimis safe harbor, repairs Reg. §1.263(a)-3), bad debts (§166), prepaid and accrued items (Reg. §1.461-1(a)(2), 12-month rule, recurring item exception), bonuses, vacation, §174A R&E. *Check:* each row has a source (return page, workpaper).
2. **Classify the change.** (a) Is the present method permissible? Impermissible methods used on 2+ consecutively filed returns (an adopted method, Rev. Proc. 2015-13 §2.01(2)) need a change filed to get consent and audit protection; a single-return practice is generally not yet an adopted method. (b) Is the change on the automatic list in **Rev. Proc. 2025-23** (2025-24 I.R.B. 1476, effective Jun 9, 2025; replaces Rev. Proc. 2024-23; modified by Rev. Proc. 2025-28 for TCJA §481(a) recovery and by **Rev. Proc. 2026-32**, effective for Forms 3115 filed after Sep 4, 2026 (§6.01), which extends time and waivers for automatic §174 changes through taxable years beginning before 2028)? If yes use the DCN (designated change number). (c) If not listed: non-automatic under **Rev. Proc. 2015-13**, with a user fee, a request filed in advance of the year-end of change, and IRS letter ruling process. **Verify the current automatic-change procedure** each filing season: the list is revised several times a year; confirm in the current Internal Revenue Bulletin that no later revenue procedure supersedes 2025-23, and confirm the 2026 user fee (Rev. Proc. 2026-1, Appendix A; USD 13,225 for 2026, same amount before and after 1/29/2026). *Check:* each change cites DCN or non-automatic basis.
3. **Eligibility screens (automatic):** the change is on the list and meets the list's requirements; no overall-method change in the last 5 years (Rev. Proc. 2015-13 §5.04); no change or applied-for change for the same item in the last 5 years, with exceptions (§5.05, including a pending Form 3115); no §381(a) transaction or final year of the business (§§5.02-5.03). Exam does not bar an automatic change but removes audit protection for prior years (§8.02(1)). Eligibility-rule waivers apply to specified changes (e.g., §174 changes under 2026-32). *Check:* a screen checklist signed by the CPA.
4. **Compute the §481(a) adjustment** as the cumulative difference between the old and new method at the beginning of the year of change (the first day), so that no item is duplicated or omitted. Positive (income-increasing) adjustments are generally spread over **4 tax years**; negative (income-decreasing) adjustments are taken **entirely in the year of change** (Rev. Proc. 2015-13 §7.03(1)). A positive adjustment under USD 50,000 may be taken in one year by election (§7.03(3)(c)). Exceptions: some changes use cutoff (no §481(a)), 1-year or 2-year spreads (for example under Rev. Proc. 2026-32 §3.01(iii)), or an unfavorable-adjustment cap. Compute the cash tax effect by year at the blended rate. *Check:* beginning balances tie to the closed TB; a roll-forward proves the adjustment runs to zero.
5. **Cash method eligibility (§448(c), §471(c), §263A(i)).** A taxpayer may use the cash method, and is exempt from inventory accounting (use non-incidental materials and supplies or the books-and-records method under §471(c)) and from UNICAP, if average annual gross receipts of the prior 3 years are at or below the inflation-adjusted threshold (**USD 32M for 2026**, Rev. Proc. 2025-32 §4.30; USD 31M for 2025), aggregated across the controlled group, and the taxpayer is not a tax shelter. Partnerships and S-corps with C-corp partners/shareholders: apply the test at the corporate level (§448(a)(1)). Long-term contracts: completed-contract available to small contractors under §460(e). *Check:* the gross receipts test is computed with the aggregated group and attached to the file.
6. **Build the Form 3115 package (proposed, not filed).** Components: Form 3115 completed with DCN or non-automatic items; Part IV §481(a) schedule; statements (description of old and new method, authority, facts); signature page for the taxpayer (and the preparer); timing. **Automatic changes:** original attached to the timely filed (including extensions) federal return for the year of change, and a duplicate copy sent to the IRS office stated in the revenue procedure by the same date. **Non-automatic:** filed no later than the last day of the year of change, plus fee. Consolidated groups: parent files; each member's change is separately scheduled. *Check:* a filing calendar row with deadline in `tax-compliance-calendar`; copy-to-IRS step on the checklist.
7. **Book and monitor.** Record deferred taxes (ASC 740) for the §481(a) adjustment (route `income-tax-provision`); update accounting policies, tax fixed-asset register and calendar; set a recheck at next return that the new method is used consistently. Do not change again within 5 years without counsel. *Check:* year-1 and year-2 returns use the new method; the §481(a) installment is on the return.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Current method impermissible, used on 2+ returns | File Form 3115 now; automatic if listed; file before any IRS contact for audit protection |
| Receipts <= USD 32M (2026), accrual taxpayer with inventory | Evaluate cash method and §471(c); compute AR/AP effect |
| §481(a) positive | 4-year spread by default (Rev. Proc. 2015-13 §7.03(1)); one-year election if the adjustment is under USD 50,000 (§7.03(3)(c)) |
| §481(a) negative | Take all in the year of change |
| Change not on automatic list | Non-automatic: file before year-end of the year of change; budget fee and letter ruling timing |
| Taxpayer under exam on the same item | Automatic generally unavailable; consider consent from exam team |
| Change same item within 5 years | Eligibility rule issue; check waivers |
| Domestic R&E after 2025 under §174A | Method change status: check Rev. Proc. 2025-28 and 2026-32 (Rev. Proc. 2025-23 §7.02(3) covers domestic R&E changes only for taxable years beginning before 1/1/2026, so changes for later years are outside the automatic list) |
| Deferred revenue where books recognize over time | §451(c) one-year deferral for advance payments (Reg. §1.451-8) |

## Formulas

- **§481(a) adjustment (accrual to cash, no inventory/deferred revenue)** = - (AR) + (AP and accrued deductible liabilities) at the beginning of the year of change.
- **Annual cash tax effect (negative adjustment)** = adjustment x rate in the year of change. **Positive adjustment** = adjustment / 4 per year x rate.
- **PV of a spread** = sum (installment x rate) / (1 + discount rate)^t.
- **Gross receipts test** = average of annual receipts for the 3 preceding tax years (annualize short years); compare to the §448(c) threshold.

**Worked example** [Calc], calendar-year C-corp (21% federal rate), no inventory, no deferred revenue, beginning of 2026 balance sheet: AR USD 2,400,000; AP and accrued deductible liabilities USD 900,000; average gross receipts USD 18M (below USD 32M).

| Item | Amount |
|---|---|
| §481(a) = -2,400,000 + 900,000 | **USD (1,500,000)** negative (favorable) |
| Taken entirely in 2026 | Taxable income reduced by 1,500,000 |
| Federal cash tax effect = 1,500,000 x 21% | **USD 315,000** one-time deferral |
| Reversal | If growth stops and AR/AP stay flat there is no reversal; if the business shrinks the deferral reverses |

Opposite case: a correction of an impermissible method with a positive adjustment of USD 800,000 spread 4 years = USD 200,000 per year on 2026 to 2029 returns; at 21% = USD 42,000 of tax per year. Filing before an exam keeps the 4-year spread; a change made while under exam is ordinarily made in the earliest year under examination with a one-year §481(a) adjustment (Rev. Proc. 2015-13 §2.09; see §8 for audit protection).

## Deliverable

1. **Verdict line:** `3 items identified for TY2026: cash method (§481(a) USD (1.50M), 2026 deferral USD 315,000); QIP capitalization correction (positive USD 800,000, USD 200,000 a year for 4 years); de minimis safe harbor election (annual return statement under Reg. §1.263(a)-1(f)(5), no Form 3115). Both Form 3115 changes automatic under Rev. Proc. 2025-23 (verify list); none under exam.`
2. **Method inventory** table: item | current | permissible? | proposed | automatic DCN or non-automatic | §481(a) | spread | cash tax by year.
3. **§481(a) workpaper** with TB tie and roll-forward.
4. **Form 3115 draft package** (`Form-3115-DRAFT-<item>.pdf`/workbook) labeled `proposed`, with the filing checklist.
5. **Provision impact** note for `income-tax-provision` and calendar entries.
6. **Not checked:** state conformity to each method change, exam status confirmation, user fee.

## Red flags

- Changing method without consent (including switching cash/accrual in a return without a Form 3115).
- Duplication or omission of an item because the §481(a) was computed on the wrong date.
- Changing the same method year after year.
- Cash method used by a taxpayer over the receipts threshold or one with a tax shelter.
- A "partnership with a C-corp partner" ignoring the §448(a)(2) corporate-partner test.
- Using Rev. Proc. 2024-23 or a stale automatic list for a 2026 filing.
- Missing the copy to the IRS for an automatic change.

## Common mistakes

- Treating a positive §481(a) as a one-year hit; spread is 4 years in the common case.
- Assuming cash method eliminates inventory accounting without choosing §471(c) treatment.
- Ignoring state conformity (states may not accept the spread or the method).
- Forgetting that a deferral reverses on a sale or liquidation, and that buyers price it in a deal.
- Filing Form 3115 after the return is filed (automatic procedure requires attachment to the timely return; late relief rules are narrow).

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Annually, Q4 | Method inventory refresh with the lever list | CFO, CPA |
| Before year-end | Non-automatic request filed (if any) | CPA files; CFO approves |
| With the return | Automatic Form 3115 + IRS copy | CPA; CFO signs |
| After filing | Provision entry, calendar, consistency check | Controller |

## Sources

- IRC §446(e), §481(a), §448(c), §263A(i), §471(c), §451(c), §460, §174A; Reg. §1.446-1(e); Rev. Proc. 2015-13 (non-automatic); Rev. Proc. 2025-23 (automatic list, 2025-24 I.R.B. 1476, effective Jun 9, 2025); Rev. Proc. 2025-28 (2025-38 I.R.B. 393); Rev. Proc. 2026-32 (Sep 4, 2026 filing cutoff, §6.01; waivers for taxable years beginning before 1/1/2028); Rev. Proc. 2026-1, Appendix A (user fee USD 13,225). Verified at the revenue procedures themselves 2026-12-08.
- Research `02-tax.md` §2.19; `references/rates-2026.md`.
