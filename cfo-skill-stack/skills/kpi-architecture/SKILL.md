---
name: kpi-architecture
description: >-
  Builds the KPI system from the company's value equation: north star metric, three-layer pyramid (outcomes, drivers,
  controllable inputs), ROIC/DuPont/cash-conversion driver trees, a KPI dictionary (formula, owner, source, target, RAG
  thresholds), the "dashboard five", and the SPC rules for reacting to noise. Use for "what should we measure", "KPI
  dictionary", "scorecard", "driver tree", "ROIC tree", "north star metric", "KPIs for the board", "leading indicators",
  "retire metrics". Not for building the dashboard itself (advisory:dashboard), SaaS cohort math (private-equity:unit-economics),
  or meeting cadence (operating-rhythm).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, fpa-analyst, advisory:flux]
  feeds: [operating-rhythm, board-pack-builder, advisory:dashboard, strategic-plan-3yr, sales-comp-margin-design, holdco-capital-allocation]
---

# KPI Architecture

Produces the measurement system a company runs on: one north star, a pyramid of outcome, driver and input metrics, a KPI dictionary with one definition per metric, and the driver trees that connect operating metrics to ROIC and cash. Audience: owner/CEO and department heads (what they own), the board (scorecard of 8-15), lenders (defined, non-drifting metrics), and `operating-rhythm` (what the weekly meeting reviews).

Governing rule: **start from the model, not the menu.** Metrics come from the company's value equation; a metric no one can influence, own or define in one line is removed.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the measurement system. Lenses firing by default: people and incentives, cash and capital (cash KPIs). No tax or pricing bullet: this skill selects and defines metrics, it sets no commercial terms.

- **Metrics serve the decisions the owner makes.** For each KPI, name the decision a red reading triggers and who takes it; a metric whose red reading changes nothing is retired at the next review. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-heading-kpi-selection); [FW](../../resources/secret-cfo/FRAMEWORKS.md#kpi-chain-reaction-system))
- **Run the perverse-metric test on every metric.** Revenue per head rewards underinvestment, DSO rewards early billing that is later credited, days-to-close rewards late adjustments; pair each outcome metric with a counter-metric and test what someone would do to hit it the wrong way. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Cash KPIs belong to the people who control them.** Operating units own maintainable free cash flow and working capital days; the center owns the allocation of the surplus. A cash KPI with no causal line from the owner's action (credit terms, inventory buys) is a report, not a control. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#maintainable-free-cash-flow-mfcf-earn-vs-deploy); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid))
- **Separate timing from performance in the thresholds.** Red/amber/green on a lumpy business misfires on phasing; use YTD or rolling-twelve-month for lumpy metrics and annotate seasonal swings so owners are not chasing noise. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check))
- **A definition change is a second-order event.** Changing a metric mid-year breaks trend, bonus baselines and covenant comparisons; restate history and tell the board, lender and incentive-plan owners before the change lands. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reporting-for-public-investors-versus-internal-metrics))
- **Retire on a trigger, not on a calendar.** Drop any metric not acted on for two quarters and reopen the whole scorecard when the business model changes (new channel, acquisition, pricing shift). ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-heading-kpi-selection))

## When to use / when not

| Use | Route instead |
|---|---|
| New client with no scorecard or with 40+ metrics nobody reads | Rendering the dashboard → `advisory:dashboard` |
| Board scorecard needs definitions that do not drift | Board deck assembly → `board-pack-builder` |
| Linking operating metrics to ROIC/economic profit | Hurdle rates and WACC → `cost-of-capital` |
| Choosing leading indicators for a lagging result | SaaS ARR/cohort/LTV:CAC → `private-equity:unit-economics` |
| Margin movement explained | Price/volume/mix bridge → `gross-margin-bridge` |
| Incentive plans tied to metrics | Commission design → `sales-comp-margin-design` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Business model description (how revenue is made) and 12-24 months of monthly actuals | `CLIENT.md`, TB, CRM | Yes | STOP; the value equation cannot be written without it |
| Budget/plan for the current year | `fpa-analyst`, `annual-budget` | Yes for targets | Define metrics without targets and mark targets "not set" |
| Current reports/scorecards in use | Client | Optional | Note that no inventory could be reconciled |
| Source-system map (CRM, ERP, payroll, ops systems) | `finance-stack-selector` inventory | Yes for dictionary | Mark source "TBD" and the metric `not yet measurable` |
| Owners (names) for each department | Org chart | Yes | A KPI without a named owner is not published |

## Procedure

**Model routing:** Pulling 12-24 months of history, lag/correlation tests, RAG calculation and dictionary formatting are mechanical (script/Haiku). The value equation, north star choice, metric selection and retirement calls are judgment (top model).

1. **Write the value equation** in one line. Services: revenue = billable capacity x utilization x rate. Product: units x price - variable cost. SaaS: customers x ARPA x retention. Distribution: inventory turns x margin %. Contracting: backlog x win rate x margin. *Check:* each term is measurable from a system of record within 30 days.
2. **Choose one north star** that captures customer value delivered and predicts revenue (examples: billable hours delivered, on-time-in-full shipments, weekly active accounts, gross profit per labor hour). Test all three: it moves before revenue; it cannot be gamed without helping customers; the team can influence it. *Check:* correlation with next-quarter revenue or gross profit over the last 12-24 months is documented; if no predictive power, choose another.
3. **Build the three-layer pyramid.** Layer 1 outcomes (lagging): revenue, gross profit, EBITDA, cash conversion, ROIC. Layer 2 drivers (leading): pipeline coverage, conversion, utilization, backlog, on-time delivery, DSO. Layer 3 controllable inputs (weekly behaviors): quotes sent, calls, hires, tickets closed. This is the controllable-input vs output-metric distinction (Bryar and Carr, *Working Backwards*, 2021). *Check:* every Layer 1 metric has at least one Layer 2 leading indicator.
4. **Validate the lag.** For each leading metric, find the lead time (for example quote volume leads revenue by 30-60 days) by correlating the leading series shifted 0-12 weeks against the lagging series over 12-24 months; drop leading metrics with no predictive power (|r| < 0.3 [Est threshold]). *Check:* lag and r recorded in the dictionary.
5. **Apply count limits.** Executive scorecard 8-15 measures; board scorecard 8-15; department 3-7 (EOS weekly measurables run 5-15 per leadership team). One owner per KPI and one definition. *Check:* counts within limits; zero KPIs without owners.
6. **Write the KPI dictionary** (template in `references/kpi-dictionary-template.md`): name, formula, numerator/denominator, source system and table, refresh cadence, owner, target, RAG thresholds, caveats, first date this definition applies, GAAP/non-GAAP label. *Check:* a second analyst recomputes 3 KPIs from the dictionary alone and matches to the displayed rounding.
7. **Set targets and thresholds.** Target = plan. Green >= 100% of plan (<= plan for cost metrics), amber 90-99%, red < 90% [Est convention]; ratios use absolute bands. Show a trailing 13-week or 12-month trend and rolling average. React to noise only when a point is beyond +/-2 standard deviations of the baseline or 3 consecutive weeks fall on the same side off trend (Western Electric / SPC run rules). *Check:* baseline window and sigma stored with each KPI.
8. **Build driver trees** (below): DuPont, ROIC, cash conversion cycle, services/labor. Tie each branch to a dictionary KPI. *Check:* tree arithmetic reproduces the top number from the leaves.
9. **Select the dashboard five:** one each for growth, margin/profitability, cash/liquidity, customer, people. Hand to `advisory:dashboard`. *Check:* five names with owners.
10. **Governance.** No new metric without a dictionary entry and a retired metric or an explicit exception; no definition change mid-year without restating history and footnoting the first date; retire metrics nobody acted on in 2 quarters; do not mix GAAP and non-GAAP without labels. *Check:* a definition-change log exists.

### Driver trees

- **DuPont (3-step):** ROE = net margin x asset turnover x equity multiplier = (NI / Sales) x (Sales / Assets) x (Assets / Equity).
- **ROIC tree:** ROIC = NOPAT / invested capital; NOPAT = EBIT x (1 - tax rate); invested capital (operating) = net working capital + net PP&E + other operating assets (financing approach: debt + equity - excess cash). ROIC = NOPAT margin x capital turnover. Margin branches into gross margin, opex %, tax; turnover into NWC/sales (DSO, DIO, DPO) and PP&E/sales (Koller et al., McKinsey *Valuation*). **Economic profit** = (ROIC - WACC) x invested capital.
- **Cash conversion cycle** = DSO + DIO - DPO.
- **Services/labor:** gross profit = billable FTE x hours x utilization x (bill rate - cost rate).

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Scorecard > 15 measures at exec/board level | Cut; move extras to department level |
| KPI without owner or dictionary entry | Not published |
| Leading metric with no predictive power over 12-24 months | Drop |
| Definition change mid-year | Restate history; footnote first date |
| Actual < 90% of plan | Red; owner annotates the cause before the meeting |
| 3 consecutive weeks off trend, or point beyond +/-2 sigma | Investigate; one-off points inside bands are not actioned |
| Metric not acted on for 2 quarters | Retire |
| Non-GAAP metric on board/lender material | Label it, reconcile to GAAP, show definition |
| ROIC < WACC (economic profit negative) | Flag to `holdco-capital-allocation` for the keep-fix-sell review |
| Metric source system TBD | Mark `not yet measurable`; do not populate with an estimate |

### Secret CFO playbook additions
- **Maintainable free cash flow (MFCF) as the unit cash KPI.** MFCF = cash after the spending needed to sustain the current competitive position. Operating units own MFCF; growth capex, growth R&D and long-payback marketing sit below the line and are allocated centrally. Classify maintenance vs growth by economics, not accounting; charge SBC to department budgets with offsetting notional equity; include interest and tax; reconcile to GAAP. Label it a management metric, not GAAP. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#maintainable-free-cash-flow-mfcf-earn-vs-deploy)

## Formulas

- **RAG %** = actual / plan (cost metrics: plan / actual).
- **SPC bands** = baseline mean +/- 2 x baseline sample standard deviation (12+ points).
- **ROIC** = EBIT x (1 - t) / (NWC + net PP&E + other operating assets).
- **Economic profit** = (ROIC - WACC) x invested capital = NOPAT - WACC x invested capital.
- **Capital turnover** = Sales / invested capital. **NOPAT margin** = NOPAT / Sales.
- **CCC** = DSO + DIO - DPO. DSO = AR / revenue x days; DIO = inventory / COGS x days; DPO = AP / COGS x days.
- **Working capital intensity** = change in NWC / change in revenue.

**Worked example A, ROIC tree** (USD 20.0M sales, FY26; tax 25%; WACC 12% [Est]) [Calc]:

| Item | Value |
|---|---|
| EBIT | USD 3.00M |
| NOPAT = 3.00 x (1 - 0.25) | USD 2.25M (margin 11.25%) |
| Invested capital = NWC 4.00 + PP&E 6.00 + other 0.50 | USD 10.50M |
| Capital turnover = 20.0 / 10.5 | 1.905x |
| **ROIC** = 2.25 / 10.50 = 11.25% x 1.905 | **21.43%** |
| **Economic profit** = (21.43% - 12.0%) x 10.50 = 2.25 - 1.26 | **USD 0.99M** |

DuPont check (NI USD 1.60M, assets USD 14.0M, equity USD 8.0M): 8.0% x 1.4286 x 1.75 = **20.0% ROE** = 1.60 / 8.00.

**Worked example B, SPC rule** [Calc]: 12 baseline weeks of quotes sent with mean 100.0 and sample sigma 3.16 give bands 93.7-106.3. Week 13 = 107 is outside the upper band: investigate; weeks 5 = 104 and 10 = 105 are inside: no action.

**Worked example C, CCC:** DSO 45 + DIO 60 - DPO 35 = **70 days**.

## Deliverable

1. **Verdict line:** `North star: billable hours delivered per FTE-week. 12-measure board scorecard, 5 dashboard KPIs, 14 definitions in the dictionary; ROIC 21.43% vs WACC 12.0% [Est], economic profit USD 0.99M, FY26.`
2. **Value equation and north star** with the predictive-power evidence.
3. **Pyramid** (Layer 1/2/3) with lags.
4. **KPI dictionary** (Sheet) per `references/kpi-dictionary-template.md`.
5. **Driver tree diagram** with computed values.
6. **Scorecard template** (actual vs plan vs prior year, RAG, trend arrow, owner).
7. **Retirement list** and definition-change log.
8. **Not checked:** metrics whose source could not be verified.

Labeled `proposed` until the owner approves definitions. Run `deliverable-tieout-review` before the scorecard goes to a board or lender.

## Red flags

- Vanity metrics (traffic, gross bookings) on the scorecard.
- Metrics without owners; owner is "finance" for an operating metric.
- Definition changes quarter to quarter with no restatement.
- Lagging-only board scorecards.
- Too many leading metrics (> 2-3 per outcome).
- GAAP and non-GAAP mixed without labels; EBITDA defined differently in the deck and the credit agreement.
- Incentives paid on a metric finance cannot measure.

## Common mistakes

- Picking KPIs from a template list instead of the value equation.
- Using calendar-month averages to react to weekly noise.
- Setting a target equal to last year's actual with no plan linkage.
- Letting the north star be revenue (lagging).
- Building the dashboard before the dictionary.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Weekly | KPI refresh and owner annotations | Metric owners; finance publishes |
| Monthly | Scorecard with plan variance | CFO; department heads |
| Quarterly | Targets reset, lag validation refresh | CFO |
| Annually | Dictionary review; retire unused metrics | CFO; CEO approves |

## Sources

- Bryar and Carr, *Working Backwards* (2021), input vs output metrics and WBR conventions.
- Koller, Goedhart, Wessels (McKinsey), *Valuation* (ROIC tree, economic profit).
- Wickman, *Traction* (2007), scorecard sizing; Western Electric / Shewhart SPC run rules (AT&T *Statistical Quality Control Handbook*, 1956).
- RAG band convention and the |r| 0.3 screen are practitioner conventions [Est], not published standards.
- Research: `research/06-strategic-cfo-holdco.md` §2.10.
