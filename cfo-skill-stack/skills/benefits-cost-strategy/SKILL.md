---
name: benefits-cost-strategy
description: >-
  Compares employer health-plan options for a renewal (fully insured, level-funded, self-funded with stop-loss, ICHRA,
  QSEHRA) in USD per enrolled employee per month, sizes stop-loss attachment points and claims volatility, and runs the
  compliance gates that change the answer: the employer mandate (§4980H) penalties and affordability test, §105(h)
  nondiscrimination for self-insured plans, §125 cafeteria plans, HSA and FSA limits, and ERISA and Form 5500 triggers.
  Use when a user says "health insurance renewal", "level-funded", "self-funded", "stop-loss", "ICHRA", "QSEHRA", "HSA
  contribution", "benefits cost went up 14%", "employer mandate penalty", "Form 5500". Not for payroll tax filings
  (payroll-tax-compliance), fully loaded cost per hire (headcount-cost-modeling) or coverage adequacy (insurance-program-review).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, headcount-cost-modeling, insurance-program-review, payroll-tax-compliance, s-corp-owner-compensation, scenario-stress-test, annual-budget]
  feeds: [headcount-cost-modeling, annual-budget, scenario-stress-test, tax-planning-meeting, board-pack-builder, lender-reporting-package]
---

# Benefits Cost Strategy

Produces the renewal decision memo for an employer's health plan: every option priced in USD per enrolled employee per month (PEPM) and per year, the worst case under each, the compliance gates that apply at the client's size, and a recommendation with a trigger that reopens it. Audience: CEO, CFO, HR lead, the broker (who is paid on premium and must be tested), and the lender when benefits are a covenant-forecast line.

The governing principle: **compare options on expected cost and on the worst case you could be billed, then check the legal gate before the price.** A cheaper option that fails a nondiscrimination test, an affordability test or a filing trigger is not cheaper. The CFO prices and tests; the broker, ERISA counsel and the carrier supply and warrant the plan terms. Nothing here enrolls anyone, signs a stop-loss contract or files a return; outputs are `proposed`.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the benefits renewal. Lenses firing by default: cash and capital, risk, people, tax. No pricing lens: benefits are a cost line, not a price.

- **Worst case, not the quote, sets the risk.** A level-funded or self-funded plan swaps a fixed premium for claims you can be billed up to the aggregate attachment; size that cap in USD and compare it with the fully insured renewal before looking at the expected saving. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **Cash timing differs from the P&L.** Claims are paid as incurred and reimbursed by stop-loss after the employer pays; a USD 350,000 claimant is a cash call before it is a recovery. Model month-by-month funding, not the annual total. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast))
- **A renewal is a one-way door for the next two years.** Moving a healthy group to level-funded can be reversed only if the fully insured market will still quote it; one large claim can leave the group lasered or re-rated at the next renewal. Stage the decision and write the kill condition. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Tax lens: the legal gate precedes the price.** Employer-provided health coverage is excluded from the employee's income (§106(a)), but self-insured plans must pass §105(h), cafeteria plans must pass §125 tests, and an applicable large employer owes §4980H payments that are not deductible (§275(a)(6)). State no rate or limit that is not in `references/benefit-limits-2026-2027.md`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **People: who is hurt by the cheaper plan.** Deductible and network changes land on the sick and the low-paid; ICHRA moves risk to employees; a plan that drives out two key people costs more than the premium saved. Name the owner of the employee communication. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Insurance is a counterparty.** Stop-loss pays only what the contract says: contract basis (incurred and paid, run-in, run-out), lasers, and exclusions decide whether the cap is real. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#insurance-reality-check))

## When to use / when not

| Use | Route instead |
|---|---|
| Renewal came in at +14%; compare alternatives | Fully loaded cost of a hire, benefit load per role → `headcount-cost-modeling` |
| Level-funded vs self-funded vs fully insured; stop-loss attachment points | Property, liability, D&O, key-person coverage → `insurance-program-review` |
| ICHRA or QSEHRA design and affordability | Owner and >2% S shareholder health premiums, W-2 reporting → `s-corp-owner-compensation` |
| 50+ FTE employer mandate exposure | 1094-C/1095-C and 941/940 filings → `payroll-tax-compliance` |
| HSA, FSA, cafeteria plan limits and tests | 401(k), SEP, cash balance plans → `retirement-plan-tax-design` |
| Form 5500 trigger test | Payroll runs, pay-period planning → `small-business:plan-payroll` |
| Benefits line in the budget and downside case | Budget build, 18-month liquidity → `annual-budget`, `scenario-stress-test` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Census: employees, FT/PT hours, enrolled by tier, ages, states, COBRA | HRIS, payroll (Gusto/Rippling), carrier | Yes | STOP. |
| Renewal quote(s), current premiums, employer share, plan designs (deductible, OOP max, network) | Broker, carrier | Yes | STOP; request in writing. |
| 24 months of paid claims by month, large-claimant list (above 50% of the proposed specific attachment), pharmacy | Carrier or TPA claims reports | Yes for self-funded/level-funded | STOP for those options; fully insured and ICHRA only. |
| Stop-loss proposal: specific and aggregate attachment, contract basis (12/12, 12/15, 24/12), lasers, aggregating specific, corridor, run-out | Stop-loss carrier via broker | Yes if self-funding | STOP. |
| Prior-year FTE count by month (30+ hours, plus FTE equivalents) | Payroll | Yes for §4980H | Count from payroll hours; flag as `[Est]`. |
| Controlled-group and affiliated-service-group facts | Client, counsel | Yes | Ask; §4980H(c)(2)(C)(i) aggregates the group. |
| Employee wages (W-2 box 1 or rate of pay) for affordability testing | Payroll | Yes for §4980H and ICHRA | Use the lowest-paid FT employee as the stress case. |
| Existing plan documents, SPD, cafeteria plan document, last Form 5500 | HR, broker | Yes | Mark "plan documents not reviewed"; counsel to confirm. |
| Owners' participation (S corp >2% shareholders, partners) | Cap table, CPA | Yes | Ask; they sit outside §125 and have their own §162(l) mechanics. |

If `clients/<client>/CLIENT.md` is absent, ask: (1) renewal date and open-enrollment dates; (2) how many FT employees on average in 2026; (3) any employee on a spouse's plan or Medicare; (4) risk appetite for a USD 50,000 surprise; (5) who owns the broker relationship.

## Procedure

**Model routing:** Steps 2, 4 and 5 (census counts, PEPM tables, stop-loss arithmetic) are mechanical: script or Haiku subagent into a workbook. Steps 1, 3, 6-9 (decision frame, option fit, compliance gates, recommendation) need judgment: top model.

1. **Frame the decision and the clock.** Renewal date, who decides, the option "do nothing", and the legal lead times. ICHRA notice must be given "at least 90 calendar days before the beginning of the plan year" (Reg. §54.9802-4(c)(6)(i)(A)): from 2026-12-08 the earliest compliant plan-year start is 2027-03-08 [Calc], so a 1 January 2027 ICHRA is not available to an employer that has not yet given notice. *Check:* every option has a feasible effective date.
2. **Price every option in PEPM and per year,** on the same census and the same employer-share rule: total premium or funding, employee contribution, employer cost, and the worst case. Use the table in the worked example. *Check:* each option ties to the enrolled count; the fully insured renewal ties to the carrier rate sheet.
3. **Test the fit.** Fully insured: fixed price, no claims risk, rates re-pool each year. Level-funded: fixed monthly funding with an aggregate cap and a possible surplus refund; the carrier underwrites each year and may re-rate after a large claim. Self-funded: you carry claims up to the attachment points and own plan assets, ERISA duties and the claims-run-out liability. ICHRA: fixed dollar allowance, risk moves to employees, class rules apply. QSEHRA: only for an employer that is not an applicable large employer and offers no group plan. *Check:* an option the client is ineligible for is removed, with the rule cited.
4. **Size stop-loss and claims volatility** (Formulas). Specific attachment is the retained loss per claimant; aggregate attachment is a corridor above expected claims (commonly 120%-125% `[Est]`); read the contract basis, lasers and run-out before the premium. A group of about 100 covered lives is too small for claims to be stable: one USD 350,000 claimant is 122% of annual expected claims in the example. *Check:* the worst-case annual cost is computed in USD and PEPM, and the number of claimants above the specific attachment in the last 24 months is stated.
5. **Run the §4980H screen** (Decision rules and `references/benefit-limits-2026-2027.md`). Applicable large employer: an average of "at least 50 full-time employees" in the preceding year, with FTE equivalents added only for the size test (§4980H(c)(2)(A), (E)). Compute the (a) payment and the (b) payment for the plan year, and the affordability test. *Check:* the penalty is computed per month, with the 30-employee reduction applied once for the controlled group (§4980H(c)(2)(D)).
6. **Run the self-insured and cafeteria tests.** §105(h) applies to a plan where reimbursement is not provided under a policy of accident and health insurance (§105(h)(6)); treat level-funded and self-funded plans as self-insured for §105(h) [unverified at primary source: no IRS authority located on level-funded stop-loss structures; conservative reading]. Eligibility test: 70% of all employees, or 80% of those eligible where 70% are eligible (§105(h)(3)(A)(i)); highly compensated individuals include the 5 highest paid officers, shareholders above 10%, and the highest paid 25% (§105(h)(5)). §125: written plan, no discrimination in favor of highly compensated participants (§125(b)(1)), key employees limited to 25% of benefits (§125(b)(2)). *Check:* the test result and the data used are in the file; failures carry a USD consequence.
7. **Check HSA, FSA and QSEHRA limits for the plan year** (`references/benefit-limits-2026-2027.md`): confirm the limit in the year the plan year begins, not the year of the quote. The 2027 amounts were published in Rev. Proc. 2026-24 (HSA), Rev. Proc. 2026-35 (FSA, QSEHRA, §132(f)) and Rev. Proc. 2026-22 and 2026-26 (§4980H). *Check:* each limit shows year and source.
8. **Run the ERISA and filing triggers** (Decision rules): Form 5500 for a welfare plan unless fewer than 100 participants at the start of the plan year and unfunded, fully insured or both; ACA returns (§6056 for applicable large employers, §6055 for coverage providers); plan documents, SPD and the cafeteria plan document. *Check:* each filing has an owner and a due date; the penalty exposure is stated (Form 5500: up to USD 2,739 a day).
9. **Recommend, with a trigger.** State the option, the expected and worst-case USD, the confidence as a probability, and the metric that reopens it (claims run-rate above 110% of expected for three months, a claimant above 50% of the specific attachment, a renewal quote above a stated PEPM). Stage with the broker; produce the employee communication plan. Run `deliverable-tieout-review` before it goes to the board or lender. *Check:* recommendation, number, driver, confidence and trigger are on one line.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Worst-case cost of the self-funded or level-funded option is not below the fully insured renewal | Stay fully insured; the saving is not covered by the risk |
| Worst case below the renewal but one large claim leaves the group non-renewable | Proceed only with a 24-month rate-cap or lasers disclosed in writing; otherwise stay insured |
| Fewer than about 25 covered lives | Level-funded or self-funded not recommended; claims too volatile `[Est]` |
| 50 or more FT employees on average in the prior year | Applicable large employer: §4980H applies; file §6056 returns |
| Offer to all but 5% (or 5 employees if greater) of FT employees is missed | Exposure to the (a) payment: (FT count - 30) x applicable amount per year if one FT employee gets a premium tax credit |
| Coverage offered but unaffordable or below minimum value | (b) payment per employee who receives a premium tax credit, capped at the (a) amount |
| Employee's required contribution above the percentage of W-2 wages, rate of pay or poverty-line safe harbor | Treat as unaffordable for that employee; reprice contribution tiers |
| ICHRA required contribution (lowest-cost silver premium minus allowance) above the affordability percentage of income | Raise the allowance or fix by class; retest by age band and rating area |
| ICHRA classes with fewer employees than the minimum class size (10 if fewer than 100 employees) | Class not recognized; merge classes |
| Employer is an ALE or offers any group health plan | QSEHRA unavailable |
| Self-insured plan: fewer than 70% of employees eligible (80% of eligible if 70% are) | Highly compensated individuals taxed on excess reimbursements; widen eligibility |
| Cafeteria plan has no written plan document | Do not run pre-tax premiums until adopted; counsel |
| Plan covers 100 or more participants, or is funded through a trust | Form 5500 required; add Schedule A for insured contracts |
| Plan covers fewer than 100 participants, unfunded or insured, no MEWA | No Form 5500 under 29 CFR 2520.104-20; keep the plan document and SPD |
| Participants between 80 and 120 | May elect to file in the prior year's category |

## Formulas

- **PEPM** = annual cost / (enrolled employees x 12).
- **Employer cost** = total funding x employer share; employee contribution = total funding x (1 - employer share), fixed at the start of the year.
- **Level-funded fixed monthly** = expected claims + admin/TPA + stop-loss premium (specific + aggregate), each PEPM.
- **Aggregate attachment** = expected annual claims x aggregate factor (for example 120%).
- **Maximum annual cost** = aggregate attachment + admin + stop-loss premium (claims above the attachment are reimbursed).
- **Claims retained, one claimant** = min(claim, specific attachment).
- **Surplus refund** = refund share x max(0, expected claims - actual claims).
- **§4980H(a)** = (FT employees - 30) x annual applicable amount (monthly: 1/12 each), only if at least one FT employee receives a premium tax credit.
- **§4980H(b)** = employees receiving a premium tax credit x annual (b) amount, capped at the (a) amount.
- **ICHRA required contribution** = monthly lowest-cost silver self-only premium - monthly HRA allowance; affordable if at most 1/12 x affordability percentage x household income (or the W-2, rate-of-pay or poverty-line safe harbor).
- **§125 FICA saving** = employee pre-tax contributions x 7.65% (employer share; below the Social Security wage base).

**Worked example** (USD, plan year starting 2027-01-01; client: 60 full-time employees, all in one state, 48 enrolled, employer pays 75% of premium; all [Est] quotes from the broker, not yet in writing):

| Option | Total PEPM (USD) | Annual total, 48 enrolled (USD) | Employer 75% (USD) | Worst-case annual total (USD) |
|---|---|---|---|---|
| Current plan (2026) | 712.00 | 410,112.00 | 307,584.00 | n/a |
| A. Fully insured renewal, +14.0% [Calc: 712.00 x 1.14] | 811.68 | 467,527.68 | 350,645.76 | 467,527.68 (fixed) |
| B. Fully insured HSA-qualified alternative | 705.00 | 406,080.00 | 304,560.00 | 406,080.00 (fixed) |
| C. Level-funded | 640.00 | 368,640.00 | 276,480.00 | 426,009.60 (PEPM 739.60) |
| D. ICHRA, flat allowance | 425.00 | 244,800.00 | 244,800.00 (100% employer) | 244,800.00 (employee carries the gap) |

Option C build [Calc]: expected claims 498.00 + admin 62.00 + stop-loss 80.00 (specific 71.00, aggregate 9.00) = **640.00 PEPM**; 640.00 x 48 x 12 = **368,640.00**. Expected annual claims 498.00 x 576 = 286,848.00. Aggregate attachment at 120% = 286,848.00 x 1.20 = **344,217.60**. Maximum annual cost = 344,217.60 + admin 35,712.00 + stop-loss 46,080.00 = **426,009.60** = 739.60 PEPM, which is 41,518.08 below option A's total. Specific attachment 50,000.00 per claimant `[Est]`.

Employer cost: employee contributions are set at 25% of the fixed funding (368,640.00 x 25% = 92,160.00), so the employer carries any overrun. Expected employer cost 276,480.00; employer worst case 426,009.60 - 92,160.00 = **333,849.60**. Against option A (350,645.76): expected saving **74,165.76** a year (128.76 PEPM); worst-case saving **16,796.16**. Claims scenarios [Calc], with a 50% surplus refund `[Est]`:

| Claims vs expected | Claims retained (USD) | Refund (USD) | Total cost (USD) | PEPM (USD) |
|---|---|---|---|---|
| 80% | 229,478.40 | 28,684.80 | 282,585.60 | 490.60 |
| 100% | 286,848.00 | 0.00 | 368,640.00 | 640.00 |
| 120% or more | 344,217.60 | 0.00 | 426,009.60 | 739.60 |

One claimant at USD 350,000: the employer retains 50,000.00 (17.4% of expected claims) and stop-loss reimburses 300,000.00 after the employer has paid it, so the cash call precedes the recovery by the stop-loss processing time `[Est]`; the larger risk is the next renewal, where the group can be re-rated or lasered. B with a USD 500 per employee HSA seed adds 24,000.00 to the employer cost: 304,560.00 + 24,000.00 = 328,560.00 [Calc]; at USD 1,000 it is 352,560.00, above A.

Compliance on the same census [Calc]: 60 FT employees makes the client an applicable large employer. If the client offered no coverage and one FT employee received a premium tax credit, the (a) payment for 2027 is (60 - 30) x USD 3,780 = **USD 113,400** a year; the (b) amount is USD 5,670 per credit recipient, capped at the same 113,400. The payment is not deductible (§275(a)(6)). ICHRA affordability for a plan year beginning in 2027 at 10.22%: with a lowest-cost silver premium of USD 540.00 `[Est]` and a 425.00 allowance the required contribution is 115.00 a month; an employee is covered if 1/12 x 10.22% x wages is at least 115.00, i.e., annual W-2 wages of at least 115.00 x 12 / 0.1022 = USD 13,502.94. §125 premium conversion saves 92,160.00 x 7.65% = **USD 7,050.24** of employer FICA under option C (written plan required).

Verdict [Calc]: C saves an expected USD 74,165.76 against A and still costs USD 16,796.16 less in the worst case, but compare B (USD 304,560.00, no claims risk) before choosing; D is cheapest for the employer but shifts USD 115.00 a month, plus any age-rating gap, to employees and cannot start before 2027-03-08.

## Deliverable

1. **Verdict line first:**
   > `Level-funded saves an expected USD 74,165.76 a year (USD 128.76 per enrolled employee per month) against the +14.0% renewal, and costs USD 16,796.16 less even if claims reach the USD 344,217.60 aggregate attachment; stay fully insured (B, USD 304,560.00 employer) if the group has a claimant above USD 50,000 in the last 24 months. Confidence 70%. Reopen if claims run above 110% of expected for 3 months. Plan year starts 2027-01-01.`
2. **Option table:** total PEPM, annual total, employer cost, worst case, effective date, eligibility, source of each quote.
3. **Stop-loss terms:** specific and aggregate attachment, contract basis, lasers, run-out, refund share, cash timing of reimbursements.
4. **Compliance screen:** §4980H status and USD exposure, §105(h) and §125 test results, HSA/FSA limits for the plan year, ERISA and 5500 trigger, filing calendar.
5. **Risks and kill condition,** employee impact by tier and age, communication plan owner.
6. **Not checked:** e.g., "quotes not yet in writing", "claims lag report not received", "plan documents not reviewed by counsel".
Files: `Benefits-Renewal-Model.xlsx` (formulas live, one input per driver). Labeled `proposed`. House style applies.

## Red flags (failure modes)

- Choosing level-funded on the expected saving without computing the maximum cost and the next-renewal risk.
- A renewal quote that quietly drops a large claimant (laser) or changes the contract basis from 12/12 to 12/15 `[Est]`.
- A broker proposing a self-funded plan with no claims data and paid on premium.
- ICHRA offered to employees "on the same terms" but different allowances by hire date (breaks the same-terms rule) or classes below the minimum size.
- Employer mandate (a) payment risk ignored because "we offer coverage" while 6% of FT employees were not offered it (above the all-but-5% rule).
- Pre-tax premiums with no written cafeteria plan, or S corporation owners in the plan.
- Employee contributions held more than 3 months before they reach the carrier (plan-asset and 5500 exposure).
- 2026 limits quoted for a plan year that starts in 2027.

## Common mistakes

- Comparing total premium on one side with employer cost on the other.
- Treating the stop-loss premium as the whole risk: the specific attachment times the number of claimants is the retained cost.
- Using the 95% offer rule as if it were a penalty-free zone for the (b) payment.
- Forgetting that the 30-employee reduction applies once per controlled group.
- Using the household income an employee reports to the Exchange rather than the safe harbors.
- Ignoring that ICHRA affordability is by age band and rating area, not a company average.
- Counting employees by headcount rather than FT status (30 or more hours a week) and FTE equivalents for the size test.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| 120 days before renewal | Census, claims pull, broker RFP, ICHRA go/no-go (90-day notice) | HR lead; CFO |
| 60 days before | Option table, stop-loss terms in writing, compliance screen | CFO; counsel on plan documents |
| Monthly | Claims vs expected, large-claimant list, funding vs invoice | Controller |
| January | FTE count, §6056 returns, limits update for the new year | Payroll; CFO |
| 7th month after plan year end | Form 5500 where triggered (Form 5558 extension up to 2.5 months) | HR lead; counsel |
| Annual | Plan documents, SPD, cafeteria plan, nondiscrimination tests | HR lead; CFO signs |

## Sources

All verified 2026-12-08 at the primary source; log in `verification/benefits-lease-bonus-results.jsonl`.
- IRC §§105(h), 106(a), 125, 223, 4980H, 6055, 6056, 9831(d) (release point 119-154): https://uscode.house.gov
- Rev. Proc. 2025-19 (2026 HSA limits), https://www.irs.gov/pub/irs-drop/rp-25-19.pdf; Rev. Proc. 2026-24 (2027 HSA limits), https://www.irs.gov/pub/irs-drop/rp-26-24.pdf.
- Rev. Proc. 2025-26 (2026 §4980H amounts) and Rev. Proc. 2026-22 (2027): https://www.irs.gov/pub/irs-drop/rp-25-26.pdf, https://www.irs.gov/pub/irs-drop/rp-26-22.pdf. Affordability: Rev. Proc. 2025-25 (9.96%, 2026) and Rev. Proc. 2026-26 (10.22%, 2027).
- Rev. Proc. 2025-32 §4.15, §4.63 and Rev. Proc. 2026-35 (FSA, QSEHRA): https://www.irs.gov/pub/irs-drop/rp-25-32.pdf, https://www.irs.gov/pub/irs-drop/rp-26-35.pdf.
- 26 CFR §54.9802-4 (ICHRA), §54.4980H-4, -5; §1.36B-2(c)(5); 29 CFR §2520.104-20, §2520.104-44, §2510.3-102: https://www.ecfr.gov.
- 29 U.S.C. §1144(b)(2)(B) (2023 edition), https://www.govinfo.gov; Instructions for Form 5500 (2025), https://www.dol.gov.
- Open items tagged `[unverified at primary source]`: stop-loss and level-funded characterization for §105(h); state insurance and stop-loss rules; ASC treatment of IBNR for self-funded plans (FASB codification not accessible).
