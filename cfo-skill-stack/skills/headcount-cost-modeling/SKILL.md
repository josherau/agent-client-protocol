---
name: headcount-cost-modeling
description: >-
  Builds the fully loaded cost of an employee from base pay up (employer FICA to the Social Security wage base,
  FUTA/SUTA, benefits, workers' comp, equipment, recruiting), cost per productive hour, hire-or-contract and
  payback decisions, and a monthly headcount plan with cash impact and the January payroll-tax reset. Use when a
  user says "fully loaded cost", "what does a hire really cost", "burden rate", "headcount plan", "should we hire or
  use a contractor", "cost per FTE", "hiring plan budget", or "revenue per employee". Not for running payroll (small-business:plan-payroll,
  small-business:payroll-prep), payroll tax filings (payroll-tax-compliance), salary benchmarking (human-resources:comp-analysis), or commission design (sales-comp-margin-design).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, payroll-tax-compliance, annual-budget, fpa-analyst, human-resources:comp-analysis]
  feeds: [annual-budget, zero-based-budget-review, strategic-plan-3yr, scenario-stress-test, services-rate-card-realization, finance-org-design, board-pack-builder]
---

# Headcount Cost Modeling

Produces the loaded-cost table by role, the hire/contract decision memo with payback, and the monthly headcount plan with P&L and cash impact. Audience: CEO/CFO, hiring managers, the board (hiring plan against runway), and lenders (payroll is typically the largest fixed cost in the covenant forecast).

The governing principle: **budget on loaded cost, never on base salary, and build the roll-forward month by month because payroll taxes are front-loaded each January.** An employee's cost to the company is typically 1.2-1.5× base; at the Social Security wage base the multiplier falls for high earners and rises for low-wage roles with high fixed benefits.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to hiring decisions. Lenses firing by default: cash and capital, people, risk (reasonable worst case). No tax or pricing bullet: payroll tax mechanics are in the procedure; this skill models cost, not commercial terms.

- **A hire is fixed cost that is easier to add than remove.** Treat each non-revenue hire as a commitment with a severance and a recruiting tail; stage starts against the metric that justifies them (backlog, pipeline coverage, ticket volume) rather than against the budget calendar. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#growth-underwriting-and-speculative-working-capital-tolerance))
- **Cash timing differs from the P&L.** Payroll taxes are front-loaded each January, bonus and commission pay out after the accrual, and a start date a month late moves cash more than a salary change; show cash by month beside the loaded P&L cost, and the Q4 step-down for high earners. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast))
- **Payback is a test of the revenue assumption, not the salary.** The hire's value rests on ramp time and attainment; run the payback on a delayed-ramp, lower-attainment case beside the base case, and write the quota or output metric that kills the hire if missed by the review date. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **Hire, contract or outsource is also a control decision.** A contractor can flex with demand but carries classification exposure when the company controls the work, and an outsourced function moves the approver away from the error; compare on loaded cost per productive hour plus the oversight hours. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#offshore-accounting-talent))
- **Stress the plan with correlated risks.** A revenue miss, a delayed hire and a benefits renewal arrive together; test the headcount plan against liquidity and the covenant in the combined downside and name the hires that freeze first. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing); [FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))
- **Hiring managers own the capacity case.** The sponsor of each non-revenue role writes the capacity case and owns the productivity metric at six months; without that owner the role drifts into permanent overhead. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#strategy-fit-and-the-team-stage-gap))

## When to use / when not

| Use | Route instead |
|---|---|
| "What does this hire cost?" / role-by-role loaded cost | Running the payroll, pay-run planning → `small-business:plan-payroll`, `small-business:payroll-prep` |
| Hire vs contractor vs outsource | Worker classification, withholding, 941/940 reconciliation → `payroll-tax-compliance` |
| Headcount budget and hiring plan with cash impact | Market pay ranges and bands → `human-resources:comp-analysis`, `human-resources:org-planning` |
| Payback test for a revenue or efficiency hire | Commission and quota design → `sales-comp-margin-design` |
| Cost per productive hour for pricing | Rate cards, utilization, realization → `services-rate-card-realization` |
| Equity grants as part of comp | `equity-incentive-design` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Roster: role, base pay, bonus/commission target, state, hire date, exempt status | Gusto/Rippling/QBO payroll | Yes | STOP. |
| Benefits: employer medical premium by tier, 401(k) match formula, HSA contribution, life/disability | Benefits broker, plan documents | Yes | Use the stated default with `[Est]` and show the sensitivity. |
| State unemployment (SUTA) rate and wage base by state for the client | State DOL rate notice | Yes | STOP for that state; do not apply a national average. |
| Workers' comp class codes and rates per USD 100 of payroll | Policy declarations / carrier | Yes | Use a default of 0.3-1.0% for clerical `[Est]`; flag. |
| Equipment, software, seat cost per hire; recruiting channel and fee | IT, HR | Yes | Use defaults and flag. |
| Productive hours: PTO, holidays, sick, training | HR policy | Yes for cost per hour | Use 1,700-1,850 hours `[Est]`. |
| Incremental contribution of the role: revenue, CM %, capacity value, ramp months | CEO, sales leader, `fpa-analyst` | Yes for payback | STOP the payback; deliver cost only. |
| Prior-year payroll register by month | Payroll | Preferred | Skip the variance step. |

## Procedure

**Model routing:** Steps 1-3 and 7 (payroll register pulls, the tax and benefit math, roll-forward) are mechanical: script or Haiku subagent into a workbook. Steps 4-6 and 8-9 (hire/contract judgment, payback, scenarios, recommendations) need the top model.

1. **Confirm the rates for the year.** Social Security wage base, FUTA credit-reduction states, SUTA, benefits trend. Source from `references/rates-2026.md` and re-verify law-dependent values before use. *Check:* the rates table carries a date and source for every row; any row older than the current tax year is flagged.
2. **Build the loaded cost per role** (Formulas): base; bonus/commission at target; employer Social Security 6.2% up to the wage base; employer Medicare 1.45% (uncapped; the 0.9% Additional Medicare Tax is employee-only); FUTA; SUTA at the state rate and base; employer medical, 401(k) match, HSA, life/disability; workers' comp = rate per USD 100 × payroll ÷ 100; PTO is inside base (accrual liability noted); equipment/software/seat; recruiting (agency 15-25% of base `[Est]`; internal channel cost); training; management time (optional "burdened" tier). *Check:* each component shows [Data], [Calc] or [Est]; loaded ÷ base multiplier computed.
3. **Show the multiplier two ways:** taxes-only (base + employer payroll taxes) and fully loaded. Compare with the BLS Employer Costs for Employee Compensation (June 2026: wages 70.0% of private-industry employer cost, implying 1.43× on wages including benefits and legally required costs) [unverified at primary source: bls.gov unreachable]. A large gap vs BLS needs an explanation (health tier, high comp, thin benefits). *Check:* reconciliation line to BLS, with the release date.
4. **Cost per productive hour** = loaded annual cost ÷ productive hours (2,080 − PTO − holidays − non-productive time; typically 1,700-1,850). Use for pricing and make-vs-buy. *Check:* hours bridge shown.
5. **Hire vs contractor vs outsource.** Compare total cost per productive hour needed, including payroll taxes, benefits, utilization (idle time), management, and misclassification risk. Classification: IRS common-law control test (behavioral, financial, relationship); state ABC tests (e.g., California); DOL FLSA economic-reality test (the 2024 rule's enforcement status has been under review: verify current before relying) [unverified at primary source: dol.gov blocked (HTTP 403)]; Section 530 relief and IRC §3509 reduced rates are fallback defenses, not planning positions. A contractor working 30+ hours/week for 6+ months under company control is a classification red flag. Route classification to `payroll-tax-compliance`. *Check:* classification factors documented per contractor above USD 10K/yr.
6. **Hire decision rule.** Payback = loaded cost ÷ incremental annual contribution (revenue × contribution margin − incremental variable cost). Require ≤12 months after ramp for revenue roles; ≥3× return of capacity value for non-revenue roles, with the capacity claim written down. Include ramp months (sales 3-9). Also compute **cumulative cash breakeven**, which includes the ramp cost; it is later than simple payback. *Check:* contribution inputs are signed by the sponsoring leader.
7. **Build the monthly headcount plan:** roles × start dates × loaded cost; attrition and backfill lag (vacancy factor 3-5% `[Est]`, with lost output noted); merit cycle; benefit renewal (+8-10% medical trend `[Est]`); overtime; bonus accrual timing; commissions accrued per ASC 340-40 where capitalized [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403] (coordinate with accounting). Include the **January reset:** employer Social Security restarts each year; employees above the wage base cost less late in the year and more in Q1. FUTA (first USD 7,000) and SUTA (state base) front-load in Q1-Q2. *Check:* month-by-month plan ties to the payroll register for actual months within 1%.
8. **Variance analysis** vs register: rate (pay change), volume (FTE), mix (role/level), overtime, benefits, taxes. *Check:* variance components sum to total variance.
9. **Scenarios:** base; hiring freeze; delayed starts by 1-3 months; benefit renewal +10%; merit 0/3/5%. Link outputs to `scenario-stress-test` and `cash-flow-model-builder`. Present as `proposed`; no offer, pay change, or contractor engagement is made without approval. Run `deliverable-tieout-review` before the plan goes to the board or lender.

### Tax-advantaged benefits menu (2026)

Added 2026-12-08 from the tax strategy atlas (entries 25-26, Ops 2.1 and 2.2; quotes verified in `resources/tax-strategy-atlas/_work/claims-1.jsonl`). Use it in step 2 when choosing what goes into the loaded cost: a pre-tax benefit costs the company the same cash as wages but buys more after-tax value for the employee, and pre-tax payroll deductions under §125 also cut employer FICA.

| Benefit | IRC | 2026 limit (cite) | Who can use it | Tier |
|---|---|---|---|---|
| Employer health coverage and reimbursements | §106, §105 | No cap | Employees | CORE |
| Cafeteria plan (pre-tax premiums, FSA) | §125 | Health FSA USD 3,400, carryover USD 680 (Rev. Proc. 2025-32 §4) | Employees; not >2% S shareholders or partners | CORE |
| HSA with an HDHP | §223 | USD 4,400 self-only / USD 8,750 family; HDHP minimum deductible USD 1,700 / USD 3,400 (Rev. Proc. 2025-19) | Employees in an HDHP | CORE |
| ICHRA (individual-market premiums by class) | Reg. §54.9802-4 | No dollar cap; same terms within a class, notice required | Employers of any size | PLANNING (class design) |
| QSEHRA | See atlas 2.1 | 2026 cap USD 6,450 self-only / USD 13,100 family per year (Rev. Proc. 2025-32 §4.63: "cannot exceed $6,450 ($13,100 for family coverage)") | Small employers with no group plan | CORE |
| >2% S shareholder health insurance | §162(l); Notice 2008-1 | Premium in W-2 Box 1, not FICA wages; deducted on the 1040 | >2% S owners, self-employed | CORE; AVOID if reimbursed outside the Notice 2008-1 mechanics |
| Dependent care assistance | §129 | USD 7,500 (USD 3,750 MFS) (§129, as raised by OBBBA) | Employees; owner share limits apply | CORE |
| Educational assistance incl. student loans | §127 | USD 5,250; indexed only after 2026 (§127) | Employees; owner share limits apply | CORE |
| Transit and parking | §132(f) | USD 340/month each (Rev. Proc. 2025-32 §4.16) | Employees; employer deduction disallowed (§274(a)(4)) [unverified at primary source] | CORE |

- **Worked examples [Calc].** Non-owner employee at 22% receives USD 5,250 of §127 tuition: employee saves 5,250 × (22% + 7.65%) = USD 1,556.63; employer saves 5,250 × 7.65% = USD 401.63. Owner-employee at 35% funds a family HSA to USD 8,750: USD 3,062.50 of income tax saved; payroll-tax saving applies only to non-owners, because >2% shareholders cannot use §125.
- **Traps.** >2% S shareholders and partners cannot use §125; §127 and §129 benefits to owners are limited by concentration tests [unverified at primary source: §127(b)(3), §129(d)(4) not quoted]; every plan needs a written document and nondiscrimination testing.
- Spotted by `tax-strategy-lens` (trigger "health plan design", "fringe and education benefits"); owner-specific items execute in `s-corp-owner-compensation`, payroll reporting in `payroll-tax-compliance`, retirement plans in `retirement-plan-tax-design`.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Loaded multiplier < 1.15× for a non-executive role | Re-check inputs; likely missing benefits or taxes |
| Loaded multiplier 1.20-1.45× | Normal range `[Est]`; compare with BLS (June 2026: about 1.43× on wages) |
| Loaded multiplier > 1.5× | High-cost benefits or low base; review plan design |
| Revenue hire payback > 12 months after ramp | Do not approve without a strategic rationale in writing |
| Cumulative breakeven > 18 months | Test whether runway and covenants support it |
| Non-revenue hire with no written capacity case | Reject or defer |
| Contractor > 30 hours/week, > 6 months, company-controlled | Reclassify analysis; route to `payroll-tax-compliance` |
| Employee earns above the Social Security wage base | Employer SS cost stops after the cap month; model the Q4 drop |
| Company in a FUTA credit-reduction state | Add the reduction to FUTA (2026: California 1.5%; see rates) |
| Opex per FTE or revenue per FTE out of industry range | Investigate mix; use client history (benchmarks are `[Est]`) |
| Hiring plan makes minimum liquidity or covenant fail in downside | Phase starts; link `covenant-compliance-tracker` |

## Formulas

- **Employer Social Security** = 6.2% × min(wages, wage base). 2026 wage base USD 184,500; maximum employer tax USD 11,439.
- **Employer Medicare** = 1.45% × all wages.
- **FUTA** = 0.6% × USD 7,000 = USD 42 per employee (6.0% less the 5.4% credit), plus any credit-reduction % × USD 7,000 in affected states.
- **SUTA** = state rate × state wage base (state-specific).
- **Workers' comp** = payroll ÷ 100 × class rate.
- **Loaded cost** = base + bonus + employer taxes + benefits + workers' comp + equipment/software + recruiting (year 1) + training.
- **Multiplier** = loaded cost ÷ base.
- **Cost per productive hour** = loaded annual cost ÷ productive hours.
- **Payback (months)** = loaded annual cost ÷ (annual incremental contribution ÷ 12), after ramp.
- **Cumulative cash breakeven (months)** = ramp months + (ramp-period cost ÷ monthly net contribution after ramp).

**Worked example** (USD, FY26; TX employee, base 100,000) [Calc]:

| Component | Basis | USD |
|---|---|---|
| Base pay | [Data] | 100,000 |
| Employer Social Security | 6.2% × 100,000 | 6,200 |
| Employer Medicare | 1.45% × 100,000 | 1,450 |
| FUTA | 0.6% × 7,000 | 42 |
| SUTA | 3.0% × 9,000 [Est: state-specific] | 270 |
| Health, employer share | [Est] | 9,600 |
| 401(k) match | 3% × 100,000 | 3,000 |
| Workers' comp | 0.8% × 100,000 [Est] | 800 |
| Equipment / software / seat | [Est] | 3,000 |
| **Fully loaded** | | **124,362 = 1.244×** |
| Taxes-only multiplier | (100,000 + 6,200 + 1,450 + 42 + 270) ÷ 100,000 | 1.080× |
| Year 1 with 20% agency fee | + 20,000 | **144,362 = 1.444×** |
| Cost per productive hour | 124,362 ÷ 1,780 hours (2,080 − 120 PTO − 80 holidays − 100 other [Est]) | **USD 69.87** |

High earner (base 250,000, same assumptions, 3% match): employer SS capped at 184,500 × 6.2% = **11,439** (not 15,500); Medicare 3,625; loaded **287,476 = 1.150×**. At 250,000 ÷ 12 = 20,833/month the SS wage base is reached in **September** (184,500 ÷ 20,833 = 8.86 months): employer SS cost is zero Oct-Dec.

Payback example: sales hire, loaded USD 160,000/yr (13,333/mo), 6-month ramp, mature contribution = USD 600,000 revenue × 40% CM = USD 240,000/yr (20,000/mo). Simple payback = 160,000 ÷ 240,000 × 12 = **8.0 months after ramp** (passes the ≤12 rule). Cumulative cash: ramp cost 6 × 13,333 = 80,000; net after ramp 20,000 − 13,333 = 6,667/mo; recover in 12.0 months; **cumulative breakeven = month 18**. Approve only if runway covers 18 months.

## Deliverable

1. **Verdict line first:**
   > `Loaded cost USD 124,362 for a USD 100,000 base (1.244×; taxes-only 1.080×), TX, FY26. USD 69.87 per productive hour. Year 1 with a 20% agency fee: USD 144,362.`
2. **Loaded-cost table by role:** base | each component with tag | loaded | multiplier | cost per hour.
3. **Reconciliation to BLS ECEC** and to the payroll register.
4. **Hire/contract memo:** options, total cost per productive hour needed, classification factors, risk, recommendation.
5. **Payback table:** simple payback, cumulative breakeven, assumptions signed by the sponsor.
6. **Monthly headcount plan:** FTE, P&L cost, cash cost, January reset effect, scenarios.
7. **Not checked:** e.g., "SUTA rate assumed pending state notice", "Benefit renewal quote not received".
Files: `Headcount-Model.xlsx` (formulas live, one input per driver). Labeled `proposed`. House style applies.

## Red flags

- Budgeting at base salary.
- Ignoring the January Social Security reset: Q1 payroll tax cash is higher than Q4 for earners near or above the base.
- Commission accrual mismatch; unrecorded PTO liability growth.
- Contractors with ongoing 30+ hours/week; contractors paid through card to avoid 1099 follow-up.
- SUTA applied at a national average rather than the state notice rate.
- Plan that ignores vacancy and ramp: cost without contribution.
- A credit-reduction state employee base without the FUTA add-on (California in 2026).

## Common mistakes

- Using the research rule of thumb (1.25-1.4×) instead of building from actuals.
- Treating the BLS ratio as a client target. It is an all-industry benchmark.
- Putting payroll taxes in the same month as the wages without the Q1 front-load.
- Comparing contractor hourly rate to employee base hourly rate, not loaded cost per productive hour.
- Evaluating hires on simple payback and missing the ramp-inclusive cumulative breakeven.
- Applying the Additional Medicare Tax (0.9%) to the employer cost; it is employee-only.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| January | Update wage base, FUTA reductions, SUTA notices, benefit renewals | Payroll lead; CFO reviews |
| Monthly | Roll-forward vs register; variance | Controller |
| Per hire request | Loaded cost and payback | FP&A; CFO approves |
| Quarterly | Plan refresh; scenario | CFO |
| Annual | Budget build and `references/rates-2026.md` swap | CFO |

## Sources

- SSA, Contribution and Benefit Base (2026: USD 184,500): Federal Register Doc. 2025-19763 (3 Nov 2025), https://www.govinfo.gov/content/pkg/FR-2025-11-03/pdf/2025-19763.pdf — verified 2026-12-08 at the primary notice.
- Federal Register, 2026 OASDI notice: https://www.govinfo.gov/content/pkg/FR-2025-11-03/pdf/2025-19763.pdf
- FUTA credit reduction 2026 (California only, 1.5%): IRS Schedule A (Form 940) for 2026 and Instructions for Form 940 (2026), https://www.irs.gov/pub/irs-pdf/f940sa.pdf and https://www.irs.gov/pub/irs-pdf/i940.pdf — verified 2026-12-08.
- BLS, Employer Costs for Employee Compensation, June 2026 (released 9 Sept 2026): https://www.bls.gov/news.release/ecec.nr0.htm. The September 2026 edition is scheduled for 16 Dec 2026 and BLS is removing workers' compensation from ECEC starting with December 2026 data.
- IRS, Independent Contractor (Self-Employed) or Employee: https://www.irs.gov; IRC §3509; Revenue Act of 1978 §530. DOL FLSA independent contractor guidance: https://www.dol.gov/agencies/whd (verify current status).
- Research corpus: `research/05-pricing-profit-wc.md` §2.19.
