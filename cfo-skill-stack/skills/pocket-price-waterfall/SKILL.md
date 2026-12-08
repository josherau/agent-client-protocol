---
name: pocket-price-waterfall
description: >-
  Builds the list-to-pocket price waterfall by customer and SKU (on-invoice discounts, rebates, early-pay
  discounts, freight absorbed, credits, free services, cost of terms), ties it to GL net revenue, ranks pocket-price
  dispersion, and sizes recoverable leakage with root causes and owners. Use when a user says "pocket price",
  "price waterfall", "where is our margin leaking", "net price by customer", "rebate leakage", "invoice price vs
  net price", or "why is realized price below list". Not for approval matrices (discount-governance-deal-desk),
  rebate accounting under ASC 606 (revenue-recognition-606) [unverified at primary source: ASC codification login-only; fasb.org unreachable], or full customer cost-to-serve (customer-product-profitability).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, revenue-recognition-606, fpa-analyst]
  feeds: [discount-governance-deal-desk, customer-product-profitability, price-increase-playbook, gross-margin-bridge, board-pack-builder]
---

# Pocket Price Waterfall

Produces the transaction-level walk from list price to the price the company actually keeps, by customer and SKU, reconciled to the general ledger, with a ranked leakage list and the root cause behind each gap. Audience: CEO/CFO and head of sales deciding where to tighten discounts and rebates; also a buyer's QoE team testing revenue quality.

The governing principle: **invoice price is not realized price.** Marn and Rosiello's price-waterfall framing (HBR, 1992) exists because most firms measure only invoice price while a material share of margin leaks after the invoice.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to pocket price. Lenses firing by default: value, cash, people (who controls each leak), tax (taxability of billed extras).

- **Rank leaks by recoverable contribution, not by size.** A leak is worth fixing when the increment carries margin and the fix does not push volume away; list recoverable leakage by CM$ and by who can change it, and rank by CM$ per hour of effort. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions); [FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium))
- **Off-invoice leakage is a governance gap, not a pricing problem.** A discount is visible and approved; free freight, rebates and extended terms leak unseen; the first fix is authority and visibility, before any price move. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Payment terms and rebate timing are cash price.** Terms creep and year-end rebate accruals move cash and a P&L true-up; put early-pay discounts and extended terms into the waterfall at their cash cost, and test whether the rebate pays for growth. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker); [FW](../../resources/secret-cfo/FRAMEWORKS.md#negative-working-capital-and-marginal-cash-economics))
- **A leak fixed is a reference price reset.** Moving the lowest-pocket customers toward the band can lose them, or prompt requests from their peers; test the volume-loss case and any MFN exposure before sizing the saving. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Pay and authority shape the leaks.** Reps on bookings at list discount freely, and credit memos with no reason code accumulate; set the owner per leak (sales, service, logistics) and a threshold for escalation. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#sales-commission-design-from-the-sales-model); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Tax lens: taxability of billed extras.** Separately billed freight, services or handling can be taxable or not by state and by how the invoice is built; check before restructuring charges. Route to `sales-use-tax-compliance`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))

## When to use / when not

| Use | Route instead |
|---|---|
| Realized price is below list and nobody can say where | Who may approve which discount → `discount-governance-deal-desk` |
| Rebate, freight, credit-memo and terms leakage by customer | Accounting for rebates and variable consideration → `revenue-recognition-606` |
| Same-size customers pay very different net prices | Full cost-to-serve and whale curve → `customer-product-profitability` |
| Preparing a price-increase target list | Increase execution → `price-increase-playbook` |
| Margin moved and the question is price vs mix vs cost | `gross-margin-bridge` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Invoice lines: list price (price book), invoiced price, discount codes, quantity, customer, SKU, date | ERP / billing (NetSuite, QBO sales detail, Stripe, Chargebee) | Yes | STOP. List the missing fields. Do not estimate list price from averages. |
| Rebate and incentive accruals and settlements by customer | Rebate sub-ledger, GL accrual accounts | Yes if rebates exist | STOP for the rebate step; deliver the invoice-level waterfall only and mark rebates "Not produced". |
| Credit memos, returns, allowances with reason codes | AR sub-ledger | Yes | STOP. |
| Early-pay discounts taken, payment dates | Cash application | Yes if terms offer discounts | Exclude and flag. |
| Freight/delivery absorbed, free services, unbilled time | Freight AP, PSA/time system | Optional | Mark `Not produced`; leakage understated. |
| COGS per unit and cost-to-serve rate | `close:*` output, `customer-product-profitability` | Required for pocket margin | Deliver pocket price only. |
| Standard terms and cost of funds | Contracts, `CLIENT.md` | Yes for cost of terms | Ask; do not default to a rate. |
| GL net revenue for the period | Closed trial balance | Yes | STOP. The reconciliation cannot be completed. |

## Procedure

**Model routing:** Steps 1-3 (joins, column build, reconciliation) are mechanical: script or Haiku subagent writing to disk. Steps 4-7 (peer-band judgment, root cause, actions) need the top model.

1. **Fix the unit of analysis.** Transaction line is best; customer-SKU-month is the fallback. State the period (trailing 12 months, plus the latest quarter). *Check:* line count and unit totals tie to the sales register.
2. **Build the waterfall columns** per line, in this order:
   list price → on-invoice discounts (volume, customer-type, promo, order size) → **invoice price** → rebates accrued → early-pay discounts taken → freight/delivery absorbed → credits, returns, allowances → free services and unbilled work → cost of terms → **pocket price**.
   Cost of terms = invoice × (days beyond standard terms ÷ 365) × cost of funds. It is an analytic item, not a GL line. *Check:* each column has a source account or report named.
3. **Reconcile to the GL.** Σ(invoice − rebates − early-pay − credits) must equal GL net revenue within ±0.5%. Freight absorbed and free services reconcile to their expense accounts. *Check:* unexplained difference listed with amount, month and next step; never plugged.
4. **Compute pocket price and pocket margin.** Pocket margin = pocket price − COGS − cost-to-serve per unit. *Check:* Σ(pocket margin × units) agrees with customer-level margin in `customer-product-profitability` when both exist.
5. **Build the pocket-price band.** Scatter: x = volume, y = pocket price per unit, one point per customer within a SKU family. Compute the coefficient of variation (CV) of pocket price within each volume tier. *Check:* tiers have ≥8 customers; otherwise report the range, not CV.
6. **Size recoverable leakage.** For each customer below the 25th-percentile pocket price of its volume tier: gap = (P25 − customer pocket price) × annual units. Recoverable = gap × realization factor 25-50% `[Est]` (practitioner heuristic; calibrate on the client's last renewal cycle). *Check:* gaps sum to a stated total; the realization factor is shown, not hidden.
7. **Root-cause every top-20 gap** into one of: rep discretion; stale contract; rebate not tied to growth; unbilled extras; terms creep; credit memos from service failure; freight policy. Assign owner and date.
8. **Fix list** (propose, do not execute): tighten authority (→ `discount-governance-deal-desk`); convert rebates to growth-based tiers; charge freight and expedites; bill scope creep; enforce minimum order; remove stale exceptions at renewal. Rebate design changes that alter variable consideration go to `revenue-recognition-606` first.
9. **Tie-out** with `deliverable-tieout-review`; list "Not checked".

## Decision rules & thresholds

| Condition | Status | Action |
|---|---|---|
| Waterfall reconciles to GL within ±0.5% | Green | Proceed |
| Reconciliation gap 0.5-2.0% | Amber | Report with the gap; trace by month before sizing leakage |
| Gap > 2.0% | Red | Stop sizing; the data cannot support a dollar claim |
| Credit memos > 2-3% of revenue `[Est]` | Flag | Reason-code analysis; service-quality owner |
| Pocket price CV within a volume tier > 15-20% `[Est]` | Flag | Peer-gap targeting (Step 6) |
| Off-invoice leakage ≥ on-invoice discount | Flag | Governance gap: discounts are visible, leakage is not |
| Customer pocket margin < 0 after cost-to-serve | Escalate | `customer-product-profitability` before any action |
| Rebate accrual true-up at year-end > 1% of revenue | Flag | Accrual method review with `revenue-recognition-606` |

List-to-pocket gap is client-specific. A 20-40% gap is often cited for industrial and distribution `[Est]`; do not quote it to a client as a benchmark.

Data-sufficiency rules for the peer band:

| Customers in tier | Method |
|---|---|
| ≥ 8 | P25 and CV |
| 4-7 | Median and range; no CV |
| < 4 | Compare to price-book segment price; label `[Est]` |
| Product is custom or quoted per job | Waterfall by job margin, not peer band |

## Formulas

- **Invoice price** = List × (1 − Σ on-invoice discount %).
- **Pocket price** = Invoice − Rebates − Early-pay discounts − Freight absorbed − Credits/returns − Free services − Cost of terms (all per unit).
- **Leakage % of list** = (List − Pocket) ÷ List; split into on-invoice % and off-invoice %.
- **Cost of terms** = Invoice × (Actual DSO − Standard terms days) ÷ 365 × Cost of funds.
- **Pocket margin** = Pocket price − COGS − Cost-to-serve (per unit); **%** = ÷ Pocket price.
- **Peer gap $** = (P25 pocket price of tier − customer pocket price) × annual units.
- **CV** = standard deviation ÷ mean of pocket price within a tier.

**Worked example** (USD per unit, one SKU, trailing 12 months) [Calc], verified in Python:

| Step | USD | Note |
|---|---|---|
| List price | 100.00 | Price book |
| On-invoice discount 12% | −12.00 | Invoice price 88.00 |
| Rebate 3% of invoice | −2.64 | Accrual sub-ledger |
| Early-pay discount 1% × 60% take rate | −0.53 | Cash application |
| Freight absorbed | −2.00 | Freight AP |
| Credits 1.5% of invoice | −1.32 | Reason-coded |
| Free services | −1.20 | PSA unbilled |
| Cost of terms: 88.00 × 30 ÷ 365 × 9% | −0.65 | Analytic |
| **Pocket price** | **79.66** | Leakage 20.34% of list: 12.00 on-invoice + 8.34 off-invoice |

COGS 58.00 and cost-to-serve 4.50 give pocket margin **USD 17.16 (21.5%)**. A customer at pocket price 71.50 against a tier P25 of 78.00 buying 12,000 units: gap = 6.50 × 12,000 = **USD 78,000**; recoverable at 25-50% = **USD 19,500-39,000** `[Est]`.

## Deliverable

1. **Verdict first:** `Realized price is 79.7% of list across the top-20 (USD 79.66 vs 100.00 per unit, TTM Q3 FY26); 8.34 of the 20.34-point gap is off-invoice and untracked. Recoverable leakage USD 0.9-1.8M [Est, 25-50% realization].`
2. **Waterfall chart** per top-20 customer (use `advisory:dashboard` for rendering) and a portfolio waterfall.
3. **Leakage table:** customer | list-to-pocket gap % | USD gap vs tier P25 | root cause | action | owner | date.
4. **Reconciliation page:** waterfall total vs GL net revenue, difference, explanation.
5. **Dispersion page:** pocket-price band scatter, CV by tier.
6. **Files:** `Pocket-Price-Waterfall.xlsx` (formulas, not hardcodes) and 1-page memo, both `proposed`.
7. **Not checked:** e.g., "Rebate accrual adequacy not tested"; "Unbilled services not captured for customers X-Y".

House style applies: currency, units, period on every figure; `[Data]/[Calc]/[Est]`.

## Red flags

- Reps and finance report invoice price only; no one owns off-invoice leakage.
- Rebates paid on volume already achieved (no growth hurdle) or accrued at a rate that is trued up in Q4.
- Same-volume customers with pocket prices more than 20% apart.
- Credit memos concentrated in a few customers or in the last 5 days of a quarter.
- Early-pay discounts taken after the discount deadline and not clawed back.
- Unbilled time and materials, or free expedites, that never reach AR.
- Cost of terms ignored while DSO drifts 10+ days beyond contract terms.

## Common mistakes

- Starting from the GL instead of the invoice line: GL revenue is already net, so the waterfall cannot be built backward without the price book.
- Excluding rebates because they settle after year-end; accrue them in the period of the sale.
- Counting recoverable leakage at 100%; some of the gap is real mix, service level or strategic value.
- Treating a low-pocket-price customer as a firing candidate before cost-to-serve is known; pass to `customer-product-profitability`.
- Mixing currencies without converting to the functional currency first; FX goes to `gross-margin-bridge`.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Quarterly (top-20 monthly if leakage is material) | Rebuild waterfall, reconcile to GL | FP&A / controller prepares; CFO reviews |
| Before each price increase and contract renewal cycle | Refresh peer bands and target list | CFO with head of sales |
| Annual | Rebate program review | CFO, CRO; accounting policy via `revenue-recognition-606` |

## Sources

- Marn, M. and Rosiello, R., "Managing Price, Gaining Profit," HBR, Sept-Oct 1992 (price waterfall) https://pages.charlotte.edu/wp-content/uploads/sites/868/2014/12/ManagingPrice.pdf
- McKinsey, "Bringing discipline to pricing" https://www.mckinsey.com/capabilities/growth-marketing-and-sales/our-insights/bringing-discipline-to-pricing
- FASB ASC 606-10-32-5 through 32-9 (variable consideration, price concessions, rebates); verify current codification. [unverified at primary source: fasb.org not reachable from this environment]
- Research corpus: `research/05-pricing-profit-wc.md` §2.2. The 25-50% realization factor, 2-3% credit-memo and 15-20% CV thresholds are practitioner heuristics, not published benchmarks: calibrate on client history.
