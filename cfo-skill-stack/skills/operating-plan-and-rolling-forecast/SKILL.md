---
name: operating-plan-and-rolling-forecast
description: >-
  Builds the annual operating plan, the monthly rolling 12-18 month reforecast and the weekly 13-week direct cash
  forecast as one linked system: driver tree (volume x price x mix, headcount x loaded cost), plan vs actual vs forecast
  variance bridge (volume, price, mix, FX, timing), reforecast cadence and lock rules, 13-week receipts and
  disbursements build, cash floor with trigger actions, forecast accuracy (MAPE and bias) tracked over time, and the
  handoffs to covenants, the board pack and hiring gates. Use for "build the plan", "rolling forecast", "reforecast",
  "13-week cash forecast", "why did we miss plan", "cash floor", "forecast accuracy", "can we release this hire". Not for
  the 3-year strategy (strategic-plan-3yr), downside scenarios (scenario-stress-test), covenant math
  (covenant-compliance-tracker) or collections work (ar-credit-collections).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, kpi-architecture, headcount-cost-modeling, working-capital-diagnostic, scenario-stress-test]
  feeds: [board-pack-builder, covenant-compliance-tracker, lender-reporting-package, operating-rhythm, strategic-plan-3yr, turnaround-cfo-playbook, fractional-engagement-os]
---

# Operating Plan and Rolling Forecast

Produces three linked artifacts: (1) the annual operating plan, a performance contract built from a driver tree; (2) a monthly rolling reforecast, 12-18 months, that updates the view without rewriting the contract; (3) a weekly 13-week direct cash forecast with a cash floor and pre-agreed trigger actions. It also produces the plan-actual-forecast variance bridge, the forecast accuracy record, and the rules by which the plan gates hiring, covenants and board reporting. Audience: owner/CEO, board, lender, the budget owners. The three horizons share one set of drivers so a change in one shows up in the other two.

The skill is procedural. Few legal facts appear; those that do (employer payroll tax, owner estimated-tax dates) are cited. Model structure belongs here; 3-year strategy, stress scenarios, covenant formulas and collections execution are routed to their own skills.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to planning and forecasting. Lenses firing by default: cash and capital, people and incentives, stakeholders. Tax and pricing fire only where noted (owner tax distributions in the 13-week; rate-card drivers in the plan).

- **A forecast needs a decision attached.** Every forecast serves one of four purposes: performance management, cash and covenant visibility, external communication, decision support. Cash and covenant visibility is non-negotiable and runs weekly; any other reforecast that changes no decision is not run. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#forecast-purpose-test-default-to-no-re-forecast))
- **Cash before profit: the 13-week is the control, the plan is the contract.** Small timing moves in receipts swamp profit in a given month; forecast usable cash by week, and show the floor week, not the average. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker))
- **Split timing from performance in every bridge.** A USD 180,000 receipt that slips 5 weeks is a timing item that reverses; lower billable hours is performance and persists. A variance with no timing/performance tag does not go to the board. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf))
- **One owner per driver, and no sandbagged plan.** Each driver has a named budget owner whose bonus does not reward beating a padded target; contingency is one visible line, not buried in every owner's number. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#budget-in-six-steps-one-budget-visible-contingency))
- **The forecast is a range with a floor you believe.** Show the base case and the reasonable worst case; the co-signer test applies to any forecast shown to a lender or investor. Reliability is earned: if 1-4 week receipts miss by more than 10% in most weeks, suspend the long forecast and fix the balance sheet. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#forecast-co-signer-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#forecast-reliability-gate))
- **Tax lens (13-week only): owner tax distributions and payroll taxes are fixed dates.** Put the owner's fourth-quarter estimated-tax distribution (January 15) and employer payroll tax in the week they leave the bank, not in the month they accrue. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast))

## When to use / when not

| Use | Route instead |
|---|---|
| Building or refreshing the annual operating plan (Oct-Dec) | Three-year targets, pillars and initiatives → `strategic-plan-3yr` |
| Monthly reforecast after the close; "are we still on plan" | Account-level variance investigation → `advisory:flux`; KPI definitions → `kpi-architecture` |
| Weekly 13-week cash view, floor and trigger actions | Spreadsheet build mechanics → `cash-flow-model-builder`; DSO/DPO/DIO levers → `working-capital-diagnostic` |
| Hiring request: does the forecast support it | Fully loaded cost per role and benefits → `headcount-cost-modeling` |
| Plan feeding covenant tests and lender reports | Covenant definitions and cushion → `covenant-compliance-tracker`; package → `lender-reporting-package` |
| Downside, severe and reverse-stress cases | `scenario-stress-test` (built on this base forecast) |
| Cash under 8 weeks of runway or a forecast covenant breach | `turnaround-cfo-playbook` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Closed trial balance, 12+ months, and balance sheet | `close:close`, ERP | Yes | STOP; reforecast on an unclosed month is invalid. Route `close:close`. |
| Driver data: billable hours, rates, volumes, price list, mix, headcount roster with start/end dates | Time system, CRM, HRIS | Yes | Ask; build the driver tree with the fields available and mark gaps `[Est]`. |
| AR aging by invoice (customer, amount, due date) and AP aging by vendor | ERP | Yes (13-week) | STOP the 13-week; weeks 1-4 come from open AR/AP, not from a forecast. |
| Collection curve by customer segment (share of invoice cash received at +0, +30, +45, +60 days) | 12 months of cash application | Yes | Use the trailing DSO and a 3-point curve `[Est]`. |
| Payroll calendar, benefits, bonus, owner distributions, tax payment dates | Payroll provider, `CLIENT.md` | Yes | Ask. |
| Debt schedule, covenants, test dates | Credit agreement | If debt | Mark covenant outputs "Not produced". |
| Cash floor policy | Treasury policy, `CLIENT.md` | Yes | Compute default in step 9 and label `[Est]`. |
| Prior forecast versions (to measure accuracy) | Forecast archive | For accuracy | Start the archive this week; accuracy begins after 6 weeks. |

## Procedure

**Model routing:** Pulling actuals, rolling the 13-week, bridge arithmetic and accuracy statistics are mechanical (script or Haiku into the workbook). Driver assumptions, collection-curve changes, lever choice and the commentary are judgment (top model).

1. **Frame the decision.** For each forecast, write the purpose (performance, cash/covenant, external, decision) and the decider. Drop any forecast with no purpose. *Check:* each deliverable has a named reader and the decision it informs.
2. **Build the driver tree.** Revenue = volume x price x mix by segment (services example: billable staff x billable hours x realized rate by tier). Cost = headcount x fully loaded cost + non-people cost by behaviour (fixed, step, variable). Loaded cost = salary x (1 + employer payroll tax + benefits and other); employer FICA is 7.65% (6.2% + 1.45%), plus benefits and other load [Est]. Each driver has one owner and a source system. *Check:* revenue and cost lines reconcile to last year's actuals within 1%.
3. **Build the annual plan** top-down then bottom-up: targets from the 3-year plan, bottom-up from drivers, close the gap with named initiatives and one visible contingency line (e.g. 1.5% of revenue [Est]). Include a full 3-statement and monthly cash. *Check:* plan EBITDA, cash and covenant headroom each month; initiatives each have an owner and a date.
4. **Lock the plan.** After board approval the plan is read-only and versioned ("Plan FY27 v1"). In-year changes go to the forecast, not the plan. Re-budget only on a trigger (acquisition, loss of a customer above 15% of revenue, covenant reset, YTD revenue off plan by more than 10% [Est]). *Check:* the file is locked; the change log records any re-budget with approver.
5. **Run the monthly rolling reforecast** on BD10 after the BD8 close: actuals for closed months plus forecast to a 12-18 month horizon (always at least 12 months forward). Update drivers with signals (backlog, pipeline, utilization, headcount), not just last month's variance. *Check:* the forecast ties to the closed balance sheet; the forecast version number and date are stamped.
6. **Build the variance bridge** plan -> actual (closed months) and plan -> forecast (full year): volume, price, mix, FX, timing (see Formulas). Tag each bar timing or performance. *Check:* bars sum to total variance with zero residual; every bar over materiality has a cause and an owner.
7. **Build the 13-week direct cash forecast.** Week 1 starts the Monday after the actualisation. Receipts: weeks 1-4 from open AR by invoice and due date, adjusted by each customer's actual payment pattern; weeks 5-13 from the billing forecast x collection curve. Disbursements: payroll and payroll taxes on actual dates, vendor payments from AP aging and due dates, rent and fixed commitments on due dates, debt service, owner tax distributions (the fourth installment of individual estimated tax is due January 15 of the following year), bonuses, capex. Opening cash = bank balance after outstanding checks, excluding restricted cash. *Check:* the opening balance ties to the bank to USD 1; weeks 1-4 receipts trace to named invoices.
8. **Roll weekly.** Monday: replace last week's forecast with actuals, record the miss by line; Tuesday: review this forecast against the previous forecast (this week's week 9 vs last week's week 9) as well as against actuals, and tag each change timing or performance. *Check:* a one-line bridge from prior forecast to current for the floor week.
9. **Set the cash floor and trigger ladder.** Floor = (one payroll run + one week of vendor payments + one month of rent) x 1.15 buffer, unless policy or lender says otherwise. Ladder: Amber (forecast breaches the floor within 13 weeks): freeze discretionary spend and hiring releases, start collections acceleration. Red (breach within 8 weeks): pull pre-approved levers, notify owner and lender within 2 business days. Black (breach within 4 weeks, or forecast cannot meet payroll plus payroll tax): route `turnaround-cfo-playbook`. *Check:* every ladder step has a named owner and pre-approval on file.
10. **Track accuracy.** Each Monday log the forecast for weeks 1, 2, 4 and 8 ahead, then the actual when it lands. Compute MAPE and bias by line (receipts, payroll, vendor, total). *Check:* a rolling 13-week accuracy table by horizon; gate: if 1-4 week receipts MAPE exceeds 10% most weeks, suspend the long forecast and fix the balance sheet and billing first.
11. **Hand off.** To covenants (forecast test-date ratios and cushion), to the board pack (range, bridge, ladder status, accuracy), to hiring gates (rule in Decision rules). *Check:* the covenant test date calculations use the same forecast version as the board pack.

## Cadence of the three horizons

| Horizon | Frequency | Content | Lock |
|---|---|---|---|
| Annual operating plan | Once, Oct-Dec, approved by board | Drivers, P&L, balance sheet, cash, contingency, initiatives | Read-only after approval; re-budget on trigger only |
| Rolling reforecast | Monthly (BD10); quarterly formal with the board | 12-18 months forward, bridge to plan | Version stamped; prior version archived |
| 13-week cash | Weekly (Mon actualise, Tue review) | Direct receipts and disbursements, floor, ladder | Roll weekly; keep prior forecast for the comparison |

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Forecast breaches the cash floor within 13 weeks | Amber: freeze discretionary spend and hiring releases; owner review within 1 week |
| Breach within 8 weeks | Red: pull pre-approved levers in order of reversibility; notify the lender per the credit agreement; weekly cash call |
| Breach within 4 weeks, or payroll plus payroll tax cannot be met | Black: `turnaround-cfo-playbook`; pay payroll taxes before other creditors (see `fractional-cfo-liability-shield`) |
| 1-4 week receipts MAPE > 10% in most of the last 6 weeks | Suspend the long forecast; fix AR data, billing and cut-off before relying on weeks 5-13 |
| Bias beyond +/-3% for 6 weeks in the same direction | Re-calibrate the collection curve and payroll timing; owners explain the bias |
| YTD revenue vs plan outside +/-5% (or EBITDA outside +/-10%) | Run the reforecast now, not at the next cycle |
| Variance bridge residual > 1% of the total variance | Reject the bridge; rebuild with the missing driver |
| Customer above 15% of revenue changes terms or slips payment | Re-run the 13-week the same day; consider an amber trigger |
| Hire request | Release only if (a) forecast minimum cash over the next 13 weeks >= floor + 3 months of the hire's loaded cost, (b) covenant cushion >= 10% on every test date in the next 12 months with the hire, (c) revenue driver supporting the hire is in backlog or signed |
| Pre-agreed lever has no owner or lead time | Do not count it in the forecast |
| Reforecast changes no decision | Do not run it |

## Formulas

- **Revenue bridge** (plan P to actual A; tiers i): Volume = (total hours_A - total hours_P) x average plan rate_P. Mix = sum_i hours_A,i x rate_P,i - total hours_A x average plan rate_P. Price (rate) = sum_i hours_A,i x (rate_A,i - rate_P,i). FX = foreign-currency revenue x (actual rate - plan rate), reported inside price. Timing = shifts between periods that reverse (cash, billing, hiring dates). Volume + Mix + Price = A - P.
- **Loaded cost** = salary x (1 + 7.65% employer FICA + benefits and other load). Employer FICA: 6.2% under §3111(a) and 1.45% under §3111(b), applied up to the Social Security wage base for the 6.2% portion.
- **Ending cash week t** = ending cash week t-1 + receipts_t - disbursements_t.
- **Cash floor** = (payroll run + one week of vendor payments + one month of rent) x 1.15.
- **Headroom** = ending cash - floor. **Shortfall** = floor - ending cash when negative headroom.
- **MAPE** = (1/n) x sum |actual - forecast| / actual. **Bias** = (sum forecast - sum actual) / sum actual (positive = over-forecast). **WAPE** = sum |actual - forecast| / sum actual.

**Worked example 1: plan-to-actual bridge** (USD 6M-revenue services company, FY2026 plan vs actual, annual) [Calc]:

| Driver | Plan | Actual |
|---|---|---|
| Senior hours at rate | 10,000 h at USD 240 = USD 2,400,000 | 8,700 h at USD 244 = USD 2,122,800 |
| Staff hours at rate | 20,000 h at USD 180 = USD 3,600,000 | 20,400 h at USD 181 = USD 3,692,400 |
| Total | 30,000 h; USD 6,000,000; average USD 200 per hour | 29,100 h; USD 5,815,200 |

| Bridge bar | Calculation | USD | Tag |
|---|---|---|---|
| Volume | (29,100 - 30,000) x 200 | -180,000 | Performance |
| Mix | (8,700 x 240 + 20,400 x 180) - 29,100 x 200 = 5,760,000 - 5,820,000 | -60,000 | Performance (fewer senior hours) |
| Price (rate), including FX | 8,700 x 4 + 20,400 x 1 | +55,200 | Performance |
| of which FX | EUR 150,000 billed x (1.06 - 1.10 USD per EUR) | -6,000 | Not controllable |
| Price ex-FX | 55,200 + 6,000 | +61,200 | Performance |
| **Total variance** | -180,000 - 60,000 + 55,200 | **-184,800** | 5,815,200 - 6,000,000 = -184,800, residual 0 |

Reading: revenue missed plan by USD 184,800 (3.1%), driven by 900 fewer billable hours and a lighter senior mix; rate gains recovered USD 55,200. The fix is utilization and senior hiring pace, not price.

**Worked example 2: 13-week forecast hits the USD 250,000 floor in week 9** (same company; opening bank cash USD 527,000 at the Monday of week 1 = 2026-12-14; weeks in USD thousands) [Calc]:

Assumptions [Est]: base receipts USD 115,000 per week (6,000,000 / 52 = 115,385, rounded); holiday weeks 2-3 at USD 90,000; payroll USD 150,000 every other week (weeks 1, 3, 5, 7, 9, 11, 13; 26 runs x 150,000 = USD 3,900,000 per year); vendor payments USD 27,000 per week; rent USD 38,000 in weeks 1, 5, 9, 13; owner estimated-tax distribution USD 45,000 in week 5 (Jan 15, 2027); insurance premium USD 42,000 in week 7; annual bonus USD 90,000 in week 9. Floor = (150,000 + 27,000 + 38,000) x 1.15 = USD 247,250, rounded to USD 250,000.

| Week | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Receipts | 115 | 90 | 90 | 112 | 111 | 111 | 111 | 111 | 111 | 111 | 291 | 111 | 111 |
| Disbursements | 215 | 27 | 177 | 27 | 260 | 27 | 219 | 27 | 305 | 27 | 177 | 27 | 215 |
| Ending cash (current) | 427 | 490 | 403 | 488 | 339 | 423 | 315 | 399 | **205** | 289 | 403 | 487 | 383 |
| Ending cash (prior forecast) | 427 | 490 | 403 | 491 | 346 | 614 | 510 | 598 | 408 | 496 | 434 | 522 | 422 |

Week 9: payroll 150 + vendors 27 + rent 38 + bonus 90 = USD 305,000 out against USD 111,000 in, so ending cash is USD 205,000, a **USD 45,000 shortfall** to the USD 250,000 floor (headroom -45,000). Week 9 is inside 13 weeks but beyond 8, so the status is Amber; at next Monday's roll week 9 becomes week 8 and the status turns Red unless levers are agreed. Lever lead times of 1-3 weeks mean the decision is needed now.

**Bridge, week-9 ending cash, prior forecast to current** [Calc]:

| Bar | Calculation | USD | Type |
|---|---|---|---|
| Prior forecast, week 9 | | 408,000 | |
| Timing: top customer's USD 180,000 invoice slips from week 6 to week 11 | -180,000 | -180,000 | Timing (reverses in week 11) |
| Volume: utilization down 3 points lowers receipts USD 3,000 per week, weeks 4-9 | 6 x -3,000 | -18,000 | Performance |
| FX: EUR invoices weaker, USD 1,000 per week, weeks 5-9 | 5 x -1,000 | -5,000 | Not controllable |
| Price, mix | | 0 | |
| **Current forecast, week 9** | 408,000 - 180,000 - 18,000 - 5,000 | **205,000** | Ties to the table |

Three levers with cash effect [Calc]:

| Lever | Action | Cash effect by end of week 9 | Net by week 13 | Type, backlash, lead time |
|---|---|---|---|---|
| 1. Collect | Customer pays 50% of the USD 180,000 invoice on account by week 8 | +90,000 | 0 (week 11 receipt falls by 90,000) | Timing; customer relationship; 2-3 weeks |
| 2. Defer bonus | Pay 50% of the USD 90,000 bonus in week 9, the rest in week 13 | +45,000 | 0 (paid in week 13) | Timing; morale, needs owner/board consent; 1 week |
| 3. Cut | Cancel contractor and software renewals worth USD 8,000 per week from week 5 | 5 x 8,000 = +40,000 | 9 x 8,000 = +72,000 | Permanent; capacity risk; 1 week |

All three: week 9 ending cash = 205,000 + 90,000 + 45,000 + 40,000 = **USD 380,000**, headroom USD 130,000. Minimum plan: levers 1 and 3 give 205,000 + 130,000 = USD 335,000 (headroom USD 85,000), leaving lever 2 in reserve. By week 13 the base case is USD 383,000; timing levers 1 and 2 net to zero by then, and lever 3 adds USD 72,000, so USD 455,000 with all three. Timing levers do not cure a performance gap: if utilization stays 3 points lower, the volume bar (-USD 3,000 per week) recurs every week.

**Worked example 3: accuracy** (weekly receipts, USD thousands, 1-week-ahead forecast vs actual, 6 weeks) [Calc]: forecast 115, 115, 90, 90, 115, 115; actual 108, 119, 84, 97, 98, 121. Absolute % errors: 6.5%, 3.4%, 7.1%, 7.2%, 17.3%, 5.0%. **MAPE = 7.8%** (46.5 percentage points / 6). **Bias** = (640 - 627) / 627 = **+2.1%** (over-forecast). **WAPE** = 47 / 627 = 7.5%. Result inside the 10% gate; week 5 (17.3%) is the miss to explain, and the +2.1% bias is within +/-3%.

## Deliverable

1. **Verdict line (first):** `Week 9 ending cash USD 205,000 vs USD 250,000 floor: shortfall USD 45,000 (Amber). Drivers: customer receipt slip -USD 180,000 (timing), utilization -USD 18,000, FX -USD 5,000. Levers 1+3 restore USD 85,000 headroom; decision by [date].`
2. Annual operating plan workbook (drivers, P&L, balance sheet, cash, initiatives, contingency), locked and versioned.
3. Monthly rolling forecast (12-18 months) with the plan-forecast-actual bridge and timing/performance tags.
4. 13-week direct cash forecast: receipts by customer/week, disbursements by category/week, floor line, ladder status, prior-forecast comparison.
5. Lever register: lever, cash effect by week, net at week 13, type, owner, lead time, pre-approval.
6. Accuracy log: MAPE, WAPE and bias by horizon and line; rolling 13 weeks.
7. **Not checked:** collection curve if estimated; items not traced to invoices; legal and tax dates not confirmed with the client's CPA; covenant definitions if not provided.

House style applies. Assumptions are `[Est]`; every USD figure carries its week or period.

## Red flags

- Plan edited in-year to match actuals (sandbagging or "plan creep").
- Forecast with no timing/performance split, or a bridge with an unexplained residual.
- 13-week built from monthly P&L divided by 4.33, not from invoices and due dates.
- Opening cash that does not tie to the bank, or includes restricted cash.
- Levers counted without an owner or a lead time; timing levers shown as permanent cures.
- Covenant test uses a different forecast version than the board pack.
- Reforecast run monthly with no decision attached, while the 13-week is not run weekly.
- Accuracy never measured; the same miss recurs.

## Common mistakes

- Bridging revenue with price and volume only and omitting mix.
- Showing the average weekly cash and not the floor week.
- Forecasting payroll tax in the accrual month rather than the deposit week.
- Treating the Tuesday review as variance to actuals only; comparing this week's week 9 to last week's week 9 finds the real change.
- Dropping the rolling forecast to 6 months and calling it a "13-week".
- Releasing a hire against the plan without testing minimum cash and covenant cushion.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Monday | Actualise 13-week; log accuracy | Finance lead (controller) |
| Tuesday | Forecast review: vs actual and vs prior forecast; ladder status | CFO, owner or CEO |
| Monthly BD10 | Rolling reforecast and bridge | CFO; budget owners sign their drivers |
| Quarterly | Formal reforecast to the board; re-test covenants; re-set the cash floor | CFO; board |
| Oct-Dec | Annual plan build; lock in December | CFO; owner/board approves |
| On trigger | Re-budget (with approver and change log) | Board |

## Sources

- IRC §3111(a)-(b): employer Social Security 6.2% and Medicare 1.45%; IRC §6654(c)(2): individual estimated-tax installment dates (April 15, June 15, September 15, January 15 of the following year): US Code via uscode.house.gov, release point 119-154.
- Secret CFO framework library entries linked above (paraphrased): `resources/secret-cfo/FRAMEWORKS.md`.
- Thresholds (MAPE 10% gate, bias +/-3%, hiring gate multiples, 15% customer concentration, contingency 1.5%) are house conventions [Est]; document changes.
- Verification log: `verification/liability-forecast-results.jsonl`. Template and checklists: `references/forecast-templates.md`.

## Related

- `scenario-stress-test`: downside and reverse stress on this base forecast.
- `strategic-plan-3yr`: the targets this plan funds in year 1.
- `working-capital-diagnostic`: DSO, DPO and DIO levers behind the collection curve.
- `headcount-cost-modeling`: loaded cost build for the hiring gate.
- `covenant-compliance-tracker`: test-date ratios fed by the forecast.
- `board-pack-builder`: how the range, bridge and accuracy are presented.
