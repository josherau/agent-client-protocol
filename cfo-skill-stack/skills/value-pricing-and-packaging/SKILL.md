---
name: value-pricing-and-packaging
description: >-
  Sets price from customer economic value (EVC) between the competitive reference and a cost floor, selects the
  pricing metric, designs good-better-best tiers with fences and expected mix, plans price research and tests, and
  models ARPA and margin by tier. Use when a user says "how should we price this", "value-based pricing",
  "good better best", "tier design", "pricing metric", "per seat vs usage", "packaging", "free tier", "launch
  pricing", or "enterprise pricing floor". Not for the break-even test of a price move (use pricing-economics),
  executing increases (price-increase-playbook), cohort metrics (private-equity:unit-economics), or revenue
  recognition of usage and bundles (revenue-recognition-606).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, pricing-economics, client-context-setup, revenue-recognition-606]
  feeds: [discount-governance-deal-desk, price-increase-playbook, business-case-evaluator, strategic-plan-3yr, board-pack-builder, ai-and-usage-based-pricing, healthcare-pricing-and-reimbursement]
---

# Value Pricing and Packaging

Produces a pricing and packaging blueprint: the EVC build, the recommended price range with its floor and ceiling, the pricing metric, the tier table with fences and expected mix, the research and test plan, and the financial impact (ARPA, CM by tier). Audience: CEO, CFO, product and sales leaders launching or restructuring an offer; board when the change moves revenue by more than 5%.

The governing principle: **cost-plus is the floor, competitors are the reference, customer value is the ceiling.** Price between the reference and EVC, never below the CM floor.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to pricing and packaging. Lenses firing by default: value, cash, tax (taxability), people (deal desk).

- **Price is one of three levers.** If EVC minus the floor is thin, the durable fix is raising the value line (fences, outcomes, proof) or lowering cost-to-serve, not a lower price; price alone is a short-term weapon. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium))
- **Floors on the increment.** Set floors on the variable cost and cost-to-serve a tier actually triggers (onboarding, support hours, hosting), not absorbed gross margin, and keep the floor CM% high enough to carry fixed cost. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions))
- **Second-order effects before launch.** Model downgrade flows, the reference price a new tier sets for existing accounts and renewals, channel-partner margin, and how the deal desk will discount the new list; a tier-mix miss is a price miss. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Billing terms are price.** Annual upfront vs monthly, usage billed in arrears and payment terms move cash more than ARPA moves profit; show cash collected per account over the first 12 months by tier next to ARPA. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker); [FW](../../resources/secret-cfo/FRAMEWORKS.md#subscriber-cash-lifecycle-versus-cac-payback))
- **Build pass-through into the package.** Where a tier carries a volatile input (AI compute, freight, licensed content), write the repricing mechanism (index, cap, true-up date) into the terms and protect gross profit dollars per unit, not margin percent. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#commodity-surcharge-pass-through-governance); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hybrid-tech-industrial-cfo-skills))
- **Tax lens: taxability of the package.** Bundling a component some states tax (SaaS, digital goods) with non-taxable services, or moving to usage pricing, can change sales-tax treatment and invoice separation requirements state by state; run `sales-use-tax-compliance` before the price book is published. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Pay reps for the margin, not the logo.** Commission on bookings at list with no margin floor pays reps to discount the new tiers; set floors and clawbacks with `sales-comp-margin-design`. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#sales-commission-design-from-the-sales-model); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))

## When to use / when not

| Use | Route instead |
|---|---|
| New product or new segment price | Is a change to an existing price worth it → `pricing-economics` |
| Restructuring tiers or the pricing metric | Rolling out the change to the base → `price-increase-playbook` |
| Enterprise "contact us" pricing with no floor | Concession control → `discount-governance-deal-desk` |
| Free tier or freemium economics | SaaS payback, NRR, cohort math → `private-equity:unit-economics` |
| Usage, bundle or tiered-rate revenue treatment | `revenue-recognition-606` |
| Investment in a new product | `business-case-evaluator` |
| AI, usage-based or platform offer: rails vs reads, credits, outcome pricing, human-in-the-loop cost at p90 | `ai-and-usage-based-pricing` |
| Buyer bills Medicare/Medicaid, or any referral link (reimbursement anchor, AKS/Stark/FMV gates) | `healthcare-pricing-and-reimbursement` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Cost to serve per unit or per account (variable cost, support, hosting, onboarding) | GL, `customer-product-profitability` | Yes | STOP. No floor can be set. |
| Reference alternatives and their prices (competitors, in-house, do-nothing) | Sales, public lists, customer interviews | Yes | STOP for EVC; deliver the floor and a research plan only. |
| Customer value drivers in dollars (labor saved, revenue gained, risk reduced) with evidence | Customer interviews, case studies, ROI calculators | Yes for EVC | Mark each driver `[Est]`; do not publish the EVC as fact. |
| Current price list, tier mix, ARPA, discount rate, legacy plans | Billing, CRM | Yes for restructures | STOP for the impact model. |
| Usage telemetry (units per account, distribution) | Product database | Yes for metric selection | Choose metric qualitatively; mark `[Est]`. |
| Research budget and timeline | CEO | Optional | Default to the cheapest method in Step 6. |

## Procedure

**Model routing:** Steps 1, 3, 8 (cost floor, usage distributions, impact model arithmetic) are mechanical: script or Haiku subagent. Steps 2, 4-7, 9 (EVC drivers, metric choice, fences, research design) need the top model.

1. **Set the floor.** Floor = (variable cost + cost-to-serve) ÷ (1 − minimum CM%). *Check:* CM% by tier at the proposed price ≥ the floor CM%; a free or cheap tier has a stated cost per user.
2. **Build EVC.**
   - Reference value = price of the best alternative (competitor, in-house build, do nothing).
   - Differentiation value = dollar value of positive differentiators minus dollar value of negatives.
   - EVC = reference + differentiation. Target price = reference + (1 − customer share) × differentiation, with customer share commonly 30-50% of the surplus `[Est]` (a heuristic; a 10-30% share of total value created is also cited `[Est]`).
   *Check:* every differentiator has a dollar value, an owner of the evidence and a confidence tag.
3. **Pick the pricing metric** (the unit that scales price). Score candidates 1-5 on: correlation with customer value, predictability for the buyer, ease of measurement, fairness, expansion path, gaming resistance. Seats fail when value decouples from users; usage and outcome metrics need a base commitment and a cap to keep revenue forecastable. *Check:* the chosen metric correlates with value in the usage data (report r) and the 90th percentile account is not priced at more than 5x the median unless value is 5x.
4. **Design tiers (good-better-best).** Three tiers, a fourth only for enterprise "contact us" with a floor. Anchor "best" at 2-3x "good". Make the better-to-best step cost less per added feature than good-to-better (center-stage effect). Target mix 15-25% good, 50-60% better, 20-25% best `[Est]`. *Check:* no tier is dominated; tiers differ by at least 3 value-bearing fences.
5. **Set fences.** Features, usage limits, SLA/support level, users, compliance and security features. Fence by something the segment values, not by something cheap to remove. *Check:* each fence maps to a segment's willingness-to-pay driver from Step 2.
6. **Choose research per decision** (full table in `pricing-economics/references/elasticity-methods.md`): Van Westendorp for range (n of 150-300 per segment), Gabor-Granger for one product's demand curve (apply a 30-50% intent haircut `[Est]`), conjoint for multi-feature tiering (n of 200-300), controlled price test for many small buyers. *Check:* each method has a sample size, decision it informs and the cost.
7. **Test before rollout.** New tiers to new customers first; grandfather existing accounts; monitor tier mix, ARPA, discount rate, trial-to-paid conversion and pricing-page conversion. *Check:* a pre-stated success threshold and a rollback rule.
8. **Model the impact.** ARPA = Σ(mix × tier price); CM by tier; cannibalization and downgrade flows (Net = Σ tier ΔP × retained accounts − downgraded accounts × (old CM$ − new CM$)). *Check:* the model reproduces current ARPA within 1% before any change is applied.
9. **Governance.** Publish a price book with floors; legacy-plan migration schedule; sunset date for grandfathering (grandfathering forever is a red flag). Hand the concession policy to `discount-governance-deal-desk`. *Check:* the CFO has approved the floors and the tier table; status `proposed` until then.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Proposed price < floor CM% | Reject, or change cost-to-serve (scope, onboarding charge), not the floor |
| Proposed price > EVC − 30% of surplus with no proof points | Hold; test with new customers |
| Tier mix expected < 15% in "best" | Best tier is mispositioned; revisit fences or price anchor |
| 4+ tiers with micro-differences | Collapse to 3; choice overload and discount negotiation rise |
| Per-seat metric and value per seat varies > 3x | Add a usage or role-based metric |
| Free tier conversion < break-even conversion | Cap or gate the free tier |
| Legacy customers > 25% of ARR on old pricing | Migration plan with dated sunset (→ `price-increase-playbook`) |
| Enterprise price requested with no list | Create a floor and a standard enterprise rate card before quoting |

Metric scorecard template (score 1-5; weights are starting points `[Est]`):

| Criterion | Weight | Seats | Usage unit | Outcome (% of savings) | Flat fee |
|---|---|---|---|---|---|
| Tracks customer value | 30% | 2 | 4 | 5 | 1 |
| Predictable for the buyer | 20% | 5 | 3 | 2 | 5 |
| Easy to measure and bill | 15% | 5 | 3 | 2 | 5 |
| Expands as the customer succeeds | 20% | 3 | 5 | 5 | 1 |
| Resists gaming | 15% | 2 | 4 | 3 | 5 |
| **Weighted score** | 100% | 3.25 | 3.85 | 3.65 | 3.00 |

Scores above are illustrative for a workflow product; replace with client evidence. A usage metric usually needs a monthly minimum and a cap to preserve forecastability.

Industry stats on usage-based and hybrid adoption move yearly and the vendor surveys disagree (one buyer survey: hybrid 23%, seat-based 21%, L.E.K. [unverified at primary source: vendor survey; primary report not opened]; another: 31% hybrid among AI monetizers, High Alpha 2025 [unverified at primary source: vendor survey; primary report not opened]). Fetch the current edition of a primary report (for example Kyle Poyar's Growth Unhinged 2025 benchmarks, 800 companies, published 12 Nov 2025; full report gated) and cite vendor, year and sample. The Monetizing Innovation claim that about 72% of new products fail is a vendor statistic `[Est]`: do not repeat it as a fact.

## Formulas

- **EVC** = Reference value + Σ positive differentiation $ − Σ negative differentiation $.
- **Target price** = Reference + (1 − s) × (EVC − Reference), s = customer share of surplus.
- **Price floor** = (VC + CTS) ÷ (1 − min CM%).
- **ARPA** = Σ (tier mix share × tier price). **Blended CM%** = Σ(mix × tier CM$) ÷ ARPA.
- **Break-even free-to-paid conversion** = Annual cost per free user ÷ (Paid CM$ per year × expected paid lifetime in years).
- **Tier step ratio** = (Price_best − Price_better) ÷ (Features_best − Features_better), compared with the good-to-better step.

**Worked example** (USD) [Calc], verified in Python. A workflow product. Best alternative (reference) USD 1,000 per month. Differentiators: +600 labor saved, −150 for a missing integration → differentiation 450, EVC **USD 1,450**. Customer keeps 40% of the differentiation: target price = 1,000 + 0.60 × 450 = **USD 1,270**. Cost floor: VC 380 + CTS 70 = 450 ÷ (1 − 0.40) = **USD 750**: the target clears it by USD 520.

Tiers: good 100, better 180, best 280 (best is 2.8x good). Expected mix 20% / 55% / 25%: ARPA = 20 + 99 + 70 = **USD 189**. If mix lands at 30/55/15 instead, ARPA = 30 + 99 + 42 = **USD 171** (−9.5%): mix risk is a price risk, so model it.

Free tier: cost USD 6 per free user per year; paid CM USD 150 per year; lifetime 3 years → break-even conversion = 6 ÷ 450 = **1.33%**.

## Deliverable

1. **Verdict first:** `Price at USD 1,270 per month (EVC USD 1,450, floor USD 750); three tiers at USD 100/180/280 per user per month, expected ARPA USD 189 [Est], 9.5% below if mix shifts to 30/55/15.`
2. **EVC table:** driver | USD | evidence | confidence | tag.
3. **Packaging blueprint:** tier | price | fences | target segment | expected mix | CM%.
4. **Metric scorecard** and usage distribution.
5. **Research and test plan:** method, n, cost, decision, timeline, success threshold, rollback rule.
6. **Impact model:** ARPA, CM by tier, downgrade and cannibalization flows, mix sensitivity (live formulas).
7. **Files:** `Packaging-Blueprint.xlsx` and 2-page memo; `proposed`.
8. **Not checked:** list (competitor reaction, channel-partner margin, ASC 606 treatment of usage tiers). [unverified at primary source: fasb.org not reachable from this environment]

## Red flags

- Per-seat pricing where value does not scale with seats.
- Four or more tiers with micro-differences.
- Enterprise pricing "by negotiation" with no floor or rate card.
- Legacy grandfathering with no sunset.
- A free tier consuming contribution margin with no conversion data.
- EVC built from vendor-supplied ROI claims no customer has validated.
- The best tier priced so close to better that nobody picks better.
- Usage pricing with no commitment or cap, making forecast revenue unmanageable.

## Common mistakes

- Pricing from cost and calling it value-based.
- Using stated willingness to pay without a purchase-intent haircut.
- Testing new pricing on existing customers first (contamination and churn risk).
- Ignoring that the tier mix, not the price points, drives ARPA.
- Forgetting channel margin and payment fees when computing CM by tier.
- Treating pricing as a one-time project instead of a quarterly review.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Product launch or new segment | Full procedure | Product and CFO; CEO approves |
| Quarterly | Tier mix, ARPA, discount rate, conversion; legacy share | FP&A; CFO |
| Annual | Re-test metric and tiers; floors | CFO; product |

## Sources

- Ramanujam, M. and Tacke, G., *Monetizing Innovation* (Wiley, 2016); Simon, H., *Confessions of the Pricing Man* (Springer, 2015) for EVC, tiering and research methods.
- Poyar, K., Growth Unhinged, "2025 SaaS Benchmarks Report" https://www.growthunhinged.com/p/2025-saas-benchmarks-report (existence and sample verified 2026-12-07; pricing shares not retrieved).
- L.E.K. Consulting, consumption-pricing survey; High Alpha 2025 SaaS Benchmarks (secondary citations only).
- Research corpus: `research/05-pricing-profit-wc.md` §2.5. Target mix, anchor ratios and customer-share ranges are practitioner heuristics `[Est]`.
