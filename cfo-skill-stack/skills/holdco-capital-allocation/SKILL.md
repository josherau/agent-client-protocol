---
name: holdco-capital-allocation
description: >-
  Runs the holdco capital allocation decision: the sources-and-uses waterfall (maintain, de-risk, reinvest, acquire,
  return capital), ranks every use on one risk-adjusted return basis, and performs the quarterly keep / harvest /
  fix / sell portfolio review with an explicit hold-versus-sell IRR test. Use when a user says "where should we put
  the cash", "reinvest or distribute", "pay down debt or buy a company", "capital allocation policy", "portfolio
  review", "which opco do we sell", or "hold versus sell". Not for the hurdle rate itself (cost-of-capital), a single
  project NPV memo (business-case-evaluator), or distribution mechanics (distributions-and-payout-policy).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, cost-of-capital, kpi-architecture, holdco-consolidation-pack, covenant-compliance-tracker, scenario-stress-test]
  feeds: [distributions-and-payout-policy, business-case-evaluator, board-pack-builder, exit-readiness-program, acquisition-strategy-and-sourcing, advisory:dashboard]
---

# Holdco Capital Allocation

Produces the annual capital plan, the ranked table of competing uses of cash, and the quarterly keep / harvest / fix / sell classification of each operating company, with the math behind any sell recommendation. Audience: holdco CEO and investment committee, board, and lenders who read the restricted-payments and leverage consequences.

Principle (Thorndike, *The Outsiders*): capital allocation is the CEO's central job; compare **all** uses on one risk-adjusted basis and focus on free cash flow per share, not EPS or revenue growth.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to capital allocation. Lenses firing by default: cash and capital, tax, value, people, risk.

- **Usable cash, not reported cash.** Size allocable cash from usable cash at the 13-week low point: strip restricted, trapped, float and minimum-operating cash entity by entity before Step 1. Cash that cannot be upstreamed (covenant baskets, minority holders, solvency tests) is not allocable; opcos hold no more than about 4–8 weeks of expenses and sweep the rest `[Est]`. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#eat-from-a-smaller-plate-operating-company-cash-cap))
- **Earn vs deploy.** Opcos own maintainable free cash flow; growth capex, growth opex, M&A and distributions are decided only in the allocation forum. Police "maintenance" labels: a request that adds capacity is growth and joins the ranking. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#maintainable-free-cash-flow-mfcf-earn-vs-deploy); [FW](../../resources/secret-cfo/FRAMEWORKS.md#open-envelope-triage-and-2x2-growth-screen))
- **Hurdle at the margin.** When the next dollar comes from a revolver draw, seller note or mezzanine, rank uses against the higher of that marginal cost and post-raise WACC, not the blended rate from `cost-of-capital`; compare on NPV per dollar. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#discount-rate-higher-of-marginal-cost-and-post-raise-wacc))
- **Tax lens: rank on owner-level, after-tax cash.** Paydown returns are after-tax rates; hold-vs-sell uses proceeds after entity- and owner-level tax on the actual basis; retained earnings at a pass-through still create owner tax distributions that come before any reinvestment. Route structure questions to `tax-strategy-lens` (in build), `ma-tax-structuring`, `qsbs-1202-planning`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Value lens before Fix or Sell.** Diagnose the ROIC gap first: price below value (route `pricing-economics`), a cost line out of line, or a structurally bad business. Do not starve a Harvest opco to dress EBITDA before a sale; buyers discount it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-bucket-failure-diagnosis); [FW](../../resources/secret-cfo/FRAMEWORKS.md#real-earnings-versus-exit-optics))
- **Pre-mortem and door type on every acquisition and Sell line.** Add a reasonable-worst-case column; the gap to base is execution risk. An acquisition is a one-way door and cannot fix an underperforming core. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case); [FW](../../resources/secret-cfo/FRAMEWORKS.md#acquisition-financing-after-a-covenant-breach-six-steps))
- **The requester owns the return.** The GM who asks for growth capital owns the promised return at the 12- and 36-month post-audit; bonus on controllable cash plus a slice of group cash, never revenue alone. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-layer-capital-allocation-with-post-investment-review); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid))

## When to use / when not

| Use | Route instead |
|---|---|
| Annual capital budget; quarterly allocation committee | Setting the hurdle → `cost-of-capital` |
| Choosing among reinvest, acquire, pay down, distribute | One project's NPV/IRR → `business-case-evaluator` |
| Quarterly portfolio review (keep/harvest/fix/sell) | Sourcing targets → `acquisition-strategy-and-sourcing` |
| Hold-vs-sell test for one opco | Executing a sale → `exit-readiness-program`, `quality-of-earnings` |
| Allocation constrained by covenants | Covenant test → `covenant-compliance-tracker` |
| Opco-level distribution approval | `distributions-and-payout-policy` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Hurdle ladder and WACC (dated) | `cost-of-capital` | Yes | STOP. Run `cost-of-capital` first. |
| Consolidating TB, TTM, by opco: revenue, EBITDA, capex, ΔNWC, NOPAT, invested capital | `holdco-consolidation-pack`, QBO/NetSuite/Xero | Yes | STOP, list opcos and months missing. |
| Debt schedule, covenants, restricted-payment baskets by borrower | Credit agreements, `covenant-compliance-tracker` | Yes | STOP. Allocation without covenant limits is not feasible. |
| Cash by entity, minimum operating cash, 13-week forecast | `cash-flow-model-builder` | Yes | STOP. |
| Pipeline: acquisitions and capex requests with IRR, risk class, owner | Deal tracker, `business-case-evaluator` | If any proposed | Allocate to maintain/de-risk/return buckets only; mark pipeline "Not evaluated". |
| Owner tax distributions required (pass-through) | `distributions-and-payout-policy` | Yes if pass-through | Flag as unquantified senior claim on cash. |
| Opco scorecard inputs (12) | Monthly packs | For portfolio review | Score only available inputs; weight renormalized and disclosed. |

## Procedure

**Model routing:** TTM roll-ups, ROIC arithmetic, scorecard scoring and IRR tables are mechanical (script or Haiku). Waterfall ordering exceptions, keep/fix/sell calls, and the hold-vs-sell recommendation are judgment (top model).

1. **Size the cash available to allocate.** Start from consolidated TTM operating cash flow. Subtract in order: maintenance capex, required working capital build, scheduled debt service, **owner tax distributions** (pass-throughs), minimum cash. Minimum cash = 2–3 months fixed costs or 8–13 weeks of disbursements `[Est]`; opco minimums at least 1 payroll + 1 week AP `[Est]`. *Check:* the residual is "allocable cash", and it ties to the 13-week forecast low point, not the month-end balance.
2. **Apply the waterfall in this order** (research 06 §2.12; Berkshire-style priority):
   1. Maintain: maintenance capex, WC, covenant liquidity.
   2. De-risk: repay debt whose after-tax cost exceeds the hurdle, or any debt with covenant cushion < 15%.
   3. Reinvest organically where marginal ROIC > hurdle (price, capacity, sales hires, tooling), each with a business case.
   4. Acquire where IRR ≥ the class-5 hurdle and the same deal beats internal reinvestment on the same basis.
   5. Return capital: pass-through tax distributions first, then special distributions, then buyback of minority interests below intrinsic value.
   6. Reserve: dry powder 5–10% of enterprise value `[Est]`.
   Deviations from the order require a written reason in the allocation log. *Check:* each dollar of allocable cash is in exactly one bucket and the buckets sum to allocable cash.
3. **Rank all uses on one basis.** For every candidate (revolver paydown, term-loan paydown, capex project, tuck-in, buyback, distribution) show: amount, return metric (interest saved, IRR, or incremental ROIC), risk class, hurdle gap = return − class hurdle, payback, covenant effect. Debt paydown return = after-tax interest rate; T-bill yield is the floor. *Check:* every row has a hurdle gap; negative gaps are not funded.
4. **Test growth quality with incremental ROIC.** `ΔNOPAT ÷ Δ invested capital`, per opco, trailing 3 years. Growth in invested capital with falling incremental ROIC is a red flag. Value created per year = `invested capital × (ROIC − WACC)`.
5. **Buyback test** (minority interests or own stock): repurchase only if price < intrinsic value × (1 − 20–25% margin of safety) `[Est]`, post-redemption leverage ≤ covenant − 0.5x, and the return beats the best alternative IRR. For S-corps and partnerships check redemption mechanics with `distributions-and-payout-policy`.
6. **Covenant and legal gates before approval.** For each approved use of cash, run the pro forma restricted-payments / leverage / FCCR test through `covenant-compliance-tracker`. No distribution while cushion < 10% or a Default exists. State-law solvency and UVTA check before any upstream. *Check:* gate result attached to each approval line.
7. **Quarterly portfolio review.** Score each opco on the 12-input scorecard (weights: growth 10, margin 10, ROIC vs hurdle 20, cash conversion 10, leverage/covenant 10, moat 10, concentration 5, management 10, fit 5, risk 5, capital needs 3, exit attractiveness 2; each 1–5; composite = Σ weight × score). Classify:
   - **Keep/Invest:** ROIC ≥ hurdle, growth ≥ budget or GDP+, composite ≥ 3.8. Allocate incremental capital; equity-align management.
   - **Keep/Harvest:** ROIC ≥ hurdle, growth < 3%, cash conversion > 80%. Maximize distributions; minimal reinvestment.
   - **Fix:** ROIC < hurdle, named fixable cause, forward ROIC ≥ hurdle within 12–18 months. 90-day plan, owner, funding cap, KPI triggers. Missed milestones twice → Sell. Maximum 4 quarters in Fix.
   - **Sell:** forward hold IRR < hurdle (or < best alternative), no credible fix; or a buyer would pay 1.5–2.0 turns more than your internal value `[Est]`; or concentration/risk exceeds tolerance.
   *Check:* every opco has exactly one class, the composite, and the rule that triggered it.
8. **Hold-versus-sell math** (for each Sell candidate and every Fix at its second miss):
   1. Net proceeds today = `EV × (1 − fees 2–5%) − debt payoff − tax on gain`. Basis and deferral (installment, QSBS if qualified; see `qsbs-1202-planning`) are stated.
   2. Hold case = 5 years FCF to equity + year-5 net proceeds at a conservative multiple.
   3. IRR of (−net proceeds today, +annual FCF, +year-5 net proceeds). **Sell if hold IRR < hurdle** or < reinvestment IRR available.
   4. Sensitivity: exit multiple ±1.0x; EBITDA ±15%.
   *Check:* the IRR is recomputed independently (Excel `IRR`) and the tax on gain is traced to basis.
9. **Governance.** Written allocation policy (2–3 pages), annual capital plan by bucket, investment committee (CEO + CFO + 1–2) for anything above a stated share of FCF, kill criteria set at approval, and post-audits at 12 and 36 months comparing actual to approved case. *Check:* every approved line has an owner, kill criteria and a post-audit date.
10. **Stage, never execute.** All recommendations are `proposed`; no wire, sweep, distribution or term sheet is released by this skill.

## Decision rules & thresholds

| Condition | Rule | Action |
|---|---|---|
| Revolver or term debt after-tax cost > best reinvestment IRR | Pay down first | Step 2 |
| Covenant cushion < 15% | De-risk before reinvest or acquire | Hold distributions except pass-through tax distributions the agreement carves out |
| Distribution requested with cushion < 10% | Decline | Re-test after cure |
| Acquisition IRR < class-5 hurdle, "strategic" rationale only | Reject or restructure price | Kill criteria |
| Total payout (all distributions) | ≤ 50–60% of FCF after debt service `[Est]` unless harvest opco | Retain growth capital |
| Fix status > 4 quarters | Reclassify to Sell | |
| Best asset proposed for sale to fund weak ones | Challenge | Run hold-vs-sell on both |
| Holdco cost drag | ≤ 10–15% of opco EBITDA for a small holdco `[Est]`, falling with scale | Report opco-sum vs consolidated EBITDA |
| Incremental ROIC < WACC for 3 years | Stop funding growth in that opco | |

Reference points (verified as public statements, not rules for you): Constellation Software's 2021 letter said it lowered hurdle rates for larger transactions while retaining its original hurdles for most small and mid-sized acquisitions; a third-party summary reports tiers of roughly 30%/25%/20% IRR by deal size `[Est]`, and the company's management bonus design (ROIC and organic growth, with a portion invested in shares) is as described in research `[Est, verify in latest annual report]`. Mark Leonard's 2025 role change: `[verify current]`. Use as a design pattern (ROIC + organic growth metrics, size-tiered hurdles), not a number.

### Secret CFO playbook additions
- **Five-section financial policy.** Board-approved, each section with metrics: objective, debt (leverage guardrail), liquidity (floor and headroom warning level), distributions, capital allocation. Capital has three real uses: strengthen the balance sheet, invest in growth, return cash. Illustrations from the source: a prudent policy capping leverage at 1.5x EBITDA with a minimum cash floor; refinancing 18 months before maturity; raising liquidity in the order working-capital facilities, equity, term debt. For an owner-led SMB the policy can be one sentence. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#financial-policy-five-sections)
- **Eleven-step annual capital plan.** Strategy; 2-4 long-range-plan scenarios each with base and downside; policy review; quantify capital available; liquidity first; debt paydown to guardrails; hurdle rates; prioritise into capital-budget guardrails; stakeholder management; investment-committee appraisal; post-investment review. Holding cash instead of repaying debt costs the spread (about 2-5% for good credits). (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#eleven-step-capital-allocation-framework)

## Formulas

- `ROIC = NOPAT ÷ average invested capital`; `Incremental ROIC = ΔNOPAT ÷ ΔIC`
- `Reinvestment rate = (net capex + ΔNWC) ÷ NOPAT`; `growth ≈ reinvestment rate × ROIC`
- `Value created = IC × (ROIC − WACC)`
- `Owner earnings = net income + D&A − maintenance capex ± ΔNWC` (Buffett, 1986 letter)
- `Cash conversion = (EBITDA − capex − ΔNWC) ÷ EBITDA`
- `Hurdle gap = return − class hurdle`
- `Hold IRR`: solve `0 = −NetProceedsToday + Σ FCF_t/(1+r)^t + NetExit_5/(1+r)^5`

**Worked example** (USD M; opco "B"; hurdle class 5, 20% `[Est]`; valuation 2026-12-07):

| Item | Value |
|---|---|
| EV today 10.00; fees 3% | 10.00 × 0.97 = 9.70 |
| Less debt 2.00; tax on gain 1.20 | **Net proceeds today 6.50** [Calc] |
| Hold: FCF to equity yrs 1–5 | 0.90 / yr |
| Year-5 EV 11.00 × 0.97 − debt 1.00 − tax 1.50 | **Net exit 8.17** [Calc] |
| Cash flows | −6.50; 0.90; 0.90; 0.90; 0.90; 0.90 + 8.17 = 9.07 |
| **Hold IRR** | **17.5%** vs 20% hurdle → **Sell candidate** [Calc] |
| Sensitivity: exit multiple −1.0x (EV 10.00 yr 5) | Net exit ≈ 7.2 → IRR lower; sale holds |

The hold case misses the hurdle by 2.5 pts. Because the shortfall is small, the recommendation is Fix with a 12-month milestone if a credible lever exists; otherwise Sell. Do not average away the gap.

## Deliverable

1. **One-line verdict first:** `Allocable cash USD 3.2M, FY26. Fund: revolver paydown 1.0M (after-tax 8.3%), Opco A reinvestment 1.2M (IRR 24% vs 18% hurdle), reserve 1.0M. Opco B: hold IRR 17.5% vs 20% hurdle, reclassify to Fix, second miss triggers Sell.`
2. Sources-and-uses table by bucket with covenant gate result per line.
3. Ranked uses table (amount, return, class, hurdle gap, payback, covenant effect).
4. Portfolio dashboard (hand to `advisory:dashboard`): revenue, EBITDA, margin, growth, ROIC, FCF conversion, net debt/EBITDA, covenant cushion, classification, next milestone; opco-sum vs consolidated EBITDA.
5. Hold-vs-sell workbook per Sell/Fix candidate; action tracker with owners and dates.
6. Capital allocation policy (2–3 pages) on first issue, then annual redline.
7. **Not checked:** e.g. "Tax on gain not reviewed by CPA", "Opco C ROIC uses estimated invested capital".

House style applies; all items `proposed`.

## Red flags

- "Strategic" acquisition below hurdle; EPS-accretion-only logic.
- Reinvestment approved without owner, kill criteria or post-audit.
- Distributions paid while covenant cushion < 10%.
- Fix list unchanged for > 4 quarters; best asset sold to fund laggards.
- Nobody outside the opco challenges its forecast.
- Management bonus tied only to revenue (no ROIC or cash gate).
- Holdco cost drag rising while portfolio EBITDA is flat.
- Incremental ROIC falling while invested capital grows.

## Common mistakes

- Comparing an IRR on an acquisition with an interest rate on debt without tax-effecting.
- Using enterprise value gains as the sell test and ignoring tax on gain and fees.
- Treating pass-through owner tax distributions as discretionary.
- Letting the waterfall order drift without logging the exception.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Monthly BD15 | Opco scorecards | Controller; GM attests |
| Quarterly, 2–3 weeks after close | Portfolio review (3 hrs), allocation decisions | CEO and CFO; investment committee |
| Annually Q4 | Capital plan, policy redline, hurdle refresh | CFO; board approves |
| 12 and 36 months after approval | Post-audit | CFO |

## Sources

- Thorndike, *The Outsiders* (2012); Berkshire Hathaway shareholder letters (1984 "one-dollar premise", 1986 owner earnings).
- Mark Leonard, Constellation Software shareholder letters (2021 letter on hurdle rates): csisoftware.com. Verified partially by web search 2026-12-07; bonus metric and tiers not confirmed from primary text.
- Mauboussin & Callahan, "Calculating Return on Invested Capital"; Koller et al., *Valuation*.
- IRC §1202 (QSBS), applicable only where the opco is a C-corp. Verify current as of 2026-12-07.
- Research corpus: `research/06-strategic-cfo-holdco.md` §2.12, §2.14; `research/04-treasury-capital-risk.md` §2.14.
