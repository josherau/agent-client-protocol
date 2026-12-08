---
name: cash-bonus-and-incentive-plans
description: >-
  Designs and prices annual cash bonus and incentive plans: pool formula, threshold, target and cap, the blend of
  company and personal metrics, the perverse-metric check, accrual during the year, and the tax and payroll mechanics
  that decide when the deduction lands (2½-month rule, §409A short-term deferral, §267 owner-employees, §162(m)),
  supplemental-wage withholding, clawbacks and FLSA regular-rate traps. Use when a user says "design the bonus plan",
  "bonus pool", "accrue the bonus", "pay the bonus in March or December", "can we deduct the bonus this year",
  "bonus clawback", "retention bonus". Not for equity grants (equity-incentive-design), commission plans
  (sales-comp-margin-design) or payroll filing (payroll-tax-compliance).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, sales-comp-margin-design, equity-incentive-design, headcount-cost-modeling, payroll-tax-compliance, year-end-tax-close, kpi-architecture, internal-controls-design]
  feeds: [headcount-cost-modeling, year-end-tax-close, payroll-tax-compliance, tax-compliance-calendar, board-pack-builder, scenario-stress-test, income-tax-provision]
---

# Cash Bonus and Incentive Plans

Produces the annual cash incentive plan: the pool formula and its payout curve, the individual allocation rule, the monthly accrual, the timing and tax mechanics (which year the deduction lands, what is withheld, who is excluded from the quick route), and the clawback and wage-law terms that keep the plan enforceable. Audience: CEO, CFO, compensation committee or owner, HR, payroll, CPA. The governing principle: **pay for results the person can move, price the whole pool before announcing it, and fix the formula before year end so the accrual and the deduction follow it.**

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to variable pay. Lenses firing by default: people and incentives, cash and capital, tax, risk and controls. Pricing is omitted: the plan does not change what a customer pays.

- **Causal line first.** A metric motivates only when the person's actions move it; blend a company slice with a personal slice (finance skews company, sales skews personal) and run a perverse-metric test on every period-end measure before the plan is published. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Price the pool as a cash and margin number, not a percentage.** State the pool at threshold, target and cap in USD, with employer payroll tax, and the EBITDA at which it stops growing. Show cash timing: a pool earned in year 1 is paid in year 2. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker))
- **Tax lens: the deduction follows the fixed formula and the payment date.** Accrual-basis employers can deduct a bonus in the year earned only if the liability is fixed by year end and paid within 2½ months after it; owner-employees of S corporations and partnerships follow different timing (§267). Federal and state conformity are inputs. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Controls: leanest effective.** One written plan, one approval, a calculation that ties to the audited EBITDA, a clawback clause. Principles over a 40-page policy. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules))
- **Second-order check.** Missing the threshold costs retention; a cap that is never reached is a number nobody believes; a bonus that depends on EBITDA after the bonus is circular. State each in the deliverable.

## When to use / when not

| Use | Route instead |
|---|---|
| Annual cash plan for managers, finance team, support functions | Commission and quota plans → `sales-comp-margin-design` |
| Pool sizing against EBITDA or cash, accrual, deduction timing | Equity, phantom equity, profits interest → `equity-incentive-design` |
| Year-end "pay in December or March" decision | Year-end tax planning across items → `year-end-tax-close` |
| Withholding on a bonus run | Payroll filings and deposits → `payroll-tax-compliance` |
| Retention bonus in distress, closing bonus | `turnaround-cfo-playbook`; counsel for any executive agreement |
| S corporation owner bonus vs distribution | `s-corp-owner-compensation` |
| Headcount cost including variable pay | `headcount-cost-modeling` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Plan-year budget and forecast: EBITDA, revenue, cash | `annual-budget`, FP&A | Yes | STOP; no pool without a plan number. |
| Eligible roster: role, base pay, target bonus % of base, hire date | HRIS | Yes | STOP; request the list. |
| Existing plan documents, offer letters, prior-year payments and communications | HR, counsel | Yes | Assume discretionary and say so; an implied promise can become a wage claim. |
| Entity type and tax method: C corporation or pass-through; accrual or cash; FYE | `client-context-setup` | Yes | Ask; the deduction timing differs. |
| Public company status (Rule 10D-1 clawback, §162(m)) | Counsel, 10-K | Yes if listed | Ask. |
| State of each employee: final-pay, bonus-payment and wage-deduction rules | HR, counsel | Preferred | Flag `[unverified at primary source: state wage law not retrieved]`. |
| Credit-agreement limits on cash bonuses or restricted payments | `covenant-compliance-tracker` | If levered | Ask. |

If `clients/<client>/CLIENT.md` is absent, ask: (1) who is eligible and who decides; (2) what is the plan EBITDA and the cash floor; (3) is the company accrual-basis and a C corporation; (4) is anyone a more-than-2% S corporation owner or a related party; (5) listed or private.

## Procedure

**Model routing:** Steps 3-5 (pool math, accrual, withholding arithmetic) are mechanical: script or Haiku subagent into a workbook. Steps 1-2, 6-9 (metric selection, perverse-metric test, tax timing judgment, clawback terms, recommendation) need judgment: top model.

1. **Set the purpose and the pot.** Retain, focus or reward; who is in. Start from a fully loaded total-pay target for each role and the share that is variable. *Check:* the purpose is one sentence; eligible headcount ties to the roster.
2. **Pick metrics with a causal line and test them for distortion.** For each metric ask: can this person move it; what would they do to hit it at period end that hurts the business (cut maintenance, push shipments, delay hiring, pull in receipts). Blend: finance about 70% company and 30% personal; sales about 80% personal and 20% company (house rule from the framework). *Check:* a written "how this can be gamed" line per metric.
3. **Build the payout curve in USD.** Threshold (below it, no pool), target, cap. Pool = share x (EBITDA above plan) or payout factor x aggregate target. *Check:* pool at 90%, 100%, 120% of plan and at the cap is on one table, with employer payroll tax.
4. **Define EBITDA for the plan.** Before or after the bonus expense? Adjusted for one-offs and acquisitions? Written in the plan. *Check:* with the bonus measured after itself, pool = share x gap / (1 + share); the circular figure is shown.
5. **Accrue monthly.** Accrue the expected pool by the service already rendered, updated for the latest forecast; true up quarterly. Recognition under ASC 710 and 450 [unverified at primary source: FASB codification not accessible]. *Check:* the accrual at each month-end equals months elapsed / 12 x forecast pool, and the December balance equals the final pool.
6. **Fix the formula before year end for the tax deduction.** Accrual-basis taxpayer: the liability exists at 31 December only if all events fixing it have occurred and the amount can be determined; a bonus declared and fixed for the group before year end can be deducted in that year even when individual allocation and recipients are determined later (Rev. Rul. 2011-29). Paid within 2½ months after year end it is not treated as deferred compensation (Reg. 1.404(b)-1T, Q&A-2); later payment is deducted when included in the employee's income (§404(a)(5)). *Check:* a board or committee resolution is dated by 31 December and the payment date is on or before 15 March for a December year end.
7. **Owner-employees and related parties.** For a pass-through, an amount owed to a more-than-2% owner-employee or related party is deductible only when included in the payee's income (§267(a)(2), (e)); pay by 31 December. *Check:* the owner list is run against the roster before the accrual is taken to the return.
8. **Check §409A and the payment window.** A short-term deferral does not defer compensation if paid by the last day of the applicable 2½-month period (Reg. 1.409A-1(b)(4)); a plan that pays later, or lets the employee choose timing, needs counsel. *Check:* payment date written in the plan as a fixed date or a date by 15 March, with retention-until-payment conditions explicit.
9. **Withholding, wage-law and clawback terms.** Withhold federal income tax on a separately paid bonus at the flat supplemental rate or aggregate with regular wages (Pub. 15 and Reg. 31.3402(g)-1), plus FICA. A nondiscretionary bonus belongs in the FLSA regular rate for overtime-eligible staff; a bonus is discretionary only if the fact and the amount are at the employer's sole discretion at or near period end (29 CFR 778.211). Add a clawback: for listed issuers, Rule 10D-1 applies to executive officers; for others use a contract term and state law counsel. *Check:* each rule applied or marked not applicable; counsel reviews the plan above 25 participants `[Est]`.
10. **Recommend and stage the announcement.** Present the plan with confidence as a probability, the pool at three outcomes, the tax result and the trigger that reopens it. Run `deliverable-tieout-review` before the committee sees it.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| EBITDA below 90% of plan (threshold) | No pool; communicate the threshold at plan launch; review retention risk |
| Pool at target is more than 5% of plan EBITDA `[Est]` | Re-test the metric split and the cap; a pool that large crowds out reinvestment |
| Payout cap never reached in a three-year back-test `[Est]` | Lower the cap or add a stretch tier; an unreachable cap does not motivate |
| EBITDA measured after the bonus | Use the circular formula; show pool = share x gap / (1 + share) |
| Bonus fixed by 31 December and payable by 15 March | Accrual-basis deduction in the plan year (Rev. Rul. 2011-29; Reg. 1.404(b)-1T) |
| Payment later than 15 March | Deduction when paid; 409A analysis; counsel if timing is elective |
| Payee is a more-than-2% S corporation owner or partner | Pay by 31 December to deduct in the year; confirm with the CPA |
| Supplemental wages to one employee exceed USD 1,000,000.00 in a calendar year | Mandatory 37% on the excess (Pub. 15, 2026); 22% below that |
| Listed company, executive officer, accounting restatement | Recover excess incentive pay over the three completed fiscal years (Rule 10D-1) |
| Employee is overtime-eligible and the bonus is non-discretionary | Recompute the regular rate and any overtime due |
| Covenant headroom under 0.25x `[Est]` | Pay in two parts or condition payment on the compliance certificate |
| Plan EBITDA missed but cash runs ahead | Do not pay on cash alone; reset at the next plan year, not mid-year |

## Formulas

- **Pool (excess-EBITDA formula)** = share x max(0, actual EBITDA - plan EBITDA), capped at cap % x aggregate target.
- **Pool (EBITDA measured after the bonus)** = share x gap / (1 + share), gap = EBITDA before bonus - plan EBITDA.
- **Payout factor** = pool / aggregate target.
- **Blended payout** = company weight x company factor x target + personal weight x personal factor x target.
- **Employer payroll tax** = pool x 7.65%, for wages below the Social Security wage base (above it the rate is 1.45%).
- **Monthly accrual** = months elapsed / 12 x forecast pool (less prior accruals).
- **Net after withholding** = bonus - bonus x 22% - bonus x 7.65%, below the USD 1,000,000.00 supplemental threshold.
- **Value of deduction timing** = pool x tax rate x cost of capital for the years deferred.

**Worked example** (USD; C corporation, accrual basis, December FYE; plan year 2026; 24 eligible employees; aggregate target bonus USD 150,000.00; plan EBITDA USD 5,000,000.00; share of EBITDA above plan 10%; threshold 90% of plan EBITDA = USD 4,500,000.00; cap 150% of target = USD 225,000.00; federal rate 21% `[Est]` for timing):

| Item | Calculation (USD) | Result (USD) |
|---|---|---|
| Actual 2026 EBITDA before bonus | given | 6,200,000.00 |
| Gap to plan | 6,200,000.00 - 5,000,000.00 | 1,200,000.00 |
| Pool | 10% x 1,200,000.00 | **120,000.00** |
| Payout factor | 120,000.00 / 150,000.00 | 80.0% of target |
| EBITDA measured after the bonus | 10% x 1,200,000.00 / 1.10 | 109,090.91 |
| Cap check | 225,000.00 reached at EBITDA 5,000,000.00 + 2,250,000.00 | 7,250,000.00 |
| Employer payroll tax | 120,000.00 x 7.65% | 9,180.00 |
| All-in cost | 120,000.00 + 9,180.00 | 129,180.00 |

Accrual [Calc]: at 30 November, forecast pool 120,000.00, so accrued = 11 / 12 x 120,000.00 = **110,000.00**; December adds 10,000.00 to the full 120,000.00 (plus 9,180.00 payroll tax accrued with it).

Deduction timing [Calc]: if the formula is fixed by 31 December 2026 and paid by 15 March 2027, the 120,000.00 plus tax is deducted in 2026: federal tax saved 129,180.00 x 21% = 27,127.80 in the 2026 return. If it is paid on 5 April 2027, the 2026 deduction is lost and arrives in 2027: the 27,127.80 of tax cash is deferred by one year (about 2,034.59 at 7.5% `[Est]`). On the bonus alone the figure is 120,000.00 x 21% = 25,200.00.

Individual check [Calc]: a USD 15,000.00 bonus paid separately: withholding at 22% = 3,300.00; employee FICA 7.65% = 1,147.50; net pay 15,000.00 - 3,300.00 - 1,147.50 = **10,552.50**.

Blend example [Calc] (finance team, target USD 150,000.00; company weight 70%, personal 30%): company slice 105,000.00 x 80% factor = 84,000.00; personal slice 45,000.00 x 100% = 45,000.00; total **129,000.00 = 86% of target**, below the cap of 225,000.00.

Clawback example [Calc]: restated 2026 EBITDA 5,600,000.00; restated pool = 10% x 600,000.00 = 60,000.00; excess paid = 120,000.00 - 60,000.00 = **60,000.00** recoverable under the plan (for a listed executive officer, Rule 10D-1 requires recovery without regard to taxes paid, then §1341 may give the employee relief).

## Deliverable

1. **Verdict line first:**
   > `Fund the 2026 plan at USD 120,000.00 (80% of the USD 150,000.00 target, 10% of the USD 1,200,000.00 EBITDA excess), USD 129,180.00 with payroll tax. Fix the formula by resolution before 31 December and pay by 15 March 2027 to deduct in 2026 (federal tax USD 27,127.80). Confidence 80%. Reopen if EBITDA restates below USD 5,500,000.00 or covenant headroom falls under 0.25x.`
2. **Plan one-pager:** metrics, weights, threshold, target, cap, definitions, payment date, clawback, eligibility.
3. **Pool table:** USD at threshold, target, 120% and cap, with payroll tax and EBITDA at each level.
4. **Accrual schedule:** monthly entries `proposed`.
5. **Tax and payroll page:** deduction year, owner-employee list, withholding method, state items.
6. **Not checked:** e.g., "state wage-payment rules not retrieved", "ASC 710/450 text not accessible", "executive agreements not reviewed".
Files: `Bonus-Plan-Model.xlsx` (formulas live), `Bonus-Plan-Summary.docx`. Labeled `proposed`. House style applies.

## Red flags (failure modes)

- A metric the recipient cannot move, or one that can be hit by pulling revenue, cash or cost across the period end.
- A pool defined on EBITDA that includes the bonus itself, discovered at payout.
- Formula changed after the year ended, then a deduction taken for the year.
- Bonus described as discretionary in the plan but promised in offer letters or paid every year at the same percentage.
- Owner-employees and related parties accrued in the pass-through return without a payment date.
- The plan pays out when the company misses the covenant or the cash floor.
- A cap above 200% of target, or a threshold below 80% of plan, set to guarantee a payout `[Est]`.
- Clawback absent when numbers can be restated.

## Common mistakes

- Treating 22% flat withholding as the final tax; it is a withholding method, not the liability.
- Forgetting employer payroll tax in the pool cost.
- Accruing the full pool in December rather than over the year as the service is rendered.
- Paying on 20 March and still deducting in the prior year.
- Mixing the commission plan and the bonus plan so one metric pays twice.
- Leaving overtime-eligible staff out of the regular-rate recalculation for a non-discretionary bonus.
- Applying §162(m) to a private company; it covers publicly held corporations (and, for tax years beginning after 31 December 2026, five more highest-paid employees).
- Omitting the state: final-pay and bonus-forfeiture rules differ by state.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Plan launch (before the year) | Metrics, curve, definitions, communication | CFO and CEO; committee approves |
| Monthly | Accrual from the latest forecast | Controller |
| Quarterly | Forecast pool, threshold risk, retention flags | FP&A; CFO |
| 30 November | Decide whether to fix the formula and pay timing for the deduction | CFO; CPA |
| By 31 December | Resolution fixing the pool; owner-employee payments | Committee; payroll |
| By 15 March | Payment run; withholding; Form W-2 inclusion | Payroll |
| On restatement | Clawback test | CFO; counsel |

## Sources

All verified 2026-12-08 at the primary source unless tagged; log in `verification/benefits-lease-bonus-results.jsonl`. Detail in `references/bonus-tax-and-wage-rules.md`.
- Reg. 1.404(b)-1T (2½-month rule), https://www.ecfr.gov; Reg. 1.409A-1(b)(4) (short-term deferrals), https://www.ecfr.gov; Reg. 1.461-1(a)(2), https://www.ecfr.gov.
- Rev. Rul. 2011-29, 2011-49 I.R.B. 824, https://www.irs.gov/pub/irs-irbs/irb11-49.pdf.
- IRC §267(a)(2), (e); §404(a)(5); §162(m); §1341, https://uscode.house.gov (release point 119-154).
- IRS Pub. 15 (2026) (supplemental wages 22% and 37%); Reg. 31.3402(g)-1.
- 17 CFR 240.10D-1 (recovery of erroneously awarded compensation); 29 CFR 778.211; 29 CFR 531.35.
- Open items tagged `[unverified at primary source]`: ASC 710 and 450 (FASB codification not accessible), state wage-payment and forfeiture law, state conformity.
