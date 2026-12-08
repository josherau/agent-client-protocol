---
name: nonprofit-finance-and-compliance
description: >-
  Runs finance and compliance for 501(c)(3) nonprofits and for-profit spin-outs of a nonprofit: Form 990 and
  schedules (A, B, L, O), filing deadlines and penalties, net assets with and without donor restrictions and
  functional expense allocation, unrelated business income (UBIT, Form 990-T), private benefit and inurement,
  Section 4958 excess benefit and the rebuttable-presumption procedure, public support tests, and spin-out
  mechanics (IP at fair market value, shared services, parent equity, board independence). Use when a user says
  "Form 990", "UBIT", "990-T", "excess benefit", "4958", "public support", "spin-out from a nonprofit", "functional
  expenses". Not for federal grant cost rules (grants-and-federal-awards-finance) or entity choice (entity-selection-conversion).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, tax-strategy-lens, entity-governance-calendar, intercompany-transfer-pricing]
  feeds: [grants-and-federal-awards-finance, government-contracts-pricing, healthcare-pricing-and-reimbursement, equity-fundraising-playbook, tax-compliance-calendar, audit-readiness]
---

# Nonprofit Finance and Compliance

Produces the compliance file for a 501(c)(3): which annual return it files and when, a net-asset and functional-expense schedule that ties to the audit, a UBIT screen, a Section 4958 control file for every insider transaction, a public-support computation, and, for a spin-out, the arm's-length file that lets a for-profit subsidiary or affiliate deal with its nonprofit parent without creating excess benefit, private benefit or an unrelated-income problem. Audience: CFO, executive director, board finance and audit committee, outside CPA and exempt-organization counsel.

Governing principle: **tax exemption is a conditional privilege, and every dollar that moves between the nonprofit and an insider or a for-profit must be provable as arm's-length.** The file is built before the transaction, not after the notice. Statute and regulation are quoted in `references/thresholds-and-penalties.md`; claim log in `verification/nonprofit-govcon-results.jsonl`.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to a nonprofit and its spin-outs. Lenses firing by default: risk and controls, stakeholders (board, funders, regulators), tax, value (spin-out pricing), cash and capital.

- **Test the insider transaction before the board vote.** The Section 4958 exposure arises at the moment value moves to a disqualified person, so the three-part procedure (conflict-free body, comparables, concurrent minutes) has to exist before approval; a memo written after a Form 990 Schedule L question is evidence of a gap, not a defence. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging); [FW](../../resources/secret-cfo/FRAMEWORKS.md#three-lines-for-ethical-grey-zones))
- **Restricted cash is not usable cash.** A balance that is mostly donor-restricted or grant-advance money funds payroll only if the restriction allows it; show net assets with and without donor restrictions next to the 13-week forecast so the board sees the cash it can really spend. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast))
- **Functional allocation is a control, not a formatting task.** Program, management and fundraising ratios are read by funders and watchdogs, so the allocation basis (time, space, headcount) is written down, applied the same way each year, and reviewed by someone outside the preparer. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accountant-in-chief-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules))
- **Tax lens: income from a controlled for-profit can be taxable to the parent.** Royalties, rent and interest paid by a controlled subsidiary are pulled into unrelated income to the extent they reduce the subsidiary's net unrelated income; price the IP license and shared services with that in mind, and route structure questions to `tax-strategy-lens`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Value lens: the spin-out's price is a fair-market-value question the nonprofit cannot waive.** An IP transfer below value is a benefit to whoever holds the equity; commission an independent valuation and keep the nonprofit's equity stake, license terms and any sublicense rights consistent with it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **Name who owns the conflict file.** The board secretary or general counsel, not the CFO alone, holds annual disclosures and recusal records; the CFO owns the numbers, and the two sign separately. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))

## When to use / when not

| Use | Route instead |
|---|---|
| Choose and prepare the annual information return; set the calendar | Federal deadlines across all entities → `tax-compliance-calendar` |
| Insider pay, loans, leases, IP or services with a nonprofit | Healthcare referral-law and FMV pricing → `healthcare-pricing-and-reimbursement` |
| Earned or licensing income of a nonprofit; sponsorship; UBIT | Choosing a legal entity from scratch → `entity-selection-conversion` |
| Public charity vs. private foundation status; public support computation | Federal grant cost principles and audits → `grants-and-federal-awards-finance` |
| Spin-out of a program or technology into a for-profit | Pricing a government proposal → `government-contracts-pricing` |
| Net assets, restrictions, functional expense schedule | Audit support and PBC lists → `audit-readiness` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| IRS determination letter, bylaws, conflict-of-interest policy, last 3 returns | Board secretary, IRS | Yes | STOP: status and filing history drive everything. |
| Trial balance with fund, class and function dimensions; audited statements if any | GL, auditor | Yes | STOP for net-asset and 990 work. |
| Gross receipts and total assets for the year and prior years | GL | Yes | Compute from the GL; flag. |
| List of officers, directors, key employees, highest-paid, and family and business ties | HR, D&O questionnaires | Yes | STOP for Schedule L and 4958. |
| Contracts with insiders and related entities (leases, loans, services, IP) | Legal, AP | Yes | List as not reviewed. |
| Donor and grant agreements with restrictions | Development, grants | Yes for net assets | Treat all as unrestricted only with a written note. |
| Any for-profit subsidiary or affiliate: cap table, license, shared-services agreement | Legal, spin-out CFO | If spin-out | STOP for the spin-out step. |

## Procedure

**Model routing:** Steps 1, 2 and 5 (deadline computation, net-asset roll-forward, public support arithmetic) are mechanical: Haiku/script. Steps 3, 4, 6 and 7 turn on facts and law and stay with the top model, with counsel review before anything is filed or approved.

1. **Pick the return and the date.** Form 990 is due on the 15th day of the 5th month after year end (May 15 for a calendar year). Gross receipts normally USD 50,000 or less may file Form 990-N; gross receipts under USD 200,000 and assets under USD 500,000 may file Form 990-EZ; otherwise Form 990. A controlling organization under §512(b)(13) files Form 990, not 990-EZ. Three consecutive years without a return revokes exemption automatically (§6033(j)). Late-filing penalty is USD 25 a day up to the lesser of USD 13,000 or 5% of gross receipts, or USD 130 a day up to USD 65,000 above USD 1,309,500 of gross receipts; amounts from the 2025 instructions, confirm the filing-year instructions. *Check:* the return type, due date, extension (Form 8868) [unverified at primary source: Form 8868 instructions not fetched] and e-file status are on the calendar for each entity.
2. **Net assets and functional expenses.** Report net assets in two classes, without and with donor restrictions, and release restrictions as purpose or time conditions are met [unverified at primary source: ASC 958 and ASU 2016-14 text not retrievable; fasb.org returned 403]. Form 990 Part IX requires a 501(c)(3) to complete all four columns (total, program, management and general, fundraising); where the system does not allocate, any reasonable method is allowed. Document the basis (time studies, square feet, headcount) once a year. *Check:* net assets roll-forward ties to the audit; Part IX total ties to Part I and the statement of activities.
3. **Public charity status and support.** Compute the public support test over a 5-year window (current year plus 4 prior years). Pass if public support is at least 33 1/3% of total support (Schedule A Part II), or at least 10% with the facts-and-circumstances showing. A §509(a)(2) charity needs more than one-third of support from gifts and related receipts and not more than one-third from investment income and net UBTI. Schedule B lists contributors of USD 5,000 or more; a public charity can use the special rule (greater of USD 5,000 or 2% of Part VIII line 1h). *Check:* the five-year table is filed with the working papers; the margin to 33 1/3% is stated, and a margin under 5 points triggers a donor-development plan [H].
4. **UBIT screen.** For each revenue stream ask: trade or business, regularly carried on, and not substantially related to the exempt purpose (§513(a)). Sponsorship, licensing, rentals with services, and activities through a controlled for-profit are the usual traps. Tax is at the corporate rate (21% on Form 990-T) with a USD 1,000 specific deduction, with separate computation for each unrelated trade or business (§512(a)(6)); file Form 990-T when gross income from an unrelated business is USD 1,000 or more. Dividends, interest and most capital gains are excluded (§512(b)(1), (5)), but royalties, rents and interest from a controlled entity are not (step 7). *Check:* each stream is tagged related, unrelated or excluded with the reason; a Form 990-T filing decision is recorded.
5. **Section 4958 register.** List every disqualified person: anyone with substantial influence in the last 5 years, family, and 35%-controlled entities. For each transaction (compensation, loans, leases, purchases, grants, IP) record the economic benefit and the value of consideration; an excess is taxed at 25% on the disqualified person and 10% on a knowing manager (capped at USD 20,000 per transaction), and 200% if not corrected. *Check:* the register is complete from questionnaires and the AP vendor list matched against officers' affiliations.
6. **Rebuttable presumption file.** For each insider arrangement, obtain: (1) advance approval by an authorized body of conflict-free members; (2) comparability data relied upon (for compensation, data on three comparable organizations suffices when gross receipts are under USD 1 million; for property, independent appraisals); (3) concurrent documentation, prepared before the later of the next meeting or 60 days after the action. The presumption applies to property transfers at fair market value as well as pay. *Check:* minutes show terms, the vote, who was present and recused, the data relied on, and the basis for any figure outside the data range.
7. **Spin-out file.** For a for-profit created from a nonprofit program: (a) transfer IP by written assignment at independent-valuation fair market value, or license it on documented arm's-length terms; confirm any federal funding agreement allows assignment, since a nonprofit contractor needs agency approval to assign rights in a subject invention (37 CFR 401.14(k)(1)); (b) shared services (finance, HR, space, lab) charged at documented cost allocation with a signed agreement, invoiced monthly and settled in cash; (c) equity held by the nonprofit is a program-related or investment decision for the board, with a valuation and an exit plan; (d) a license or services payment from a controlled subsidiary (more than 50% ownership) can be unrelated income to the nonprofit (§512(b)(13)); (e) board independence: overlapping directors recuse on every related-party vote, and the for-profit has a majority of directors with no role at the nonprofit where possible; (f) data licences and patient or participant data go out under a written agreement counsel has cleared. Also tell the user that SBA treats a concern that controls or can control another as an affiliate (13 CFR 121.103), and that a nonprofit majority owner breaks SBIR eligibility (`grants-and-federal-awards-finance`). *Check:* each of (a) to (f) has a signed document, a valuation or cost basis, and a board minute.
8. **Executive pay excise tax (§4960).** For tax years beginning after 2025, a "covered employee" is any employee or former employee, no longer limited to the five highest paid; tax at the corporate rate applies to remuneration above USD 1,000,000 and excess parachute payments, and pay from related organizations is aggregated, so a spin-out salary for a nonprofit executive counts. *Check:* the list of covered employees with all related-organization pay summed.
9. **State charitable registration.** Charitable solicitation registrations, annual renewals and audit thresholds are set state by state [unverified at primary source: state registry sites not fetched]; keep a state matrix with renewal dates and the audit thresholds, confirmed by counsel. *Check:* every state where the organization solicits has a current registration or a documented exemption.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Gross receipts normally <= USD 50,000 | Form 990-N allowed |
| Gross receipts < USD 200,000 and assets < USD 500,000 | Form 990-EZ allowed; Form 990 for §512(b)(13) controlling organizations |
| No return for 3 consecutive years | Exemption revoked automatically; start reinstatement with counsel |
| Public support < 33 1/3% and < 10% | Loses §170(b)(1)(A)(vi) status; test §509(a)(2) or reclassify |
| Insider transaction, no conflict-free approval | Do not execute; use the rebuttable-presumption procedure first |
| Excess benefit found | Correct (repay with interest), report on the excise-tax form with counsel [unverified at primary source: Form 4720 instructions not fetched]; 200% tax if uncorrected |
| Unrelated gross income >= USD 1,000 | File Form 990-T |
| Royalty or rent from a >50% controlled subsidiary | Treat as unrelated income unless it does not reduce the subsidiary's net unrelated income |
| Nonprofit executive also paid by the spin-out | Aggregate pay for §4960; get a joint compensation review |

## Formulas

- **Public support %** = (public support over 5 years) / (total support over 5 years); test at 33 1/3% and 10%.
- **UBIT** = 21% x (unrelated gross income - directly connected deductions - USD 1,000 specific deduction), by unrelated activity.
- **Excess benefit** = value of benefit provided - value of consideration received. First-tier tax = 25% x excess; manager tax = 10% x excess, max USD 20,000.

**Worked example** [Calc]: a nonprofit pays its chief scientist USD 400,000 against comparables supporting USD 310,000. Excess = USD 90,000. Tax on the scientist 25% = USD 22,500; manager tax 10% = USD 9,000 (under the USD 20,000 cap); if not corrected, a further 200% = USD 180,000. With three comparables and conflict-free minutes before approval, the presumption would have shifted the burden to the IRS.

### Spin-out arm's-length checklist

| Arrangement | Document | Price basis | Evidence the board keeps |
|---|---|---|---|
| IP assignment or exclusive licence | Written assignment or licence, field and territory defined | Independent valuation; licence royalty benchmarked to comparable deals [H] | Valuation report, minutes, funding-agreement consent |
| Shared services (finance, HR, lab, space) | Master services agreement with a rate sheet | Actual cost with a stated allocation key, reviewed annually | Monthly invoice, time or space log, cash settlement |
| Nonprofit equity in the for-profit | Subscription agreement, investor rights | Valuation at issue; same terms as outside investors | Investment-committee memo, exit plan |
| Employee or officer overlap | Dual-employment and time-split letter | Time records; each entity pays only its share | Conflict disclosure, recusal in both boards |
| Data or patient-information licence | Data licence with permitted uses | Fair value or documented public-benefit rationale | Counsel clearance, IRB or privacy review where relevant [unverified at primary source: privacy rules not in scope] |
| Loans or guarantees | Note, security, interest | Market rate for a comparable unsecured credit | Credit memo, 4958 screen if an insider benefits |

### Net-asset classes (presentation)

Two classes: **without donor restrictions** (board-designated amounts stay here, disclosed separately) and **with donor restrictions** (purpose or time, plus amounts held in perpetuity) [unverified at primary source: ASC 958 not retrievable]. Release from restriction is shown as a transfer in the statement of activities when the purpose is met. Grant-advance cash is a liability (refundable advance) or a restricted contribution, depending on whether the award carries a barrier and a right of return; the choice follows the award terms and `revenue-recognition-606` is not the governing standard for contributions [unverified at primary source: ASC 958-605 not retrievable].

## Deliverable

1. **Verdict line:** `Nonprofit compliance FY26: Form 990 due May 15, 2027 (extension available); public support 36.1% (margin 2.8 points); 2 UBIT streams, USD 14,200 tax; 1 insider transaction without conflict-free minutes (USD 90,000 excess exposure).`
2. **Filing calendar** by entity and state with owners.
3. **Net-asset and functional-expense schedule** tied to the audit.
4. **Section 4958 register** and rebuttable-presumption files.
5. **UBIT screen** and Form 990-T decision.
6. **Spin-out arm's-length file** (valuation, license, services agreement, board record).
7. **Not checked** list.

## Red flags

- Officers or board members on both sides of a contract with no recusal minutes.
- An IP assignment to a spin-out with no valuation.
- Shared staff or space with no allocation basis and no invoices.
- A subsidiary paying the parent a royalty that was never screened for UBIT.
- Public support slipping year over year; one donor above the 2% line.
- Functional ratios that never change while activity does.
- Pay for the same executive at the nonprofit and the spin-out with no combined review.

## Common mistakes

- Treating the 4958 procedure as optional paperwork after the vote.
- Netting UBIT losses across different unrelated activities.
- Assuming a mission-related activity is related because the income funds the mission; the test ignores how the profit is used.
- Reporting contributions as exchange revenue (or the reverse) and mis-tagging restrictions.
- Forgetting the 2025 expansion of covered employees for the executive pay excise tax.
- Forgetting that grant-funded inventions need agency consent before assignment.

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Annually (Oct) | Conflict questionnaires; 4958 register | Board secretary, CFO |
| Annually (Feb to Apr) | Net assets, Part IX, UBIT screen, Schedule B | Controller, CPA |
| Each insider transaction | Presumption file before vote | Board chair, CFO |
| By May 15 (calendar year) | Form 990 and 990-T, or Form 8868 | CPA, CFO signs |
| Quarterly | Spin-out shared-service invoices and settlements | Controller |

## Sources

- IRC §§501(c)(3), 509(a)(2), 511 to 513, 4958, 4960, 6033; Reg. §§1.170A-9(f), 1.501(c)(3)-1(d), 53.4958-3, 53.4958-6; 2025 Instructions for Forms 990, 990-EZ, 990-T and Schedules A, B, L, O; 37 CFR 401.14(k); 13 CFR 121.103. Claims and verbatim quotes: `verification/nonprofit-govcon-results.jsonl`.
- Form 990 penalty and threshold amounts are from the 2025 instructions; confirm the instructions for the filing year. [unverified at primary source: filing-year instructions not yet published]
- ASC 958, ASU 2016-14 and state charitable registration are tagged unverified above.
