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
  depends_on: [client-context-setup, s-corp-owner-compensation, qbi-199a-planning, payroll-tax-compliance]
  feeds: [tax-planning-meeting, year-end-tax-close, tax-compliance-calendar]
---

# Retirement Plan Tax Design

Produces a plan recommendation with the owner's maximum deductible contribution, the total cost to staff and administration, the net current tax reduction in USD, the adoption and funding deadlines, and the compliance calendar. Audience: owner, CPA, third-party administrator (TPA) and enrolled actuary. The governing principle: **the plan is a contract with the staff; model the whole cost, not only the owner's deduction.**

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

1. **Fix the 2026 limits** from `references/rates-2026.md`: §402(g) USD 24,500; catch-up USD 8,000 (age 50+); USD 11,250 at ages 60-63 (instead of 8,000); §415(c) USD 72,000 (excluding catch-up); §401(a)(17) compensation USD 360,000 and §415(b) USD 290,000 [verify Notice 2025-67]. **Roth catch-up:** if prior-year FICA wages exceed USD 150,000 (2025 wages for 2026) the participant's catch-up must be Roth (SECURE 2.0 §603; final regulations; confirm the plan document is amended and the payroll system can code it). *Check:* an owner-by-owner limit table; Roth catch-up flag from 2025 W-2 Box 3/5.
2. **Pick the plan architecture** by situation:
   - **Owner-only business:** solo 401(k): deferral + employer contribution up to 25% of W-2 compensation (20% of net SE earnings after half SE tax for sole proprietors); Roth option. SECURE 2.0 §317 lets a sole proprietor or single-member LLC with no employees make first-year employee deferrals up to the return due date (not S-corp owner-employees: deferrals must run through payroll by 12/31).
   - **With employees:** safe-harbor 401(k) (3% nonelective, or 4% match basic/enhanced match) avoids ADP/ACP testing; add profit sharing with new-comparability allocation (cross-tested) to push more to owners; passes §401(a)(4) with the gateway (minimum allocation ⅓ of the highest rate or 5%).
   - **Cash balance plan** (defined benefit hybrid): owner age ≥45-50, high stable income, ≥3-5 year horizon; adds roughly USD 100,000-300,000+ of owner deduction on top of the 401(k) [Est: practitioner range; actuarial illustration required]; requires an enrolled actuary (USD 3,000-10,000 per year [Est]), mandatory annual funding, PBGC premiums, Form 5500 with Schedule SB.
   - **SIMPLE IRA / SEP:** limit USD 17,000 [verify] or 25% up to USD 72,000: lower admin, less capacity; SEP contributions must be uniform for all eligible employees.
   *Check:* a decision memo naming why each alternative was rejected.
3. **Compute the owner's maximum** in each design, subject to §415(c) and the §404(a)(7) combined deduction limit when a DB/CB plan and a DC plan coexist (employer deduction generally capped at the greater of 25% of compensation or the amount to meet minimum funding; in practice profit sharing is held to about 6% of pay when a CB plan exists [verify with the actuary]). Employee deferrals are outside the 404(a)(7) cap. *Check:* the sum of owner deferral + employer DC + CB contribution ≤ the deductible limit and ≤ each §415 limit.
4. **Price the staff cost.** Safe-harbor nonelective 3% of eligible pay; profit-sharing gateway 5% (or ⅓ of the highest rate) to non-highly-compensated employees; CB credit (often 5-7.5% of pay [Est]); employer match. Include employer payroll tax on the contribution if wages, admin fees, PBGC and actuary. *Check:* total staff + admin cost in USD and as % of the owner's contribution; flag if non-owner cost > ~30% of total contribution (viability test, [Est] rule of thumb).
5. **Test coverage and nondiscrimination.** §410(b) coverage, §401(a)(4) cross-testing, top-heavy (§416): key employee >60% of account balances triggers minimum 3% contribution (or 5% in DB). Controlled-group aggregation (§§414(b),(c),(m)) can pull a sister entity into the testing. *Check:* a test run by the TPA with pass/fail and the correction cost.
6. **Quantify the net tax effect.** Current deduction × (federal + state rate) − after-tax cost of staff contributions and fees − QBI offset (employer contributions reduce QBI; run `qbi-199a-planning`). Remember it is deferral plus rate arbitrage, not permanent savings, unless retirement rates are lower. *Check:* the PV vs the "no plan" case at 7% [Est] with a 10-year deferral horizon, and the 12/31 vs return-due-date cash timing.
7. **Set deadlines.**
   - **401(k) deferrals:** election before the pay date; deposits within the DOL 7-business-day safe harbor (small plans) after each payroll; for owner-employees the deferrals must run through payroll by the last 2026 pay date.
   - **New plan adoption:** SECURE Act 2019 allows a new plan adopted by the return due date (with extensions) to be treated as in effect for the year for employer contributions. **Cash balance/DB plans: assume adoption by 12/31/2026 unless the actuary confirms retroactive adoption is acceptable for that design** [verify]. Safe-harbor 401(k) for a new plan: must be in place at least 3 months before year-end, or use the nonelective with later adoption relief (SECURE 2.0) [verify with ERISA counsel].
   - **Funding:** CB minimum required contributions due 8.5 months after year-end; deductible for the year if paid by the return due date including extensions.
   - **Form 5500:** due the last day of the 7th month after plan year-end; penalties USD 250 per day, up to USD 150,000 per return [K]; DFVCP relief.
   *Check:* each deadline has a date, an owner, and evidence to retain (adoption agreement, board/owner resolution, wire confirmation).
8. **Employer credits:** SECURE 2.0 startup credit: 100% of eligible administrative costs up to USD 5,000 a year for 3 years (≤50 employees), plus up to USD 1,000 per non-highly-compensated employee employer-contribution credit (phased) and a USD 500 auto-enrollment credit for 3 years [K; verify current under IRC §45E and §45T]. *Check:* credit claimed on Form 8881 [K].

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Owner-only, S-corp, W-2 USD 300,000 age 52 | Solo 401(k): max USD 24,500 deferral + employer up to USD 47,500 (= 72,000 − 24,500; 25% × 300,000 = 75,000 does not bind) + USD 8,000 catch-up (Roth required since 2025 FICA wages > USD 150,000). Total pre-tax capacity USD 72,000. |
| Age 60-63 | Super catch-up USD 11,250 instead of USD 8,000. |
| High stable profit, age ≥50, ≤~30% staff cost | Cash balance plan viable; ask the actuary for a 3-year funding illustration. |
| Profit volatile or < 3 years of history | Do not adopt a CB plan: mandatory funding. |
| Non-owner staff cost > ~30% of total contribution | Redesign (age-weighting, lower benefit) or choose a solo/safe harbor plan. |
| Compensation basis | S-corp owner contributions are based on W-2 wages: interacts with reasonable comp (`s-corp-owner-compensation`). |
| Late deferral deposits | Deposit within the DOL safe harbor; correct late deposits with lost earnings (Form 5330 if applicable). |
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
- Employee deferrals deposited late (fiduciary breach; Form 5330 excise tax).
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

- IRC §§401(k), 402(g), 415, 404(a)(7), 410(b), 416, 4972; SECURE Act 2019 §201; SECURE 2.0 §§109, 317, 603.
- Verified 2026-12-07: IRS IR-2025-111 and Notice 2025-67 (USD 24,500; USD 8,000; USD 11,250; USD 72,000; Roth catch-up wage threshold USD 150,000) via IRS https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500 , KPMG, EY, Mercer, Foley, Journal of Accountancy.
- Not verified: USD 360,000 / USD 290,000 / SIMPLE USD 17,000; CB adoption deadline rules; credits; 404(a)(7) practice. Verify current.
- `references/rates-2026.md`; research corpus `research/02-tax.md` §2.17.
