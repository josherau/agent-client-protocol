---
name: scenario-stress-test
description: >-
  Builds base, upside, downside, severe and reverse-stress scenarios on top of an existing driver-based forecast,
  with minimum cash and its month, liquidity runway, covenant headroom at each test date, a ranked lever library
  and a trigger-action plan with cost and run-rate savings per lever. Use when a user says "stress test", "what if
  revenue drops", "downside case", "how much can sales fall before we breach", "reverse stress test", "lose our
  biggest customer", "recession plan", or "trigger points and levers". Not for building the base forecast
  (fpa-analyst), the weekly 13-week cash model (cash-flow-model-builder), covenant calculation
  (covenant-compliance-tracker), or active distress (turnaround-cfo-playbook).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, fpa-analyst, cash-flow-model-builder, covenant-compliance-tracker, kpi-architecture]
  feeds: [board-pack-builder, strategic-plan-3yr, turnaround-cfo-playbook, lender-reporting-package, debt-financing-selector]
---

# Scenario and Stress Test

Produces the scenario set that tells management and the board how much adverse movement the business can absorb, when cash or a covenant breaks first, and which pre-approved actions restore the position, with their cost, speed and savings. Audience: CFO, board, lender, and owners deciding on distributions, leverage or an acquisition. Liquidity decisions are managed to the downside and severe case, never to the expected case; probability weighting is for valuation only.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to scenario and stress testing. Lenses firing by default: cash and capital, risk and controls, people (trigger owners). No tax or pricing bullet: this skill tests resilience; it does not set commercial terms.

- **Stress the decision that is pending, not only the plan.** The scenario set should include the dividend, acquisition, capex release or refinancing management is about to approve, run as a base and a reasonable worst case; a generic downside that ignores the live decision answers a question nobody is asking. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#downside-case-test-for-large-strategic-bets); [FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda))
- **Measure minimum cash on usable cash.** The minimum-cash month should net restricted, trapped, float and intra-month trough cash, and count undrawn facilities only if they will fund under the covenants in that scenario; a scenario that passes on reported cash and fails on usable cash has failed. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#intra-month-cash-map-and-four-part-funding-need))
- **Net levers by type: timing levers reverse.** Stretching payables and accelerating collections shift cash into the scenario window and must be repaid inside the 24 months; cost, capex and hiring levers keep their effect. Show the net-of-reversal figure so a timing lever is not counted as a cure for a performance shortfall. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#early-cash-levers-buy-time); [FW](../../resources/secret-cfo/FRAMEWORKS.md#supplier-terms-and-ap-as-a-cash-symptom))
- **Each lever has a backlash; list it.** Stretching suppliers invites tighter terms or deposits from the same suppliers in the same scenario, a hiring freeze slows the growth the plan needs, and a layoff triggers notice rules and severance. Put the backlash in the lever row as a second-order cost and a lead time. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#critical-supplier-rescue-structure))
- **A trigger needs an owner with authority to pull it.** Assign each trigger-action line to a named executive whose pre-approval is on file and whose bonus does not depend on the metric that would be missed; otherwise the lever is debated while cash runs out. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid); [FW](../../resources/secret-cfo/FRAMEWORKS.md#turnaround-gono-go-and-risk-appetite-guardrails))
- **Read the breakpoint against the client's own history.** State the reverse-stress decline as a multiple of the worst 12-month move in this business's own revenue; a breakpoint inside history is a plan to change now, one far outside it is a note in the register. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method); [FW](../../resources/secret-cfo/FRAMEWORKS.md#liquidity-sizing-the-18--95-rule-and-armageddon-buffer))

## When to use / when not

| Use | Route instead |
|---|---|
| Annual plan stress, pre-acquisition or pre-debt stress | Build the base forecast → `fpa-analyst`, `annual-budget` |
| "How far can revenue fall before we breach?" | Weekly cash detail for first 13 weeks → `cash-flow-model-builder` |
| Setting lever plan and triggers | The covenant test itself → `covenant-compliance-tracker` |
| Lender asks for a downside case | Lender package assembly → `lender-reporting-package` |
| Already in default or <8 weeks cash | `turnaround-cfo-playbook` |
| Interest-rate or FX shocks as the main risk | `interest-rate-hedging`, `fx-risk-policy` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Board-approved base forecast, monthly, ≥24 months, driver-based | `fpa-analyst` | Yes | STOP. Do not rebuild a forecast inside this skill; request or build via `fpa-analyst`. |
| Opening balance sheet, cash by bank, debt schedule | QBO/NetSuite, bank | Yes | STOP and list gaps. |
| Cost behavior: fixed vs variable by line, severance/lease/contract stickiness | GL, HR, contracts | Yes | Ask. A downside with no cost stickiness is invalid. |
| Customer concentration (top 10), contract terms and renewal dates | CRM, contracts | Yes | Ask. Needed for loss-of-customer shock. |
| Working-capital drivers: DSO, DPO, inventory days; credit terms | AR/AP aging | Yes | Ask. |
| Covenants, test dates, cure terms; borrowing base if ABL | Credit agreement | If debt | Mark covenant outputs "Not produced". |
| Minimum cash policy; revolver availability, MAC clause | Treasury policy, agreement | Yes | Propose default of the greater of USD 0.5M or 8 weeks of fixed cash costs and mark `[Est]`. |

## Procedure

**Model routing:** step 3 (monthly runs across scenarios) and step 8 (refresh) are mechanical: script or Haiku subagent writing to a workbook with a scenario selector. Steps 1, 2, 4-7 need judgment.

1. **Pick 5-8 drivers from the KPI driver tree.** Typical: volume, price, gross margin, DSO, DPO/inventory days, headcount cost, interest rate, FX, top-customer revenue. *Check:* each driver maps to a line in the forecast and has a named owner.
2. **Define each scenario with shock, timing and correlation.**

| Scenario | Definition | Indicative weight (valuation use only) [Est] |
|---|---|---|
| Base | Board-approved forecast | 50-60% |
| Upside | +10-20% volume/price with proportional variable cost | 10-15% |
| Downside | Revenue −15 to −25% vs base, gross margin −200 to −400 bps, DSO +10 days | 20-30% |
| Severe | Revenue −30 to −40%, loss of top customer, margin −500 bps or more, credit tightening (revolver not renewed) | 5-10% |
| Reverse | Solve for the break point | n/a |

   Shocks are ramped (e.g., 3-month onset) unless the event is discrete (customer loss on a contract date). Correlate: revenue down → DSO up, supplier terms tighten, inventory builds. Costs are sticky: variable costs follow revenue immediately; fixed costs only after the lever's lead time. Weights are practitioner ranges [Est]; the source (research `06` §2.15) tags them practitioner-derived. *Check:* each scenario lists shock, month start, ramp, correlated effects.
3. **Run monthly for 24 months, plus weekly for the first 13 weeks through `cash-flow-model-builder`.** Outputs per scenario: revenue, EBITDA, FCF, **minimum cash and the month it occurs**, **liquidity runway** = (cash + undrawn committed availability) ÷ average monthly net burn (if burn > 0), covenant cushion at every test date (EBITDA cushion method, `covenant-compliance-tracker`), borrowing base availability. *Check:* base scenario output equals the approved forecast to USD 1; balance sheet balances in every scenario.
4. **Reverse stress.** Hold cost structure and the lever plan constant; goal-seek the revenue decline that (a) breaches the minimum cash policy, (b) breaches the first covenant, (c) takes cash to zero. Report the break-even revenue % and the months of lead time before each. *Check:* re-run the model at the solved value and confirm the metric lands at its limit.
5. **Lever library, ranked by speed, size, reversibility, execution risk.**
   - Immediate (0-2 weeks): hiring and discretionary freeze; capex pause; extend DPO on non-critical vendors within terms or by agreement; accelerate collections (early-pay discount 1-2% / 10 days, factoring); stop distributions; draw the revolver before a covenant or MAC event.
   - Near (2-8 weeks): hours cuts/furlough/layoffs (WARN Act, 29 U.S.C. §§2101(a)(1), 2102(a): 60-day notice for covered employers with 100 or more employees (excluding part-time) for plant closings and mass layoffs; state mini-WARN laws can be stricter; verify with counsel); pricing action; rent and vendor renegotiation; excess inventory sale.
   - Structural (2-6 months): footprint, product-line exits, sale-leaseback, subordinated or equity financing, covenant amendment.
   Each lever carries one-time cost, run-rate savings, lead time, owner, reversibility. Example format: "freeze hiring: USD 0 cost, USD 42k/month by month 3". Severance and notice pay are never zero.
6. **Trigger-action plan (TAP).** Observable triggers per scenario with pre-approved actions: e.g., three consecutive weeks of orders <85% of plan; DSO >55 days; cash <8 weeks of fixed costs; forecast covenant cushion <15% (Watch) or <8% (Alert). Each trigger names the data source, the checker, the action set and the approver. *Check:* every trigger is measurable from an existing report; no trigger relies on judgment alone.
7. **Net the levers.** Show each scenario before levers and after levers, with levers required to stay above minimum cash and above covenant. Levers are applied with their lead time, not on day one. *Check:* post-lever minimum cash ≥ policy in downside; if not, state the gap in USD and the structural options.
8. **Present and refresh.** Scenario summary page, minimum-cash chart, covenant table; refresh quarterly and on trigger events (lost customer, rate move >100 bps, covenant Watch). Label `proposed`; board approves the TAP.

## Trigger-action plan template

| Trigger (measurable, source) | Scenario | Pre-approved action | One-time cost | Run-rate savings | Lead time | Owner | Approver |
|---|---|---|---|---|---|---|---|
| Orders <85% of plan, 3 consecutive weeks (CRM) | Downside | Hiring and discretionary freeze | USD 0 | USD 42k/month by month 3 | 1 week | CFO | CEO |
| DSO >55 days (AR aging) | Downside | Collections sprint; 1.5%/10 early-pay offer | USD 0.02M discount cost | Cash release USD 0.30M | 2-4 weeks | Controller | CFO |
| Forecast covenant cushion <8% (tracker) | Downside/Severe | Open lender amendment talks; stop distributions | Fee 10-50 bps + legal [Est] | Avoids default | 60-90 days | CFO | Board |
| Cash <8 weeks fixed costs (13-week) | Severe | Headcount action (WARN review); draw revolver before MAC | Severance per policy | Per plan | 2-8 weeks | CEO | Board |

Assumptions sheet columns: driver | base | downside | severe | start month | ramp months | correlated effect | owner.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Downside minimum cash < policy | Pre-approve Immediate levers now; arrange committed liquidity (revolver upsizing) while compliant |
| Reverse-stress break-even revenue decline <15% | Fragile: raise liquidity, reduce fixed costs or fixed-charge debt before growth spending |
| Covenant breach in downside within 4 test dates | Open lender conversation per `covenant-compliance-tracker` Alert ladder; consider amendment while cushion >8% |
| Top customer >20% of revenue | Severe scenario must remove it entirely on its contract end date |
| Runway <6 months in downside | Board-level TAP approval and weekly monitoring |
| Lever assumes zero severance, zero lead time | Reject the lever case |
| Scenario shows only a revenue haircut | Invalid: add cost stickiness, NWC drag and covenant outputs |

### Secret CFO playbook additions
- **18 & 95 liquidity test.** Size liquidity (cash plus committed undrawn facilities that will fund under the covenants) to survive a reasonable downside for 18 months with about 95% confidence (roughly a 1-in-20 tail). Run base (median), downside and, for fast growth with positive working capital, an upside case that shows the overtrading J-curve. A hole inside 13 weeks is a survival threat; a hole at month 12-18 leaves time for levers (pause capex, cut heads, larger facility). Report the Armageddon buffer: days of survival if sales stop and every cash action is taken. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#liquidity-sizing-the-18--95-rule-and-armageddon-buffer)
- **Amber and red zones.** Set an amber level (partial retention, slow discretionary spend) and a red level (pause all other capital allocation; 100% of cash to the balance sheet) with pre-agreed actions, tested on the forecast, not last month's actuals. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#liquidity-sizing-the-18--95-rule-and-armageddon-buffer)
- **Correlated shock and pre-approved ripcord.** Build at least one scenario where shocks land together (price, volume, working-capital reversal and one financing event such as a refinancing freeze), not one risk at a time: three USD 50m risks at 30% each are not a 2.7% joint event if they share a cause. Pre-approve an emergency liquidity line and hold a small core of liquidity; the yield given up is the insurance premium. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#vulnerability-analysis-and-the-pre-approved-ripcord), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing)
- **13-week integrity checks before stressing it.** Weeks 1-4 should come from open AR/AP; weeks 5-13 are sales-driven and need a sales forecast first. Review forecast vs prior forecast (this week's week 8 vs last week's week 8), not only vs actuals, and tag each variance as timing or permanent. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast)

## Formulas

- **Liquidity runway (months)** = (cash + undrawn committed availability) ÷ average monthly net cash burn
- **Break-even revenue decline %** = (EBITDA at limit shortfall ÷ contribution margin %) ÷ base revenue, where shortfall = base EBITDA − EBITDA at limit
- **EBITDA at covenant limit** (leverage) = Debt ÷ max leverage
- **EBITDA under revenue shock** = base EBITDA − (ΔRevenue × contribution margin %)
- **Probability-weighted value** = Σ pᵢ × Valueᵢ (valuation use only)

**Worked example** (USD M, FY27 base) [Calc]: revenue 24.0, contribution margin 40%, fixed costs 5.6, EBITDA 4.0; funded debt 12.0, max total leverage 3.75x → EBITDA at limit = 12.0 ÷ 3.75 = **3.20**. Shortfall 0.80 ÷ 0.40 = 2.00 revenue → **break-even decline 8.3%** (2.0 ÷ 24.0). Zero EBITDA at 4.0 ÷ 0.40 = 10.0 revenue decline → **41.7%**. Downside (−20%): EBITDA = 4.0 − 4.8 × 0.40 = **2.08**, leverage 12.0 ÷ 2.08 = **5.77x** (breach). The covenant breaks long before cash does, so the binding output is the covenant date, not minimum cash. Levers must restore EBITDA of at least 3.20 on the TTM basis, or an amendment is needed.

## Deliverable

1. **One-line verdict first:** `Covenant breaks at an 8.3% revenue decline (leverage 3.75x); cash does not breach until a 41.7% decline. In the −20% downside, leverage reaches 5.77x by Q3 FY27; levers worth USD x.xM TTM are needed or an amendment by [date].`
2. Scenario summary table: revenue, EBITDA, FCF, minimum cash (month), runway, covenant cushion by test date, pre- and post-levers.
3. Reverse-stress table: metric | limit | break-even revenue % | lead time (months).
4. Lever table: lever | speed | one-time cost | run-rate savings | lead time | reversibility | owner.
5. Trigger-action plan.
6. Scenario workbook (assumption sheet with named scenario selector, outputs, lever table) and a 2-page memo. Label `proposed`.
7. **Not checked** list.

## Red flags

- Downside is a single revenue haircut; no working-capital drag; no covenant outputs.
- Lever savings with zero severance or immediate effect.
- Only one scenario presented; expected-value used to size liquidity.
- Top-customer loss modeled as a partial decline.
- Base case differs from the approved forecast.
- Covenant step-downs left out of the forward test dates.
- Undrawn revolver counted as available though a MAC or borrowing base can remove it.

## Common mistakes

- Rebuilding the forecast inside the stress test, so base and plan disagree.
- Treating fixed costs as variable to make downside cash look fine.
- Ignoring the lag between revenue falling and receivables unwinding (a falling business releases cash first and then runs out).
- Stress-testing once a year; no trigger monitoring.
- Forgetting that lender actions (revolver non-renewal, tighter advance rates) are themselves scenarios.

## Scenario review checklist

- Base scenario equals the approved forecast to USD 1 and the balance sheet balances in every scenario.
- Each shock lists size, start month, ramp and correlated effects.
- Cost stickiness and lever lead times are explicit; severance is non-zero.
- Covenant outputs cover every test date including step-downs.
- Reverse stress re-run at the solved value lands on the limit.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Quarterly | Refresh scenarios and covenant cushions | FP&A prepares; CFO reviews |
| Annual plan | Full stress with reverse stress | CFO; board approves TAP |
| Weekly | Trigger monitoring | Controller |
| Event (lost customer, acquisition, rate move) | Immediate re-run | CFO |

## Sources

- Research corpus: `research/06-strategic-cfo-holdco.md` §2.15; `research/04-treasury-capital-risk.md` §2.7.
- WARN Act, 29 U.S.C. §§2101-2109; 20 C.F.R. Part 639. Verify state mini-WARN laws for the client's states.
- Scenario weights and shock sizes are practitioner ranges [Est]; adapt to the client's cost structure.
