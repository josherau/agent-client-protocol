---
name: sales-comp-margin-design
description: >-
  Designs sales commission plans that pay on gross profit or contribution margin and collected cash instead of
  revenue: OTE split, rate and quota math, discount multipliers, price-realization gates, accelerators, clawbacks,
  quota capacity, governance and the ASC 340-40 commission-capitalization hook [unverified at primary source: ASC codification login-only; fasb.org unreachable]. Use when a user says "commission
  plan", "sales comp", "pay on margin", "reps discount too much", "quota setting", "OTE", "clawback", "SPIFF",
  "accelerators", or "cost of sales". Not for the approval matrix itself (discount-governance-deal-desk), equity or
  profits-interest awards (equity-incentive-design), payroll withholding mechanics (payroll-tax-compliance), or the
  accounting memo on contract costs (technical-accounting-memo).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, discount-governance-deal-desk, pricing-economics, client-context-setup, revenue-recognition-606]
  feeds: [headcount-cost-modeling, annual-budget, board-pack-builder, kpi-architecture, payroll-tax-compliance]
---

# Sales Comp Margin Design

Produces a commission plan that makes the rep's incentive point the same way as the company's margin: pay rate, quota, discount mechanics, cash-collection and clawback rules, cost-of-sales check, written plan document, and the accounting hand-off. Audience: CEO, CFO, head of sales, and the compensation committee or board; also an auditor testing capitalized commissions.

The governing principle: **pay on what you want more of.** Revenue-only commissions with rep discretion over price transfer margin from the company to the customer, with the rep paid for it.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to sales compensation. Lenses firing by default: people and incentives, value (price realization), cash. No tax bullet: commission deductibility and the ASC 340-40 hand-off are routed, not decided here.

- **Test each mechanism for the next-best cheat.** Whatever metric pays, the gaming moves to its edge: a gross-profit plan invites arguing cost tags and steering to favorable standard-cost products, a discount multiplier invites splitting deals and bundling, and a price-floor gate invites side concessions (free services, longer terms). Replay last year's deals under the chosen design and list what the top three reps would change. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#sales-commission-design-from-the-sales-model))
- **Pay timing should follow customer cash.** Commission paid at booking while the customer pays over the term turns the plan into an advance the company funds; pay on collected cash, split multi-year deals into annual portions, and see that a clawback is collectible before relying on it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#subscriber-cash-lifecycle-versus-cac-payback); [FW](../../resources/secret-cfo/FRAMEWORKS.md#dispute-driven-overdue-receivables-diagnosis))
- **The discount bands are the real price policy.** Set the bands from the contribution margin floor, not last year's average discount, using `pricing-economics` and `value-pricing-and-packaging`; a band that starts above the floor pays reps to give away margin the company cannot afford. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium); [FW](../../resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions))
- **Model the best sellers, not the average rep.** A margin-based plan cuts the earnings of the highest discounters, who are often the highest producers; estimate the attrition risk and replacement ramp for the top fifth before launch, and name who the plan is meant to lose. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#seven-principles-for-attracting-and-keeping-a-team))
- **Pilot, then roll out, and set the reopen trigger.** Plans are hard to change mid-year, so run the design on one team for a quarter and fix the trigger that reopens it: discount dispersion between reps, margin per deal or regretted attrition crossing a stated level. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#long-cycle-sales-review-and-pipeline-accountability); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid))

## When to use / when not

| Use | Route instead |
|---|---|
| Reps discount heavily and are paid on revenue | Approval authority, floors, deal desk → `discount-governance-deal-desk` |
| Designing OTE, rate, quota, accelerators, clawbacks | Equity or phantom incentives for sales leaders → `equity-incentive-design` |
| Comp cost as % of revenue, plan cost forecast | Fully loaded cost and hiring plan → `headcount-cost-modeling` |
| Commission payroll tax and withholding | `payroll-tax-compliance` |
| Capitalizing and amortizing commissions | `technical-accounting-memo`, `revenue-recognition-606` |
| Annual quota and bookings plan | `fpa-analyst`, `annual-budget` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Gross margin or contribution margin by product and deal type | `pricing-economics`, GL | Yes | STOP. A margin-based plan cannot be built on revenue alone. |
| Discount distribution by rep and segment, 12 months | CRM, `discount-governance-deal-desk` | Yes | STOP for the multiplier calibration; deliver structure only. |
| Current plan documents and signed acknowledgments | HR, sales ops | Yes | List as missing; do not assume current terms. |
| Bookings, quota attainment by rep, ramp status, attrition | CRM, HR | Yes for quota math | Mark capacity math `Not produced`. |
| Cash collection and churn data by deal (invoice paid date, early churn) | AR, billing | Yes for cash-based pay and clawbacks | Design without the clawback window and flag. |
| States where reps are employed | HRIS, Gusto | Yes | STOP for the compliance check. |
| Target cost of sales (comp % revenue) and OTE budget | CFO | Yes | Ask; do not default. |

## Procedure

**Model routing:** Steps 1, 6, 8 (margin and discount baselines, plan-cost simulation, KPI report) are mechanical: script or Haiku subagent. Steps 2-5, 7, 9 (pay-basis decision, formula design, clawback and governance terms, legal and accounting hand-off) need the top model.

1. **Baseline the incentive gap.** For each rep compute average discount, margin per deal, comp cost % of revenue and % of gross profit. Identify reps whose pay rises while margin falls. *Check:* baseline ties to CRM closed-won and GL revenue within 1%.
2. **Choose what is paid on.** Gross profit dollars (or contribution margin) for transactional sales; collected cash for payment timing; retention for recurring revenue. Use revenue only where price is fixed and non-negotiable. *Check:* the choice is justified against the discount distribution.
3. **Set structure.** Target variable pay (OTE split commonly 50/50 for AEs, 60/40 or 70/30 for lower-complexity roles `[Est]`); commission rate = target variable ÷ quota; quota:OTE ratio 4-6x for AEs `[Est]`; comp as % of revenue 8-12% for field B2B `[Est]`; new-ARR commission 8-12% of first-year ACV `[Est]`. *Check:* target comp cost % revenue at 100% attainment is within the CFO's cost-of-sales target.
4. **Pick the margin mechanism** (one of):
   - (a) percentage of gross profit dollars, for example 10-25% `[Est]`, which penalizes discounting automatically;
   - (b) revenue rate with a discount multiplier, for example 100% at ≤10% discount, 75% at 10-20%, 50% at 20-30%, 0% beyond the approved band `[Est]`;
   - (c) price-realization gate: no payout below the floor price without deal-desk approval.
   Model each against last year's deals. *Check:* simulated margin dollars to the company are higher than under the current plan, and rep pay at target is unchanged.
5. **Add accelerators and protection.** Accelerators 1.2-1.5x above 100% attainment; decelerators below 50% `[Est]`; caps rare; SPIFFs sparingly and never for discounted or low-margin products. Pay on cash collected, net of 60-90 days, or claw back if the customer churns within 6-12 months or the invoice is unpaid after 90 days `[Est]`. Document credit rules (splits, overlays, house accounts). *Check:* no mechanism pays on a booked-not-collected deal without a clawback.
6. **Quota capacity.** Required ramped reps = Target new revenue ÷ (Quota × expected average attainment). Aim for 60-70% of reps at or above quota `[Est]`. *Check:* sum of quotas covers the target with the stated attainment assumption; ramping reps are counted at their ramp percentage.
7. **Governance and legal.** Written plan signed annually; approved by the compensation committee or CFO and CEO; no mid-year changes without written notice. California Labor Code §2751 requires commission contracts in writing, stating the computation and payment method, signed by employer and employee, with a signed copy to the employee and a signed receipt obtained [unverified at primary source: leginfo.legislature.ca.gov unreachable from this environment; earlier check was a secondary site]. Other states have final-pay and written-agreement rules: verify per state. *Check:* list of reps by state with the rule checked; signed acknowledgments on file.
8. **Accounting hand-off.** Incremental costs of obtaining a contract (commissions) are capitalized and amortized over the expected benefit period under ASC 340-40-25-1 and 35-1; the practical expedient in 340-40-25-4 allows expense as incurred only if the amortization period would be one year or less. A renewal commission that is not commensurate with the initial one pushes the amortization period beyond the first contract term. *Check:* policy memo owner named; amortization schedule built outside this skill. [unverified at primary source: fasb.org not reachable from this environment]
9. **Measure and iterate.** Comp cost % revenue, margin per rep, discount by rep, quota attainment distribution, regretted attrition. *Check:* a quarterly KPI page and a mid-year review point; plan changes take effect at the next period only.

Mechanism comparison (choose one; do not stack):

| Mechanism | Strength | Weakness | Fit |
|---|---|---|---|
| (a) % of gross profit | Automatic discount penalty; one number | Needs reliable deal-level COGS; rep may argue over cost allocation | Product and distribution with stable unit costs |
| (b) Revenue rate x discount multiplier | Simple to explain; keeps revenue quotas | Cliff effects at band edges; reps cluster just inside a band | Software and services with list prices |
| (c) Price-realization gate | Easy to audit | Binary; no gradient below the gate | Add-on to (a) or (b) when floors are enforced |

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Rep pay rises while average deal margin falls (2 quarters) | Plan flaw: move to margin basis or add the discount multiplier |
| > 80% of reps above quota | Quota too low; reset next year, not mid-year |
| < 50% of reps at or above quota | Quota too high or territories poor; check capacity before cutting rates |
| Comp cost % of revenue > 12% for field B2B `[Est]` | Review rate and OTE; compare with margin per deal |
| Commission on deals below floor price | Pay zero without deal-desk approval |
| Accelerator above 1.5x `[Est]` | Cost check; sandbagging risk; require CFO approval |
| Clawback window shorter than customer cash-conversion cycle | Extend to cover payment and early-churn risk |
| Plan change proposed mid-year | Defer; mid-year changes erode trust and may breach written terms |
| Commission paid on booked revenue with no collection test | Add cash gate or clawback |

## Formulas

- **Commission rate** = Target variable pay ÷ Quota. **Quota:OTE** = Quota ÷ OTE.
- **Comp cost % revenue** = Commission expense ÷ Revenue. **Comp cost % GP** = Commission ÷ Gross profit.
- **Margin-basis commission** = Rate_GP × Gross profit of the deal.
- **Multiplier plan commission** = Rate_rev × Revenue × Multiplier(discount band).
- **Neutral-at-list rate:** Rate_GP = Rate_rev ÷ GM% at list.
- **Required ramped reps** = Target revenue ÷ (Quota × expected average attainment).
- **Commissions asset amortization (annual)** = Capitalized commission ÷ expected benefit period in years.

**Worked example** (USD) [Calc], verified in Python. OTE USD 240,000, 50/50 → variable USD 120,000. At a 10% revenue rate, quota = 120,000 ÷ 0.10 = **USD 1,200,000** (quota:OTE 5.0x).

Same deal, 1,000 units, list price 100, COGS 60, rep chooses to discount 25%:

| Plan | At list (rev 100,000; GP 40,000) | At 25% off (rev 75,000; GP 15,000) | Company GP after commission at 25% off | Commission % of GP at 25% off |
|---|---|---|---|---|
| Revenue 8% | 8,000 | 6,000 | 9,000 | 40% |
| GP 20% (neutral at list: 8% ÷ 40%) | 8,000 | 3,000 | 12,000 | 20% |
| Revenue 8% with multiplier (50% for 20-30% off) | 8,000 | 3,000 | 12,000 | 20% |

Under the revenue plan the rep gives away 62.5% of the deal's gross profit and loses only 25% of the commission; the company keeps USD 9,000 instead of USD 12,000. Under the GP plan the rep loses 62.5% of commission, aligned with the company.
Capacity: target new revenue USD 12.0M with quota USD 1.2M and 85% average attainment → 12.0 ÷ (1.2 × 0.85) = 11.8, so **12 ramped reps**.
ASC 340-40 illustration: commission USD 12,000 on a USD 120,000 first-year contract with an expected 5-year customer life and a non-commensurate renewal commission → USD 2,400 amortized per year (not expensed at once); with a benefit period of one year or less, the practical expedient allows immediate expense. [unverified at primary source: fasb.org not reachable from this environment]

## Deliverable

1. **Verdict first:** `Move AEs from 8% of revenue to 20% of gross profit (neutral at list): company keeps USD 12,000 vs USD 9,000 on a 25%-off deal; plan cost at target 8.0% of revenue, within the 8-12% cost-of-sales limit [Calc/Est].`
2. **Baseline table:** rep | average discount | margin per deal | comp % revenue | comp % GP.
3. **Plan design table:** OTE, split, rate, quota, mechanism, accelerators, clawbacks, collection gate.
4. **Simulation:** last year's deals under current plan vs proposed plan (company margin, rep pay, cost of sales).
5. **Quota capacity model.**
6. **Plan document** `Sales-Comp-Plan-DRAFT.docx`, `proposed`, with the state-by-state checklist. Not issued until CEO, CFO and committee approve.
7. **Accounting hand-off note** for ASC 340-40 capitalization. [unverified at primary source: fasb.org not reachable from this environment]
8. **Not checked:** list (for example, "State laws other than CA not reviewed"; "Overlay and split credits not modeled").

## Red flags

- Revenue-only commissions combined with rep discretion over price.
- Commission paid on booked, uncollected revenue with no clawback.
- Windfall deals with no cap or review.
- Accelerators that reward sandbagging (rep delays deals into the next period).
- Plan changes mid-year, or plan terms not in writing.
- SPIFFs paying on low-margin or discounted products.
- Quota attainment above 80% of reps, or below 50%.
- Commissions expensed as paid while contracts exceed one year (ASC 340-40 miss). [unverified at primary source: fasb.org not reachable from this environment]

## Common mistakes

- Cutting the commission rate instead of changing the basis: the incentive stays misaligned.
- Applying a multiplier without a floor: reps still sell at a loss below zero GP.
- Ignoring non-price give-aways (free months, extended terms) that the margin formula does not capture; pair with the non-price triggers in `discount-governance-deal-desk`.
- Setting quota from last year's bookings rather than territory capacity.
- Treating clawbacks as optional in states with strict wage-deduction rules; verify before any deduction.
- Forgetting that commission is wage income subject to payroll tax and withholding; route to `payroll-tax-compliance`.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Annually, 60-90 days before plan year | Plan design, quota, written plan, acknowledgments | CFO and head of sales; CEO and committee approve |
| Quarterly | KPI page: cost of sales, margin per rep, discount by rep, attainment distribution | Sales ops; CFO |
| Monthly | Commission calculation tied to GL and collections | Payroll/sales ops; controller |
| Event | New hire, territory change, plan change | HR; CFO |

## Sources

- FASB ASC 340-40-25-1, 25-4, 35-1 (costs of obtaining a contract; one-year practical expedient) [unverified at primary source: ASC login-only; fasb.org unreachable].
- California Labor Code §2751 (written, signed commission contracts; signed copy and receipt): https://leginfo.legislature.ca.gov (primary source; not reachable on 2026-12-08, so unverified) [unverified at primary source: leginfo.legislature.ca.gov unreachable from this environment]. Other states: verify.
- Research corpus: `research/05-pricing-profit-wc.md` §2.20. OTE splits, quota:OTE 4-6x, 8-12% cost of sales, accelerator ranges and clawback windows are practitioner heuristics `[Est]`; the SaaS 8-12% of first-year ACV figure is likewise unverified.
