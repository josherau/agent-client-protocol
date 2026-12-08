---
name: retirement-plan-tax-design
description: >-
  Designs and prices the retirement plan stack that maximizes owner tax deferral at an acceptable staff cost:
  solo 401(k), safe-harbor 401(k) with profit sharing, new-comparability allocation, and cash balance plans, using
  the 2026 limits (402(g) USD 24,500, 415(c) USD 72,000, catch-ups, mandatory Roth catch-up above USD 150,000 prior-year
  FICA wages). Includes adoption deadlines, testing, QBI interaction, and employer credits. Use when a user says
  "401(k) for the owner", "cash balance plan", "profit sharing", "defined benefit plan", "max out retirement for
  tax", "safe harbor plan", "Roth catch-up", or "SIMPLE vs 401(k)". Not for payroll mechanics (payroll-tax-compliance) or
  owner pay (s-corp-owner-compensation).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, s-corp-owner-compensation, qbi-199a-planning, payroll-tax-compliance]
  feeds: [tax-planning-meeting, year-end-tax-close, tax-compliance-calendar]
---

# Retirement Plan Tax Design

Produces a plan recommendation with the owner's maximum deductible contribution, the total cost to staff and administration, the net current tax reduction in USD, the adoption and funding deadlines, and the compliance calendar. Audience: owner, CPA, third-party administrator (TPA) and enrolled actuary. The governing principle: **the plan is a contract with the staff; model the whole cost, not only the owner's deduction.**

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to retirement plan design. The skill is the tax lens, so the bullets give the cash, risk and exit consequences. Lenses firing by default: tax, cash, people (staff and advisors), risk.

- **Express the deduction as cost per USD 1 of owner benefit.** Staff contributions, fees and the QBI offset are the price of the owner's deduction; show net USD cost per USD 1 of owner contribution for each design, and compare it with paying down debt at the after-tax rate before recommending any. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leverage-priority-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions))
- **A cash balance plan is a fixed obligation: stage-gate it.** Mandatory funding in a down year is a cash call on an entity that may be covenant-constrained; fund the base and the reasonable-worst-case profit year from usable cash, and adopt in steps (solo or safe harbor first) when history is thin. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#downside-case-test-for-large-strategic-bets); [FW](../../resources/secret-cfo/FRAMEWORKS.md#liquidity-sizing-the-18--95-rule-and-armageddon-buffer))
- **Run compensation, QBI and plan limits as one model.** An S-corp owner's W-2 sets the plan limit, the QBI wage base and the FICA cost at once, so changing salary in `s-corp-owner-compensation` moves this plan and the deduction in `qbi-199a-planning`. Settle the three together before any one is approved. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Ask who is paid on the recommendation.** An advisor or administrator paid on plan sales or assets has reason to favor a larger plan; get the staff-cost ratio, the funding illustration and the fee schedule in writing, and see that the actuary is not the seller. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#buying-professional-services-on-outcomes-not-hours); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hiring-method-and-reference-check))
- **An underfunded plan is debt to a buyer.** Plan deficits and termination costs are debt-like in a sale, so terminate or fully fund a cash balance plan before the process starts, and reopen the design when a sale, a lender refinance or a profit fall below the skill's history test enters the plan. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist))

## When to use / when not

| Use | Route instead |
|---|---|
| Q3-Q4: "how much can the owner shelter?" | Owner wage level driving the contribution base → `s-corp-owner-compensation` |
| New plan or plan redesign (safe harbor, cash balance) | Payroll deferral mechanics and deposits → `payroll-tax-compliance` |
| QBI impact of contributions | `qbi-199a-planning` |
| Planning orchestration and Dec 31 deadlines | `tax-planning-meeting` |
| Plan audit, late deposits, Form 5500 | `tax-controversy-and-risk` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Entity type; owners (age, W-2 or SE income, ownership %); controlled-group and affiliated-service-group facts | CLIENT.md, CPA | Yes | STOP. Controlled-group status changes coverage testing. |
| Employee census: name, DOB, hire date, hours, W-2 compensation, 2025 FICA wages for age ≥50 | Gusto/payroll | Yes | STOP. Allocation and testing need it. |
| Existing plans and documents (adoption date, safe harbor notice, 5500s) | Plan administrator | Yes | Ask. |
| Business profit stability for 3+ years; cash available | P&L, forecast | Yes for a cash balance plan | Do not recommend a CB plan. |
| Owner's marginal rate (federal + state) | `tax-planning-meeting` | Yes | Assume 37% + state; label [Est]. |
| Actuary/TPA quote | TPA | For CB | Use [Est] ranges; mark "needs actuarial illustration". |

If `clients/<client>/CLIENT.md` is absent, ask these before starting, then offer to create it:

1. Entity type, owners' ages and W-2 or SE income?
2. Employee census and headcount?
3. Existing plan and provider?
4. Profit history for 3 years?
5. Who is the TPA or actuary?

## Procedure

**Model routing:** Steps 1, 5, 7 (limit arithmetic, census prep, calendar) are mechanical: Haiku or script. Steps 2-4, 6, 8 (plan selection, testing risk, QBI and cost trade-offs, recommendation) need the top model.

1. **Fix the 2026 limits** from `references/rates-2026.md`: §402(g) USD 24,500; catch-up USD 8,000 (age 50+); USD 11,250 at ages 60-63 (instead of 8,000); §415(c) USD 72,000 (excluding catch-up); §401(a)(17) compensation USD 360,000 and §415(b) USD 290,000 (Notice 2025-67). **Roth catch-up:** if prior-year FICA wages exceed USD 150,000 (2025 wages for 2026) the participant's catch-up must be Roth (IRC §414(v)(7), wages as defined in §3121(a) from the sponsoring employer; final regulations T.D. 10033 apply to taxable years beginning after 12/31/2026, with a reasonable good-faith standard before then; confirm the plan document is amended and the payroll system can code it). *Check:* an owner-by-owner limit table; Roth catch-up flag from 2025 W-2 Box 3/5.
2. **Pick the plan architecture** by situation:
   - **Owner-only business:** solo 401(k): deferral + employer contribution up to 25% of W-2 compensation (§404(a)(3)(A); 20% of net SE earnings after half SE tax for sole proprietors, §404(a)(8)); Roth option. SECURE 2.0 §317 (IRC §401(b)(2)) lets a sole proprietor or single-member LLC with no employees make first-year employee deferrals up to the return due date (not S-corp owner-employees: deferrals must run through payroll by 12/31).
   - **With employees:** safe-harbor 401(k) (3% nonelective, §401(k)(12)(C); or basic match of 100% of the first 3% plus 50% of the next 2%, §401(k)(12)(B); or an enhanced match) avoids ADP/ACP testing; add profit sharing with new-comparability allocation (cross-tested) to push more to owners; passes §401(a)(4) with the gateway (each non-highly-compensated employee at least ⅓ of the highest HCE allocation rate, or deemed met at 5% of compensation; Treas. Reg. §1.401(a)(4)-8(b)(1)(vi)).
   - **Cash balance plan** (defined benefit hybrid): owner age ≥45-50, high stable income, ≥3-5 year horizon; adds roughly USD 100,000-300,000+ of owner deduction on top of the 401(k) [Est: practitioner range; actuarial illustration required]; requires an enrolled actuary (USD 3,000-10,000 per year [Est]), mandatory annual funding, PBGC premiums, Form 5500 with Schedule SB.
   - **SIMPLE IRA / SEP:** limit USD 17,000 (Notice 2025-67) or 25% of compensation up to USD 72,000 for a SEP (§404(h)(1)(C), §415(c)): lower admin, less capacity; SEP contributions must be uniform for all eligible employees (§408(k)(3)(C)).
   *Check:* a decision memo naming why each alternative was rejected.
3. **Compute the owner's maximum** in each design, subject to §415(c) and the §404(a)(7) combined deduction limit when a DB/CB plan and a DC plan coexist (employer deduction generally capped at the greater of 25% of compensation or the amount to meet minimum funding; in practice profit sharing is held to about 6% of pay when a CB plan exists [verify with the actuary]). Employee deferrals are outside the 404(a)(7) cap. *Check:* the sum of owner deferral + employer DC + CB contribution ≤ the deductible limit and ≤ each §415 limit.
4. **Price the staff cost.** Safe-harbor nonelective 3% of eligible pay; profit-sharing gateway 5% (or ⅓ of the highest rate) to non-highly-compensated employees; CB credit (often 5-7.5% of pay [Est]); employer match. Include employer payroll tax on the contribution if wages, admin fees, PBGC and actuary. *Check:* total staff + admin cost in USD and as % of the owner's contribution; flag if non-owner cost > ~30% of total contribution (viability test, [Est] rule of thumb).
5. **Test coverage and nondiscrimination.** §410(b) coverage, §401(a)(4) cross-testing, top-heavy (§416(g)(1)(A)): key employee >60% of account balances triggers a minimum 3% contribution in a DC plan (§416(c)(2)) or, in a DB plan, a minimum benefit of 2% of pay per year of service up to 20% (§416(c)(1)). Controlled-group aggregation (§§414(b),(c),(m)) can pull a sister entity into the testing. *Check:* a test run by the TPA with pass/fail and the correction cost.
6. **Quantify the net tax effect.** Current deduction × (federal + state rate) − after-tax cost of staff contributions and fees − QBI offset (employer contributions reduce QBI; run `qbi-199a-planning`). Remember it is deferral plus rate arbitrage, not permanent savings, unless retirement rates are lower. *Check:* the PV vs the "no plan" case at 7% [Est] with a 10-year deferral horizon, and the 12/31 vs return-due-date cash timing.
7. **Set deadlines.**
   - **401(k) deferrals:** election before the pay date; deposits within the DOL 7-business-day safe harbor (small plans) after each payroll; for owner-employees the deferrals must run through payroll by the last 2026 pay date.
   - **New plan adoption:** §401(b)(2) (added by SECURE Act 2019 §201) treats a plan adopted by the return due date (with extensions) as in effect for the year for employer contributions. **Cash balance/DB plans: assume adoption by 12/31/2026 unless the actuary confirms retroactive adoption works for that design** (conservative house rule; §401(b)(2) does not exclude DB plans). Safe-harbor 401(k) for a new plan: must be effective at least 3 months before year-end (Treas. Reg. §1.401(k)-3(e)(2)); a plan can instead adopt the 3% nonelective safe harbor up to 30 days before year-end, or after that with a 4% contribution (§401(k)(12)(F), added by SECURE Act 2019 §103).
   - **Funding:** CB minimum required contributions due 8.5 months after year-end; deductible for the year if paid by the return due date including extensions.
   - **Form 5500:** due the last day of the 7th month after plan year-end; penalties USD 250 per day, up to USD 150,000 per return (IRC §6652(e)); DFVCP relief [unverified at primary source: DOL site not reachable].
   *Check:* each deadline has a date, an owner, and evidence to retain (adoption agreement, board/owner resolution, wire confirmation).
8. **Employer credits:** startup credit under IRC §45E: 50% of eligible administrative costs, or 100% for an employer with ≤50 employees (§45E(e)(4)), capped each year at the greater of USD 500 or the lesser of USD 250 per non-highly-compensated employee or USD 5,000, for 3 years (§45E(b)(1)); plus an employer-contribution credit of up to USD 1,000 per employee, phased out for employers with 51-100 employees and stepped down over 5 years (§45E(f)); and a USD 500 auto-enrollment credit for 3 years (§45T(a)-(b)). *Check:* credit claimed on Form 8881.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Owner-only, S-corp, W-2 USD 300,000 age 52 | Solo 401(k): max USD 24,500 deferral + employer up to USD 47,500 (= 72,000 − 24,500; 25% × 300,000 = 75,000 does not bind) + USD 8,000 catch-up (Roth required since 2025 FICA wages > USD 150,000). Total pre-tax capacity USD 72,000. |
| Age 60-63 | Super catch-up USD 11,250 instead of USD 8,000. |
| High stable profit, age ≥50, ≤~30% staff cost | Cash balance plan viable; ask the actuary for a 3-year funding illustration. |
| Profit volatile or < 3 years of history | Do not adopt a CB plan: mandatory funding. |
| Non-owner staff cost > ~30% of total contribution | Redesign (age-weighting, lower benefit) or choose a solo/safe harbor plan. |
| Compensation basis | S-corp owner contributions are based on W-2 wages: interacts with reasonable comp (`s-corp-owner-compensation`). |
| Late deferral deposits | Deposit within the DOL safe harbor (29 CFR §2510.3-102(a)(2), (b)(1)); correct late deposits with lost earnings (Form 5330 if applicable). |
| Roth catch-up wage test | Use prior-year FICA wages (Box 3/5) > USD 150,000. |

## Formulas

- **Owner deferral capacity** = min(USD 24,500 + catch-up eligible; compensation).
- **Employer DC capacity** = min(25% × W-2 compensation (limited to USD 360,000); USD 72,000 − deferral).
- **Total DC (ex catch-up)** ≤ USD 72,000.
- **Net current tax reduction** = Σ deductible owner contributions × rate − (staff cost + fees) × (1 − rate) − QBI offset.
- **QBI offset** = employer contribution × 20% × owner rate (if the QBI deduction is not wage-limited).
- **Non-owner cost ratio** = staff contributions ÷ total contributions.

**Worked example** (USD, 2026; S-corp owner age 52, W-2 USD 300,000; combined 37% + 5% state = 42% [Est]; 3 employees, pay USD 180,000) [Calc]:

| Item | Calculation | Result |
|---|---|---|
| 401(k) capacity ex catch-up | 24,500 deferral + (72,000 − 24,500) employer | USD 72,000 pre-tax capacity |
| Catch-up | USD 8,000, Roth (2025 FICA wages > 150,000) | after-tax; no deduction |
| Add CB plan: owner contribution (actuary [Est]) | | USD 150,000 |
| Current tax reduction on owner CB contribution | 150,000 × 42% | USD 63,000 |
| Staff CB credits 7.5% × 180,000 | | USD 13,500 |
| Admin: actuary/TPA | | USD 8,000 |
| After-tax cost of staff + admin | (13,500 + 8,000) × (1 − 42%) | USD 12,470 |
| QBI offset if not wage-limited | 150,000 × 20% × 37% | USD 11,100 |
| **Net current tax benefit** | 63,000 − 12,470 − 11,100 | **USD 39,430** (the USD 150,000 remains the owner's money; benefit is deferral and rate arbitrage) |
| Non-owner cost ratio | 13,500 ÷ (150,000 + 13,500) | 8.3%: viable |

## Deliverable

1. **Verdict first:** `Adopt a cash balance plan by 12/31/2026 on top of the safe-harbor 401(k): owner contribution USD 150,000 [Est, pending actuarial illustration]; net current tax benefit USD 39,430 after staff and admin cost; staff cost ratio 8.3%. Binding deadline: signed adoption 12/31/2026 (24 days).` (format; fill from data)
2. **Limits table** (2026) with owner-level capacity and Roth catch-up flag.
3. **Plan comparison:** plan | owner deduction | staff cost | admin | net benefit | flexibility | deadline.
4. **Testing summary** from the TPA.
5. **Implementation tracker:** adoption, payroll setup, safe-harbor notice, funding, Form 5500 dates; status `proposed`.
6. **Not checked:** controlled-group aggregation if not provided; state-level plan rules.

## Red flags

- Top-heavy test failing with no minimum contribution funded.
- Employee deferrals deposited late (fiduciary breach; Form 5330 excise tax under §4975; 29 CFR §2510.3-102).
- Roth catch-up not implemented for 2026 for participants above the wage threshold.
- CB plan adopted for a business with volatile profits.
- Owner W-2 too low to support contributions; or contributions based on distributions.
- Missing Form 5500.
- Plan document not amended for SECURE 2.0 provisions.

## Common mistakes

- Quoting 2025 limits (USD 23,500; USD 70,000) in a 2026 plan.
- Assuming a cash balance plan can always be adopted after year-end.
- Ignoring the 404(a)(7) combined limit.
- Counting the owner's deduction without staff cost, fees and QBI loss.
- Treating the Roth catch-up as optional above the threshold.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Q3 | Census and plan design with TPA | CFO; TPA |
| By 12/31 | Adoption; payroll deferral changes | Owner signs; CFO coordinates |
| Each payroll | Deferral deposit within the safe harbor | Payroll |
| By return due date | Employer contribution funding | CFO; CPA |
| Annually | Testing, Form 5500, notices | TPA; CFO |

## Sources

- IRC §§401(b)(2), 401(k)(12), 402(g), 414(v), 415, 404(a)(7), 410(b), 416, 4972, 6652(e), 45E, 45T; Treas. Reg. §§1.401(a)(4)-8, 1.401(k)-3; SECURE Act 2019 §§103, 201; SECURE 2.0 §§109, 317, 603; T.D. 10033.
- Verified 2026-12-08 at primary sources: Notice 2025-67 (USD 24,500; USD 8,000; USD 11,250; USD 72,000; USD 360,000; USD 290,000; SIMPLE USD 17,000; IRA USD 7,500; Roth catch-up wage threshold USD 150,000); T.D. 10033 (Roth catch-up regulations); IRC §§45E, 401(b)(2), 401(k)(12), 416, 6652(e).
- Not verified: CB adoption deadline practice with the actuary; the about-6% profit-sharing practice under §404(a)(7) (practitioner heuristic). Verify current.
- `references/rates-2026.md`; research corpus `research/02-tax.md` §2.17.
- For tax years beginning in 2027, use references/rates-2027.md.
