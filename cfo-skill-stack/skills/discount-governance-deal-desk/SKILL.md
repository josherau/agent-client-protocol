---
name: discount-governance-deal-desk
description: >-
  Designs the discount approval matrix, margin and price floors, give-get rules, non-price term triggers, deal
  scoring and deal-desk operating cadence, and tests whether discounting actually buys wins. Use when a user says
  "discount approval", "deal desk", "margin floor", "price floor", "reps are discounting", "end-of-quarter
  discounts", "approval matrix", "give-get", or "discount leakage". Not for measuring existing leakage by customer
  (use pocket-price-waterfall), commissions tied to margin (sales-comp-margin-design), contract legal terms
  (commercial-legal:review), or SaaS cohort economics (private-equity:unit-economics).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, pricing-economics, pocket-price-waterfall, client-context-setup, revenue-recognition-606]
  feeds: [sales-comp-margin-design, price-increase-playbook, board-pack-builder, kpi-architecture]
---

# Discount Governance and Deal Desk

Produces the control system for price concessions: who may approve which discount and which non-price term, the floor below which no deal closes without the CFO, the give-get rule, a deal score, and the weekly and monthly reporting that shows whether discounts earn wins. Audience: CEO, CFO, CRO and the deal desk; also a buyer's QoE team testing revenue quality.

The governing principle: **discount authority follows deal margin, not deal size, and approvals must be fast enough that reps do not route around them** (SLA 24 hours; 4 hours for small deals).

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to discount control. Lenses firing by default: value, cash, tax (taxability), people, risk.

- **Compare deals on cash-adjusted pocket price.** A deal at 10% off with net 90 and a free onboarding month can be worse than 15% off paid annually in advance; score every concession in the same currency (discount, free periods, payment terms, usage caps) before the approval band is set. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker); [FW](../../resources/secret-cfo/FRAMEWORKS.md#subscriber-cash-lifecycle-versus-cac-payback))
- **Reps cluster at the cliff, and the approver owns what sits just under it.** Authority bands create a pile of deals just below each limit; the manager who approves up to a limit owns the error under it, so move the band edges when more than a fifth of deals sit at one and report that cluster by approver. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Today's discount becomes the next renewal's price.** A concession granted to one account sets its renewal baseline and, through MFN clauses and talk between buyers, the reference price for others; write the get as a term that expires, and index renewals so the discount does not roll forward unchanged. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#inflation-pass-through-mechanisms))
- **Value lens: price the cost-to-serve the deal triggers.** Free ramp periods, custom terms and uncapped usage bring fixed onboarding and support cost the floor may not hold; test the deal's contribution including those, and check the inputs were priced on today's costs, not stale ones. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contract-win-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#contract-costing-sanity-check))
- **Tax lens: concessions can change the taxable base.** Free months, bundled credits and moves from list to usage pricing can change what is taxable, and where, in states that tax software or digital goods; route to `sales-use-tax-compliance` before a new concession type is added to the price book. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Side letters are the revenue-quality risk.** An unwritten concession or side agreement undermines revenue recognition and what a buyer's quality-of-earnings team will accept; require every non-price term in the CRM record, and test closed deals against signed contracts each quarter. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#balance-sheet-fraud-scan); [FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist))

## When to use / when not

| Use | Route instead |
|---|---|
| Setting or tightening approval authority and floors | Where leakage already sits by customer → `pocket-price-waterfall` |
| Quarter-end discount clustering; "blank check" quoting | Paying reps on margin → `sales-comp-margin-design` |
| Non-price terms (payment terms, free months, MFN, uncapped usage) | Legal review of the redlines → `commercial-legal:review` |
| Does discounting raise win rate? | Required lift for a cut → `pricing-economics` |
| Revenue accounting for free periods, renewal discounts, rebates | `revenue-recognition-606` |
| SaaS NRR/CAC payback by cohort | `private-equity:unit-economics` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Price book: list, standard terms, by product and segment | ERP, CPQ, `CLIENT.md` | Yes | STOP. No list means no discount can be measured. |
| Variable cost and cost-to-serve per unit by product | `pricing-economics`, `customer-product-profitability` | Yes for floors | STOP for floor setting. Do not copy another client's CM%. |
| 12+ months of closed deals: list, net price, discount %, reason, terms, competitor, won/lost, rep, close date | CRM (HubSpot, Salesforce), CPQ | Yes for the win-rate test and baseline | Deliver the matrix design only; mark the effectiveness test "Not produced". |
| Current approval policy and any delegations of authority | Policy docs, `internal-controls-design` | Optional | Treat as "none" and say so. |
| Compensation plan | HR/sales ops | Optional | Note the interaction risk (revenue-only commissions defeat the matrix). |

## Procedure

**Model routing:** Steps 1, 5, 7 (baseline pulls, deal-desk log, KPI report) are mechanical: script or Haiku subagent. Steps 2-4, 6, 8 (floors, matrix calibration, scoring weights, win-rate interpretation) need the top model.

1. **Baseline.** From the closed-deal history compute: average and median discount, % of deals above each authority band, discount by rep, segment and quarter-week (weeks 1-12), win rate by discount band. *Check:* deal count and revenue tie to the CRM closed-won report and to billings within 1%.
2. **Set floors from cost, not from habit.** Price floor = (variable cost + cost-to-serve) ÷ (1 − minimum CM%). Minimum CM% by product class is set by the CFO from the client's own margin structure (practitioner starting points: software 40%+, services 25-30% `[Est]`). Add a segment minimum price. *Check:* floor × units ≥ variable cost × units + required contribution; maximum allowed discount % = 1 − floor ÷ list.
3. **Calibrate the approval matrix** to client margin. Starting template (illustrative, `[Est]`):

| Discount off list | Approver | SLA |
|---|---|---|
| 0-10% | Rep, within guardrails | none |
| 10-20% | Sales manager | 4 hours |
| 20-30% | VP Sales and Finance (deal desk) | 24 hours |
| > 30%, or below floor price / CM floor | CFO or CEO | 48 hours |

   Recut the bands so that the top band starts at the floor-derived maximum discount. *Check:* no band permits a price below floor without the CFO.
4. **Non-price triggers** require approval regardless of discount: payment terms beyond net 45, free months or ramp, uncapped usage, MFN, custom liability or indemnity, termination for convenience, rebates, price holds over 12 months, non-standard acceptance. Rev-rec-relevant terms (free periods, renewal discounts that may be a material right under ASC 606-10-55-41 to 55-45, rebates as variable consideration) route to `revenue-recognition-606` before signature. *Check:* each trigger has a named approver. [unverified at primary source: fasb.org not reachable from this environment]
5. **Give-get rule.** Every concession is paired with a get (longer term, prepay, volume commitment, faster payment, annual vs monthly billing, reference, case study). Value the get: for example, net-30 instead of net-60 on USD 900,000 is worth 900,000 × 30 ÷ 365 × 9% = USD 6,658 at a 9% cost of funds. *Check:* the deal-desk record shows concession USD, get USD, and net.
6. **Deal score** (0-100, deal desk tool or spreadsheet). Starting weights `[Est]`, recalibrate each quarter to realized margin:

| Component | Weight | Scoring |
|---|---|---|
| Deal CM% vs floor | 35 | 0 at floor, full at floor + 15 points |
| Discount vs approved band | 20 | full if inside band, 0 if two bands over |
| Term and prepay (give-get value) | 15 | scaled to get ÷ concession |
| Non-price terms clean | 15 | −5 each non-standard term |
| Strategic value (logo, lighthouse, expansion path) | 10 | requires written rationale |
| Competitive evidence (named competitor, quote) | 5 | |

   Score ≥ 75 auto-approve within band; 50-74 deal desk review; < 50 CFO. *Check:* score reproduces from the record; back-test on the last 20 closed deals.
7. **Operating rhythm.** Instrument CRM with required fields (discount %, reason code, terms, competitor) and auto-routing. Weekly 30-minute deal desk reviews all deals over threshold and reason-code patterns. Quotes expire at 30 days. First-year discounts revert in year 2 unless re-earned. *Check:* zero approvals by chat without a CRM record.
8. **Does discounting buy wins?** Quarterly, compute win rate by discount band (need ≥ 30 decided deals per band). If win rate is flat across bands (spread under ~5 points, intervals overlapping), discounting is not buying wins: tighten the top two bands. *Check:* counts, win rates and intervals shown; do not infer from fewer than 30 deals.
9. **Tie-out** with `deliverable-tieout-review`; list "Not checked".

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Net price below floor | CFO approval only; record the strategic reason in writing |
| > 20% of deals at max rep or manager authority | Bands too loose or reps clustering at the cliff; tighten and add the next band |
| Discount depth rises in the last 2 weeks of the quarter by > 5 points vs weeks 1-10 | Quarter-end discounting; hold approval authority to the manager band for the last 2 weeks |
| Win rate flat across discount bands | Tighten; discounts are leakage |
| Renewal discount granted to a customer with no churn signal | Reject unless a get is recorded |
| Average discount rising 3 quarters running at constant win rate | Escalate to CRO and CFO |
| Same rep at floor 3 or more times in a quarter | Coaching and comp review (→ `sales-comp-margin-design`) |

External benchmarks, all weak, none authoritative, tag `[Est]` and recalibrate to the client (see `references/benchmarks-2024-2026.md`):
a vendor-reported 2026 median B2B SaaS deal discount near 12% off list, SMB deals 3-6% [unverified at primary source: vendor report; primary report not opened], 25% or less associated with the highest LTM ARR growth in one PE-firm-cited study (SBI), and McKinsey's finding that SaaS vendors in a 10-30% "mid-discount" cluster grew revenue per customer about 4% per quarter. None was traced to a primary dataset in this build.

## Formulas

- **Price floor** = (VC + CTS) ÷ (1 − min CM%). **Max discount %** = 1 − Floor ÷ List.
- **Deal CM%** = (Net price − VC − CTS) ÷ Net price.
- **Required volume lift** for discount d at list CM% m = d ÷ (m − d).
- **Discount leakage $** = Σ (List − Net) × Units.
- **Price realization** = Net ÷ List (or pocket ÷ list from `pocket-price-waterfall`).
- **Win rate by band** = Won ÷ (Won + Lost); Wilson 95% interval for the test in Step 8.
- **Concession net** = Concession $ − Get $.

**Worked example** (USD per unit, 1,000 units) [Calc], verified in Python. List 120.00, variable cost 48.00, cost-to-serve 3.00, minimum CM 40%.
Floor = 51.00 ÷ 0.60 = **USD 85.00**; max discount = 1 − 85 ÷ 120 = **29.2%**. A 25% deal nets 90.00: deal CM% = (90 − 51) ÷ 90 = **43.3%** (above the 40% floor; VP Sales and deal desk band). At list, CM% = 69 ÷ 120 = 57.5%, so the discount needs **+76.9%** volume to break even (0.25 ÷ (0.575 − 0.25)). CM$ falls from USD 69,000 to USD 39,000 on the same units. Pairing it with net-30 vs net-60 (USD 6,658) and a 3-year term is the give-get.

## Deliverable

1. **Verdict first:** `Discounting is not buying wins: win rate 31% at 0-10% off vs 33% at 20-30% off (n = 112 and 64, TTM Q3 FY26); 41% of deals closed above manager authority. Recommend floor of USD 85.00 (29.2% max discount) and a 3-band matrix [Calc].`
2. **Baseline table:** discount by rep, segment and quarter-week; % at max authority.
3. **Price book with floors**, approval matrix, non-price trigger list.
4. **Deal score model** and back-test.
5. **Deal-desk charter:** membership, SLA, record fields, weekly agenda, monthly report.
6. **KPI page:** average discount, % above manager authority, price realization, win rate by band, discount leakage USD, CM$ per deal.
7. **Files:** `Deal-Desk-Model.xlsx`, `Discount-Policy-DRAFT.docx`, both `proposed`. The policy is not issued until the CFO and CEO approve.
8. **Not checked:** list.

## Red flags

- End-of-quarter clusters of deep discounts.
- "Blank-check" quoting tools with no discount ceiling.
- Approvals in Slack or email with no CRM record.
- The same reps repeatedly at floor.
- Discounts on renewals to customers with no churn risk.
- Free months or ramp periods not reviewed for ASC 606 effects. [unverified at primary source: fasb.org not reachable from this environment]
- Revenue-only commissions combined with rep price discretion.
- Many deals sitting exactly at the approval threshold (rep gaming the cliff).

## Common mistakes

- Setting authority by deal size instead of deal margin.
- Approval SLAs over 48 hours: reps bypass the process.
- Reporting average discount only; the distribution and the share at max authority carry the information.
- Treating a discount as one-time when it sets next year's baseline; apply decay (revert in year 2 unless re-earned).
- Reading win-rate changes from tiny samples or without controlling for segment and deal size.
- Benchmarking to vendor blogs: use the client's own history first.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Weekly | Deal desk (30 min) over threshold deals | Deal desk lead (FP&A or sales ops); CFO delegate |
| Monthly | Discount report by rep, segment, band | Sales ops prepares; CRO and CFO review |
| Quarterly | Win-rate-by-band test; floor re-baseline | CFO; CRO |
| Annual | Matrix and floor approval; policy re-issue | CEO and CFO approve |

## Sources

- McKinsey, "How much value did you give away to close your last SaaS deal?" https://www.mckinsey.com/capabilities/growth-marketing-and-sales/our-insights/how-much-value-did-you-give-away-to-close-your-last-saas-deal (mid-discount cluster finding; reported via search 2026-12-07; confirm figures in the article).
- SBI, "The price realization gap: why discount discipline drives growth" https://sbigrowth.com/insights/sbi-pe-market-insights-the-price-realization-gap-why-discount-discipline-drives-growth ; Vertice, "Average discount from list price" https://www.vertice.one/insights/average-discount-from-list-price (vendor-reported; not primary).
- FASB ASC 606-10-55-41 to 55-45 (material rights), 606-10-32 (variable consideration); verify current codification. [unverified at primary source: fasb.org not reachable from this environment]
- Research corpus: `research/05-pricing-profit-wc.md` §2.4. The approval bands, deal-score weights and CM floors are practitioner starting points, not published benchmarks.
