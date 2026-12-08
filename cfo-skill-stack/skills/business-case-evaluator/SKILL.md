---
name: business-case-evaluator
description: >-
  Evaluates a capital investment, hire, lease-vs-buy or buy-vs-build decision with incremental after-tax cash flows,
  NPV, IRR, MIRR, payback, profitability index, ROIC, hurdle by risk class, tornado sensitivity, breakeven, kill
  criteria and a one-page decision memo with a 12-month post-audit. Use when a user says "business case", "should we
  buy this machine", "NPV", "IRR", "payback", "does this expansion pencil", "lease or buy", "ROI on this hire",
  "approve this capex", or "is it worth it". Not for acquisitions of whole companies (private-equity:returns,
  financial-analysis:lbo-model), enterprise valuation (financial-analysis:dcf-model), the discount rate itself
  (cost-of-capital), or portfolio-level allocation (holdco-capital-allocation).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, cost-of-capital, fpa-analyst, fixed-asset-tax-depreciation]
  feeds: [strategic-plan-3yr, holdco-capital-allocation, board-pack-builder, scenario-stress-test]
---

# Business Case Evaluator

Produces a decision-ready business case for a single investment: incremental after-tax cash flows, value metrics against a hurdle that matches the risk class, a sensitivity that shows what breaks the case, and a one-page memo with approval route, kill criteria and a post-audit date. Audience: CEO, board or investment committee, and the lender when the project is debt-funded. The case is judged on cash, not accounting profit, and on the incremental effect versus doing nothing.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the business case. Lenses firing by default: cash and capital, tax, value, people, risk.

- **Do-nothing is a forecast, not a status quo.** Build the baseline with its own drivers (the failing press, the customer who leaves without the upgrade, the lease that expires); a case against a flat baseline overstates the investment's incremental cash, and one against a decaying baseline understates it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#deferred-maintenance-capex-and-refurbish-versus-replace))
- **Rank by NPV per dollar when the envelope binds.** Two approvable cases compete for the same capped capex; order by NPV per dollar of capital and by cash payback, and say which case the second approval displaces. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#open-envelope-triage-and-2x2-growth-screen))
- **Working capital is where growth cases leak.** Add the ΔNWC line from the marginal working capital per USD 1 of new sales for this business's shape, and for project-based work from the billing milestones; a case that ignores it overstates year-one cash. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#marginal-working-capital-per-1-of-sales); [FW](../../resources/secret-cfo/FRAMEWORKS.md#working-capital-requirement-for-project-based-work))
- **Tax lens: the cash taxes that land at the owner.** Cash taxes use actual tax depreciation, but also ask who pays (a pass-through's owners owe on retained income, a cash call before reinvestment), whether state conformity changes the depreciation timing, and what basis a buyer would see at exit; route to `fixed-asset-tax-depreciation` and `tax-strategy-lens` (in build). ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Value lens: a case that needs a price rise is a pricing case.** If the base NPV clears only with a higher price, test the volume loss, the reference price for the next customer and the competitor response, and route the price assumption to `price-increase-playbook` rather than leaving it as an input. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium))
- **The sponsor owns the benefit, and the post-audit is dated.** Name the executive who owns each benefit line, set the 12- and 36-month audit dates before approval, and tie part of their bonus to the audited result so the case is not written to win approval. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-layer-capital-allocation-with-post-investment-review); [FW](../../resources/secret-cfo/FRAMEWORKS.md#capex-execution-success-definition-governance-and-fix-playbook))
- **Stage the fixed cost and write the kill trigger.** Fixed cost is easier to add than to remove, so release it in tranches against observable milestones (month-9 volume, first-customer margin) and write the level at which the project stops. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#four-ways-to-grow-with-stage-gate-funding))

## When to use / when not

| Use | Route instead |
|---|---|
| Capex, new line, second location, automation, software build | Buying a company → `private-equity:returns`, `financial-analysis:lbo-model`, `lmm-valuation-and-normalization` |
| Hire ROI, lease vs buy, buy vs build | Setting the discount rate → `cost-of-capital` |
| Initiative above USD 250k inside `strategic-plan-3yr` | Which of many projects to fund across a holdco → `holdco-capital-allocation` |
| Post-investment review | Tax depreciation elections in depth → `fixed-asset-tax-depreciation` |
| SaaS unit economics | `private-equity:unit-economics` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Investment by period: capex, working capital, one-time costs, installation, training | Vendor quotes, ops | Yes | STOP. No investment amount, no case. |
| Incremental revenue and cost savings by period, with the driver (units × price, hours saved × rate) | Ops, sales, `fpa-analyst` | Yes | STOP. Ask for the driver; do not accept a bare annual benefit. |
| Useful life, salvage/terminal value basis | Engineering, appraisals | Yes | Default to a finite explicit horizon (5-7 years) with zero terminal value and mark `[Est]`. |
| Tax rate (federal + state), depreciation method, state conformity to bonus | CPA, `fixed-asset-tax-depreciation` | Yes | Ask the CPA; default 21% federal plus state rate, `[Est]`. |
| Discount rate and risk class | `cost-of-capital` | Yes | Use the tiered ladder in Decision rules with company WACC; mark `[Est]`. |
| Financing terms (if analyzing levered) | Lender term sheet | Optional | Analyze unlevered first. |
| Downside/upside cases and delay risk | Management | Yes | Build from ±20% shocks. |
| Delegation of authority | `CLIENT.md`, `internal-controls-design` | Yes | Use default approval ladder, `[Est]`. |

## Procedure

**Model routing:** steps 2-3 (cash-flow table, metric calculations, tornado) are mechanical: script or Haiku subagent; verify with Excel `NPV`/`IRR` or python. Steps 1, 4-7 need judgment.

1. **Frame the decision against the alternative.** State do-nothing and mutually exclusive options. Include only incremental cash flows. Exclude sunk costs; include opportunity costs (use of existing space, staff time at redeployment value), cannibalization, and any lost revenue. *Check:* every line is labeled incremental vs do-nothing; sunk costs listed and excluded.
2. **Build incremental after-tax cash flow by year:** ΔEBITDA − Δcash taxes − capex − ΔNWC (+ salvage/terminal value). Cash taxes use actual tax depreciation. For property acquired after January 19, 2025, 100% bonus depreciation applies under IRC §168(k)(1)(A) as amended by P.L. 119-21 (OBBBA), with no phase-down in the statute; §179 expensing for 2026 is USD 2,560,000 with phase-out beginning at USD 4,090,000 (IRC §179(b)(1)-(2); Rev. Proc. 2025-32 §4.24). With bonus, the year-1 tax shield ≈ capex × tax rate; many states decouple from federal bonus, so use state tax depreciation for the state component. *Check:* tax column ties to a depreciation schedule; NWC change has its own row with DSO/DIO/DPO drivers.
3. **Compute metrics.**
   - NPV = Σ CFₜ ÷ (1+r)ᵗ (Excel `=NPV(rate, CF1:CFn)+CF0`; `XNPV` for irregular dates).
   - IRR (`IRR`/`XIRR`); MIRR (`MIRR(values, finance_rate, reinvest_rate)`) when cash flows change sign more than once (IRR is not unique).
   - Payback and discounted payback (interpolate within the year).
   - Profitability index = PV of inflows ÷ initial investment (ranking under capital rationing).
   - Project ROIC = steady-state NOPAT ÷ total capital invested; EVA = (ROIC − WACC) × capital.
   *Check:* NPV at the IRR is within USD 1 of zero; recompute NPV two ways.
4. **Set the hurdle by risk class** (Decision rules). A single company-wide hurdle is acceptable only if the portfolio's risk classes sit in a narrow band. *Check:* the risk class is justified in one line; the hurdle is not chosen after seeing the IRR.
5. **Sensitivity and breakeven.** Tornado at ±20% on price, volume and cost; delay of 6 months; capex +15%. Breakeven price/volume at NPV = 0. Scenario table (downside/base/upside) and probability-weighted NPV for decision memos only. Note real options: value of staging or waiting for phased projects. *Check:* terminal value share of NPV is stated; if >60-70%, a terminal-value sensitivity is shown.
6. **Gate on non-financial factors.** Management bandwidth, capacity, strategic fit, reversibility (cost to exit), financing availability, covenant effect on `covenant-compliance-tracker` (capex limits, added debt). *Check:* each factor has a pass/flag with a sentence.
7. **Write the one-page decision memo.** Recommendation (approve / reject / defer / stage), investment, base NPV/IRR/payback vs hurdle, downside NPV, key assumptions with owners, risks and mitigants, **kill criteria** (measurable stop conditions, e.g., "stop at month 9 if utilization <55%"), **post-audit date** (12 months after go-live), and approval per delegation of authority (default ladder, `[Est]`: <USD 25k GM; USD 25-100k CEO; >USD 100k board or investment committee). Label `proposed`; no commitment or PO is placed by this skill.

**Hire ROI variant.** Fully loaded cost = salary × 1.25-1.35 (taxes and benefits) + equipment/software + recruiting at 15-25% of salary [Est, practitioner]; ramp time (sales roles 4-6 months to productivity [Est]); incremental gross profit; breakeven gross profit per month; payback in months.

**Lease vs buy / buy vs build.** Compare PV of after-tax cash flows at the after-tax cost of debt; include residual value, maintenance, insurance, ASC 842 balance-sheet effects and covenant effects.

## Decision memo template (one page)

| Field | Content |
|---|---|
| Recommendation | Approve / Reject / Defer / Stage, with one-sentence reason |
| Investment | USD total, phasing, funding source |
| Risk class and hurdle | Class 3, hurdle 17% (WACC 13% + 4) |
| Base case | NPV, IRR, payback, discounted payback, PI |
| Downside case | NPV at volume -20%, delay 6 months, capex +15% |
| Key assumptions | Value, source, owner, [Data]/[Calc]/[Est] |
| Risks and mitigants | Top 3 |
| Kill criteria | Measurable stop conditions with dates |
| Post-audit | Date, owner, metrics compared |
| Approval | Per delegation of authority; signatures are collected by the company, not by this skill |

## Decision rules & thresholds

Hurdle ladder (IRR, after-tax unless noted). Practitioner ladder [Est]; base WACC from Damodaran industry data plus a size/illiquidity premium; LMM private WACC commonly 12-18% [Est].

| Class | Examples | Hurdle |
|---|---|---|
| 1 Compliance/safety/mandatory | Regulatory | Cost-minimization, no hurdle |
| 2 Cost reduction, maintenance replacement | Equipment replacement, automation | WACC + 0-2 pts; payback ≤3 yrs |
| 3 Capacity expansion, existing products | New line, 2nd location | WACC + 3-5 pts; payback ≤4 yrs |
| 4 New product/service/market | Market entry | WACC + 6-10 pts; payback ≤5 yrs |
| 5 Acquisition | Platform / bolt-on | Platform 20-25%+ unlevered IRR; bolt-on 15-20% [Est]; route to `private-equity:returns` |
| 6 Venture/speculative | New technology | WACC + 12-20 pts; treat as options |

| Rule | Action |
|---|---|
| NPV > 0 at hurdle and downside NPV ≥ −10% of investment | Approve |
| NPV > 0 base, downside NPV < −10% of investment | Stage the investment or add a pilot gate |
| NPV < 0 at hurdle | Reject or redesign |
| Terminal value >60-70% of NPV | Show NPV with TV = 0 |
| Payback longer than the class limit | Escalate; justify strategic reason in writing |
| Capacity project when current utilization <80% | Challenge: fix utilization first |
| Initiative >USD 250k | Memo required (`strategic-plan-3yr` rule) |

### Secret CFO playbook additions
- **Set the envelope before ranking.** Fix the total capex budget first (from the long-range plan: for example a fixed cap, a share of revenue, or the 3-year average depreciation), fund maintenance first and treat growth as the residual; exceeding the envelope is a deliberate decision to a larger envelope, not drift. Triage every request High / Medium / Low before full cases are built and spend evaluation effort on the likely winners; screen growth projects on cash return vs strategic fit and police "maintenance" labels. Rank by payback plus NPV per dollar invested, not IRR alone. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#capex-envelope), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#open-envelope-triage-and-2x2-growth-screen)
- **Hard vs soft returns.** Cost removal and proven payback have tight outcome ranges; new markets and unproven demand have wide ones. Every soft-return case carries a base case and a reasonable-worst-case column; the gap is execution risk. Fund speculative growth by stage and gate. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case)
- **Project risk map and J-curve.** Name the project-specific risks (cost overrun, delay, revenue shortfall, operational inefficiency, disruption) and their likely clustering; generic sensitivities (rate +1%, sales -10%) miss them. Show the J-curve cash profile and name the biases in the room (sponsor, opponent, sunk cost). Source case: of 13 projects over USD 10m each, about 2 passed on merit. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#capex-risk-map-and-j-curve)
- **Discovery mode.** If a decent case cannot be written (early AI and similar bets), stop pretending: fund many cheap experiments from a ring-fenced pot with graduate / fund / kill gates, baseline before claiming benefits, then back one or two larger swings. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#false-financialization-and-discovery-stage-ai-spend), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#ai-economics-cost-buckets-moonshot-pot-token-spend)

## Formulas

- **NPV** = −I₀ + Σ CFₜ ÷ (1+r)ᵗ
- **IRR**: r such that NPV = 0
- **Payback** = last full year with negative cumulative CF + (unrecovered balance ÷ next year's CF)
- **Profitability index** = (NPV + I₀) ÷ I₀
- **After-tax cash flow** = (Revenue − cash costs) × (1 − t) + depreciation × t − capex − ΔNWC
- **After-tax cost of debt** = rate × (1 − t)

**Worked example** (USD k) [Calc]: class 3 expansion, company WACC 13% so hurdle 17% (WACC + 4). Cash flows: Y0 −1,000; Y1 260; Y2 320; Y3 360; Y4 360; Y5 340. NPV at 17% = **+28**; IRR = **18.1%**; payback = 3 + (1,000 − 940) ÷ 360 = **3.17 years**; discounted payback at 17% = **4.82 years**; PI = 1.028. The case clears the hurdle by 1.1 points. Volume −20% (inflows scaled): PV of inflows 1,028 × 0.8 = 822, NPV = **−178**, i.e. −17.8% of investment, worse than the −10% tolerance. Recommendation: **stage** (pilot at 50% capacity, gate on month-9 volume ≥ 85% of plan), not approve outright.

## Deliverable

1. **Verdict first:** `Stage. Base NPV USD +28k at 17% (IRR 18.1%, payback 3.2 yrs); volume −20% gives NPV USD −178k. Kill if month-9 volume <85% of plan.`
2. Assumptions table (value, source, owner, `[Data]/[Calc]/[Est]`).
3. Annual cash-flow table and metrics vs hurdle.
4. Tornado and breakeven table; scenario table.
5. Decision memo (one page) with kill criteria, post-audit date, approval route.
6. Workbook with formulas (not hardcodes). Label `proposed`.
7. **Not checked** list (e.g., state bonus conformity unconfirmed).

## Red flags

- Sunk costs in the case; benefits with no named driver.
- Ignored working capital or ramp-up; benefits at full run-rate from month 1.
- IRR quoted on non-conventional cash flows (multiple sign changes).
- Terminal value above 60-70% of NPV with no sensitivity.
- Accounting profit used instead of cash; depreciation treated as a cash cost.
- Discount rate chosen to make NPV positive; one hurdle for all risk classes.
- Synergies counted in two projects.
- No kill criteria, no post-audit.

## Common mistakes

- Using financing cost inside an unlevered discount rate (double counting).
- Forgetting state decoupling from federal bonus depreciation.
- Treating payback as a profitability measure.
- Comparing mutually exclusive projects of different lives with IRR alone (use NPV, or equivalent annual value).
- Skipping the post-audit: no learning, no accountability.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Per proposal | Business case and memo | Sponsor prepares; CFO reviews; approver per delegation |
| Month 3, 6, 9 | Gate check against kill criteria | Sponsor; CFO |
| 12 months after go-live | Post-audit: actual vs case, lessons | CFO to board |
| Annually | Re-calibrate hurdles with `cost-of-capital` | CFO |

## Sources

- IRC §168(k)(1)(A) as amended by P.L. 119-21 (OBBBA): 100% bonus for property acquired after Jan 19, 2025. IRC §179(b); Rev. Proc. 2025-32 §4.24 (2026 limits: USD 2,560,000; phase-out USD 4,090,000; verified against the Revenue Procedure).
- Damodaran industry datasets: https://pages.stern.nyu.edu/~adamodar/ ; Koller et al., *Valuation*.
- Research corpus: `research/06-strategic-cfo-holdco.md` §2.17. Hurdle ladder and hire-cost ratios are practitioner ranges [Est].
