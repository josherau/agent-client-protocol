---
name: payroll-tax-compliance
description: >-
  Runs payroll tax compliance for multi-state employers: federal deposits and Forms 941/940/W-2 reconciliation,
  2026 wage base and FICA/FUTA parameters, multi-state withholding and SUI registration (including remote hires),
  paid family leave programs, worker classification (IRS common-law, DOL, state ABC tests, Section 530, VCSP),
  S-corp owner and fringe reporting, trust fund recovery penalty exposure and OBBBA tips/overtime reporting. Use
  when a user says "payroll tax", "941 reconciliation", "remote employee state", "contractor or employee",
  "misclassification", "VCSP", "withholding registration", "W-2 box 12". Not for payroll processing (small-business:payroll-prep,
  plan-payroll), owner pay levels (s-corp-owner-compensation) or income tax nexus (state-income-tax-nexus).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, state-income-tax-nexus, small-business:payroll-prep, close:reconcile]
  feeds: [tax-compliance-calendar, year-end-tax-close, headcount-cost-modeling, tax-controversy-and-risk, quality-of-earnings]
---

# Payroll Tax Compliance

Produces the payroll tax control set: a quarterly 941 to GL to W-2 reconciliation, a state registration and withholding map for every employee location, a worker-classification risk register, and a remediation plan when something is wrong. Audience: CFO, payroll provider, CPA, and the buyer or lender's diligence team (payroll tax is a trust-fund liability and a standard QoE debt-like item).

Governing principle: **payroll taxes are trust-fund taxes.** The employer holds employees' withheld tax in trust; non-payment exposes "responsible persons" to the 100% trust fund recovery penalty (IRC §6672), personally. Compliance is tested by tie-out, not by provider assurance: the provider files, the company owns the reconciliation. All 2026 parameters are in `references/rates-2026.md`.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to payroll tax. Lenses firing by default: cash and capital (trust-fund priority), risk and controls, people. No tax-planning or pricing bullet: this skill complies with existing rules and sets no commercial terms.

- **Trust-fund taxes come first in the cash waterfall.** When cash is tight, withheld payroll tax is paid ahead of suppliers and growth spend because the penalty lands on named individuals; check the 13-week shows payroll and its deposits as the first fixed line, and escalate any miss the same day. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast); [FW](../../resources/secret-cfo/FRAMEWORKS.md#supplier-terms-and-ap-as-a-cash-symptom))
- **Reconcile to the GL, not to the provider's report.** The provider's 941 and the GL liability can both be wrong in the same direction; the quarterly three-way tie-out, with a named reviewer outside payroll, is the control that catches an unpaid or mis-deposited liability. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accountant-in-chief-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-control-environment))
- **A new location is a second-order registration event.** Hiring in a new state or letting an employee move triggers withholding, unemployment and paid-leave registration before the first pay date; tie HR's offer step to a payroll-registration check. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Classification risk compounds with time.** A contractor who looks like an employee accumulates back tax, interest and penalties each year; reclassify the long-tenure, full-time cases first, model the cash cost of the correction and the benefits effect, and tell the owner the exposure in dollars. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging))
- **Materiality sits in the trust-fund and multi-state items.** Accept rounding differences below the stated tolerance; spend review time on deposits, unfiled returns and the states with the strictest tests. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target))
- **Name the responsible person and a backup.** One payroll preparer, one reviewer, one bank releaser, never the same; the backup must have run the deposit cycle once, since the penalty attaches to people, not to the system. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response))

## When to use / when not

| Use | Route instead |
|---|---|
| Quarterly 941/GL/state reconciliation | Running a pay cycle, drafts, approvals → `small-business:payroll-prep`, `small-business:plan-payroll` |
| New employee in a new state | Income tax nexus of the entity → `state-income-tax-nexus` |
| Contractor vs employee review; VCSP | Owner pay levels → `s-corp-owner-compensation` |
| Year-end W-2 and 1099 readiness | Full year-end package → `year-end-tax-close` |
| Notice, penalty, TFRP interview | → `tax-controversy-and-risk` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Payroll registers (all pay dates) for the period; year-to-date by employee | Gusto, ADP, QBO Payroll | Yes | STOP. |
| Forms 941 (4 quarters), 940, state quarterlies (withholding and SUI), W-3 | Provider, state portals | Yes | STOP for the reconciliation. |
| GL payroll expense and liability accounts | QBO/NetSuite/Xero | Yes | STOP. |
| Employee list with work address, home address, remote status, start date | HRIS | Yes | STOP for state map. |
| Contractor/1099 population with contracts and facts (control, schedule, tools, exclusivity) | AP, contracts | Yes for classification | List as not reviewed. |
| Depositor status and deposit history (EFTPS) | IRS EFTPS | Yes | Compute from lookback period. |
| Benefits: health, retirement, fringe, S-corp owner items | Benefits provider | Optional | Note exclusions. |

## Procedure

**Model routing:** Steps 1, 2 and 7 (pulling registers, 941/GL tie, W-2 comparisons) are mechanical: Haiku/script. Steps 3 to 6 and 8 need judgment and stay with the top model.

1. **Load the parameters** from `references/rates-2026.md`: Social Security wage base **USD 184,500** for 2026, 6.2% each for employee and employer; Medicare 1.45% each, no cap; Additional Medicare 0.9% on wages above USD 200,000 (employer withholds, no match); FUTA 6.0% less up to 5.4% credit = 0.6% on the first USD 7,000, with credit reductions in listed states. *Check:* parameters carry a date and source.
2. **Quarterly three-way reconciliation.** For each quarter: Form 941 lines 2, 5a to 5d (wages and tax) = payroll register totals = GL wages and tax liability. Tolerance: USD 0 on tax; under USD 50 on rounding. Year-end: sum of the four 941s = Form W-3 = W-2 totals = GL. Reconcile liability: tax per 941 less deposits = balance due or overpayment per account. *Check:* signed reconciliation; each break has a reason code (fringe, tips, sick pay, third-party, timing, prior-quarter adjustment on 941-X).
3. **Deposit compliance.** Monthly depositor if lookback-period liability <= USD 50,000, otherwise semiweekly; a liability >= USD 100,000 on any day triggers next-banking-day deposit (§6302; Reg. §31.6302-1(b), (c)(3)). Penalty for late deposit 2%/5%/10%/15% (§6656(b)(1)(A)). *Check:* every deposit date vs due date for the quarter; list late deposits.
4. **Multi-state withholding and registration map.** For each employee: state of work (withhold where services are performed unless reciprocity), state of residence (withhold only if required and credit rules), SUI state by the localization test (4-part: localization, base of operations, direction and control, residence), local taxes (PA EIT, OH municipal, NYC, others), state disability/paid family leave (CA SDI, NJ, NY PFL/DBL, WA PFML, MA, CO, OR, CT and others) [unverified at primary source: state agency sites not reachable], new-hire reporting within 20 days [unverified at primary source: 42 U.S.C. §653a not in the local USC cache and uscode.house.gov fetch failed]. Register before the first payroll in a new state. *Check:* each employee-state row has an account number and the first date registered.
5. **Worker classification review.**
   - Federal test: IRS common-law behavioral, financial, relationship factors (Rev. Rul. 87-41); DOL economic-reality test for FLSA; **state ABC tests** (CA, MA, NJ, IL and others) are stricter [unverified at primary source: state statutes not reachable]. Safe harbor: Section 530 of the Revenue Act of 1978 (reasonable basis, substantive consistency, reporting consistency).
   - Score each contractor: control, integration, exclusivity, duration, tools, profit/loss opportunity. High risk = full-time, indefinite, company tools, company title.
   - **VCSP (Form 8952):** if reclassifying prospectively, pay 10% of the employment tax liability for the most recent tax year determined under the reduced §3509(a) rates (about 1.068% of compensation) with no interest or penalties and no employment tax audit of the prior-year classification of those workers (Announcement 2012-45 §IV); eligibility: Forms 1099 filed for the 3 preceding years, no IRS employment tax examination, and no Department of Labor or state agency classification examination; file Form 8952 at least 120 days before the date you want to begin treating the workers as employees (Form 8952 instructions, "When To File").
   *Check:* a risk register, a decision (keep contractor, reclassify, VCSP), a date.
6. **Owner and fringe items.** S-corp >2% shareholders: health insurance premiums in W-2 Box 1, excluded from FICA (Notice 2008-1); partners cannot be W-2 employees (guaranteed payments); fringe benefits (§132, §129, §127 USD 5,250 permanent); group term life > USD 50,000 (§79(a)). OBBBA: qualified tips and overtime premium are reported by employers for the deduction (W-2 Box 12 codes TP and TT, per the 2026 W-2/W-3 instructions; transition relief applied to 2025 [unverified at primary source: Notice 2025-62 not located]). *Check:* owner W-2s tie to the owner comp memo.
7. **Year-end W-2/1099.** W-2 and 1099-NEC due **Feb 1, 2027** (Jan 31 is Sunday); 1099 threshold USD 2,000 for 2026 payments; e-file mandatory at 10 or more returns of all types (Treas. Reg. §301.6011-2); TIN match. *Check:* W-2 Box 1/3/5 totals tie to payroll registers and 941s.
8. **Remediate and report.** For each break: cause, amount, fix (941-X, 940 correction, state amended), cash, penalty relief path (§6656 reasonable cause; FTA/AEP for filing penalties via `tax-controversy-and-risk`). Report open trust-fund exposure to the CFO monthly. *Check:* closed within 30 days or escalated.

### Hiring the owner's children (IRC §3121(b)(3), §3306(c)(5))

Added 2026-12-08 from the tax strategy atlas (entry 24, Ops "Hiring your children"; quotes verified in `resources/tax-strategy-atlas/_work/claims-1.jsonl`). Spotted by `tax-strategy-lens`; executed here because it is a payroll setup and exemption decision.

- **FICA and FUTA exemptions depend on the employer's form.** FICA does not apply to "service performed by a child under the age of 18 in the employ of his father or mother" (§3121(b)(3)(A)); a partnership qualifies only if "the requisite family relationship exists between the employee and each of the partners" (Reg. §31.3121(b)(3)-1(c)); "Services performed in the employ of a corporation are not within the exception" (Reg. §31.3121(b)(3)-1(d)). FUTA excludes "service performed by a child under the age of 21 in the employ of his father or mother" (§3306(c)(5)). An S or C corporation pays full FICA and FUTA on the child's wages; the income shift still works.
- **Child's income tax.** A dependent's 2026 standard deduction "cannot exceed the greater of (1) $1,350, or (2) the sum of $450 and the individual's earned income" (Rev. Proc. 2025-32 §4.14(2)), capped at USD 16,100 (§4.14(1)).
- **Worked example [Calc].** Sole proprietor at 37% pays a 16-year-old USD 15,000 for 600 documented hours at USD 25/hour (filing, social media, cleaning). Business deduction saves USD 5,550; the child's standard deduction is the lesser of USD 16,100 and USD 15,450, so her federal income tax is USD 0; no FICA because the employer is a sole proprietorship and she is under 18. A corporate employer would owe 15.3% × 15,000 = USD 2,295 of combined FICA on the same wages.
- **Payroll setup.** Real W-2 payroll with withholding forms; payroll system flagged for the FICA/FUTA exemption only when the employer form qualifies; wages paid into the child's own account; age-appropriate duties under state child-labor rules [unverified at primary source: state rules not reviewed].
- **Substantiation file.** Job description, timesheets, payroll records and W-2, bank transfers to the child's account, evidence of work product, comparable wages for similar roles.
- **Tier.** PLANNING when the work is real and pay is reasonable (§162(a)(1)); AGGRESSIVE with no real work. Household chores are not business expenses. Wages reduce QBI (`qbi-199a-planning`); the child's earned income can fund a Roth IRA.
- *Check:* employer form tested against the exemption before the first payroll; hourly rate ≤ the market rate for the role; time records support every paid hour.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| 941 tax != GL tax liability by any amount | Open item; no sign-off |
| Rounding difference < USD 50 | Allowed with note |
| Unpaid trust-fund taxes | Pay first from available cash; escalate immediately (§6672) |
| New employee in a new state | Register for withholding and SUI before first pay date; confirm local and PFML |
| Remote worker works in two states | Allocate by days worked per state rules; check reciprocity |
| Contractor full-time > 12 months, company tools | High classification risk; reclassify or document |
| State ABC-test state | Presume employee unless all three prongs documented |
| Contractor payments >= USD 2,000 (2026) | Issue 1099-NEC (W-9 required) |
| Corporate officer performing services | Employee for employment tax (Reg. §31.3121(d)-1(b)) |
| Lookback liability > USD 50,000 | Switch to semiweekly |

## Formulas

- **Employee FICA** = 6.2% x min(wages, 184,500) + 1.45% x wages + 0.9% x max(0, wages - 200,000).
- **Employer FICA** = 6.2% x min(wages, 184,500) + 1.45% x wages.
- **FUTA** = 0.6% x min(wages, 7,000) (before any credit reduction).
- **§3509(a) rates:** 1.5% income tax + 20% of employee FICA (1.53%, with 7.65% basis) + 100% employer FICA (7.65%) = 10.68% of wages (rates differ if no 1099s were filed: §3509(b)).
- **VCSP payment** = 10% x 10.68% x compensation of the most recent year = 1.068% x compensation.
- **Reconciliation variance** = 941 tax - (register tax) - (GL tax); target 0.

**Worked example** [Calc], 2026:

| Item | Amount |
|---|---|
| Employee wages | USD 250,000 |
| Social Security 6.2% x 184,500 | USD 11,439 |
| Medicare 1.45% x 250,000 | USD 3,625 |
| Additional Medicare 0.9% x (250,000 - 200,000) | USD 450 |
| **Employee FICA withheld** | **USD 15,514** |
| Employer FICA = 11,439 + 3,625 | **USD 15,064** |
| FUTA = 0.6% x 7,000 | USD 42 |

VCSP: contractor payments of USD 300,000 in the most recent year. §3509(a) liability = 300,000 x 10.68% = USD 32,040. VCSP payment = 10% x 32,040 = **USD 3,204** (1.068% x 300,000). Compare an audit outcome of 32,040 per year for open years plus penalties and interest: reclassification via VCSP removes the prior-year exposure for these workers.

## Deliverable

1. **Verdict line:** `Payroll tax Q3 FY26: 941 ties to GL within USD 12 (rounding); 2 late deposits (USD 1,840 penalty exposure); 3 remote employees in states with no registration; contractor risk: 4 of 11 high (USD 118,000 est. §3509 exposure).`
2. **Reconciliation workbook:** 941 vs register vs GL by quarter; deposit schedule; W-2/W-3 tie.
3. **State map:** employee | work state | residence | withholding | SUI | PFML | local | registered? | first pay date.
4. **Classification risk register** with decision and VCSP eligibility.
5. **Remediation plan** with cash, forms (941-X, 940), owners, dates; labeled `proposed`.
6. **Not checked** list.

## Red flags

- Provider says "filed" but deposits do not appear in EFTPS.
- 941 line 5 wages != W-3 wages.
- Employees in states with no SUI account; first paychecks without state withholding.
- 1099 workers working exclusively for the company full time for more than a year.
- Officer paid by dividends/distributions with no salary (S-corp).
- Payroll tax liability account growing with no payment plan.
- Tips or overtime premium on W-2s without Box 12 coding when required.

## Common mistakes

- Treating the payroll provider's tax filings as a control.
- Using the home office state as the only withholding state.
- Counting the Social Security wage base against the wrong entity: wage base resets per employer unless a common paymaster or successor employer applies (§3121(s), §3121(a)(1)).
- Forgetting the Additional Medicare tax withholding at USD 200,000, regardless of filing status.
- Waiting for a state letter to register.
- Forgetting FUTA credit reduction states (verify the DOL list in November of each year) [unverified at primary source: DOL site not reachable].

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Each pay date | Deposit confirmation | Payroll admin |
| Monthly BD10 | Liability tie to GL | Controller |
| Quarterly | 941/state reconciliation, classification refresh | Controller; CFO signs |
| Nov | FUTA credit reduction check | Controller |
| Jan | W-2/W-3/1099 tie-out | Controller, CPA |

## Sources

- IRC §3101, §3111, §3121, §3301, §3402, §3509, §6302, §6656, §6672; Reg. §31.6302-1; Rev. Rul. 87-41; Section 530 of the Revenue Act of 1978; Form 8952 and its instructions; Announcement 2012-45 (I.R.B. 2012-51, VCSP); Notice 2008-1; §§3102(f), 6011, 79. [unverified at primary source: Rev. Rul. 87-41 not retrievable from irs.gov]
- SSA 2026 contribution and benefit base USD 184,500: Federal Register doc. 2025-19763 (published 11/3/2025). 2027 base USD 192,300: doc. 2026-21796. Verified at the Federal Register PDF 2026-12-08.
- OBBBA information-reporting thresholds: IRC §6041(a) (USD 2,000, OBBBA §70433), §6050W (USD 20,000 and 200 transactions); 2026 W-2/W-3 instructions (Box 12 codes TP, TT).
- Research `02-tax.md` §2.9; `references/rates-2026.md`.
