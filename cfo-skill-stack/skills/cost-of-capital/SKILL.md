---
name: cost-of-capital
description: >-
  Builds a defensible private-company WACC (build-up method: risk-free rate, ERP, relevered beta, size premium,
  company-specific premium), sets tiered hurdle rates by risk class, and computes ROIC, incremental ROIC and EVA.
  Use when a user says "what's our WACC", "hurdle rate", "cost of equity", "size premium", "discount rate for this
  project", "ROIC vs WACC", or "what return should we require". Not for a full DCF or LBO (use
  financial-analysis:dcf-model / lbo-model), project NPV memos (business-case-evaluator), or 409A/ASC 718
  valuations (technical-accounting-memo, equity-incentive-design).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, kpi-architecture, debt-financing-selector]
  feeds: [holdco-capital-allocation, business-case-evaluator, lmm-valuation-and-normalization, exit-readiness-program]
---

# Cost of Capital

Produces the discount rate and the tiered hurdle ladder that every other capital decision in the stack is measured against: the WACC build-up workbook, a hurdle table by risk class, and a ROIC/EVA view by entity. Audience: holdco CEO/CFO, investment committee, lender, and the valuation provider or auditor who will challenge the inputs.

Governing principle: **a hurdle that is not built from dated, sourced inputs is a guess.** Every input carries a source and a vintage; every judgmental premium carries a written rationale.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the discount rate and hurdle ladder. Lenses firing by default: cash and capital, tax, people. No pricing bullet: this skill sets the rate, not the price.

- **Whoever is bound by the ladder picks the class.** A project sponsor who assigns their own risk class chooses their own hurdle; the committee, not the requester, assigns the class, and a reclassification between classes appears in the memo next to the hurdle it changes. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-layer-capital-allocation-with-post-investment-review); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Spend precision on the input that reorders projects.** Step 13 names the most sensitive input; refine it only if a plausible change flips a project's rank or an approve/reject, and otherwise accept the dated estimate and move on. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#standard-cost-governance-by-materiality-tiers))
- **Tax lens: the shield may not be there.** After-tax cost of debt and relevered beta assume the interest is deducted at the rate used; ask whose tax actually applies (a pass-through's owners, a loss position, a deductibility limit) and route to `tax-strategy-lens` (in build) before using the after-tax Kd. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Leverage moves the hurdle and the covenant together.** A higher target D/V lowers WACC on paper but narrows covenant cushion and raises the cost of the next dollar; check the target weights against the covenant breakpoint before accepting the lower rate. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leverage-priority-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#debt-capacity-by-four-credit-ratios))
- **Judge incremental ROIC on the mature year.** New capacity and new markets sit on a J-curve; testing them against the hurdle in year one condemns every expansion, and the two-year remediation rule should exclude defined ramp years. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#capex-risk-map-and-j-curve); [FW](../../resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf))
- **Reissue the ladder on stale inputs, not the calendar.** Show each input's vintage and reopen when the risk-free rate, the lender's quote on the company's own debt or the beta set moves enough to change a hurdle's decision. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#unfunded-model-and-conditional-triggers))

## When to use / when not

| Use | Route instead |
|---|---|
| Setting or refreshing the company/holdco WACC and the hurdle ladder | Project-level NPV/IRR memo → `business-case-evaluator` |
| Challenging a hurdle someone quoted ("we use 10%") | Full valuation model → `financial-analysis:dcf-model`, `financial-analysis:comps-analysis` |
| ROIC / EVA by opco for ranking | Reinvest vs distribute vs acquire decision → `holdco-capital-allocation` |
| Acquisition-return threshold for the pipeline | Target valuation and normalization → `lmm-valuation-and-normalization` |
| Rate for an equity award valuation | 409A / ASC 718 inputs → `equity-incentive-design`, `technical-accounting-memo` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Valuation date and purpose (internal hurdle vs fairness/409A-type) | User | Yes | STOP. Purpose decides whether a size premium and CSRP are defensible. |
| Risk-free rate: spot 20-yr US Treasury yield at the valuation date | Treasury.gov / FRED (pull live) | Yes | STOP. Never use a remembered rate. |
| Current Kroll recommended ERP and normalized Rf guidance | kroll.com recommended ERP page | Yes | Use 5.0% ERP and "higher of 3.5% or spot" as the last verified guidance and label `[verify current]`. |
| Industry unlevered beta | Damodaran annual dataset (pages.stern.nyu.edu/~adamodar), Kroll, or Bloomberg | Yes | STOP, or use Damodaran industry beta with the January vintage stated. |
| Size premium for the equity-value decile | Kroll Cost of Capital Navigator (CRSP deciles) | Yes if equity < ~USD 1B | Use the `[Est]` range in `references/inputs-and-benchmarks.md`, label `[Est]`, and say a Navigator pull is outstanding. |
| Target capital structure (D/(D+E)) | Industry median, lender term sheet, CLIENT.md | Yes | Use industry median and state it. |
| Marginal pre-tax borrowing rate (SOFR + quoted spread) | Lender term sheet, `debt-financing-selector` | Yes | STOP. Do not use the historical coupon. |
| Entity tax rate (cash, federal + state blended) | CLIENT.md, tax provision | Yes | Use 21% + state net of federal benefit and label `[Est]`. |
| Segment NOPAT and invested capital by opco | Consolidating TB (`holdco-consolidation-pack`) | For ROIC/EVA | Produce WACC and ladder only; mark ROIC "Not produced". |

## Procedure

**Model routing:** pulling Rf, beta tables and prior-period inputs, and the ROIC arithmetic, are mechanical (script or Haiku). Choosing the size decile, the CSRP points, the target structure and the risk-class mapping is judgment and stays with the top model.

1. **State the purpose and the premise.** Internal hurdle: the build-up below. Third-party-reviewed value (fairness opinion, ASC 820/805 work): the same inputs but the valuation firm owns the final rate; this skill prepares the challenge, not the opinion. *Check:* the purpose line is on the first tab.
2. **Risk-free rate.** Spot 20-year US Treasury at the valuation date. Kroll's guidance pairs its 5.0% ERP with the spot 20-yr yield, using a normalized floor of 3.5% when spot is lower (Kroll, reaffirmed 2 Sep 2026). [unverified at primary source: kroll.com blocked automated access (Cloudflare); figures not re-read at the publisher] *Check:* date-stamped source and the higher-of test shown as a formula.
3. **ERP.** Kroll recommended US ERP **5.0%** (lowered from 5.5% on 5 Jun 2024, reaffirmed Mar 2026 and 2 Sep 2026). [unverified at primary source: kroll.com blocked automated access (Cloudflare); figures not re-read at the publisher] If a different ERP is used (Duff & Phelps legacy 5.5%, Damodaran implied), the workbook shows both and the delta in WACC. *Check:* ERP is paired with the matching Rf basis (spot 20-yr), never a 10-yr spot with a 20-yr-based ERP.
4. **Beta.** Take the industry unlevered beta, relever at the target structure: `beta_L = beta_U × [1 + (1 − t) × D/E]`. Do not use the raw regression beta of one tiny comp. *Check:* D/E equals the weights used in step 8.
5. **Size premium.** Pick the Kroll CRSP decile from the **equity** value (market value of common), not enterprise value or revenue. Micro-cap (< ~USD 300M equity) falls in decile 10 or its sub-deciles 10a/10b/10w/10x/10y/10z. Omitting the size premium for a USD 20M-EBITDA company understates Ke by several points. Exact current decile values are Navigator-only: record the pull date, or label `[Est]`. *Check:* decile, equity value used, and source on the tab.
6. **Company-specific risk premium (CSRP).** Score each factor; sum; cap at 5.0 pts absent distress. A point needs a written fact:

   | Factor | 0 pts | +1 pt | +2 pts |
   |---|---|---|---|
   | Customer concentration | Top customer < 15% | 15–30% | > 30% |
   | Key-person dependence | Documented bench | One person owns top relationships | Founder is the business |
   | Management depth | Full team | One open critical role | No second layer |
   | Scale / diversification | > USD 25M EBITDA or 4+ lines | Single line, USD 5–25M EBITDA | < USD 5M EBITDA |

   *Check:* each point has a source document (customer list, org chart). CSRP is not used to plug toward a target answer.
7. **Cost of equity.** `Ke = Rf + beta_L × ERP + size premium + CSRP`.
8. **Cost of debt and weights.** Kd = current marginal rate (SOFR + quoted spread). After-tax `Kd × (1 − t)`. Weights are **target**, not book. For pass-throughs, use a C-corp-equivalent tax rate for the valuation convention and state that you did. *Check:* the Kd is a live quote, and the weights sum to 100%.
9. **WACC** = `E/V × Ke + D/V × Kd × (1 − t)`. Sanity band: LMM private-company WACC 11–18% `[Est]` (practitioner range, research 04 §2.14). Outside the band, re-examine size and CSRP before accepting.
10. **Hurdle ladder.** Hurdle = WACC + risk-class premium (table in Decision rules). One company-wide hurdle is acceptable only when the portfolio's risk classes sit in a narrow band. *Check:* each live project or pipeline deal in `holdco-capital-allocation` maps to exactly one class.
11. **Compute ROIC / incremental ROIC / EVA** per opco from the consolidating TB. `NOPAT = EBIT × (1 − cash tax rate)`; invested capital by the operating approach (operating NWC + net PP&E + capitalized intangibles and goodwill), cross-checked to the financing approach (debt + equity − excess cash) within 1% of average capital. *Check:* the two approaches reconcile; if not, list the unreconciled items.
12. **Cross-check against market.** LMM buyer return expectations are 20–30% levered equity IRR and 12–18% unlevered `[Est]` (research 04 §2.14). A WACC far outside the band needs a one-line reason.
13. **Sensitivity.** Show WACC at ERP ±0.5 pt, size premium ±1 pt, beta ±0.15, D/V ±10 pts. Report the most sensitive input first.

## Decision rules & thresholds

| Condition | Rule | Action |
|---|---|---|
| Project risk class 1 (compliance/safety) | No hurdle; cost-minimize | Approve on least cost |
| Class 2 cost-reduction / replacement | WACC + 0–2 pts; payback ≤ 3 yrs | |
| Class 3 capacity expansion, existing product | WACC + 3–5 pts; payback ≤ 4 yrs | |
| Class 4 new product/market | WACC + 6–10 pts; payback ≤ 5 yrs | Stage-gate |
| Class 5 acquisition | Platform 20–25%+ unlevered IRR; bolt-on 15–20% `[Est]` | See `holdco-capital-allocation` |
| Class 6 venture/speculative | WACC + 12–20 pts; treat as options | Cap the exposure |
| ROIC − WACC ≥ +3 to +5 pts | Value-creating | Candidate for reinvestment |
| ROIC < WACC for 2 consecutive years | Remediate or divest | Route to portfolio review |
| Own marginal borrowing rate > computed WACC | The WACC is wrong | Recheck Ke inputs; hurdles never sit below Kd |
| Single hurdle proposed across mixed classes | Reject unless spread of class premiums < 3 pts | Use ladder |
| CSRP > 5 pts | Treat as distress or double counting | Document or reduce |

Hurdles are after-tax, incremental, cash-flow based, with working-capital build and tax effects included. Bonus depreciation (100% for qualified property acquired after 19 Jan 2025, IRC §168(k)(1)(A) as amended by OBBBA) and §179 ($2.56M limit / $4.09M phase-out for 2026, Rev. Proc. 2025-32 §4.24) change project cash flows, not the hurdle. Verify state conformity.

### Secret CFO playbook additions
- **Marginal-funding discount rate.** Real funding arrives in discrete tranches, not at one blended rate. Discount projects at the higher of the marginal cost of the funding that will pay for them and the post-raise WACC: in the source case an 11.3% WACC with mezzanine above 20% meant discounting at about 20%. Rank competing projects by NPV per dollar invested, and keep an intrinsic-value model (light quarterly, full annual) to judge buybacks (below intrinsic) versus issuance (above). (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#discount-rate-higher-of-marginal-cost-and-post-raise-wacc)

## Formulas

- `Ke = Rf + beta_L × ERP + size + CSRP`
- `beta_L = beta_U × [1 + (1 − t) × D/E]`; `D/E = (D/V) ÷ (1 − D/V)`
- `Kd_after-tax = Kd × (1 − t)`
- `WACC = (1 − D/V) × Ke + (D/V) × Kd × (1 − t)`
- `ROIC = NOPAT ÷ average invested capital`; `Incremental ROIC = ΔNOPAT ÷ Δ invested capital`
- `EVA = (ROIC − WACC) × invested capital`
- Growth-value test: growth creates value only if ROIC > WACC. `g ≈ reinvestment rate × ROIC`.

**Worked example** (illustrative inputs, `[Est]` Rf and size premium; USD, valuation date 2026-12-07):

| Step | Value |
|---|---|
| Rf (spot 20-yr, illustrative) | 4.50% (> 3.5% floor, so spot governs) |
| beta_U 0.90; D/V 25% → D/E 0.3333; t 25% | beta_L = 0.90 × (1 + 0.75 × 0.3333) = **1.125** |
| ERP × beta_L | 5.0% × 1.125 = 5.625% |
| Size premium (decile 10 range, `[Est]`) / CSRP | 4.70% / 2.00% (customer 22% = +1, key-person = +1) |
| **Ke** | 4.50 + 5.625 + 4.70 + 2.00 = **16.83%** |
| Kd 8.00% pre-tax; after-tax | 8.00 × 0.75 = **6.00%** |
| **WACC** | 0.75 × 16.83 + 0.25 × 6.00 = **14.12%** |
| Class 3 hurdle (WACC + 3–5 pts) | **17.1–19.1%** IRR |
| Opco A: NOPAT USD 1.80M on average capital USD 7.5M | ROIC 24.0%; spread +9.9 pts; EVA = 0.099 × 7.5 = **USD 0.74M** |
| Opco A incremental: ΔNOPAT 0.60 ÷ Δcapital 2.5 | **24.0%** incremental ROIC |

## Deliverable

1. **One-line verdict first:** `WACC 14.1% (Ke 16.8%, after-tax Kd 6.0%, D/V 25%), valuation date 7 Dec 2026. Class 3 hurdle 17.1–19.1%. Most sensitive input: size premium (±1 pt = ±0.75 pt WACC).`
2. `WACC-Buildup.xlsx` (formulas, not hardcodes): inputs tab with source and vintage per row; CSRP scorecard; sensitivity table; ROIC/EVA by opco.
3. Hurdle ladder table by risk class with payback ceilings.
4. Two-page memo: premise, inputs, what moved vs prior period (variance in WACC by input), what is `[Est]`.
5. **Not checked:** list (e.g. "Size premium not pulled from Kroll Navigator; `[Est]` range used").

All outputs labelled `proposed`. House style applies.

## Red flags

- CAPM with no size premium on a sub-USD 1B-equity company.
- Nominal Rf with real cash flows, or a 10-yr Rf paired with a 20-yr-based ERP.
- Regression beta of a single micro-cap comp.
- Book-value weights; a hurdle below the company's own borrowing rate.
- Pre-tax hurdle applied to after-tax cash flows.
- CSRP above 5 pts with no distress facts; CSRP changed to hit a target answer.
- Synergies counted in the cash flows and again as a lower discount rate.
- WACC unchanged for 3+ years while rates, ERP or structure moved.

## Common mistakes

- Reading Kroll's size premium off an old handbook table instead of the current Navigator.
- Using enterprise value to pick the decile.
- Quoting "20% hurdle for acquisitions" from public statements of large acquirers as if it applied to a USD 5M-EBITDA business.
- Treating the hurdle as a precise number: report a range and the sensitivity.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Annually (January, after Damodaran refresh) | Rebuild WACC and ladder | CFO prepares; investment committee approves |
| Event: Kroll ERP/Rf change, ≥ 100 bp rate move, new debt, structure change | Refresh | CFO |
| Quarterly | ROIC / EVA by opco into portfolio review | Controller prepares; CFO reviews |

## Sources

- Kroll, Recommended US Equity Risk Premium and Corresponding Risk-Free Rates: kroll.com/en/reports/cost-of-capital/recommended-us-equity-risk-premium-and-corresponding-risk-free-rates. ERP 5.0% reaffirmed 2 Sep 2026; Rf = higher of 3.5% or spot 20-yr (via web search and BVResources summary only). [unverified at primary source: kroll.com blocked automated access (Cloudflare); figures not re-read at the publisher]
- Kroll Cost of Capital Navigator (CRSP deciles) — subscription; size premium values not verified here.
- Damodaran datasets: pages.stern.nyu.edu/~adamodar. Koller et al., *Valuation* (McKinsey), 8th ed.
- Mauboussin & Callahan, "Calculating Return on Invested Capital" (incremental ROIC).
- AICPA SSVS No. 1; AICPA/ASA/IBA valuation standards.
- Research corpus: `research/04-treasury-capital-risk.md` §2.14; `research/06-strategic-cfo-holdco.md` §2.12, §2.17. Verify current as of 2026-12-07.

See `references/inputs-and-benchmarks.md` for input sources, the size-premium handling and verification status.
