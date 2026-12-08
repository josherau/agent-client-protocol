---
name: grants-and-federal-awards-finance
description: >-
  Runs finance for federal grants and cooperative agreements under 2 CFR 200 as revised effective October 1, 2024:
  cost principles and allowability, the de minimis indirect rate and negotiated-rate strategy, time and effort,
  drawdowns and cash management, subawards, program income, single-audit threshold, records and closeout. Covers
  SBIR/STTR basics (phase award guidelines, reauthorization, STTR work split, ownership and affiliation rules,
  PI employment), budget justification for a startup, and ARPA-H indirect-cost reporting. Use when a user says
  "NIH grant", "SBIR", "STTR", "ARPA-H", "indirect rate", "de minimis", "single audit", "allowable cost". Not for
  FAR contracts or proposal pricing (government-contracts-pricing).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, nonprofit-finance-and-compliance, equity-fundraising-playbook, rd-expensing-and-credit]
  feeds: [government-contracts-pricing, nonprofit-finance-and-compliance, equity-fundraising-playbook, audit-readiness, board-pack-builder]
---

# Grants and Federal Awards Finance

Produces the award finance file: an allowability screen for every cost line, a budget and justification a reviewer can fund, an indirect-cost strategy (de minimis or negotiated), a drawdown and cash plan, a subaward and monitoring file, and a closeout calendar. For an innovation company it adds an SBIR/STTR eligibility memo that tests ownership, affiliation and partner structure before any money is spent on an application. Audience: CFO, principal investigator, grants administrator, board, and the nonprofit parent if there is one.

Governing principle: **a federal award is reimbursement of allowable, allocable, documented cost, not revenue to be earned.** Every cost has to pass the same four tests (necessary and reasonable, allocable, consistent, documented), and the file has to exist before the audit, not after. Quotes are in `references/uniform-guidance-and-sbir-quotes.md`; claim log in `verification/nonprofit-govcon-results.jsonl`.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to federal awards. Lenses firing by default: cash and capital, risk and controls, tax, value (non-dilutive funding), stakeholders (program officer, parent, subrecipients).

- **An award is a reimbursement, so fund the float.** Costs are incurred before they are drawn; model drawdown timing in the 13-week forecast and size the working-capital gap for the slowest review cycle, because a startup that runs payroll ahead of reimbursement can exhaust cash with the award fully funded. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast); [FW](../../resources/secret-cfo/FRAMEWORKS.md#working-capital-requirement-for-project-based-work))
- **The indirect rate is the lever; pick it with the base in front of you.** Compare the 15% default on modified direct costs with a negotiated rate by dividing your real indirect pool by the same base; if the real ratio is clearly higher, the negotiation effort pays, and if it is lower, the default may recover more than you spend. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contract-costing-sanity-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#repricing-after-costing-errors-direct-vs-indirect))
- **Charge the same cost the same way every time.** A cost charged as direct on one award and indirect on another is a classic finding; write the direct-versus-indirect policy once and apply it to every project and funder. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accountant-in-chief-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules))
- **Tax lens: non-dilutive funding still has tax edges.** Grant income to a for-profit is generally taxable revenue offset by the funded costs, and funded research costs can interact with the R&D credit and capitalization rules; route to `rd-expensing-and-credit` and `tax-strategy-lens` before booking. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Value lens: non-dilutive money is cheap capital only if the strings are priced.** Compare the grant's reimbursement float, reporting cost, IP and data terms and ownership restrictions to a priced equity round; a grant that blocks a future investor class costs more than its face value. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#duration-matched-funding-and-the-eight-instruments); [FW](../../resources/secret-cfo/FRAMEWORKS.md#capital-raise-game-plan))
- **Check eligibility before writing the proposal.** Majority ownership by a nonprofit or an affiliate set-up can disqualify an SBIR applicant outright; spend a day on ownership and affiliation first, because a perfect application from an ineligible concern is a wasted quarter. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing); [FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))

## When to use / when not

| Use | Route instead |
|---|---|
| Budget, justification and indirect strategy for a grant or SBIR/STTR application | Pricing a FAR contract or an ARPA-H contract proposal → `government-contracts-pricing` |
| Allowability, time and effort, drawdowns, closeout | Nonprofit returns, UBIT, 4958 → `nonprofit-finance-and-compliance` |
| Single audit scoping and subrecipient monitoring | Audit support for a financial statement audit → `audit-readiness` |
| SBIR/STTR eligibility (ownership, affiliation, partner) | Equity round mechanics → `equity-fundraising-playbook` |
| ARPA-H grant or cooperative-agreement indirect reporting | R&D credit computation → `rd-expensing-and-credit` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Notice of funding opportunity, award notice, terms and conditions | Agency, grants portal | Yes | STOP: the award terms override the general rules. |
| Cap table, ownership chart, list of affiliates and their employee counts | Legal, spin-out CFO | Yes for SBIR/STTR | STOP for the eligibility memo. |
| Indirect cost pool and allocation base (actuals, last 12 months) | GL | Yes for the rate choice | Estimate; label [H]. |
| Personnel list with salaries, fringe, and planned effort by project | HR, PI | Yes | STOP for the budget. |
| Subrecipient and consultant list with proposed scopes and amounts | PI, partners | If any | Budget excludes them; note. |
| Timekeeping and approval process | Payroll, PI | Yes for awards | Build before first charge. |
| Prior single-audit and indirect rate agreements | Agency, auditor | If any | State "none". |

## Procedure

**Model routing:** Steps 2, 5 and 9 (rate arithmetic, MTDC base, drawdown schedule) are mechanical: Haiku/script. Steps 1, 3, 4, 6 to 8 and 10 turn on the award terms and on judgment and stay with the top model.

1. **Classify the instrument and the rulebook.** A grant or cooperative agreement follows 2 CFR 200 (revised effective October 1, 2024: single audit USD 1,000,000, up from USD 750,000; equipment USD 10,000, up from USD 5,000; the MTDC subaward base USD 50,000; de minimis rate 15%). A HHS award to a for-profit also follows 2 CFR 300.218: no profit may be paid on HHS funds except under SBIR/STTR, and for-profits below the audit threshold are exempt from HHS audit requirements. A FAR contract follows `government-contracts-pricing`. *Check:* the award terms are read and the governing rulebook is named on the cover sheet. [unverified at primary source: the prior 10% rate and USD 25,000 subaward base are not quoted in the retrieved OMB notice]
2. **Test every cost: allowable, allocable, reasonable, documented.** A cost must be necessary and reasonable, allocable by relative benefit, consistent with how like costs are treated, and adequately documented (§200.403, §200.405). Unallowable on any award: fundraising costs, most advertising and public relations, alcoholic beverages, bad debts, fines and penalties, and lobbying to obtain awards (§§200.442, 200.421, 200.423, 200.426, 200.441, 200.450); other items need the section text and the award terms. *Check:* each budget line carries a one-line allowability basis; unknowns are routed to the program officer.
3. **Indirect cost strategy for a startup with no negotiated rate.** A recipient with no negotiated rate may elect a de minimis rate up to 15% of MTDC, needs no documentation to justify it, and may use it indefinitely; it may not be applied to FAR cost-reimbursement contracts. MTDC includes salaries, fringe, materials and supplies, services, travel and the first USD 50,000 of each subaward; it excludes equipment, capital expenditures, patient care, rentals, tuition, participant support and the subaward balance above USD 50,000. Compare with a negotiated rate: compute real indirect pool / real MTDC base; if the real ratio exceeds 15% by a margin that covers the cost of building rate proposals and an audit, start the negotiation (cognizant agency; provisional rate first) [unverified at primary source: rate negotiation procedure under Appendix III/VII not quoted]. Keep the choice stable within an award. *Check:* a one-page comparison (de minimis vs real ratio) is in the file; the direct/indirect policy is signed.
4. **Budget and justification.** Build direct costs bottom-up: personnel (name, base salary, effort %, fringe, inflator), consultants, subawards (scope, amount, budget from the partner), equipment over the threshold, supplies, travel, other. Apply the indirect rate to MTDC and show the base. Justify each line in one sentence that ties to a specific aim. Keep the budget at or below the agency's published ceiling for the program. *Check:* budget total equals the sum of lines; the MTDC base excludes the right items; effort across all awards for each person is at or below 100%.
5. **Time and effort.** Charges for salaries must rest on records that reasonably reflect the total activity for which the employee is paid, not exceeding 100 percent, with after-the-fact review of any budget-based interim charges (§200.430(i)). Founders paid by the spin-out and the nonprofit need a split letter and separate records for each employer. *Check:* signed time records exist for every charged person each period; commitments across all awards sum to 100% or less.
6. **Cash management and drawdowns.** Payment methods must minimize the time between the transfer of funds and the disbursement (§200.305). Draw to match actual disbursements, at least as often as payroll; keep federal cash balances separate in the ledger; interest-bearing account rules apply unless interest would be under USD 500 a year. *Check:* each draw ties to disbursements in the GL; cash on hand from draws never exceeds immediate needs; the 13-week forecast carries the reimbursement lag.
7. **Subawards.** Make a case-by-case subrecipient-versus-contractor decision (§200.331), evaluate each subrecipient's fraud and compliance risk (§200.332(c)), cap fixed-amount subawards at USD 500,000 (§200.333), and set the subaward budget, reporting and invoice terms. A nonprofit parent that receives a subaward from its for-profit child counts it as federal expenditure for its own audit threshold, since the test follows when the activity occurs (§200.502(a)). *Check:* signed subaward with the flow-down terms; monitoring plan tied to risk.
8. **Program income and cost sharing.** Apply the method the award specifies (deduction, addition or cost-sharing). Voluntary committed cost sharing is not expected on research grants. *Check:* program income ledger by award; no cost share counted twice.
9. **Audit threshold, records and closeout.** A non-federal entity expending USD 1,000,000 or more in a fiscal year needs a single or program-specific audit, with the reporting package due within 30 calendar days of the auditor's report or nine months after period end, whichever is earlier. Keep records three years from the final financial report. Submit closeout reports within 120 calendar days (90 for subrecipients to the pass-through). *Check:* closeout calendar per award; record-retention date logged.
10. **SBIR/STTR eligibility memo.** (a) **Program status:** the SBIR authorization was set to terminate on September 30, 2025; Pub. L. 119-83 (April 13, 2026) moved the end date to September 30, 2031, so confirm that the agency has reopened solicitations. (b) **Award size:** the statute sets USD 150,000 for Phase I and USD 1,000,000 for Phase II as guideline amounts, adjusted yearly for inflation; the SBA Policy Directive sets current figures [unverified at primary source: SBA directive and sbir.gov not retrievable]. (c) **STTR:** at least 40% of work by the small business and at least 30% by the research institution; a nonprofit research institution can be the partner. (d) **Ownership:** the applicant must be more than 50% directly owned and controlled by US individuals, other small businesses, or listed entities; a nonprofit majority owner is not on that list, so a spin-out majority-owned by its nonprofit parent fails the test as written [H: inference from 13 CFR 121.702; confirm with SBA counsel]. (e) **Affiliation:** concerns that control or can control each other are affiliates (13 CFR 121.103), so the parent's headcount and ownership count. (f) **PI employment:** the Directive requires the principal investigator to be primarily employed by the small business [unverified at primary source: the Directive text and the percentage rule not retrieved]. *Check:* a signed memo with the cap-table facts, the test result for each point, and the restructure option if a test fails.
11. **ARPA-H and other federal programs.** ARPA-H may award grants and cooperative agreements that must publicly report indirect facilities and administrative costs broken out by fixed capital costs, administrative overhead and labor costs; it may also award contracts and enter into other transactions (see `government-contracts-pricing`). Build the budget so your indirect pool splits into those three buckets. *Check:* the indirect pool is mapped to the three buckets and ties to the GL.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| No negotiated rate, real indirect ratio below 15% of MTDC | Elect de minimis; skip the negotiation |
| Real indirect ratio well above 15% and base is stable | Open a negotiated-rate proposal; use provisional billing |
| Subaward > USD 50,000 | Only the first USD 50,000 enters MTDC |
| Purchase >= USD 10,000 per unit (or lower institutional level) | Equipment: excluded from MTDC; prior-approval check |
| Federal expenditure >= USD 1,000,000 in a year | Single or program-specific audit |
| Applicant majority-owned by a nonprofit | SBIR ineligible as written; consider STTR with the nonprofit as research partner, or restructure |
| STTR budget | Small business >= 40%, research institution >= 30% of work |
| Change in project scope or objective | Obtain prior written approval |
| Cost not clearly allowable | Do not charge it; ask the agency in writing |

## Formulas

- **MTDC** = direct salaries and wages + fringe + materials and supplies + services + travel + min(each subaward, USD 50,000). Excludes equipment and the other items above.
- **De minimis indirect** = 15% x MTDC.
- **Real indirect ratio** = indirect pool / MTDC base (same period, same basis).

**Worked example** [Calc]: salaries USD 400,000; fringe USD 100,000; supplies USD 50,000; equipment USD 60,000; one subaward USD 200,000. MTDC = 400,000 + 100,000 + 50,000 + 50,000 (first USD 50,000 of the subaward) = USD 600,000. Indirect at 15% = USD 90,000. Total award = direct 810,000 + 90,000 = **USD 900,000**. If the company's real pool is USD 250,000, the real ratio is 250,000 / 600,000 = 41.7%; a negotiated rate near that would recover about USD 160,000 more, so the negotiation is worth starting if the base is stable.

### Budget justification template (one paragraph per category)

| Category | What the reviewer needs | Typical gap |
|---|---|---|
| Personnel | Name, role, base salary, effort %, fringe %, and why that effort is needed for the aim | Effort not tied to a task; salary above the agency cap [unverified at primary source: NIH salary cap not fetched] |
| Consultants | Rate, days, deliverable, why not an employee | No signed scope or quote |
| Subawards | Partner, scope, amount, and the partner's own budget | Subaward over USD 50,000 counted in full in MTDC |
| Equipment | Item, unit cost, why it is needed | Item under the threshold listed as equipment |
| Supplies and other | Unit cost x quantity, tied to an aim | Lump sums without a basis |
| Indirect | Rate, base and basis for the rate | De minimis elected but MTDC base overstated |

### SBIR/STTR restructure options when ownership fails

| Option | What changes | Watch |
|---|---|---|
| STTR with the nonprofit as research institution | Nonprofit performs at least 30% of the work; spin-out performs at least 40% | Written agreement on IP and data; the nonprofit's own audit scope |
| Reduce the nonprofit's equity below the line before the award | Cap-table change at the next financing | Control tests under affiliation, not just the percentage; counsel and SBA guidance first |
| Nonprofit applies directly for grants | Nonprofit is the recipient; for-profit is a subaward or contractor | Allowability, program income, and the §4958 file for any insider payment |
| Apply for non-SBIR funding (ARPA-H, contracts) | Different rules on profit and indirect costs | See `government-contracts-pricing` |

## Deliverable

1. **Verdict line:** `Award finance FY26: SBIR eligibility FAIL on ownership (nonprofit parent holds 62%); budget USD 900,000 at 15% MTDC; real indirect ratio 41.7%, negotiate; drawdown lag 21 days needs USD 140,000 of working capital.`
2. **Allowability screen** for the budget and the first 90 days of charges.
3. **Budget and justification** with the MTDC base shown.
4. **Indirect strategy memo** (de minimis vs negotiated).
5. **SBIR/STTR eligibility memo** with restructure options.
6. **Closeout and audit calendar.**
7. **Not checked** list.

## Red flags

- Salaries charged without time records, or one person above 100% across awards.
- A cost billed as direct on one award and as indirect on another.
- Draws well ahead of disbursements; idle federal cash.
- A nonprofit parent owning most of an SBIR applicant, or shared executives with no split letter.
- Subawards over USD 50,000 where the budget put the full amount in MTDC.
- Equipment, patient care, rent or tuition left in the MTDC base.
- Fundraising, alcohol, fines or lobbying embedded in an overhead pool charged to the award.

## Common mistakes

- Applying the de minimis rate to a FAR contract; it is not allowed there.
- Using last year's thresholds; the October 1, 2024 revision raised the audit, equipment and subaward amounts.
- Treating "fixed amount" subawards as unlimited; the cap is USD 500,000.
- Assuming the application deadline matters more than the eligibility test.
- Forgetting that a nonprofit's single audit counts subawards received.
- Treating HHS profit rules as the same for a grant and an SBIR/STTR award.

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Each pay period | Time records approved and posted | PI, payroll |
| Per draw (at least monthly) | Draw tied to disbursements | Grants accountant |
| Quarterly | Subaward invoices and monitoring; indirect pool recalculation | Controller |
| Annually | Rate review (de minimis vs negotiated), audit scoping | CFO |
| 120 days after period end | Closeout reports | Grants administrator |

## Sources

- 2 CFR 200.1, 200.302, 200.305 to 200.308, 200.331 to 200.334, 200.344, 200.403, 200.405, 200.414, 200.421, 200.423, 200.426, 200.430, 200.441, 200.442, 200.450, 200.501, 200.502, 200.512; 2 CFR 300.218; OMB final guidance (effective October 1, 2024).
- 15 U.S.C. 638 and 638b; Pub. L. 119-83; 13 CFR 121.103 and 121.702; 42 U.S.C. 290c(g). SBA SBIR/STTR Policy Directive not retrieved [unverified at primary source: sbir.gov unreachable]. NIH fee and indirect norms [unverified at primary source: NIH pages not fetched].
- Claims and quotes: `references/uniform-guidance-and-sbir-quotes.md`; `verification/nonprofit-govcon-results.jsonl`.
