---
name: spend-and-vendor-optimization
description: >-
  Builds the spend cube from AP, card and expense data, classifies it, finds savings by lever (demand reduction,
  consolidation, competitive bid, renegotiation, off-contract and duplicate vendors), runs the RFx and renewal
  negotiation playbook, and keeps a savings register where only GL-verified savings count. Use when a user says
  "cut vendor spend", "spend analysis", "vendor consolidation", "RFP for insurance or freight", "renegotiate contracts",
  "tail spend", "savings tracker", or "procurement policy". Not for SaaS licenses and shelfware (saas-spend-audit),
  payment terms and discounts (ap-terms-and-early-pay), reviewing contract legal terms (commercial-legal:vendor-agreement-review),
  or discretionary budget zeroing (zero-based-budget-review).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, close:categorize, commercial-legal:vendor-agreement-review, commercial-legal:renewal-tracker]
  feeds: [saas-spend-audit, ap-terms-and-early-pay, zero-based-budget-review, annual-budget, board-pack-builder, quality-of-earnings]
---

# Spend & Vendor Optimization

Produces the spend cube (supplier × category × business unit × time), the Pareto and tail analysis, an opportunity pipeline by lever with owner and timing, a contract and renewal calendar, and a savings register in which only savings that reach the general ledger are counted. Audience: CFO, CEO, department heads, and a buyer or lender who will test whether claimed cost savings are in run-rate EBITDA.

The governing principle: **a saving is real only if the GL shows it against a defined baseline.** Quotes, rate cards and "negotiated discounts" are pipeline, not savings. The register separates cost reduction, cost avoidance and one-time items so avoidance never inflates an EBITDA bridge.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to supplier spend. Lenses firing by default: value (cost lever), cash, risk (concentration), people. No tax bullet: this skill sets purchasing levers; deductibility timing is routed elsewhere.

- **Squeezing a critical supplier is a risk decision.** A price cut on a sole-source or hard-to-replace vendor trades margin for fragility: a squeezed supplier cuts service or fails, and consolidation raises switching cost. Rate each category on replaceability before choosing price over spec or volume levers. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#critical-supplier-rescue-structure); [FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Terms are cash; extending them is not a saving.** A longer payment term releases cash once and reverses if the vendor prices it back or tightens terms; show the cash release separately from hard savings, and test early-pay discounts against the funding rate. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#supplier-terms-and-ap-as-a-cash-symptom); [FW](../../resources/secret-cfo/FRAMEWORKS.md#procure-to-pay-discipline))
- **Reduce demand before negotiating price.** Specification, quantity and usage cuts compound with any later rate cut, so negotiate the reduced volume, and cut by lever and category, not by an across-the-board percentage that starves the lines that earn money. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#value-leakage-case-against-blanket-cuts); [FW](../../resources/secret-cfo/FRAMEWORKS.md#owned-versus-on-loan-budgets-proper-zbb))
- **Pay buyers on realized savings.** A buyer paid on the negotiated discount has reason to start from an inflated quote; pay out only after the six-month realization audit against the GL, and pay budget owners a share of realized demand cuts so they do not hide slack. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#savings-baseline-test))
- **Set the re-bid trigger in the contract file.** Record the price index or market move, the expiry 120 days out and the supplier performance miss that reopens the sourcing decision, so renewals are decisions rather than auto-renewals. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#inflation-pass-through-mechanisms); [FW](../../resources/secret-cfo/FRAMEWORKS.md#eight-moves-for-tech-and-ai-spend))

## When to use / when not

| Use | Route instead |
|---|---|
| Spend analysis across AP, card and expense | SaaS license and shelfware audit → `saas-spend-audit` |
| RFP/RFQ for insurance, freight, telecom, merchant processing, PEO, benefits broker | Legal review of the contract text → `commercial-legal:vendor-agreement-review`, `commercial-legal:saas-msa-review` |
| Renewal negotiation prep, leverage map | Renewal date tracking → `commercial-legal:renewal-tracker` |
| Procurement policy and approval thresholds | Delegation-of-authority matrix → `internal-controls-design` |
| Savings tracking that must tie to P&L | Terms, discounts, card rebates → `ap-terms-and-early-pay` |
| Question is "which budget lines can we zero" | `zero-based-budget-review` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| 12-24 months of all payments: AP, card, expense reimbursements, payroll-adjacent vendors (PEO, benefits) | ERP/QBO, Ramp/Brex/Mercury, expense tool | Yes | STOP. Spend from POs only misses most of the spend. |
| Vendor master with legal name, TIN, address, payment method | ERP, W-9 file | Yes | Proceed with fuzzy matching; flag that TIN dedupe was not possible. |
| Category taxonomy (UNSPSC or a custom 2-3 level) | Client or default in `references/negotiation-playbook.md` | Yes | Propose a default and get approval before classifying. |
| Contract list: vendor, annual value, term, renewal date, notice period, auto-renew, uplift clause | Contracts, `commercial-legal:renewal-tracker` | Yes for the renegotiation phase | List vendors above the materiality line (default USD 25K/yr) with no contract on file. |
| Usage or volume data per top category (units, hours, miles, seats) | Operations | Preferred | Price-only analysis; flag demand-side levers as "Not assessed". |
| GL baseline: prior-year actual by account and cost center | GL | Yes for the savings register | STOP the register. A saving needs a baseline. |
| Related-party vendor list | Owners, `client-context-setup` | Yes | Ask. Related-party vendors are excluded from savings claims and flagged. |

## Procedure

**Model routing:** Steps 1-4 (extraction, dedupe, classification, Pareto) are mechanical: Haiku subagent or script with fuzzy matching and a rules table. Steps 5-9 (lever selection, bids, negotiation, savings validation) need the top model.

1. **Extract and consolidate.** Union all payment sources; normalize vendor names; dedupe by TIN, then by fuzzy name plus address. Card and AP payments to the same vendor combine. *Check:* total spend ties to GL expense + COGS + capex purchases + prepaid within the stated tolerance; exclusions (payroll, taxes, debt service, intercompany, distributions) listed.
2. **Classify to the taxonomy.** Top 80% of spend by hand or rule-assisted; tail by rule. Target ≥90-95% classified. *Check:* uncategorized spend ≤10%; every vendor above USD 25K has a category and an owner.
3. **Pareto and tail.** Expect ~80% of spend in ~20% or fewer of the vendors; the tail often holds 60-80% of the vendor count for ~20% of spend `[Est]`. Tail rule: vendors under USD 5K/yr go to card or a preferred-vendor catalog. *Check:* Pareto chart reproduces from the register.
4. **Find opportunities** by category:
   - Fragmentation: ≥3 vendors in the same category with different unit prices.
   - Price variance for the same item across business units or locations.
   - Off-contract and maverick buys; duplicate vendors by TIN.
   - Contract expiries inside 120 days.
   - Usage vs need (demand management).
   Typical SMB categories: PEO/payroll and benefits broker, insurance (broker RFP every ~3 years), telecom, software (→ `saas-spend-audit`), freight, facilities, professional fees, merchant processing, fuel/fleet, uniforms, MRO supplies, marketing agencies.
5. **Pick the lever and size it.** Ranges (practitioner, `[Est]`; lower for lean SMBs already managed by the owner): demand reduction/specification change 5-15%; consolidation and volume leverage 3-10%; competitive bid with ≥3 vendors 5-15% first time; incumbent renegotiation 3-8%; GPO/cooperative contracts; insource/outsource; process fix. *Check:* each pipeline row has spend, lever, savings % with `[Est]`, USD, effort, timing, owner, and confidence.
6. **Run the sourcing event** (RFx) when the pipeline row justifies it (rule of thumb: annual spend ≥ USD 100K and a credible alternative exists). Spec the requirement; invite ≥3; scorecard weights price 40-60% with quality, risk, service the rest; BAFO; award; contract with CPI-capped uplift, SLAs with credits, termination rights, benchmark or most-favored clause; ramp plan. Data pack and leverage map in `references/negotiation-playbook.md`. Legal text → `commercial-legal:vendor-agreement-review`. *Check:* scoring sheet stored; award rationale documented; conflicts and related-party interest disclosed.
7. **Renegotiate incumbents.** Sequence: signal an RFP (credible alternative) → request a revised quote → trade term for price (multi-year for a lower rate only with termination rights) → escalate to executive sponsors → close before the notice date, never at the deadline. Targets: price, uplift cap ≤ CPI or 3-5%, price lock, true-down rights (±10-20%), payment terms (net 45-60), SLA credits, removal of auto-renew or a 90-day reminder duty. *Check:* signed amendment on file; register updated; renewal calendar alerts at 120/90/60 days before the notice deadline.
8. **Savings accounting** (the CFO rule: only count savings that hit the GL). Classes:
   - **Cost reduction (hard):** (prior price − new price) × actual volume, visible in the GL against baseline.
   - **Cost avoidance (soft):** vs budget or a vendor's proposed increase; reported but never added to EBITDA.
   - **One-time:** credits, rebates, refunds; excluded from run-rate.
   Net the cost to achieve (consultants, exit fees, severance, switching). Audit realization at 6 months. *Check:* each register line has a GL account and period; Σ hard savings in-year equals the GL variance explanation after volume adjustment.
9. **Governance.** Purchasing policy: PO required above USD 5K `[Est]`; three quotes above a set threshold (e.g., USD 25K); preferred-vendor list; new-vendor onboarding (W-9 and TIN match, certificate of insurance, security review for data access); contract owner named; approvals per the delegation matrix. Tooling (Ramp, Bill, Coupa, Procurify) via `finance-stack-selector`. *Check:* every new vendor has a W-9, an owner and a category before first payment.
10. **Stage only.** Savings, bids and renewals are `proposed` until signed. Nothing is cancelled, awarded or paid without approval. Run `deliverable-tieout-review` on the savings bridge before it goes to lender, board or buyer.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| >10% of spend uncategorized | Fix classification before any savings claim |
| Category with ≥3 vendors and >15% price spread | Consolidate and bid |
| Contract renewal inside 120 days, annual value ≥ USD 50K | Start renegotiation now; no exceptions |
| Auto-renew with uplift >5% or uncapped | Negotiate cap ≤ CPI or 3-5%; or terminate |
| Vendor >10% of a category and single-source | Do not bid blind; build a second source first |
| Savings claim with no GL line or baseline | Reclassify as pipeline or avoidance |
| Related-party vendor | Arm's-length test; exclude from savings; disclose |
| Multi-year prepay with a vendor of questionable solvency | Reject or require escrow/refund rights |
| Same vendor paid by card and AP at different prices | Consolidate pricing; enforce one channel |
| Vendors under USD 5K/yr > 40% of vendor count | Tail program: card and catalog |
| Realized hard savings < 70% of plan at 6 months | Root-cause (volume, leakage, scope creep); reset forecast |

## Formulas

- **Pareto share** = cumulative spend ÷ total spend, vendors ranked descending.
- **Hard savings** = (baseline unit price − new unit price) × actual units, measured at GL level.
- **Savings % of addressable spend** = hard savings ÷ addressable spend.
- **Net savings** = gross savings − cost to achieve (amortize one-time costs over the contract term).
- **In-year realization** = annualized savings × months in effect ÷ 12.
- **Merchant processing effective rate** = total fees ÷ card volume. Switch value = volume × (current rate − target rate).
- **Price-variance spread** = (max unit price − min unit price) ÷ min unit price.

**Worked example** (USD, annualized) [Calc]:

| Category | Annual spend | Lever | Savings % [Est] | Savings |
|---|---|---|---|---|
| Freight | 1,200,000 | Competitive bid | 8% | 96,000 |
| Insurance | 600,000 | Broker RFP | 5% | 30,000 |
| Professional fees | 500,000 | Renegotiate | 4% | 20,000 |
| Software | 900,000 | `saas-spend-audit` rightsizing | 15% | 135,000 |
| Merchant processing | 312,000 (12.0M volume × 2.60% blended) | Interchange-plus re-bid at 2.20% | 12.8% | 48,000 (12,000,000 × 0.40%) |
| **Total** | **3,512,000** | | **9.4%** | **329,000** |

In-year effect: freight bid effective 1 April = 96,000 × 9 ÷ 12 = **USD 72,000** hard savings in FY26; the remaining USD 24,000 is FY27 run-rate. If the freight bid costs USD 15,000 in consultant fees, net first-year freight saving = 72,000 − 15,000 = USD 57,000. Only the USD 329,000 that clears a GL baseline after 6 months is reported to the lender as run-rate savings; the rest stays pipeline.

## Deliverable

1. **Verdict line first:**
   > `USD 329K/yr (9.4% of USD 3.51M addressable spend) identified across 5 categories [Est ranges]; USD 72K lands in FY26 after a 1 April freight award. <N>% of vendors by count hold <M>% of spend (tail) [Data: fill from the client's Pareto].`
2. **Spend cube workbook:** supplier, category, BU, month; classification coverage; Pareto; tail.
3. **Opportunity pipeline:** category | spend | lever | savings % | USD | effort | timing | owner | confidence | status.
4. **RFx pack** per sourcing event: spec, invitation list, scoring sheet, award memo.
5. **Contract and renewal calendar** with alert dates (120/90/60) and notice deadlines.
6. **Savings register:** class (hard/avoidance/one-time), baseline, GL account, in-year and annualized USD, cost to achieve, realization audit at 6 months.
7. **Not checked:** e.g., "No usage data: demand levers not assessed", "Related-party vendors excluded".
Files: `Spend-Cube.xlsx` (formulas live), `Savings-Register.xlsx`. Labeled `proposed`. House style applies.

## Red flags

- Reported savings that cannot be found in the GL.
- Many vendors under USD 5K/yr; >10% of spend uncategorized.
- Same vendor on card and AP at different prices.
- Contracts auto-renewing with uncapped increases or a 90-day notice nobody calendared.
- Multi-year prepay with a vendor of doubtful solvency; uncapped usage-based overages.
- "Price protection" that excludes add-ons; non-solicit clauses blocking alternatives.
- Procurement decisions by an employee with an undisclosed interest in the vendor.
- Savings that disappear because quality or volume fell.

## Common mistakes

- Counting cost avoidance in an EBITDA bridge.
- Bidding without a credible alternative (a bid with no walk-away is theatre).
- Chasing a 5% saving on a USD 30K vendor while a USD 500K category sits unreviewed.
- Closing the negotiation at the deadline rather than 60-90 days before it.
- Applying large-company savings percentages to a lean SMB budget the owner already trimmed.
- Skipping legal review of indemnity, liability caps and data terms in the rush to price.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Monthly | Spend cube refresh, uncategorized %, new-vendor review | Controller |
| Monthly | Savings register tie to GL | Controller prepares; CFO signs |
| Quarterly | Contract calendar review; pipeline | CFO and department heads |
| Annual | Top-20 vendor benchmark; insurance, telecom, merchant processing, benefits re-bid every 2-3 years | CFO |
| 6 months after each award | Realization audit | CFO |

## Sources

- UNSPSC taxonomy: https://www.unspsc.org
- Savings classification (hard vs soft) follows standard procurement practice; the "only GL-verified savings count" rule is the CFO standard in `research/05-pricing-profit-wc.md` §2.15 and §2.17.
- IRS TIN Matching and W-9 collection (Form W-9; IRC §6109): https://www.irs.gov — verify current.
- Savings percentage ranges are practitioner estimates `[Est]` from the research corpus and were not independently verified.
