---
name: finance-integration-100-day
description: >-
  Plans and runs the finance workstream of a post-acquisition 100-day integration (Day-1 readiness, bank and cash
  control, payroll continuity, COA mapping, close alignment, controls baseline, systems path, treasury, procurement,
  Day-100 review) and tracks synergies against underwriting with an Identified/Actioned/Banked scorecard and
  remediation triggers. Use when a user says "integration plan", "100 day plan", "onboard the acquisition", "COA
  mapping", "Day 1 finance", "synergy tracker", "did the deal deliver", "post-deal review". Not for the purchase
  accounting (purchase-price-allocation), legal integration (corporate-legal:integration-management), or holdco
  consolidation mechanics (holdco-consolidation-pack).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, purchase-price-allocation, closing-funds-flow-and-true-up, internal-controls-design, close-process-design, cash-flow-model-builder, holdco-consolidation-pack, corporate-legal:integration-management]
  feeds: [holdco-consolidation-pack, board-pack-builder, kpi-architecture, acquisition-strategy-and-sourcing, covenant-compliance-tracker, payroll-tax-compliance]
---

# Finance Integration: 100 Days and Synergy Scorecard

Produces the integration charter, a dated 100-day finance plan with owners and outputs, and a synergy scorecard that reconciles to the P&L. Audience: CEO and integration sponsor, board, lender (reporting continuity), auditor (opening balance sheet), and the earnout seller (shadow earnout calculation).

Principle: on Day 1 pay people, pay vendors, collect cash, keep bank access, keep invoicing running. Change nothing customer-facing in the first 30 days except remittance details.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to post-deal integration. Lenses firing by default: cash, value (synergy quality), tax (structure carry-over), people, stakeholders.

- **Continuity before synergy, and say so to the board.** Days 1-30 protect the revenue and cash base (signers, payroll, remittance); a quick-win cost cut that touches the customer-facing core risks the "golden goose" the price paid for. Running the target separately for a while is a decision to record, not a failure. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#post-merger-integration-in-three-phases))
- **Score synergies on cash, net of the cost to get them.** One-time integration cost lands before the saving; show cumulative cash spent against Banked run-rate and the payback month, and carry Identified-only items at zero in the consolidated forecast. A synergy that cannot be tied to a GL line and an owner stays Identified. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **Bridge on drivers so base-business drift is not credited as synergy.** If the target's base EBITDA falls (customer loss, price give-ups to win cross-sells) while synergies bank, the bridge must show both columns; the earnout shadow calculation breaks the same way if the seller's definition lets integration savings count. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#surprises-versus-volatility-in-a-rollup))
- **Centralize the control points, leave the local mechanics.** Treasury, close calendar, policies, signing limits and key controls move to the center early; local statutory filings, payroll and supplier relationships stay local until two or three closes prove the team. Spend more time with the local finance lead than feels necessary. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#post-acquisition-control-relationship-led-central-standards-local-execution))
- **Retention is the largest hidden synergy line.** Key-person and key-customer attrition erodes the underwriting faster than any cost item; tie retention pay to delivered milestones, not to closing, and track it next to the scorecard. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#retention-bonus-in-distress); [FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda))
- **Tax lens: carry the deal structure into Day 1.** Asset vs stock purchase, any step-up and the earnout's tax character set payroll-tax continuity, depreciation schedules and what the seller is taxed on; confirm the structure memo before the opening balance sheet is locked. Route to `ma-tax-structuring`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))

## When to use / when not

| Use | Route instead |
|---|---|
| Pre-close through Day 100 for a tuck-in or platform | Purchase accounting and opening balance sheet → `purchase-price-allocation` |
| Synergy tracking and Day-100 / 12 / 24-month reviews | Legal and HR integration workstreams → `corporate-legal:integration-management` |
| COA mapping and close alignment | Standing close design → `close-process-design` |
| Controls baseline | Full control framework → `internal-controls-design` |
| Cash from Day 1 | `cash-flow-model-builder` |
| Ongoing consolidation | `holdco-consolidation-pack` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Underwriting case: revenue, GM, EBITDA by quarter, years 1-5; synergy hypotheses | IC memo, `lmm-valuation-and-normalization` | Yes | STOP: the scorecard needs the locked baseline. |
| Closing date, structure (asset/stock), TSA terms | Agreement | Yes | STOP. |
| Target systems inventory: ERP, payroll, banks, benefits, insurance | Seller, QoE | Yes | List gaps; plan discovery in week 1. |
| Holdco COA, close calendar, policy manual | `CLIENT.md`, `accounting-foundation-setup` | Yes | Ask; offer `coa-design` reference there. |
| Key employee and customer lists | Seller, CRM | Yes | Flag retention plan as incomplete. |
| Earnout definitions | `loi-term-sheet-builder` | If any | Skip step 11 and say so. |

## Procedure

**Model routing:** Steps 7-8 (mapping tables, KPI pulls, scorecard roll-ups, reconciliation) are mechanical: Haiku subagent or script. Steps 1-6 and 9-12 (priorities, risk calls, trigger decisions) need the top model.

**Pre-close (T-30 to T-0)**
1. **Charter and governance.** Integration sponsor (CEO), integration lead (CFO or COO), finance lead; weekly 60-minute IMO meeting; RAID log; decision-rights matrix. *Check:* each workstream has a named owner and a date for its first output.
2. **Day-1 readiness checklist.** Authorized signers and bank access; first payroll funded under new ownership with tax IDs (asset purchase: successor-employer rules for the FICA wage base, IRC §3121(a)(1), and W-2 procedures per Rev. Proc. 2004-53; stock purchase: same EIN continues); benefits continuation (COBRA, 401(k) terminate pre-close or merge post); insurance (GL, workers' comp, cyber, D&O, key person); vendor payment run; customer letters (W-9, remittance); procurement cards. *Check:* a missed payroll or unfunded tax deposit on Day 1 is a zero-tolerance item; dry-run payroll before close.
3. **Remittance.** New account at acquirer's bank with sweep; keep seller accounts open 30-90 days and redirect ACH and lockbox. *Check:* all customer remittance addresses are mapped.

**Days 1-30: Stabilize**
4. **Cash and banks.** Open entity accounts, dual approval, positive pay, structure (operating, payroll, tax, collections); daily cash report; 13-week cash flow from Day 1 and weekly thereafter (`cash-flow-model-builder`). *Check:* cash position reconciles to bank daily for the first 30 days.
5. **Delegation of authority and vendor controls.** Payments > USD 5K two approvals; > USD 25K CEO/CFO [Est: set per client]; callback verification for bank detail changes (`payment-fraud-controls`). *Check:* DOA signed and loaded in the bank and AP system.
6. **Payroll and HR finance items.** Keep seller's payroll provider 90 days; worker classification review (3 years of back taxes plus penalties exposure); PTO accrual policy; retention bonuses at 6 and 12 months. *Check:* registers tie to GL and 941.
7. **Close calendar and opening balance sheet.** Align to the acquirer's close (BD5-8); first close under the seller's process with acquirer review; month-end package due BD3; provisional ASC 805 entries from `purchase-price-allocation`. *Check:* Day-30 trial balance ties to the closing balance sheet plus PPA entries.

**Days 31-60: Standardize**
8. **COA mapping and policies.** Map target GL to a 40-80 account reporting COA with entity and department/location dimensions before changing the source system; align revenue recognition, capitalization threshold (USD 2.5-5K), inventory valuation, reserves, accruals; quantify first-quarter GAAP conformity adjustments. *Check:* mapped TB equals source TB by account to USD 1.
9. **Controls baseline** (COSO 2013): cash controls, three-way match, JE approval, segregation of duties, ERP access, bank reconciliation by BD10, payroll register review; prioritized gap list. Systems rule: if the target is < 15% of holdco revenue and has < 10 finance FTE, keep its systems until the next fiscal year and report through consolidation mapping; otherwise plan a 3-9 month migration with year-end or quarter-end cutover. Never migrate ERP in the first 60 days. *Check:* gap list severity-rated with dates.
10. **Treasury and procurement.** Covenant and borrowing-base reporting (`covenant-compliance-tracker`, `lender-reporting-package`), tax distributions for pass-throughs, insurance and benefits consolidation; vendor overlap on top 20 vendors, 3-8% savings target on addressable spend [Est].

**Days 61-100: Integrate and optimize**
11. **Budget, KPIs, earnout shadow.** FY plan for the consolidated group; KPI scorecard (revenue, GM%, EBITDA, DSO, DPO, turns, backlog, churn, headcount) in `kpi-architecture`; monthly package with variance to underwriting; shadow earnout calculation monthly using contractual definitions. First fully integrated close by Day 90. *Check:* the package reconciles to the ledger.
12. **Day-100 review.** Synergy realization vs plan, retention check (key employees and customers), lessons log, ERP migration roadmap, audit scope for year one including opening balance sheet procedures, tax registrations and final-return responsibilities. *Check:* review memo presented to the board via `board-pack-builder`.

**Synergy scorecard (runs weekly to Day 100, monthly to month 24, quarterly to board)**
13. **Baseline at close.** Lock underwriting; list each hypothesis (owner, type, run-rate USD, timing, one-time cost, probability, evidence). Apply the Identified/Actioned/Banked rule and phasing priors in `references/synergy-scorecard.md`. Finance validates banked amounts; initiative owners do not.
14. **Reconcile to the P&L.** Bridge underwriting EBITDA → actual EBITDA with columns: base business, synergies banked, one-time costs, market and FX. *Check:* the bridge foots to reported EBITDA.
15. **Apply triggers** and run the post-deal reviews at 12 and 24 months (actual vs underwriting IRR; update buy-box priors in `acquisition-strategy-and-sourcing`).

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Cumulative EBITDA < 90% of underwriting, two consecutive quarters | Remediation plan within 30 days |
| < 75% of underwriting | Board review: hold, restructure, divest |
| Revenue synergies > 30-40% of total synergy value | Re-underwrite; haircut 50-100% |
| Banked < 50% of Actioned after 2 quarters | Execution review of owner and evidence |
| DSO up > 5 days vs pre-close | Collections intervention (`ar-credit-collections`) |
| First close later than BD15 by Day 90 | Escalate; resource gap |
| Key-employee attrition > 10% in 12 months | Retention plan reset |
| ERP migration proposed before Day 60 | Reject |
| Target < 15% of holdco revenue and < 10 finance FTE | Keep systems to next fiscal year |
| One-time integration costs | Budget 1.0-1.5x run-rate cost synergies [Est] |

## Formulas

- Achievement % = actual TTM EBITDA ÷ underwriting TTM EBITDA
- Banked % = Banked ÷ Identified; Actioned % = Actioned ÷ Identified
- DSO cash release = ΔDSO days ÷ 365 × annual revenue
- Net synergy = banked run-rate − one-time costs ÷ amortization years
- Procurement savings = addressable spend × 3-8% [Est]
- Cost synergy at month 12 = 50% × target (prior); at month 24 = 90-100%

**Worked example** (USD K, quarter 2 post-close) [Calc]. Scorecard: Identified 1,800; Actioned 1,200 (66.7% of Identified); Banked 650 (36.1% of Identified; 54.2% of Actioned). Revenue synergies 450 of 1,800 = 25.0% of total: below the 30-40% flag. Underwriting TTM EBITDA 2,600 (base 2,000 + synergies 600). Quarter 1: actual 2,300 = **88.5%**. Quarter 2 bridge: base business 1,880 + banked synergies 400 = **2,280** = **87.7%** of underwriting. Two consecutive quarters under 90% triggers a remediation plan within 30 days; the 75% board-review threshold is not hit (floor USD 1,950K). Working-capital lever: DSO down 5 days on USD 20,000K revenue releases 5 ÷ 365 × 20,000 = USD 274K one-time cash.

## Deliverable

1. **Headline:** `Q2 post-close TTM EBITDA USD 2.28M = 87.7% of underwriting (USD 2.60M); second consecutive quarter below 90%: remediation plan due in 30 days. Banked synergies USD 0.65M of USD 1.80M identified.`
2. Integration charter, RAID log, decision-rights matrix.
3. Day-1 checklist with status, 100-day plan with owners and dates, COA mapping table, control baseline matrix.
4. Synergy scorecard workbook (Identified/Actioned/Banked), EBITDA bridge, KPI dashboard, shadow earnout calculation.
5. Day-100 review memo and 12/24-month post-deal reviews. All items `proposed`/status-labeled.
6. Metrics: Day-1 incidents (target 0), DSO change (≤ +5 days), first close day, % vendors on holdco terms, control deficiencies closed by Day 100, key-employee attrition < 10%.

## Red flags

- Seller's controller leaves at close with undocumented processes (require 90-day transition in the SPA).
- Missed payroll tax deposits; ERP migration in first 60 days; customers told late.
- Nobody owns cash on Day 1; synergies counted at announcement; one-time costs untracked.
- Revenue synergies > 30-40% of value; integration team disbanded before month 12.
- Closing balance sheet and ledger do not tie on Day 30.

## Common mistakes

- Using "70% of mergers fail" as a fact. The sourced figure is narrower: McKinsey (2004) found almost 70% of mergers in its database missed expected revenue synergies, while about 60% delivered planned cost synergies almost totally.
- Letting the initiative owner declare a synergy banked.
- Harmonizing benefits mid-year instead of at open enrollment.
- Changing customer remittance and invoicing in month one.
- Forgetting the earnout shadow calculation until the seller disputes.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Weekly to Day 100 | IMO, RAID, synergy scorecard | Integration lead; CFO |
| Monthly to month 24 | Scorecard, bridge, shadow earnout | Controller; CFO |
| Quarterly | Board scorecard | CEO and CFO |
| Day 100, 12, 24 months | Reviews and lessons | CFO |

## Sources

- McKinsey Quarterly, "Where mergers go wrong" (2004), https://www.mckinsey.com/capabilities/m-and-a/our-insights/where-mergers-go-wrong : revenue-synergy and cost-synergy outcomes in McKinsey's database. Excerpt-level verification only; read the article before quoting numbers to a client.
- COSO Internal Control: Integrated Framework (2013); IRC §3121(a)(1); Rev. Proc. 2004-53; ASC 805.
- Research: `research/03-mna.md` §2.9-2.10; PMI-Stack pmi-plan-generator (GitHub) for workstream structure. Priors marked [Est] are practitioner ranges. HBR 2011 and Bain "most deals fail" statistics were not verified and are not used.
