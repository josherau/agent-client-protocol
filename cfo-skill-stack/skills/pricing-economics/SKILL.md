---
name: pricing-economics
description: >-
  Quantifies what a price change does to profit: client-specific 1%-price effect on EBIT, break-even volume for any
  price move, the elasticity tolerance rule, cost-volume-profit break-even and operating leverage, with a go/no-go
  and a monitoring plan. Use when a user says "should we raise prices", "how much volume can we lose", "price vs
  volume", "break-even on a discount", "elasticity", "operating leverage", "contribution margin", or "what is a 1%
  price increase worth". Not for executing an increase (use price-increase-playbook), discount approval rules
  (discount-governance-deal-desk), or SaaS cohort/LTV math (route to private-equity:unit-economics).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, fpa-analyst, finance:variance-analysis]
  feeds: [price-increase-playbook, discount-governance-deal-desk, value-pricing-and-packaging, scenario-stress-test, business-case-evaluator, board-pack-builder]
---

# Pricing Economics

Produces the go/no-go and sizing for a price move: the profit value of 1% of price for this client, the break-even volume change for each scenario, the elasticity the move can tolerate, and the CVP/operating-leverage view that shows how fixed cost amplifies both. Audience: CEO/CFO deciding a price change, a board reviewing a pricing proposal, a lender or buyer testing margin durability.

The governing principle: **profit sensitivity is computed from the client's own contribution margin, never quoted from a study.** Marn and Rosiello's 11.1% is a historical average, not a law. [unverified at primary source: hbr.org not reachable; HBR Sept-Oct 1992 exhibit not opened]

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to price-move economics. Lenses firing by default: value, cash, people (volume read and commission).

- **Price is one lever; name the other two.** Before a "go", ask why CM% is thin: a cost line that crept, a cost-to-serve concentrated in a few accounts, or a value line the customer no longer sees. A rise that papers over a cost problem returns as volume loss at the next renewal. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium); [FW](../../resources/secret-cfo/FRAMEWORKS.md#repricing-after-costing-errors-direct-vs-indirect))
- **Show when the profit lands, not just how much.** On 12-month contracts a go decision delivers EBIT only as each contract renews and bills, so month-3 results will read as "no effect"; put the renewal calendar next to the %ΔV* grid so a slow start is not mistaken for failure. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker))
- **Volume does not leave at random, and a cut anchors the whole book.** The accounts that churn on a rise skew to low switching cost, which may be the low or the high CM$; check which before reading %ΔV*. A cut for one segment becomes the reference price for every renewal and the next quote, so model the cut against the whole book, not the target segment. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Size elasticity and competitor response together.** The bad case is not low elasticity alone: a rival matching the cut, or holding price after a rise, is correlated with the same market. Run the reasonable worst case with both at the adverse end and see whether the move still clears %ΔV*. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **Read the stop-loss from invoiced volume, and pay on contribution.** If reps are paid on bookings or volume, the stop-loss tripwire will be argued down by the people paid to keep it from tripping. Pull weekly volume from billing, not from the pipeline, and route commission design to `sales-comp-margin-design`. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#sales-commission-design-from-the-sales-model))

## When to use / when not

| Use | Route instead |
|---|---|
| "What is 1% of price worth?" / price-vs-volume-vs-cost lever ranking | Executing the increase (segments, letters, escalators, tariffs) → `price-increase-playbook` |
| Break-even volume on a price cut, promotion or discount program | Per-deal approval matrix and floors → `discount-governance-deal-desk` |
| Elasticity evidence and method selection | Setting price from customer value, tiers → `value-pricing-and-packaging` |
| CVP break-even, margin of safety, degree of operating leverage | Full downside planning → `scenario-stress-test` |
| Price investment as a capital decision | NPV/IRR with hurdle → `business-case-evaluator` |
| SaaS LTV/CAC, NRR cohorts | `private-equity:unit-economics` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Revenue, units, variable cost per unit, 12-24 months, by product/segment | QBO/NetSuite/Xero P&L + sales detail, ERP | Yes | STOP. Do not use blended or industry margins. List missing fields. |
| Classification of each cost line as variable, step or fixed | GL, `CLIENT.md` CoA map, management | Yes | STOP for the variable-cost split. Gross margin is not contribution margin when COGS holds fixed labor or overhead. |
| EBIT (or operating income) for the same period | Closed P&L | Yes | STOP. The 1%-price effect needs the EBIT denominator. |
| Price change history, quote/win-loss log, competitor price points | CRM, price book | Optional | Bound elasticity with the qualitative method (Step 6), label `[Est]`. |
| Contract terms (price locks, MFN, notice) | Contracts | Optional here, required before execution | Flag; hand to `price-increase-playbook`. |

## Procedure

**Model routing:** Steps 1-4 (data pulls, CM% by product, grids) are mechanical: script or Haiku subagent, output to disk. Steps 5-9 (elasticity judgment, segment calls, recommendation) need the top model.

1. **Define variable cost honestly.** Include materials, direct labor only if scheduling can flex it within the horizon, commissions, payment processing, freight, usage-based hosting, warranty. Exclude allocated overhead. *Check:* variable cost per unit × units + fixed cost = total cost; ties to the P&L within 0.5%.
2. **Compute CM% by product or segment**, CM% = (P − VC) ÷ P. Never use a blended CM% when mix varies. *Check:* Σ(CM$ by segment) = total CM$ on the P&L.
3. **State the profit-leverage headline.** %ΔEBIT from a 1% price rise with no volume loss = (1% × Revenue) ÷ EBIT. Compute it for the client. Compare to Marn and Rosiello (HBR Sept-Oct 1992; average of 2,463 Compustat companies: price 11.1%, variable cost 7.8%, volume 3.3%, fixed cost 2.3%) [unverified at primary source: hbr.org not reachable; HBR 1992 Exhibit 1 not opened] only as context, labeled historical average. *Check:* headline recomputes from the P&L; the four-lever ranking (price, variable cost, volume, fixed cost) uses client numbers.
4. **Build the break-even grid.** For each ΔP in {-10%, -5%, +3%, +5%, +8%}, %ΔV* = −ΔP ÷ (CM% + ΔP). Show the dollar impact for plausible volume outcomes. *Check:* at %ΔV* the recomputed profit equals base profit to the dollar.
5. **Apply the elasticity rule.** A price rise adds profit locally if |ε| < 1 ÷ CM%. For finite moves with constant elasticity, test (1+ΔP)^ε against the break-even volume ratio; the finite threshold is slightly tighter than 1 ÷ CM%. *Check:* state both the local threshold and the finite-move threshold.
6. **Estimate or bound elasticity.** Choose the method per `references/elasticity-methods.md` (regression, controlled test, Van Westendorp, Gabor-Granger, conjoint, win/loss logit). With no data, score qualitative drivers: switching cost, spend as share of customer budget, mission-criticality, price gap to nearest substitute. Mark `[Est]` with the method and confidence. *Check:* every elasticity figure carries method, sample size and period.
7. **Probability-weight outcomes.** Base, low and high volume-loss cases with probabilities; compute expected dollar impact = ΔP × Q_after − (Q_before − Q_after) × (P_before − VC). *Check:* weights sum to 100%; the expected value sits inside the grid.
8. **CVP and operating leverage.** Break-even units = Fixed cost ÷ CM per unit; margin of safety = (Revenue − Break-even revenue) ÷ Revenue; DOL = CM$ ÷ EBIT. High DOL means volume loss hurts more and price gain helps more. Re-test step variable costs (second shift, new truck) for volume swings above ±15%.
9. **Segment and recommend.** Rank segments by (CM%, switching cost, price gap to market, relationship value). Output go / no-go / staged by segment, with a stop-loss: if volume loss exceeds %ΔV* for 2 consecutive weeks or 1 sales cycle, pause. Hand the approved segments to `price-increase-playbook`.
10. **Tie-out.** Run `deliverable-tieout-review` before the memo reaches the board or lender.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Expected volume loss < 50% of %ΔV* | Go; execute via `price-increase-playbook` |
| Expected loss between 50% and 100% of %ΔV* | Stage: test on new quotes and one renewal cohort first |
| Expected loss ≥ %ΔV*, or elasticity unbounded | No-go on the broad increase; reprice only segments with low switching risk |
| Price cut proposed and required %ΔV* > 25% | Reject unless volume is contractually committed or fixed cost is idle capacity (CM% still governs) |
| |ε| estimate relies only on stated preference (survey) | Apply a 30-50% intent haircut and label `[Est]` (practitioner heuristic) |
| CM% < 25% | A price rise tolerates a large volume loss (1 ÷ CM% ≥ 4); prioritize price over volume push |
| DOL > 6 | Volume shock is the larger risk; pair any price move with a volume-protection plan |

## Formulas

- **1%-price effect (client-specific)** %ΔEBIT = 1% × Revenue ÷ EBIT; USD = 1% × Revenue.
- **Break-even volume change** %ΔV* = −ΔP ÷ (CM% + ΔP), with CM% = (P − VC) ÷ P and ΔP as a fraction of current price. Derivation: (CM% + ΔP)(1 + %ΔV) = CM%.
- **Local elasticity rule** raise price if |ε| < 1 ÷ CM%. CM 40% → |ε| < 2.5; CM 25% → 4; CM 80% → 1.25.
- **Finite-move constant-elasticity threshold** ε* = ln(1 ÷ (1 + |%ΔV*|)) ÷ ln(1 + ΔP).
- **Dollar impact** = ΔP$ × Q_after − (Q_before − Q_after) × (P_before − VC).
- **Lerner sanity check** (P − MC) ÷ P = −1 ÷ ε. ε = −2 → 50% margin; −4 → 25%. Sanity only; capacity and fixed cost override.
- **Discount volume lift** needed for a discount d at CM% m: d ÷ (m − d). 10% at CM 50% → +25.0%; 20% at CM 50% → +66.7%.
- **Break-even units** = Fixed ÷ (P − VC). **Margin of safety** = (Rev − BE Rev) ÷ Rev. **DOL** = CM$ ÷ EBIT.

**Worked example** (USD, FY26) [Calc], verified in Python. Revenue 20.0M, variable cost 12.0M, fixed 7.0M, EBIT 1.0M, CM% 40%:

| Lever, 1% change | USD effect | % of EBIT |
|---|---|---|
| Price +1%, volume held | +200K | +20.0% |
| Variable cost −1% | +120K | +12.0% |
| Volume +1% (at CM 40%) | +80K | +8.0% |
| Fixed cost −1% | +70K | +7.0% |

Price +5%: %ΔV* = −0.05 ÷ (0.40 + 0.05) = **−11.1%**. Local elasticity limit 2.5; finite-move limit ε* = ln(1/1.1111) ÷ ln(1.05) = **−2.41**. Price −5%: needs **+14.3%** volume. Price −10% at CM 30%: **+50%**; at CM 20%: **+100%**. If +5% price loses 2% of 100,000 units at P = 100, VC = 60: impact = 5 × 98,000 − 2,000 × 40 = **USD +410K**. DOL = 8.0M ÷ 1.0M = **8.0x**.

**Special cases** (apply before reporting the grid):

| Case | Treatment |
|---|---|
| Multi-product with cross-sell or attach | Compute break-even on the bundle CM$ (lead product + attach), not the lead product alone. |
| Subscription / contracted revenue | Volume loss arrives only at renewal; spread the effect over the renewal calendar, not the calendar year. Cohort math → `private-equity:unit-economics`. |
| Capacity-constrained | If demand exceeds capacity, volume loss costs nothing until demand falls below capacity; price is the rationing tool. Test with the capacity-adjusted break-even. |
| Price cut to fill idle capacity | Use incremental CM only if the cut is fenced from existing customers; otherwise existing volume reprices at the lower price (cannibalization = existing Q × ΔP). |
| Pass-through of a cost increase | Required price move to hold CM$ is ΔP$ = ΔC$; to hold CM% it is ΔC$ ÷ (1 − CM%). Mechanics in `price-increase-playbook`. |
| Tiered line with downgrade risk | Net impact = Σ over tiers of (tier ΔP × retained Q) − migrated Q × (old tier CM$ − new tier CM$). Report migration share explicitly. |
| FX-exposed price | Convert to functional currency before CM%; see `gross-margin-bridge` for the FX bar. |

## Deliverable

1. **Verdict line first:** `Go on +5% for segments A/B: 1% price = USD 200K (+20.0% EBIT); break-even volume loss 11.1%; expected loss 2-4%; expected impact USD +0.31-0.41M annualized [Calc/Est].`
2. **Lever table** (price, VC, volume, fixed; USD and % EBIT; client vs Marn-Rosiello historical average, labeled).
3. **Break-even grid** (ΔP × CM% by segment) and **outcome grid** (ΔP × volume change in USD).
4. **Elasticity assumption table:** segment | method | estimate | n | period | confidence | tag.
5. **Segment recommendation table** and stop-loss triggers.
6. **Tracking template:** win rate, volume, realized price, CM$, weekly.
7. **Files:** `Pricing-Economics-Model.xlsx` (formulas live, no hardcoded totals), 1-page memo. Both `proposed`.
8. **Not checked:** list (e.g., competitor reaction, cross-sell effects, step-cost thresholds).

House style: currency/units/period on every figure; `[Data]/[Calc]/[Est]`; conclusion first.

## Red flags

- Gross margin % used as CM% when COGS contains fixed labor or plant overhead.
- "11%" quoted as the client's profit leverage.
- A one-time volume loss treated as permanent, or cross-sell and attach losses ignored.
- Elasticity taken from a period when price and demand moved together (endogeneity biases ε toward zero).
- Sales leadership asserting "we cannot raise price" with no win/loss evidence; reps are paid on volume.
- Cost-plus pricing leaving margin at customers with high switching cost.
- Cannibalization across tiers ignored.

## Common mistakes

- Mixing sign conventions: ΔP is a signed fraction, so %ΔV* is negative for a rise (volume you can lose) and positive for a cut (volume you must gain). Print the sign in every grid header.
- Blending CM% across segments with different mix, then applying one break-even to all.
- Applying the local elasticity rule to a 10%+ move without the finite-move check.
- Treating allocated overhead as variable, which understates volume tolerance.
- Quoting survey purchase intent as demand without a haircut.
- Forgetting that a discount is not just −ΔP: required volume lift is d ÷ (CM% − d), and it explodes as d approaches CM%.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Before any price change or promotion | Run steps 1-9 | FP&A prepares; CFO signs off |
| Quarterly | Refresh CM% and elasticity bounds; compare realized vs modeled volume loss | FP&A; CFO |
| Annual budget | 1%-price effect and lever ranking into plan | CFO; CEO approves |

## Sources

- Marn, M. and Rosiello, R., "Managing Price, Gaining Profit," Harvard Business Review, Sept-Oct 1992 (Exhibit 1: 2,463 Compustat companies; 11.1% / 7.8% / 3.3% / 2.3%). Figures confirmed against an excerpt of the exhibit on 2026-12-07; historical average only. [unverified at primary source: hbr.org not reachable; the excerpt is a secondary copy, not the HBR article]
- McKinsey, "The power of pricing" (later samples, e.g. 8.7% for Global 1200; secondary, different sample) [unverified at primary source: mckinsey.com not reachable from this environment] https://www.mckinsey.com/featured-insights/business-functions/the-power-of-pricing
- Simon-Kucher, Ramanujam and Tacke, *Monetizing Innovation* (2016); Simon, *Confessions of the Pricing Man* (2015) for method definitions.
- Research corpus: `research/05-pricing-profit-wc.md` §2.1, §2.9. Formulas re-derived and re-verified in Python 2026-12-07.
