---
name: services-rate-card-realization
description: >-
  Builds the services rate card from loaded cost, utilization and target margin, then measures billable
  utilization, pricing/billing/collection realization, effective rate, leverage, WIP age and project margin, with
  fixed-fee estimating buffers and annual rate-review rules. Use when a user says "rate card", "billing rates",
  "utilization", "realization", "effective rate", "WIP", "write-offs", "fixed fee vs hourly", "project margin", or
  "are we pricing our consultants right". Not for loaded-cost computation (use headcount-cost-modeling), revenue
  recognition on fixed-fee work (revenue-recognition-606), collections (ar-credit-collections), or price
  increases to existing clients (price-increase-playbook).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, headcount-cost-modeling, client-context-setup, revenue-recognition-606, pricing-economics]
  feeds: [price-increase-playbook, ar-credit-collections, board-pack-builder, kpi-architecture, fractional-engagement-os]
---

# Services Rate Card and Realization

Produces the rate card by role (from break-even rate to target rate, checked against the market), the monthly utilization and realization dashboard by person, project and client, the fixed-fee estimating rule, and the WIP discipline that turns hours into cash. Audience: managing partner or CEO, CFO, practice leads; also a buyer's QoE team testing services-margin quality. Applies equally to a fractional-CFO practice (see `fractional-engagement-os` for engagement scope).

The governing principle: **a rate is only a price if it is realized.** Standard rate × hours is a wish; billed and collected dollars are the revenue.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to services pricing and realization. Lenses firing by default: value, cash, people (delivery and sales). No tax bullet: sales tax on services is routed to `sales-use-tax-compliance`.

- **Read the leak to find the lever.** A low pricing realization points to discounting and the deal desk, a low billing realization to estimating and delivery write-offs, and a low collection realization to client terms; raising the rate card fixes none of them, and a higher card on a firm giving away 20% of it only raises the discount. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium); [FW](../../resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions))
- **Services cash lags profit by WIP plus receivables.** Revenue booked on hours is cash only after billing and collection; compute days of WIP and DSO per client and favor milestone or advance billing for large fixed-fee work, since a growing firm funds its own unbilled time. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#working-capital-requirement-for-project-based-work); [FW](../../resources/secret-cfo/FRAMEWORKS.md#marginal-working-capital-per-1-of-sales))
- **Utilization alone pays for underpriced work.** Managers measured on billable hours keep staff busy on low-rate or write-off-prone work; set targets on yield and effective rate beside utilization, and compare each manager's utilization with their yield before rewarding the first. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#tiered-profitability-targets))
- **Whoever scopes a fixed fee owns the overrun.** A fee priced by sales and delivered by someone else lets the seller keep the win and the firm absorb the loss; have the delivery lead sign the hours estimate and see overruns on that lead's engagement margin. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contract-costing-sanity-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#long-cycle-sales-review-and-pipeline-accountability))
- **Read utilization over a rolling quarter.** One month of bench time after a project ends, or a PTO spike, is timing; a rolling three-month dip in yield on the same clients is performance. Trigger a rate or scope review on the trend by client, not a single month. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf); [FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check))

## When to use / when not

| Use | Route instead |
|---|---|
| Setting or reviewing billing rates by role | Fully loaded cost per hire, comp benchmarks → `headcount-cost-modeling` |
| Utilization, realization and effective-rate reporting | Collections cadence, DSO, write-off policy → `ar-credit-collections` |
| T&M vs fixed fee vs retainer decision | ASC 606 revenue pattern of a fixed-fee contract → `revenue-recognition-606` [unverified at primary source: fasb.org not reachable from this environment] |
| Project margin, overruns, scope-change control | Raising rates on existing clients → `price-increase-playbook` |
| Discounted proposals and rate exceptions | `discount-governance-deal-desk` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Fully loaded annual cost by role (salary, taxes, benefits, equipment, allocated direct overhead) | `headcount-cost-modeling`, payroll (Gusto), GL | Yes | STOP. Do not use a salary multiple as a stand-in unless labeled `[Est]` and the user accepts it. |
| Time entries by person, project, client with billable flag and date | PSA / timesheet (Harvest, Toggl, QBO Time, Replicon) | Yes | STOP. Utilization cannot be computed from invoices. |
| Invoices, write-offs, credit memos, cash receipts by project | AR sub-ledger, GL | Yes for realization | Deliver utilization and effective rate only; mark realization "Not produced". |
| Standard rates and rate-card history | Price list, SOWs | Yes | STOP for realization against standard. |
| Available hours policy (holidays, PTO) | HR policy | Yes | Default 1,800-1,850 `[Est]`; confirm with HR. |
| Fixed-fee estimates and actual hours by project | PSA, proposals | Yes for estimating accuracy | Mark "Not produced". |
| Market rate evidence (win/loss, GSA CALC+ for government exposure, BLS OEWS) | Public sources, sales | Optional | Label the rate-card comparison `[Est]`. |

## Procedure

**Model routing:** Steps 1-3, 6 (time and invoice joins, metric computation, WIP aging) are mechanical: script or Haiku subagent. Steps 4, 5, 7, 8 (target margin, pricing model choice, fixed-fee buffer, rate decision) need the top model.

1. **Define available hours.** 2,080 less holidays and PTO, commonly 1,800-1,850 `[Est]`. Use the same denominator for everyone in a role. *Check:* available hours × headcount reconciles to HR's capacity file.
2. **Compute core metrics monthly** per person, role, project, client:
   - billable utilization = billable hours ÷ available hours;
   - pricing realization = billed revenue ÷ (billable hours × standard rate); the gap is write-downs and discounts;
   - billing realization = invoiced ÷ billed-eligible WIP; the gap is write-offs of unbilled time;
   - collection realization = cash collected ÷ invoiced;
   - yield = collected ÷ standard value = product of the three;
   - effective rate = revenue ÷ total billable hours;
   - leverage = junior hours ÷ senior hours.
   *Check:* the three realizations multiply to yield; Σ project revenue = GL services revenue within 0.5%.
3. **Compute break-even and target rates by role.** Break-even rate = loaded cost ÷ (available hours × target utilization). Target rate = loaded cost ÷ (available hours × target utilization × (1 − target margin)). *Check:* the loaded cost used ties to payroll plus benefits plus allocated direct overhead; margin target is the CFO's.
4. **Compare to market.** Check the target rate against win/loss, competitor quotes, and where relevant GSA CALC+ rates (https://buy.gsa.gov/pricing/) and BLS OEWS. A target rate [unverified at primary source: bls.gov and buy.gsa.gov not reachable from this environment] far above market means the cost base or the utilization assumption is wrong, not that the market is wrong. *Check:* each rate has an evidence source.
5. **Choose the pricing model per engagement.** T&M for undefined scope; fixed fee when estimating accuracy is within ±15% on the last 10 comparable projects; retainer for recurring access; value or outcome pricing only with a measurable outcome and a cap. *Check:* the estimating-accuracy statistic is computed, not asserted.
6. **Estimate fixed-fee work.** Hours × loaded cost per billable hour, plus a 15-25% risk buffer on hours `[Est]`, then divide by (1 − target margin). Require a change-order clause with a billing trigger. *Check:* actual vs estimate tracked weekly; overruns beyond 20% trigger a scope conversation, not silent absorption.
7. **Manage WIP.** Bill monthly or on milestones; WIP older than 45 days is at risk; unbilled WIP above 10% of monthly revenue signals billing discipline failure. Write-offs need a named approver and a reason code. *Check:* WIP aging ties to the balance sheet unbilled-receivable or contract-asset line.
8. **Annual rate review.** Increase rates 3-6% on new engagements `[Est]`; step legacy clients up via `price-increase-playbook`. Re-run Step 3 with current loaded cost and the realized utilization (not the target).
9. **Tie-out** with `deliverable-tieout-review`; list "Not checked".

## Decision rules & thresholds

Benchmarks carry source and year. Reported by SPI Research, 2026 Professional Services Maturity Benchmark (covering 2025): average billable utilization 66.4%, down from 68.9% in 2024 [unverified at primary source: deltek.com and certinia.com not reachable; SPI Research report not opened], the lowest SPI has recorded; high-performance organizations 75.0% versus 64.9% for others; best-practice target 80%+ for Level 5 firms (SPI via Deltek/Certinia summaries, searched 2026-12-07; confirm in the report). Role targets and realization thresholds below are practitioner heuristics `[Est]`.

| Metric | Healthy | Flag | Source |
|---|---|---|---|
| Firm billable utilization | 70-75% (SPI HPO 75.0%, 2025) [unverified at primary source: SPI Research report not opened (deltek.com not reachable)] | < 65% (below SPI average 66.4%) or > 85% sustained | SPI 2026; burnout and no sales capacity above 85% `[Est]` |
| Partner / principal utilization | 30-50% | < 20% | `[Est]` |
| Senior manager | 55-65% | < 45% | `[Est]` |
| Consultant / staff | 70-80% | < 60% | `[Est]` |
| Overall realization (law, accounting) | 85-92% | < 85% | `[Est]` |
| Project gross margin, consulting | 40-50%+ | < 30% | `[Est]` |
| Rate card vs loaded cost | 2.5-3x loaded cost, 3.0-3.5x direct hourly pay | < 2.2x loaded cost | `[Est]` |
| Fixed-fee overruns > 20% | on < 25% of projects | on ≥ 25% of projects | `[Est]` |
| Unbilled WIP | < 10% of monthly revenue; < 45 days old | above either | `[Est]` |

| Condition | Action |
|---|---|
| Effective rate < break-even target rate for 3 months | Reprice new work, cut discounts, or reduce delivery cost; do not wait for year-end |
| Utilization high, realization low | Underpricing or scope creep: audit write-downs by reason code |
| Utilization low, realization high | Capacity problem: sales pipeline or hiring ahead of demand |
| Many clients below blended break-even rate | Client-level repricing list for `price-increase-playbook` |

## Formulas

- **Billable utilization** = Billable hours ÷ Available hours.
- **Pricing realization** = Billed ÷ (Billable hours × Standard rate). **Collection realization** = Collected ÷ Invoiced. **Yield** = Collected ÷ Standard value.
- **Effective rate** = Revenue ÷ Billable hours. **Leverage** = Junior hours ÷ Senior hours.
- **Break-even rate** = Loaded cost ÷ (Available hours × Target utilization).
- **Target rate** = Loaded cost ÷ (Available hours × Target utilization × (1 − Target margin)).
- **Required utilization** at a given realized rate r: Loaded cost ÷ (Available hours × r × (1 − Target margin)).
- **Fixed fee** = Hours × (1 + buffer) × Loaded cost per billable hour ÷ (1 − Target margin).

**Worked example** (USD, FY26, one consultant) [Calc], verified in Python. Loaded cost 150,000; available hours 1,800; target utilization 70%; target margin 40%.
Break-even rate = 150,000 ÷ (1,800 × 0.70) = **USD 119.05**. Target rate = 119.05 ÷ 0.60 = **USD 198.41**.
Actual: 1,260 billable hours (70.0% utilization) at standard rate USD 210: standard value USD 264,600. Pricing realization 93% → billed USD 246,078; collection 97% → collected USD 238,696; yield **90.2%**. Effective rate = 246,078 ÷ 1,260 = **USD 195.30**, below the USD 198.41 target. Margin on billed = 1 − 150,000 ÷ 246,078 = **39.0%** (target 40%).
To hit 40% at USD 210 with 93% pricing and 97% collection realization (realized rate USD 189.43), utilization must be 150,000 ÷ (1,800 × 189.43 × 0.60) = **73.3%**.
Fixed fee: 420 estimated hours × 1.20 buffer = 504 hours × USD 119.05 = USD 60,000 cost ÷ 0.55 (45% target margin) = **USD 109,091**.

## Deliverable

1. **Verdict first:** `Effective rate USD 195.30 vs target USD 198.41; yield 90.2%; utilization 70.0% vs SPI 2025 average 66.4% [unverified at primary source: SPI Research report not opened (deltek.com not reachable)]. Margin 39.0% vs 40% target [Calc]. Largest leak: 7% pricing write-downs on three fixed-fee projects.`
2. **Rate card by role:** loaded cost | break-even | target | proposed | market evidence | tag.
3. **Dashboard:** utilization, realization (three parts), yield, effective rate, leverage by person, role, project, client.
4. **Project margin report** with estimate vs actual hours and change orders billed.
5. **WIP aging** and write-off log with approver.
6. **Annual rate review memo.**
7. **Files:** `Rate-Card-and-Realization.xlsx` (formulas live) and memo; `proposed`.
8. **Not checked:** e.g., "Subcontractor margin excluded"; "Non-billable internal projects not categorized".

## Red flags

- Realization below 85%.
- Utilization above 85% for months (burnout, no capacity for selling or quality).
- Partners below 20% billable.
- Many clients with effective rates below blended break-even.
- Fixed-fee overruns above 20% on more than a quarter of projects.
- Unbilled WIP above 10% of monthly revenue or older than 45 days.
- Write-offs approved by the person who did the work.
- Standard rate unchanged for 3+ years while loaded cost rose.

## Common mistakes

- Using total hours, not billable hours, in the effective-rate denominator.
- Setting the rate card from salary multiples without checking realized utilization.
- Measuring utilization against 2,080 hours instead of true available hours.
- Pricing fixed fee on best-case hours with no risk buffer or change-order clause.
- Treating write-downs as a billing problem when they are a pricing or scoping problem.
- Counting subcontractor hours in utilization.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Weekly | WIP aging, unbilled hours by project | Practice lead; billing |
| Monthly | Utilization, realization, effective rate, project margin | Controller prepares; CFO reviews |
| Annually (Q4) | Rate card, loaded cost, market check | CFO; managing partner approves |

## Sources

- SPI Research, 2026 Professional Services Maturity Benchmark (2025 data; utilization 66.4%, 68.9% in 2024) [unverified at primary source: deltek.com not reachable] https://www.deltek.com/en-gb/learn/reports/spi-research ; Certinia analysis https://www.certinia.com/blog/analyzing-the-2026-spi-research-professional-services-maturity-benchmark-report/ (summary figures; confirm in the report).
- GSA CALC+ labor rates https://buy.gsa.gov/pricing/ ; BLS OEWS https://www.bls.gov/oes/ (market checks; verify current).
- FASB ASC 606-10-25-27 to 25-37 (over-time recognition; fixed-fee) via `revenue-recognition-606`. [unverified at primary source: fasb.org not reachable from this environment]
- Research corpus: `research/05-pricing-profit-wc.md` §2.6. Role utilization targets, realization thresholds, 15-25% buffer and rate multiples are practitioner heuristics `[Est]`.
