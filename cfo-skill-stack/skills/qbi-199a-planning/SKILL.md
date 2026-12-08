---
name: qbi-199a-planning
description: >-
  Computes and optimizes the §199A qualified business income deduction under the permanent post-OBBBA rules:
  2026 thresholds (USD 201,750 single / USD 403,500 MFJ), the widened phase-in range (USD 75,000 / USD 150,000),
  the USD 400 minimum deduction, W-2 wage and UBIA limits, SSTB treatment, aggregation, and the interactions with
  owner pay, retirement contributions, PTET and bonus depreciation. Use when a user says "QBI deduction",
  "199A", "20% pass-through deduction", "SSTB", "W-2 wage limit", "aggregate our businesses", or "does bonus
  hurt QBI". Not for owner salary setting (s-corp-owner-compensation) or entity choice (entity-selection-conversion).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, s-corp-owner-compensation, ptet-salt-planning, retirement-plan-tax-design, fixed-asset-tax-depreciation]
  feeds: [tax-planning-meeting, entity-selection-conversion, year-end-tax-close]
---

# QBI §199A Planning

Produces the 2026 QBI deduction by owner and by trade or business, the binding limitation (taxable income cap, wage/UBIA limit, SSTB reduction), and a ranked list of levers with USD effects. Audience: owners and the CPA preparing the return. The governing principle: **every planning lever that lowers QBI (retirement, PTET, bonus, §179, self-employed health insurance) or changes wages must be run through the §199A formula, not valued at the gross marginal rate.**

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the §199A deduction. The skill is the tax lens, so the bullets give the cash and structure consequences. Lenses firing by default: tax, cash, people (owner and CPA), risk.

- **Run the levers jointly, not one at a time.** Retirement contributions, PTET, bonus depreciation and a W-2 wage raise each reduce or raise QBI, and the binding limit (taxable income, wage/UBIA, SSTB) can switch between them. Evaluate the stack once, in the owner's zone, before any single lever is approved elsewhere in the plan. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **A wage raise is a cash cost and a fixed cost.** The FICA is paid now to buy a deduction at filing, and the higher salary persists into years when the break-even fails or the rules change; it also reduces distributions the owner is counting on. Prefer the lever that can be switched off next year. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#overhead-sized-to-the-sustainable-base); [FW](../../resources/secret-cfo/FRAMEWORKS.md#owner-distributions-that-outrun-cash))
- **Intercompany prices are a tax position.** Moving income to a non-SSTB entity depends on what the entities charge each other for rent, fees and services; set those at documented market terms, because the price is what the position rests on. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions); [doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Position strength is the owner's risk; the CPA signs it.** Aggregation and rental trade-or-business conclusions are where owners push, so label each as should, more likely than not or substantial authority, and have the statement and hours log written now, not at examination. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#refusing-fraudulent-addbacks); [FW](../../resources/secret-cfo/FRAMEWORKS.md#three-lines-for-ethical-grey-zones))
- **A one-time gain can flip the binding limit.** A sale, a large capital gain or a mid-year loss changes the taxable-income cap and the zone; run the base and a reasonable worst case with the gain in, and re-run whenever projected taxable income moves into the phase-in range or an exit enters the plan. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case); [FW](../../resources/secret-cfo/FRAMEWORKS.md#unfunded-model-and-conditional-triggers))

## When to use / when not

| Use | Route instead |
|---|---|
| Projecting the deduction for a pass-through owner | Choosing the wage level → `s-corp-owner-compensation` (this skill computes the break-even) |
| Above-threshold owner with low W-2 wages | Entity form → `entity-selection-conversion` |
| Rental real estate: does it qualify as a trade or business? | Cost segregation / bonus → `fixed-asset-tax-depreciation` |
| PTET or retirement decisions affecting QBI | `ptet-salt-planning`, `retirement-plan-tax-design` |
| Planning orchestration | `tax-planning-meeting` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Owner taxable income before the QBI deduction, filing status | Owner projection (`tax-planning-meeting`) | Yes | STOP. The threshold test depends on it. |
| QBI by trade or business (net of deductions attributable: half SE tax, SE health insurance, retirement plan) | K-1s, entity P&L | Yes | STOP and list entities. |
| W-2 wages paid by each business (§199A(b)(4): the §6051(a)(3) and (8) amounts, i.e. Box 1 wages plus elective deferrals, allocable to QBI and filed with SSA by the 60th day after the due date, including extensions), UBIA of qualified property | Payroll (Gusto), fixed-asset register | Yes | STOP. Wages for an S-corp include owner W-2. |
| SSTB classification per business | CPA, business description | Yes | Ask. |
| Common ownership data for aggregation | Cap table, operating agreements | For aggregation | Skip aggregation; note. |
| Net capital gain, qualified REIT dividends, PTP income, prior-year QBI losses | CPA | Yes | Ask. |

If `clients/<client>/CLIENT.md` is absent, ask these before starting, then offer to create it:

1. Entity types and owners, filing status, estimated 2026 taxable income?
2. W-2 wages by entity and the fixed-asset register available?
3. Any SSTB or related-party service arrangements?
4. Any rental real estate?
5. Who is the CPA?

## Procedure

**Model routing:** Steps 2, 3, 6 (limitation arithmetic, scenario sweeps) are mechanical: Haiku or a script. Steps 1, 4, 5, 7 (classification, aggregation, lever judgment, memo) need the top model.

1. **Classify each activity.** Trade or business under §162 (rental: Rev. Proc. 2019-38 safe harbor, 250 hours of rental services per year, separate books); SSTB under §199A(d)(2) and Treas. Reg. §1.199A-5(b)(2) (health, law, accounting, actuarial science, performing arts, consulting, athletics, financial services, brokerage, investing and investment management, trading, dealing; or where the principal asset is the reputation or skill of one or more employees or owners). *Check:* each business has a written classification with the regulation reference.
2. **Determine the owner's zone** (2026): threshold USD 201,750 single / USD 403,500 MFJ; top of the range USD 276,750 / USD 553,500 (OBBBA §70105(a) widened the range to USD 75,000 / USD 150,000 for tax years beginning after 12/31/2025: §199A(b)(3)(B), (d)(3)(A); thresholds per Rev. Proc. 2025-32 §4.26). Below the threshold: deduction = lesser of 20% of QBI or 20% of taxable income less net capital gain; no wage limit or SSTB test. In the range: phase-in percentage = (taxable income − threshold) ÷ range. Above: full limitations. *Check:* zone stated with taxable income and the percentage.
3. **Compute the deduction per business** (Formulas), then combine: total = Σ per-business deductions (+ 20% of qualified REIT dividends and PTP income) limited to 20% × (taxable income − net capital gain). Add the USD 400 minimum deduction where total QBI from businesses in which the taxpayer materially participates is ≥ USD 1,000 (§199A(i)(1)-(2); both amounts indexed for years beginning after 2026, §199A(i)(3)). *Check:* the result equals the return software output within USD 1; reconcile differences.
4. **Test aggregation** (Treas. Reg. §1.199A-4(b)(1)(i)-(v)): same person or group owns 50% or more of each business (directly or by §267(b)/§707(b) attribution) for a majority of the year including the last day; same tax year; no SSTB; and at least two of three factors (same or customarily offered-together products/services; shared facilities or significant centralized business elements; operations in coordination or reliance). Aggregation lets high-wage entities support low-wage entities. Once aggregated, the individual must report consistently in later years, with a change only on a significant change in facts and circumstances (§1.199A-4(c)(1)). *Check:* disclosure statement drafted (`proposed`).
5. **Test the SSTB de minimis and related-party rules** (Treas. Reg. §1.199A-5(c)): under the de minimis rule (§1.199A-5(c)(1)) a business is not an SSTB if SSTB receipts are less than 10% of gross receipts (gross receipts of USD 25M or less) or less than 5% (gross receipts above USD 25M); where a business provides property or services to a commonly owned (50% or more, §267(b)/§707(b) attribution) SSTB, that portion is treated as a separate SSTB (§1.199A-5(c)(2)(i)-(ii); there is no 80% test in the final regulation). *Check:* each related-entity pair has a receipts table.
6. **Run lever scenarios** with the exact formula (not marginal rates):
   - **Raise W-2 wages** (S-corp above threshold): net = Δ deduction × rate − Δ FICA (both halves) + employer FICA deduction × rate.
   - **Retirement contributions:** employer contributions to an S-corp owner's plan are a deductible expense of the S-corp and reduce QBI; deductions for a sole proprietor's or partner's plan contributions, half of SE tax and SE health insurance reduce QBI directly (Treas. Reg. §1.199A-3(b)(1)(vi)). Employee deferrals come out of W-2 wages already counted and do not reduce QBI.
   - **PTET, bonus, §179:** reduce QBI.
   - **Reduce taxable income below the threshold** (cash balance plan, charitable) to unlock the unlimited deduction.
   - **Shift income** to a non-SSTB entity only within the crack/pack rules.
   *Check:* each lever has Δ deduction, Δ cost, Δ net tax.
7. **Document and flag.** Classification memo, aggregation statement, wage allocation. *Check:* K-1 reporting of W-2 wages and UBIA (Form 1120-S K-1 Box 17 code V; Form 1065 K-1 Box 20 code Z) matches.

### Escalate to the CPA before proceeding

- Any reliance on aggregation, or on the related-party SSTB rules: the CPA signs the disclosure statement and owns the position.
- Rental activities: the §162 trade-or-business conclusion (and the Rev. Proc. 2019-38 statement) is the CPA's.
- Large capital gains or losses in the year: the taxable-income cap and QBI loss carryforwards change the result; use the CPA's full return computation.
- Trusts and estates as owners: separate threshold rules and K-1 reporting.
- Treat every figure from this skill as a projection `[Est]` until the return software output is reconciled.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Taxable income < threshold | 20% of QBI deduction regardless of wages; maximize by lowering taxable income, not by adding wages. |
| In range, non-SSTB | Wage limit applies by phase-in %; extra wages have partial value. |
| In range, SSTB | Applicable percentage = 1 − phase-in %: QBI, wages, and UBIA scaled; then limits phased in. |
| Above range, SSTB | Zero deduction (except the USD 400 minimum where qualifying). Planning is about getting under the range. |
| Above range, non-SSTB, 50% × W-2 < 20% × QBI | Wage-limited: deduction = the wage/UBIA limit. Raise wages only up to the break-even where 50% × W-2 = 20% × QBI, and only if net positive after FICA. |
| Wage raise break-even | Net positive only if Δ deduction × rate > Δ FICA (15.3% under the SS base, 2.9% above) less employer-FICA tax effect. |
| Rental with < 250 hours or no separate books | May fail the trade or business test; no QBI. |
| Planned bonus/§179 reducing QBI | Compare the deduction lost × 37% against the deduction gained; usually bonus still wins, but check the wage-limited case. |
| Taxable income cap binds | Deduction limited to 20% × (taxable income − net capital gain): large capital gains reduce it. |

## Formulas

- **Per-business deduction (above range, non-SSTB)** = min(20% × QBI; max(50% × W-2 wages; 25% × W-2 wages + 2.5% × UBIA)).
- **In range, non-SSTB** = 20% × QBI − phase-in % × (20% × QBI − wage/UBIA limit) (reduction applies only if the limit < 20% QBI).
- **In range, SSTB**: scale QBI, W-2 wages and UBIA by (1 − phase-in %), compute as above, then apply the reduction with the same phase-in %.
- **Phase-in %** = (taxable income − threshold) ÷ USD 150,000 (MFJ) or ÷ USD 75,000 (other).
- **Overall cap** = 20% × (taxable income − net capital gain).
- **Break-even wage** (wage-limited, non-SSTB): W where 50% × W = 20% × (QBI0 − (W − W0) − employer FICA on the increment).

**Worked example** (USD, 2026, MFJ; QBI USD 500,000; W-2 wages USD 150,000; UBIA USD 400,000) [Calc]:

| Case | Calculation | Deduction |
|---|---|---|
| Taxable income USD 600,000 (above USD 553,500), non-SSTB | limit = max(50% × 150,000 = 75,000; 25% × 150,000 + 2.5% × 400,000 = 47,500) = 75,000 < 100,000 | **USD 75,000** |
| Taxable income USD 450,000 (in range; phase-in = 46,500 ÷ 150,000 = 31%), non-SSTB | 100,000 − 31% × (100,000 − 75,000) | **USD 92,250** |
| Same, SSTB (applicable % = 69%) | QBI 345,000; wages 103,500; UBIA 276,000; 20% QBI = 69,000; limit = max(51,750; 25,875 + 6,900) = 51,750; 69,000 − 31% × 17,250 | **USD 63,653** |
| Raise wages USD 150,000 → 200,000 (above range): FICA both halves rises USD 5,728 (12.4% × 34,500 + 2.9% × 50,000); QBI falls to 500,000 − 50,000 − 2,864 = 447,136 | new deduction = min(20% × 447,136 = 89,427; 100,000) | Δ = **+USD 14,427** |
| Net of the wage raise at 37% | 14,427 × 37% = 5,338 − (5,728 − 2,864 × 37% = 4,668) | **+USD 670 per year**: marginal; not worth a reasonable-comp story |

## Deliverable

1. **Verdict first:** `2026 QBI deduction USD 75,000 (above-range, non-SSTB, wage-limited: 50% of USD 150,000 W-2). 20% of QBI would be USD 100,000; USD 25,000 is lost to the wage limit. Best lever: none above break-even (wage raise nets +USD 670).` (format; fill from data)
2. **Zone table** per owner: taxable income, threshold, range, phase-in %.
3. **Deduction build** per business: QBI, wages, UBIA, SSTB, limit, result.
4. **Lever table:** lever | Δ deduction | Δ cost | Δ net tax | risk.
5. **Aggregation and classification memo** (draft, `proposed`).
6. **Not checked:** qualified REIT/PTP income; prior-year QBI loss carryforward if not provided.

## Red flags

- Above-threshold SSTB with no planning for taxable income.
- S-corp with owner W-2 at USD 0 or low wages leaving the deduction wage-limited.
- Rental activity treated as QBI without §162 support or the safe harbor.
- Aggregation claimed without ≥50% ownership evidence.
- Retirement, PTET and bonus modeled at the gross rate with no QBI offset.
- 2025 thresholds (USD 197,300 / 394,600) or the old USD 50,000/100,000 range used in a 2026 projection.

## Common mistakes

- Forgetting that the 2026 range is wider; more taxpayers are partially phased.
- Raising wages "to get the deduction" without the break-even.
- Applying the deduction to wages, guaranteed payments or capital gains.
- Ignoring the taxable-income cap when large capital gains exist.
- Not reporting K-1 wage and UBIA data correctly.
- Using book wages rather than the §199A(b)(4) W-2 wages (Box 1 plus elective deferrals) attributable to the business for the limit.
- Forgetting that the USD 400 minimum requires material participation (§469(h)).

- Using the prior-year thresholds when the return software has not been updated.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Q3-Q4 projection | Deduction and levers | CFO prepares; CPA reviews |
| Year-end (payroll) | Wage decisions by 12/31 | CFO; owner approves |
| Return preparation | Final computation, disclosures | CPA |

## Sources

- IRC §199A; Treas. Reg. §§1.199A-1 to -6; Rev. Proc. 2019-38 §3.03(A)-(C) (separate books; 250 hours per year, or in any 3 of 5 consecutive years for enterprises of 4 or more years; contemporaneous records); OBBBA P.L. 119-21 (permanence, range USD 75,000/150,000, USD 400 minimum).
- Verified 2026-12-08 at primary sources: thresholds USD 201,750 single / USD 403,500 MFJ (range tops USD 276,750 / USD 553,500) per Rev. Proc. 2025-32 §4.26; range USD 75,000/150,000 per §199A(b)(3)(B), (d)(3)(A) as amended by OBBBA §70105(a); USD 400 minimum and USD 1,000 QBI floor per §199A(i), indexed after 2026 under §199A(i)(3) (rounded to a multiple of USD 5).
- `references/rates-2026.md`; research corpus `research/02-tax.md` §2.14.
- For tax years beginning in 2027, use references/rates-2027.md.
