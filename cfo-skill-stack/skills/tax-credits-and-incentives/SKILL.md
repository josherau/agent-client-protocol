---
name: tax-credits-and-incentives
description: >-
  Screens a company for the federal business credits other than R&D and retirement credits (WOTC, paid family and
  medical leave section 45S, tip credit section 45B, employer child care section 45F, small-employer health section
  45R, energy credits with their OBBBA termination dates) and for state and local incentives, then runs a capture
  workflow: pre-screening, documentation, general business credit limit and carryover, section 280C deduction
  reduction, and clawback tracking. Use when a user says "tax credits", "WOTC", "paid leave credit", "FICA tip credit",
  "child care credit", "energy credit", "179D", "45L", "incentive package", "clawback". Routes R&D to rd-expensing-and-credit
  and the small-employer plan credits to retirement-plan-tax-design; not for payroll mechanics (payroll-tax-compliance).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, payroll-tax-compliance, rd-expensing-and-credit, retirement-plan-tax-design, tax-compliance-calendar, year-end-tax-close]
  feeds: [year-end-tax-close, tax-compliance-calendar, tax-controversy-and-risk, quality-of-earnings, exit-readiness-program]
---

# Tax Credits and Incentives

Produces a credit screen (credit, eligibility test, status after the 2025 legislation, amount, form, owner), a capture workflow with a documentation file per credit, a general-business-credit usage schedule, and an incentive-agreement register with clawback dates. Audience: the CFO (cash tax and forecast), the controller (the documents and the book effect), the outside CPA (the forms) and, in a deal, the buyer's diligence team.

Governing principle: **a credit exists only if the facts, the documents and the effective date line up, and the last of the three is the one most often wrong.** P.L. 119-21 (OBBBA, signed July 4, 2025) made some credits permanent, ended others on fixed dates, and left WOTC lapsed. A client working from a 2024 credit checklist will claim credits that no longer exist or miss ones that now do. Every legal figure below was read at the Code, the Act or the Treasury text and is cited; anything not read is tagged [unverified at primary source: reason].

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to credits and incentives. The skill is the tax lens, so the bullets give the decision, cash and clawback consequences. Lenses firing by default: tax, cash, value (net return), risk.

- **A credit is never the reason for the decision.** Test the hire, the location or the project without the credit, and add the credit only as an upside; a project that works only with the credit and a clawback-bound incentive is a below-hurdle project with a dated exit. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case); [FW](../../resources/secret-cfo/FRAMEWORKS.md#capex-risk-map-and-j-curve))
- **Value a credit when it is usable, not at face.** The general business credit limit and carryforwards defer cash, so discount the credit to the year it will offset tax and treat a long carryforward as a soft return; show the PV beside the face amount in the schedule. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case); [FW](../../resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf))
- **Treat a sunset date as a decision deadline, not a reason to accelerate.** Energy and similar credits turn on start or in-service dates; commit before the date only if the project clears its hurdle without the credit, since starting construction is a one-way door and the next rule change may not restore it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#unfunded-model-and-conditional-triggers); [FW](../../resources/secret-cfo/FRAMEWORKS.md#capex-risk-map-and-j-curve))
- **Clawbacks turn a downsizing lever into a cost.** A layoff, relocation or investment shortfall can trigger repayment of a state incentive, so list each incentive's promise and clawback in the scenario levers and the exit schedule, and give the executive who signed the jobs promise ownership of the measurement. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid))
- **Spend capture effort by net value.** Rank credits by value after documentation cost, vendor fees, the credit limit and the deduction disallowed under §280C; skip rows below that, and carry only rows marked Applies, never Cannot tell, into the plan. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions); [FW](../../resources/secret-cfo/FRAMEWORKS.md#buying-professional-services-on-outcomes-not-hours))

## When to use / when not

| Use | Route instead |
|---|---|
| Annual credit screen before the return or before year-end planning | Research and experimental credit, section 174A, Form 6765 → `rd-expensing-and-credit` |
| Hiring programs, paid-leave policies, tipped workforce, child care, health coverage for a small group | Retirement plan startup and auto-enrollment credits (section 45E) → `retirement-plan-tax-design` |
| Energy-efficient building, new homes, clean vehicles, solar, storage | Depreciation and bonus on the same property → `fixed-asset-tax-depreciation` |
| State or local incentive offer, grant or abatement being negotiated or already received | State income tax on the benefit → `state-income-tax-nexus`; QBI interaction → `qbi-199a-planning` |
| Payroll tax filings, FICA deposits | `payroll-tax-compliance` |
| Notice on a claimed credit | `tax-controversy-and-risk` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Payroll register by employee: hire date, hours, wages, tips, state | Payroll system | Yes | STOP for WOTC, 45S, 45B. List what is missing. |
| Leave and benefit policies, and written-policy date | HR | Yes for 45S | Ask HR. A credit needs a written policy that meets the statute. |
| Child care spending by facility, and who operates it | AP | Yes for 45F | Ask. |
| Group health plan: employer contribution, enrolment, FTEs, average wage | Benefits broker, payroll | Yes for 45R | Ask. |
| Construction or acquisition start dates for buildings, homes, vehicles, generation assets | Project files | Yes for energy | STOP. The date is the test. |
| Incentive agreements, grant letters, clawback terms | Legal, CFO | Yes for state and local | Ask legal. |
| Prior-year credit carryforwards and the Form 3800 | Prior return | No | Assume none; verify at the return. |

Intake (ask these first):
1. Did we hire anyone in 2026 from a targeted group, and did we submit the pre-screening notice inside 28 days?
2. Do we have a written paid family and medical leave policy for at least 2 weeks a year?
3. Do tipped employees work for us, and in what kind of establishment?
4. Do we pay for child care for employees, or run a facility?
5. Did we start building, buy or place in service any energy property this year?
6. Do we have any grant, abatement or cash incentive with a hiring or investment promise?

## Procedure

Model routing: eligibility tests, dates and arithmetic are rule-bound, so use a fast model with the Formulas section; use the strongest model for incentive-agreement clawback analysis, for a position on any credit lacking a certified document, and for any conflict between this skill and an existing skill. All outputs are drafts for the CPA; no form is filed and no election made without human approval.

1. **Run the credit screen.** Walk the table in Decision rules, one row per credit, marking Applies, Does not apply, or Cannot tell. *Check:* every row has a status, a reason and a named owner.
2. **WOTC.** Under §51(c)(4), wages exclude amounts paid to individuals who begin work after December 31, 2025, so as of the 2026-12-02 Code text the credit is lapsed for hires in 2026. For hires on or before Dec 31, 2025 the credit remains: 40% of qualified first-year wages (§51(a)), capped at USD 6,000 of wages per employee for most categories (§51(b)(3)), with 25% for employees working 120 to 399 hours and nothing under 120 hours (§51(i)(3)). The pre-screening notice goes to the state workforce agency within 28 days of the start date (§51(d)(13); Form 8850). Congress extended WOTC retroactively twice before (P.L. 116-94, P.L. 116-260, per the Code notes), so keep screening and keep the notices on file in case of a retroactive extension. *Check:* hires dated 2025 with a certification are in the claim; 2026 hires are logged as "contingent, no credit booked".
3. **Paid family and medical leave (§45S).** OBBBA struck the sunset in §45S(i), so the credit continues for tax years beginning after Dec 31, 2025 (P.L. 119-21 §70304). The applicable percentage is 12.5%, rising by 0.25 percentage point for each percentage point by which the leave payment rate exceeds 50%, to a maximum of 25% (§45S(a)). An employer may also count premiums paid for insurance that provides paid leave (§45S(a)(1)(B)), capped at 12 weeks per employee per year (§45S(b)(3)); a qualifying employee has been employed for 1 year or more, or at the employer's election not less than 6 months (§45S(d)(1)). Claim on Form 8994. *Check:* the written policy, the leave payment rate (percent of normal pay), and weeks paid per employee are in the file.
4. **Employer child care credit (§45F).** For amounts paid after Dec 31, 2025: 40% of qualified child care expenditures, or 50% for an eligible small business, capped at USD 500,000 (USD 600,000 for an eligible small business), indexed after 2026 (P.L. 119-21 §70401). Eligible small business is defined with the §448(c) gross receipts test over 5 years. Claim on Form 8882. *Check:* each expenditure ties to a qualified facility or a third-party resource and referral arrangement, and the supporting agreement or invoices are on file.
5. **FICA tip credit (§45B).** The credit equals the employer FICA tax on tips above the amount needed to bring the employee to the federal minimum wage. OBBBA extended §45B to beauty services (barbering, nail care, esthetics, body and spa treatments), for tax years beginning after Dec 31, 2024 (P.L. 119-21 §70201(e), (j)). The minimum wage used for non-food establishments is the current federal rate, USD 7.25 an hour (29 USC 206(a)(1)(C)); for food and beverage it is still the Jan 1, 2007 rate, USD 5.15 an hour. Claim on Form 8846. *Check:* each tipped employee has hours, cash wages and reported tips per pay period, and the establishment type is recorded.
6. **Small employer health insurance (§45R).** A small employer that pays at least a uniform 50% of premiums for employees through a SHOP exchange may claim up to 50% of the lesser of contributions or the small-group average premium; the credit reduces as the employer has more than 10 full-time equivalent employees and as average wages rise above the indexed wage amount, USD 34,100 for 2026 (Rev. Proc. 2025-32 §4.09). The credit period is 2 consecutive years. Claim on Form 8941. *Check:* the FTE count, average wages and premium evidence are in the file.
7. **Retirement credits (§45E).** Route to `retirement-plan-tax-design` for the startup-cost and employer-contribution credits (Form 8881). *Check:* the screen row cites that skill, not a duplicate calculation.
8. **R&D credit (§41).** Route to `rd-expensing-and-credit`. *Check:* the screen row shows the other skill's result and the §280C interplay below.
9. **Energy credits: apply the termination dates.** Read the date against the project's start, acquisition or in-service date:
   - §179D: does not apply to property whose construction begins after June 30, 2026 (P.L. 119-21 §70507).
   - §45L: no credit for homes acquired after June 30, 2026.
   - §45W: no credit for vehicles acquired after September 30, 2025.
   - §30C: not applicable to property placed in service after June 30, 2026.
   - §48E(e)(4) and §45Y(d)(4): wind and solar facilities placed in service after December 31, 2027 are not eligible; the rule applies to facilities whose construction begins after July 4, 2026 (P.L. 119-21 §70512(l)(4) and §70513(g)(5)); the cut-off reaches only property that is part of an applicable facility using wind or solar (§48E(e)(4)(A)-(B)), so energy storage technology is outside its terms.
   - §45X: the eligible-component credit phases down to 75% in 2030, 50% in 2031 and 25% in 2032, and is zero after (§45X(b)(3)(B)).

   *Check:* each energy project has a start date, an in-service date and an evidence file proving them.
10. **Test the general business credit limit.** The credits in steps 2 to 9 are part of the §38 general business credit; the annual limit is net income tax less the greater of the tentative minimum tax or 25% of net regular tax liability above USD 25,000 (§38(c)(1)). Unused credit carries back 1 year and forward 20 years (§39(a)(1)). Report on Form 3800. *Check:* a usage schedule shows credit earned, limit, used, carried forward, by year.
11. **Apply §280C.** No deduction is allowed for the portion of wages equal to the credits under §§45A(a), 45P(a), 45S(a)(1)(A), 51(a) and 1396(a), and none for the portion of premiums equal to the §45S(a)(1)(B) credit (§280C(a)). *Check:* the return and the tax provision both show the deduction reduction.
12. **Register state and local incentives.** For every grant, abatement or credit, record the promise (jobs, investment, years), the measurement dates and the clawback mechanism. Terms are contractual, so there is no statutory figure; the register must store the agreement's own dates. Government incentive grants are generally not capital contributions to the recipient (§118(b)(2)), so assume income unless a specific exclusion is cited. *Check:* each row has a clause reference, a monitoring owner and a next measurement date.
13. **Hand off.** Send the credit schedule to `year-end-tax-close`, dates to `tax-compliance-calendar`, and clawback risk to `exit-readiness-program` and the diligence schedule. *Check:* the CPA has the credit, the form and the evidence file for each credit.

## Decision rules & thresholds

All figures in US dollars unless stated. "Per employee" means per qualifying individual per year.

| Credit | Rate or cap | Status for 2026 | Form | Source |
|---|---|---|---|---|
| WOTC | 40% of first-year wages; USD 6,000 wage cap (higher for certain veterans); 25% at 120 to 399 hours | Lapsed for hires after Dec 31, 2025 | 5884; 8850 for pre-screening | §51(a), (b)(3), (c)(4), (d)(13), (i)(3) |
| Paid leave | 12.5% to 25% of paid leave wages; 12-week cap | Permanent after OBBBA | 8994 | §45S(a), (b)(3); P.L. 119-21 §70304 |
| Child care | 40% (50% small business); cap USD 500,000 (USD 600,000 small business) | New for amounts paid after Dec 31, 2025 | 8882 | §45F; P.L. 119-21 §70401 |
| FICA tip credit | Employer FICA on tips above the minimum-wage shortfall | Expanded to beauty services | 8846 | §45B; P.L. 119-21 §70201 |
| Small employer health | Up to 50% of the lesser of contribution or average premium | Active; 2026 wage amount USD 34,100 | 8941 | §45R; Rev. Proc. 2025-32 §4.09 |
| Retirement plan | 50% of costs, 100% for 50 or fewer employees; USD 1,000 per employee contribution credit | Active | 8881 | §45E; `retirement-plan-tax-design` |
| R&D | See the other skill | Active | 6765 | §41; `rd-expensing-and-credit` |
| §179D | Deduction for energy-efficient buildings | Ends for construction beginning after Jun 30, 2026 | 7205 | P.L. 119-21 §70507 |
| §45L | New energy-efficient home credit | Ends for homes acquired after Jun 30, 2026 | 8908 | §45L |
| §45W | Commercial clean vehicle | Ends for vehicles acquired after Sep 30, 2025 | 8936 | §45W |
| Wind and solar (§48E, §45Y) | Clean electricity credits | Placed in service after Dec 31, 2027 not eligible; construction start after Jul 4, 2026 | 3468, 8835 | §48E(e)(4); §45Y(d)(4) |
| §45X | Component credit | 75% in 2030, 50% in 2031, 25% in 2032, 0% after | 7207 | §45X(b)(3)(B) |
| General business credit limit | Net income tax less greater of TMT or 25% of net regular tax above USD 25,000 | Active | 3800 | §38(c)(1) |
| Carryover | 1 year back, 20 years forward | Active | 3800 | §39(a)(1) |

Form numbers for §179D, §45L, §45W, §45X, §48E and §45Y are drawn from standard practice and were not re-read in this build [unverified at primary source: those form instructions not retrieved]. State and local incentive amounts, caps and clawback periods are contractual; none is stated here.

## Formulas

- **WOTC for a 2025 hire.** `credit = 40% x min(first-year wages, USD 6,000)` for an employee with at least 400 hours; 25% for 120 to 399 hours. Example: USD 9,000 of wages and 500 hours gives 40% x 6,000 = USD 2,400 [Calc].
- **FICA tip credit, one employee-period.** `credit = 7.65% x (tips - (federal minimum wage x hours - cash wages paid))` where the bracket is the shortfall the tips must cover, floored at 0. Example: 150 hours at the food and beverage rate of USD 5.15 = USD 772.50; cash wages USD 319.50; shortfall USD 453.00; tips USD 2,000; excess USD 1,547; 7.65% x 1,547 = USD 118.35 [Calc]. A non-food establishment uses USD 7.25 and the same steps.
- **§45S premium and wage pool.** `credit = applicable percentage x paid leave wages (up to 12 weeks)`. Example: USD 20,000 of paid leave wages at a 60% payment rate. Applicable percentage = 12.5% + 0.25 x (60 - 50) = 15%. Credit = 15% x 20,000 = USD 3,000 [Calc].
- **§280C effect.** Deduction after credit = `wages deducted - credit claimed`. Example: USD 3,000 §45S credit on USD 20,000 of leave wages leaves USD 17,000 deductible for the leave wage amount counted in the credit [Calc].
- **General business credit.** `allowed = min(credit earned plus carryforward, limit)`; `limit = net income tax - max(TMT, 25% x (net regular tax - 25,000))`. Example: net income tax USD 300,000, TMT USD 120,000, net regular tax USD 300,000. 25% x (300,000 - 25,000) = USD 68,750; the greater is USD 120,000; limit = USD 180,000. Credits of USD 60,000 are fully usable [Calc].
- **Incentive net benefit.** `net benefit = incentive received - tax on the incentive - cost of compliance - expected clawback`. Use the agreement's own clawback terms; this skill supplies none.

## Deliverable

1. **Credit screen** (credit, eligible yes/no/unknown, amount, form, evidence status, owner). 2. **Capture workflow and documentation file index** per credit in `references/credit-capture-workflow.md`. 3. **General business credit usage schedule** by year. 4. **Incentive register** (agreement, promise, measurement dates, clawback, owner). 5. **One-paragraph CFO summary** with the amount of credit claimed, the amount at risk for missing documents, and the next deadline. All drafts; claims are filed only after CFO and CPA approval.

## Red flags

- A 2026 WOTC claim in the draft return or the tax provision.
- A §45S claim with no written policy, or with leave paid under a plan that does not meet the statute's terms.
- Energy projects with no recorded construction-start date, or a start date taken from a purchase order without evidence of when construction began [unverified at primary source: Treasury beginning-of-construction guidance not read].
- A §179D, §45L, §45W or §30C claim dated after its termination date.
- A beauty-services business that does not know it can now claim the tip credit.
- Credits booked without a deduction reduction under §280C.
- State incentive receipts booked as a capital contribution (equity) rather than income.
- A clawback date inside the next 12 months and a hiring or investment promise that is behind plan.
- Credit carryforwards not tracked by year on Form 3800.

## Common mistakes

- Treating a lapsed credit as permanent because it was extended retroactively before. Keep the pre-screening file, but book no credit.
- Using the wrong minimum wage for the tip credit: food and beverage uses the 2007 rate (USD 5.15 an hour), not the current federal rate.
- Counting premiums without the 12-week cap for §45S.
- Applying the child care credit to a pre-2026 payment.
- Forgetting the 28-day pre-screening deadline for WOTC.
- Claiming a credit in a loss year without checking the §38(c) limit and the carryforward.
- Double counting §45E or §41 here and in the other skill.
- Assuming a state incentive has no tax: grants are generally income unless a specific rule excludes them.

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| At each hire | Pre-screening notice inside 28 days; log it even while WOTC is lapsed | HR |
| Monthly | Tipped-employee wage and tip data; leave payments by employee | Payroll lead |
| Quarterly | Energy project date check against the termination table | Controller |
| Q4 | Full credit screen; usage schedule; §280C reduction | Controller; CPA |
| At the return | Forms 3800, 5884, 8846, 8881, 8882, 8941, 8994 | CPA; CFO signs |
| Per agreement | Clawback measurement dates | CFO; Legal |

## Sources

- IRC §30C; §38(c)(1); §39(a)(1); §41 (routed); §45B; §45E (routed); §45F; §45L; §45R; §45S; §45W; §45X(b)(3)(B); §45Y(d)(4); §48E(e)(4); §51(a), (b)(3), (c)(4), (d)(13), (i)(3); §118(b)(2); §179D; §280C(a); §448(c).
- P.L. 119-21 §§70201, 70304, 70401, 70507, 70513; Rev. Proc. 2025-32 §§2.06, 4.09; 29 USC 206(a)(1)(C) and the note on the 2007 rate; instructions for Forms 5884, 8846, 8881, 8882, 8941, 8994 and 3800.
- `references/rates-2026.md`; `references/credit-capture-workflow.md`; `references/energy-termination-dates.md`.
