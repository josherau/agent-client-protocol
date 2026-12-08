---
name: strategic-plan-3yr
description: >-
  Builds a three-year strategic plan for a private company or holdco: diagnostic, value-linked targets, 3-5 strategic
  pillars with a kill list, scored initiative portfolio, integrated 3-statement financial plan, probability-adjusted
  EBITDA bridge, capital and funding plan, and governance cadence. Use when a user says "3-year plan", "strategic
  plan", "strategy offsite", "where do we want to be in 2029", "plan for the board", "growth plan with capital needs",
  or "initiative prioritization". Not for the annual budget (annual-budget, fpa-analyst), a single investment
  decision (business-case-evaluator), downside testing (scenario-stress-test), or holdco portfolio allocation
  (holdco-capital-allocation).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, finance-health-diagnostic, kpi-architecture, fpa-analyst, annual-budget, business-case-evaluator, scenario-stress-test, cost-of-capital]
  feeds: [board-pack-builder, scenario-stress-test, holdco-capital-allocation, covenant-compliance-tracker, exit-readiness-program]
---

# Strategic Plan (3-Year)

Produces the three-year plan the board approves: where the company will be in year 3 (revenue, EBITDA, cash flow, ROIC, tied to enterprise value), the choices and initiatives that get it there, the financial model that proves it reconciles, the capital it needs, and the governance that keeps it alive. Audience: board, lenders (leverage path), equity holders, and the management team that must execute. The plan is a reconciliation exercise: initiative impacts plus base momentum equal the target, within capacity.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the three-year plan. Lenses firing by default: cash and capital, value, tax, people and incentives, risk.

- **Set the capital envelope before ranking initiatives.** Bound the plan by usable cash, covenant headroom at each test date and the distribution the owners expect, then fund initiatives in score order until the envelope is used; scoring first and finding the money later produces a plan nobody can fund. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#capex-envelope); [FW](../../resources/secret-cfo/FRAMEWORKS.md#eleven-step-capital-allocation-framework))
- **Name which value line each initiative moves.** The plan should show revenue split into volume, price realization and mix, and cost per unit, so growth bought by discounting or a cost line that crept is visible; a price fix for a weak value line is a short-term answer and should be labeled so. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium); [FW](../../resources/secret-cfo/FRAMEWORKS.md#revenue-mix-and-lagging-monetisation-bridge))
- **Tax lens: plan on owner-level cash and dated structure moves.** Free cash flow in the plan is before owner tax, and at a pass-through the owner tax distribution comes first; a conversion, raise or exit in the three years is a dated structure decision that changes basis, exclusion eligibility and state footprint. Route to `entity-selection-conversion`, `qsbs-1202-planning`, `state-income-tax-nexus`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Normalize the base year before setting year-3 targets.** One-offs in the diagnostic year (a lost contract, a large settlement, a favorable timing swing) inflate or deflate every target; run baseline ROIC and EBITDA on a normalized figure and show the bridge. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#adjusted-ebitda-bridge-review-and-mfcf-build); [FW](../../resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf))
- **Initiative owners own the promised return.** Scores are written by the people who want the funding, so probability-adjust them, require a 12- and 36-month post-audit, and link bonus to controllable results with a causal line, not to the plan's revenue target alone. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-layer-capital-allocation-with-post-investment-review); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Stage-gate the one-way doors and set kill triggers.** Fund acquisitions, footprint and fixed headcount in tranches against an observable (orders, margin, a signed customer) and write the kill condition next to each initiative; fixed cost is easier to add than remove, so year-2 and year-3 hiring is contingent, not scheduled. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#four-ways-to-grow-with-stage-gate-funding); [FW](../../resources/secret-cfo/FRAMEWORKS.md#overhead-sized-to-the-sustainable-base))

## When to use / when not

| Use | Route instead |
|---|---|
| Annual or biennial 3-year planning cycle; new CEO; pre-sale positioning | Year-1 budget only → `annual-budget` |
| Choosing which initiatives to fund | Evaluating one >USD 250k investment → `business-case-evaluator` |
| Plan needs a capital and leverage path | Debt selection → `debt-financing-selector`; equity → `equity-fundraising-playbook` |
| Plan for a holdco portfolio | Keep/fix/sell and allocation → `holdco-capital-allocation` |
| Plan stress and levers | `scenario-stress-test` |
| Finance function not stable (late close, no forecast) | `finance-health-diagnostic` first; steward domains gate strategy work |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| 3 years of closed financials (P&L, BS, CF) by segment/customer | `close:*`, QBO/NetSuite | Yes | STOP. A plan on unreliable history is a guess. |
| Current-year forecast and approved budget | `fpa-analyst`, `annual-budget` | Yes | STOP. Year 1 of the plan is the budget. |
| Customer/segment/product profitability | `customer-product-profitability`, GL | Yes | Build a contribution-margin cut first; do not set pillars without it. |
| Debt agreements, covenants | `covenant-compliance-tracker` | If debt | Leverage path cannot be tested; mark "Not produced". |
| Owner objectives: hold/sell horizon, distribution needs, risk appetite | Owners, CEO | Yes | Ask. Posture (grow/harvest/reposition/sell) depends on it. |
| Capacity data: headcount, systems, facilities, management bandwidth | HR, ops | Yes | Ask. Plans that ignore capacity fail the hockey-stick check. |
| Market/competitor evidence | CEO, customers, third-party reports | Yes | Mark market claims `[Est]`; never quote a market size without a source and year. |

## Procedure

**Model routing:** steps 1 and 5 (data pulls, model roll-forward) are mechanical: script or Haiku subagent. Steps 2-4, 6-8 need the top model and the leadership team.

The standard timeline is 12-14 weeks; it compresses to a 2-day offsite plus 4 weeks of modeling when the diagnostic exists.

1. **Diagnostic (weeks 1-3).** Customer/segment profitability (whale curve), market position, moat, capability gaps, 3-year financial baseline, and finance-health scores. Compute baseline ROIC = NOPAT ÷ (net working capital + net fixed assets + capitalized intangibles). *Check:* baseline EBITDA ties to the closed TB within USD 1; the top 20% of customers' share of gross profit is stated.
2. **Aspiration (week 4).** Set year-3 targets as ranges for revenue, EBITDA margin, free cash flow, ROIC, and implied enterprise value (EBITDA × multiple from `lmm-valuation-and-normalization` or comps). Decide posture: grow, harvest, reposition, or prepare for sale. *Check:* the value created (EV_3 − EV_0 + cumulative distributions) is stated and exceeds the cost of capital times capital employed (`cost-of-capital`).
3. **Strategic choices (weeks 5-6).** Where to play / how to win (Lafley & Martin, *Playing to Win*) or the EOS V/TO: 3-5 pillars and a **kill list** (what is stopped, with the USD freed). *Check:* every pillar maps to at least one initiative; the kill list has ≥1 item with a dollar value, otherwise the plan has no trade-offs.
4. **Initiatives (weeks 6-8).** List 8-15 candidates. Score 1-5 on value (NPV/ROIC), feasibility, time-to-impact, strategic fit, risk (weights agreed in advance, default 30/20/15/20/15). Fund the top scorers within the capital and management-bandwidth envelope. Each funded initiative has owner, milestones, KPIs, cost (opex/capex/people), and risks. Any initiative >USD 250k carries a `business-case-evaluator` memo. *Check:* sum of funded initiative cost ≤ plan capital envelope; no owner holds more than 3 initiatives.
5. **Financial plan (weeks 8-10).** Driver-based three-year P&L, balance sheet and cash flow, integrated with the budget (year 1 = approved budget). Include capex, headcount plan, working capital, tax, M&A, and debt capacity at target leverage. Build the **EBITDA bridge**: current EBITDA + base momentum + Σ(initiative run-rate impact × probability of success) = year-3 EBITDA. *Check:* balance sheet balances every period; cash ties to CF; bridge sums exactly to the P&L EBITDA.
6. **Hockey-stick and capacity tests.** (a) Year-3 growth rate must not exceed years 1-2 without a named driver. (b) A plan above 30% revenue CAGR needs explicit evidence of demand and capacity (hires, systems, working capital). (c) Revenue per FTE, capex per revenue dollar, and working-capital intensity in year 3 must sit within 10% of the current ratios unless an initiative explains the change. *Check:* each test has a pass/fail line in the plan.
7. **Capital and funding (week 10).** Sources and uses by year, leverage path (debt ÷ EBITDA by test date vs covenant steps), distribution policy, covenant cushion by year (from `covenant-compliance-tracker`), equity need. Run `scenario-stress-test` on the plan (downside, severe, reverse stress). *Check:* cash never falls below minimum liquidity policy in base; in the downside the lever plan restores it; funding gap, if any, has a named source.
8. **Governance (weeks 11-12).** Quarterly strategy review, scorecard with initiative KPIs, rocks/OKRs cascade, annual refresh, board approval. *Check:* every initiative has a quarterly milestone in the scorecard and an owner; approval minute drafted via `board-pack-builder`.
9. **Communicate.** One-page strategy summary and management cascade. Label the plan `proposed` until the board approves; do not circulate externally.

## Initiative scoring template

Weights (default, agree before scoring): value 30%, feasibility 20%, time-to-impact 15%, strategic fit 20%, risk 15% (5 = lowest risk).

| Initiative | Value | Feas. | Time | Fit | Risk | Weighted score | Cost USD M | Run-rate EBITDA USD M | Prob. | Owner |
|---|---|---|---|---|---|---|---|---|---|---|
| A Pricing/packaging | 5 | 4 | 5 | 4 | 4 | 4.45 | 0.20 | 1.50 | 70% | CRO |
| B Second location | 4 | 3 | 2 | 4 | 2 | 3.20 | 1.80 | 0.90 | 50% | COO |
| C Procurement | 3 | 5 | 4 | 3 | 5 | 3.85 | 0.10 | 0.60 | 80% | CFO |

Weighted score = Σ weight × score (A: 0.3×5 + 0.2×4 + 0.15×5 + 0.2×4 + 0.15×4 = 4.45). Fund in score order until capital or bandwidth runs out, then test the portfolio's total cost against the capital envelope.

## Decision rules & thresholds

| Rule | Threshold | Source |
|---|---|---|
| Revenue CAGR needing capacity proof | >30% | Practitioner rule [Est] |
| Year-3 growth > years 1-2 growth | Requires a named driver | Hockey-stick check |
| Initiative needing a business case | >USD 250k total cost | Research `06` §2.16 |
| Initiative probability weights | 90% committed contract; 70% funded and owned; 50% unproven but resourced; 25% exploratory | House convention [Est]; set explicitly |
| Plan EBITDA vs bridge | Must reconcile within USD 1 | Tie-out |
| Plan leverage | Year-end ≤ covenant max minus 15% EBITDA cushion | `covenant-compliance-tracker` |
| Terminal value share of plan value | >65% → sensitivity required | Valuation practice |
| Posture = sell within 3 years | Add `exit-readiness-program` workstream; EBITDA quality over growth | Judgment |

## Formulas

- **CAGR** = (Year-3 value ÷ Year-0 value)^(1/3) − 1
- **Probability-adjusted initiative impact** = run-rate EBITDA impact × probability of success (the unadjusted impact is shown beside it)
- **Year-3 EBITDA** = current EBITDA + base momentum + Σ adjusted initiative impacts
- **ROIC** = NOPAT ÷ invested capital; **NOPAT** = EBIT × (1 − tax rate)
- **Implied EV** = EBITDA × multiple; **value creation** = EV₃ − EV₀ + cumulative distributions − equity injected
- **Leverage** = funded debt ÷ TTM EBITDA

**Worked example** (USD M) [Calc]: baseline revenue 20.0, EBITDA 3.0 (15.0%). Base momentum +1.20 (price and volume carry-over). Initiatives (run-rate × probability): A pricing/packaging 1.50 × 70% = 1.05; B second location 0.90 × 50% = 0.45; C procurement 0.60 × 80% = 0.48. Year-3 EBITDA = 3.00 + 1.20 + 1.05 + 0.45 + 0.48 = **6.18**. Unadjusted total would be 7.20, so risk-weighting removes 1.02. Year-3 revenue 30.4 gives CAGR (30.4 ÷ 20.0)^(1/3) − 1 = **15.0%**, margin 6.18 ÷ 30.4 = **20.3%** (vs 15.0%). Margin expansion of 5.3 points exceeds what initiatives A and C explain (pricing and procurement add 1.53 ÷ 30.4 = 5.0 points), so the plan must name the remaining 0.3 points (operating leverage) or trim it.

## Deliverable

1. **Plan summary first:** `Year-3 (FY29): revenue USD 30.4M (15.0% CAGR), EBITDA USD 6.18M (20.3%), FCF USD x.xM, leverage x.xx. Binding constraint: [capacity/covenant/capital].`
2. Target table (year 0-3: revenue, EBITDA, FCF, ROIC, leverage, EV at stated multiple).
3. Pillars and kill list (with USD freed).
4. Initiative portfolio tracker (score, owner, cost, run-rate impact, probability, milestones).
5. EBITDA bridge, year 0 to year 3.
6. Integrated 3-statement model (workbook) and sources and uses by year.
7. Stress results (from `scenario-stress-test`), hockey-stick and capacity test results.
8. Governance calendar, scorecard, one-page strategy summary (≤25-slide deck at most).
9. **Not checked** list; every file labeled `proposed`.

## Red flags

- Targets set first, initiatives reverse-engineered to hit them.
- No kill list; every initiative additive.
- Initiative impacts at 100% probability.
- Year-1 does not equal the approved budget.
- Margin expansion with no named driver; working capital flat while revenue grows 30%.
- Leverage path ignores covenant step-downs.
- Market size quoted without source or year.
- One owner across 5+ initiatives.

## Common mistakes

- Treating the plan as a longer budget instead of a set of choices.
- Counting synergies twice across initiatives.
- Ignoring that growth consumes cash (NWC, capex, hires before revenue).
- Skipping the refresh: a plan not reviewed quarterly is dead within two quarters.
- Funding initiatives without business cases above the USD 250k line.

## Plan review checklist

- Year 1 equals the approved budget to USD 1.
- Every pillar has a funded initiative; every funded initiative has an owner and a quarterly milestone.
- Bridge uses probability-adjusted values; unadjusted values shown beside them.
- Leverage and covenant cushion tested at every test date in base and downside.
- Hockey-stick, capacity and working-capital tests recorded as pass/fail.
- Market claims carry source and year or are tagged [Est].

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Annually, 4-5 months before FYE | Full plan refresh | CEO owns; CFO runs model; board approves |
| Quarterly | Strategy review, scorecard, re-forecast of bridge | CEO and CFO |
| On trigger (lost top customer, acquisition, covenant Alert) | Re-baseline and re-run stress | CFO |
| Initiative gate | Business case and post-audit | Initiative owner; CFO |

## Sources

- Lafley and Martin, *Playing to Win* (2013); Wickman, *Traction* (EOS V/TO); Doerr, *Measure What Matters*; Koller et al., *Valuation* (McKinsey).
- Research corpus: `research/06-strategic-cfo-holdco.md` §2.16.
- Probability weights and score weights are house conventions [Est]; document changes.
