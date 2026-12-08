---
name: customer-product-profitability
description: >-
  Computes customer and SKU profitability after cost-to-serve and capital charge, builds the Kaplan whale curve,
  runs an ABC-lite or time-driven cost allocation, classifies customers by action (reprice, re-engineer, migrate,
  exit) using avoidable cost, and screens SKUs for rationalization with demand-transfer assumptions. Use when a
  user says "which customers are unprofitable", "whale curve", "cost to serve", "customer profitability", "SKU
  rationalization", "should we fire this customer", "activity-based costing", or "contribution margin by segment".
  Not for list-to-pocket leakage (pocket-price-waterfall), inventory policy (inventory-optimization), SaaS
  cohorts (private-equity:unit-economics), or segment reporting disclosures (technical-accounting-memo).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, pocket-price-waterfall, client-context-setup, fpa-analyst, close:close]
  feeds: [price-increase-playbook, discount-governance-deal-desk, inventory-optimization, holdco-capital-allocation, board-pack-builder]
---

# Customer and Product Profitability

Produces customer-level and SKU-level profit after cost-to-serve and capital charge, the whale curve showing where cumulative profit peaks and how much the unprofitable tail destroys, and an action list that uses avoidable cost rather than fully allocated margin. Audience: CEO, CFO, sales and operations leaders; holdco CEO testing a portfolio company's customer concentration and quality; a buyer's QoE team.

The governing principle: **decide on contribution after avoidable cost, not on fully allocated margin, and never allocate overhead by revenue.** Revenue-based allocation hides exactly the cost-to-serve differences this analysis exists to find.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to customer and product profitability. Lenses firing by default: value, cash, people, stakeholders (a buyer's quality-of-earnings team). No tax bullet: this analysis informs commercial terms, not a tax position.

- **Order the actions by reversibility.** Repricing at renewal and re-engineering service are two-way doors; exiting a customer is one-way and loses the acquisition cost already sunk. Run the ladder reprice, re-tier, migrate, then exit, and exit only after the avoidable-cost test. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#value-leakage-case-against-blanket-cuts); [FW](../../resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions))
- **The capital charge turns slow payers negative.** A customer with positive CM1 and 75 days to pay can be negative after the charge; show cash collected per customer beside margin so sales sees terms as a discount. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker); [FW](../../resources/secret-cfo/FRAMEWORKS.md#single-late-paying-customer-diagnosis))
- **Value lens: cost-to-serve before price.** A negative customer usually has a fixable driver (small orders, custom specs, free support hours); change order minimums, service tiers and pass-through of freight first, and route price to `price-increase-playbook` and `pocket-price-waterfall` only for what remains. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium); [FW](../../resources/secret-cfo/FRAMEWORKS.md#unit-economics-three-levels-and-seven-step-costing-routine))
- **Check the stranded overhead after the exit.** Fixed cost does not leave with the customer; re-run the whale curve with the exits applied, since remaining customers then carry more overhead and the next tail appears. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#overhead-sized-to-the-sustainable-base))
- **Whoever owns the loss-making account argues for revenue allocation.** Set the drivers and rates in finance, have operations sign the driver data, and pay account managers on contribution after cost-to-serve so the allocation is not a negotiation. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#sales-commission-design-from-the-sales-model); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Concentration and tail quality are what a buyer reads.** A customer above a tenth of revenue with below-median margin lowers the quality of revenue a buyer or lender pays for; show the top customers' CM-CTS beside their share, with the plan to move them. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist))

## When to use / when not

| Use | Route instead |
|---|---|
| Rank customers or SKUs by profit after cost-to-serve | Why pocket prices differ across similar customers → `pocket-price-waterfall` |
| Whale curve and ABC-class segmentation | Stocking, EOQ, safety stock, E&O reserves → `inventory-optimization` |
| Reprice, re-engineer, migrate or exit a customer | Executing the repricing → `price-increase-playbook` |
| SKU rationalization with demand-transfer estimates | Segment disclosure under ASC 280 → `technical-accounting-memo` [unverified at primary source: fasb.org not reachable from this environment] |
| Portfolio-level keep-fix-sell for business units | `holdco-capital-allocation` |
| SaaS customer LTV and CAC | `private-equity:unit-economics` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Revenue by customer and SKU, trailing 12 months, reconciled to GL | ERP/billing, QBO sales by customer | Yes | STOP. List missing fields. |
| Direct costs by customer or SKU: COGS, freight, commissions, payment processing, returns, warranty | GL, ERP, AP | Yes | STOP for CM1; list the missing cost lines. |
| Cost pools (customer service, order processing, warehouse, delivery, collections, onboarding, account management) with annual cost and headcount | GL by department, payroll | Yes | STOP for cost-to-serve; deliver CM1 only and mark CM-CTS "Not produced". |
| Activity driver volumes per customer (orders, lines, deliveries, tickets, hours, returns, collection touches) | ERP, ticketing, CRM | Yes (at least 3 drivers) | Use the available drivers and list the unmeasured pools as unallocated, never as zero. |
| AR balances and days-to-pay by customer; inventory attributable | AR sub-ledger, ERP | Yes for capital charge | Exclude the capital charge and say so. |
| Cost of funds | `cost-of-capital`, `CLIENT.md` | Yes | Ask. |
| Avoidability assessment for each cost pool | Operations, finance | Yes before any exit decision | STOP exit recommendations. |

## Procedure

**Model routing:** Steps 1-4 and 6 (revenue and cost joins, driver rates, allocation, ranking, curve) are mechanical: script or Haiku subagent writing to disk. Steps 5, 7, 8, 9 (driver choice, avoidability, action calls, SKU judgment) need the top model.

1. **Scope and reconcile.** Revenue by customer (or SKU) for trailing 12 months. *Check:* Σ revenue = GL revenue within 0.5%; unmatched revenue shown as "Other/unassigned".
2. **Direct costs to CM1.** Revenue − COGS − variable fulfillment − commissions − processing fees − freight − returns/credits − warranty = CM1. *Check:* Σ CM1 = GL gross margin less variable selling costs.
3. **ABC-lite cost-to-serve** (full method in `references/abc-lite-method.md`). Use 4-6 pools, drivers from systems you already have, and rate = pool cost ÷ driver volume. Where staff time varies by activity, use time-driven ABC (Kaplan and Anderson, HBR Nov 2004): capacity cost rate = department cost ÷ practical capacity in minutes; assign by time equations (for example 3 min per order line + 25 min per special-handling event + 15 min per return). Practical capacity is commonly 80-85% of theoretical `[Est]`. *Check:* allocated cost = 100% of each pool (unallocated idle capacity shown separately).
4. **Capital charge.** (AR + inventory attributable) × cost of funds. AR carrying cost = revenue × days-to-pay ÷ 365 × cost of funds. Slow payers lose margin. *Check:* AR days by customer tie to the aging report.
5. **Compute CM-CTS** = CM1 − cost-to-serve − capital charge. Rank, plot the **whale curve**: customers ordered from most to least profitable on the x-axis, cumulative profit on the y-axis. It rises to a peak above 100% of total profit, then falls as the unprofitable tail erodes it. *Check:* the last point of the curve equals total CM-CTS; the peak and the number of customers at the peak are reported.
6. **ABC classes.** A = top 20% of customers, B = next, C = remainder, plus "negative". Report share of revenue, share of profit, share of cost-to-serve per class. *Check:* class totals sum to the whole.
7. **Find the drivers of unprofitability.** Cluster by channel, size, industry, product mix. Typical causes: small orders, custom specs, high-touch service, deep discounting, long terms, high returns. *Check:* each unprofitable customer carries one primary driver and the evidence.
8. **Apply the avoidable-cost test before any exit.** Recompute contribution using only avoidable cost pools (cost that disappears if the customer leaves within 12 months: headcount that can be redeployed or cut, freight, handling). A customer with positive CM1 but negative fully allocated margin lowers profit if dropped unless the allocated cost goes away. Order of actions: reprice (surcharges, minimum order, freight charge, tiered service levels) → re-engineer (self-service, EDI, standard pallets) → migrate to a lower-cost channel → exit, only when contribution after avoidable cost is negative after repricing attempts and there is no strategic value (reference customer, anchor volume). *Check:* each action row shows the avoidable cost, the evidence, and an owner.
9. **SKU rationalization** (below). 
10. **Report ladder.** Revenue → variable cost → CM1 (product contribution) → direct segment costs → CM2 (segment contribution) → allocated shared costs (shown separately, below the line) → EBITDA. *Check:* allocations never pushed above CM2.
11. **Tie-out** with `deliverable-tieout-review`; list "Not checked".

**SKU rationalization.** (a) Score each SKU: revenue, CM$, CM% after cost-to-serve (handling, carrying cost 20-30% of inventory value per year `[Est]`, complexity), sales trend, attach or halo role, substitutability, contractual necessity. (b) Candidates: the bottom 20-30% of SKUs delivering under 5% of revenue with negative CM-CTS and no halo. (c) Estimate demand transfer to substitutes (30-70% `[Est]`; measure on past discontinuations). (d) Net annual impact = −lost CM on non-transferred volume + carrying-cost savings + complexity savings; inventory release is a one-time cash item. (e) Staged exit: stop reordering, sell through, liquidate, release reserve. (f) Track SKU count, inventory USD, turns, fill rate, margin. *Check:* the net impact shows the transfer-rate sensitivity at 30%, 50% and 70%.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Whale-curve peak > 100% of total profit | Normal shape (Kaplan: roughly 15-20% of customers generate 100%+ of profit in virtually every study, via HBS summary [unverified at primary source: hbswk.hbs.edu not reachable; secondary summary]); the tail size is the finding |
| Customers with negative CM-CTS | Reprice before exit; report share of customers (15-30% in distribution is reported as common `[Est]`; no primary source verified) |
| Negative fully allocated margin, positive contribution after avoidable cost | Keep; reprice or cut cost-to-serve |
| Negative contribution after avoidable cost, repricing refused, no strategic value | Exit with a transition plan |
| Customer > 10% of revenue and CM-CTS below the median | Reprice at renewal; concentration + low margin is the worst case |
| Overhead allocated by revenue | Reject the analysis; rebuild with drivers |
| Unallocated cost pools > 30% of cost-to-serve | The result is directional; label every figure `[Est]` |
| SKU transfer rate unknown | Show 30/50/70% cases; do not report a single net impact |

### Secret CFO playbook additions
- **Decide on contribution, report on absorption.** Accept or drop orders, SKUs, shifts and customers on incremental revenue and cost (contribution margin); use absorption only for inventory valuation and capacity sanity, because it rewards producing for stock and pricing from cost. Map each cost to its attachment level (unit, batch, line, shift, time) and set the contribution hurdle high enough to cover fixed cost and capital intensity. Size overhead to the recurring base and treat overhead that protects revenue already sold as a cost of doing business. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#overhead-sized-to-the-sustainable-base)

## Formulas

- **CM1** = Revenue − COGS − variable selling and fulfillment costs.
- **Cost-to-serve** = Σ over pools (driver units for the customer × pool rate); **pool rate** = Pool cost ÷ total driver units.
- **TDABC capacity cost rate** = Department cost ÷ practical capacity (minutes); **activity cost** = rate × minutes from the time equation.
- **Capital charge** = (AR + inventory) × cost of funds; **AR carrying cost** = Revenue × days-to-pay ÷ 365 × cost of funds.
- **CM-CTS** = CM1 − CTS − Capital charge.
- **Cumulative profit %** at rank k = Σ_{i≤k} CM-CTS_i ÷ Σ_all CM-CTS.
- **Contribution after avoidable cost** = CM1 − avoidable CTS − capital charge.
- **SKU net impact** = −CM lost × (1 − transfer rate) + carrying cost × inventory + complexity savings.

**Worked example** (USD thousands, TTM Q3 FY26, 10 customers) [Calc], verified in Python. Cost-to-serve: USD 0.9K per order (blended handling, support, returns). Capital charge: revenue × days-to-pay ÷ 365 × 10%.

| # | Revenue | CM1 | Orders | CTS | AR days | Capital | CM-CTS | Cumulative |
|---|---|---|---|---|---|---|---|---|
| 1 | 2,400 | 816 | 60 | 54 | 45 | 29.6 | 732.4 | 732.4 |
| 2 | 1,800 | 594 | 50 | 45 | 45 | 22.2 | 526.8 | 1,259.2 |
| 3 | 1,500 | 480 | 80 | 72 | 60 | 24.7 | 383.3 | 1,642.6 |
| 4 | 1,200 | 360 | 120 | 108 | 60 | 19.7 | 232.3 | 1,874.8 |
| 5 | 1,000 | 280 | 150 | 135 | 75 | 20.5 | 124.5 | 1,999.3 |
| 6 | 800 | 240 | 200 | 180 | 90 | 19.7 | 40.3 | **2,039.6** |
| 7 | 600 | 156 | 180 | 162 | 90 | 14.8 | −20.8 | 2,018.8 |
| 8 | 400 | 120 | 160 | 144 | 75 | 8.2 | −32.2 | 1,986.5 |
| 9 | 200 | 50 | 140 | 126 | 100 | 5.5 | −81.5 | 1,905.1 |
| 10 | 100 | 22 | 120 | 108 | 120 | 3.3 | −89.3 | 1,815.8 |

The curve peaks at **USD 2,039.6K = 112.3%** of total profit (USD 1,815.8K) after six customers; the four negative customers destroy **USD 223.8K**. Avoidable-cost test, assuming 40% of CTS is avoidable: customer 7 = 156 − 64.8 − 14.8 = **+76.4** (keep, reprice); customer 8 = **+54.2** (keep); customer 9 = 50 − 50.4 − 5.5 = **−5.9**; customer 10 = 22 − 43.2 − 3.3 = **−24.5** (exit candidates after repricing). Fully allocated margin would have flagged all four.

SKU example: revenue USD 200K, CM 30% (USD 60K); 50% demand transfers at the same CM → lost CM 30K; inventory USD 120K × 25% carrying = 30K saved; complexity savings 15K → net **USD +15K per year** `[Est]`, plus one-time cash release of up to USD 120K less liquidation loss. At 30% transfer lost CM is 42K (net +3K); at 70% it is 18K (net +27K).

TDABC rate: department cost USD 240,000; capacity 5 FTE × 1,800 h × 60 × 80% = 432,000 minutes → USD 0.556 per minute; a 12-minute order = **USD 6.67**.

## Deliverable

1. **Verdict first:** `Cumulative profit peaks at 112.3% of total after the top 6 of 10 customers; 4 customers lose USD 223.8K after cost-to-serve (TTM Q3 FY26). Two of the four clear contribution after avoidable cost: reprice, do not exit [Calc/Est].`
2. **Customer waterfall** to CM-CTS per customer; whale-curve chart (`advisory:dashboard` for rendering).
3. **ABC class table.**
4. **Action list:** customer or SKU | driver of loss | action (reprice, re-engineer, migrate, exit) | avoidable cost evidence | USD impact | owner | date.
5. **SKU rationalization list** with transfer-rate sensitivity.
6. **Allocation method page:** pools, drivers, rates, unallocated amount.
7. **Files:** `Customer-Product-Profitability.xlsx` (formulas live), memo; `proposed`.
8. **Not checked:** list (for example "Shared-production cost not split"; "Strategic value unscored").

## Red flags

- Overhead allocated by revenue.
- Deleting SKUs or customers without checking avoidable cost.
- Cross-customer shared production ignored, so exit savings are overstated.
- The unprofitable customer is the reference logo that wins other deals.
- Whale curve built on gross margin only, with cost-to-serve omitted.
- Cost-to-serve rates from a single pool applied to all customers regardless of activity.
- Capital charge omitted while AR days differ by 30+ days across customers.
- Exit decision made on one year of data without checking trend.

## Common mistakes

- Treating the whale curve as a firing list.
- Using fully allocated cost to decide exits.
- Allocating on drivers that are not causal (revenue, headcount).
- Ignoring pricing and terms as levers before exit.
- Mixing time periods across revenue, cost pools and AR balances.
- Calling an ABC-lite result precise: report the unallocated share and the driver data quality.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Annually (and on M&A integration) | Full rebuild of pools, drivers, whale curve | FP&A prepares; CFO reviews |
| Semi-annually | Refresh rates and customer ranking; action tracker | FP&A; head of sales and operations |
| Before renewals of top-20 customers | Customer P&L one-pager | Account owner; CFO |

## Sources

- Cooper, R. and Kaplan, R.S., "Profit Priorities from Activity-Based Costing," Harvard Business Review, May-June 1991 (origin of the cumulative profitability curve).
- Kaplan, R.S. and Narayanan, V.G., "Measuring and Managing Customer Profitability," Journal of Cost Management, Sept/Oct 2001, pp. 5-15 (whale curve; citation confirmed 2026-12-07 via secondary reference list; the article text was not opened). The "top 20% generate 150-300% of profit" and "15-20% of customers generate 100%+" statements are secondary summaries that differ: quote neither without reading the article.
- Kaplan, R.S. and Anderson, S.R., "Time-Driven Activity-Based Costing," HBR, Nov 2004.
- Kaplan HBS Working Knowledge, "A balanced scorecard approach to measure customer profitability" https://hbswk.hbs.edu/archive/a-balanced-scorecard-approachto-measure-customer-profitability
- Method detail: `references/abc-lite-method.md`. Research corpus: `research/05-pricing-profit-wc.md` §2.7. Carrying cost 20-30%, transfer rates 30-70% and the 15-30% unprofitable-customer share are `[Est]` heuristics.
