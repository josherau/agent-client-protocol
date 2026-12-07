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
  depends_on: [client-context-setup, s-corp-owner-compensation, ptet-salt-planning, retirement-plan-tax-design, fixed-asset-tax-depreciation]
  feeds: [tax-planning-meeting, entity-selection-conversion, year-end-tax-close]
---

# QBI §199A Planning

Produces the 2026 QBI deduction by owner and by trade or business, the binding limitation (taxable income cap, wage/UBIA limit, SSTB reduction), and a ranked list of levers with USD effects. Audience: owners and the CPA preparing the return. The governing principle: **every planning lever that lowers QBI (retirement, PTET, bonus, §179, self-employed health insurance) or changes wages must be run through the §199A formula, not valued at the gross marginal rate.**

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
| W-2 wages paid by each business (Box 1 wages only attributable to QBI), UBIA of qualified property | Payroll (Gusto), fixed-asset register | Yes | STOP. Wages for an S-corp include owner W-2. |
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

1. **Classify each activity.** Trade or business under §162 (rental: Rev. Proc. 2019-38 safe harbor, 250 hours of rental services per year, separate books); SSTB under §199A(d)(2) and Treas. Reg. §1.199A-5 (health, law, accounting, actuarial science, performing arts, consulting, athletics, financial services, brokerage, investing and investment management, trading, dealing; or where the principal asset is the reputation or skill of one or more employees or owners). *Check:* each business has a written classification with the regulation reference.
2. **Determine the owner's zone** (2026): threshold USD 201,750 single / USD 403,500 MFJ; top of the range USD 276,750 / USD 553,500 (OBBBA widened the range to USD 75,000 / USD 150,000 for tax years after 12/31/2025). Below the threshold: deduction = lesser of 20% of QBI or 20% of taxable income less net capital gain; no wage limit or SSTB test. In the range: phase-in percentage = (taxable income − threshold) ÷ range. Above: full limitations. *Check:* zone stated with taxable income and the percentage.
3. **Compute the deduction per business** (Formulas), then combine: total = Σ per-business deductions (+ 20% of qualified REIT dividends and PTP income) limited to 20% × (taxable income − net capital gain). Add the USD 400 minimum deduction where total QBI from businesses in which the taxpayer materially participates is ≥ USD 1,000. *Check:* the result equals the return software output within USD 1; reconcile differences.
4. **Test aggregation** (Treas. Reg. §1.199A-4): common ownership ≥50% for the majority of the year (including the last day); same tax year; no SSTB; and two of three factors (same products/services; shared facilities or centralized business functions; operations in coordination). Aggregation lets high-wage entities support low-wage entities. Irrevocable-ish: once aggregated, must continue unless facts change. *Check:* disclosure statement drafted (`proposed`).
5. **Test the SSTB crack and pack rules** (Treas. Reg. §1.199A-5(c)(2)): a business is not an SSTB under the de minimis rule if SSTB receipts are ≤10% of gross receipts (gross receipts ≤ USD 25M) or ≤5% (above USD 25M); ≥50% common ownership and >80% of the non-SSTB's services or property provided to the SSTB means the non-SSTB is treated as part of the SSTB. *Check:* each related-entity pair has a receipts table.
6. **Run lever scenarios** with the exact formula (not marginal rates):
   - **Raise W-2 wages** (S-corp above threshold): net = Δ deduction × rate − Δ FICA (both halves) + employer FICA deduction × rate.
   - **Retirement contributions:** employer contributions to an S-corp owner's plan are a deductible expense of the S-corp and reduce QBI; deductions for a sole proprietor's or partner's plan contributions, half of SE tax and SE health insurance reduce QBI directly (Treas. Reg. §1.199A-3(b)(1)). Employee deferrals come out of W-2 wages already counted and do not reduce QBI.
   - **PTET, bonus, §179:** reduce QBI.
   - **Reduce taxable income below the threshold** (cash balance plan, charitable) to unlock the unlimited deduction.
   - **Shift income** to a non-SSTB entity only within the crack/pack rules.
   *Check:* each lever has Δ deduction, Δ cost, Δ net tax.
7. **Document and flag.** Classification memo, aggregation statement, wage allocation. *Check:* K-1 reporting of W-2 wages and UBIA (Box 17 code V) matches.

### Escalate to the CPA before proceeding

- Any reliance on aggregation, or on the crack-and-pack rules: the CPA signs the disclosure statement and owns the position.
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
- Using book wages rather than W-2 Box 1 wages attributable to the business for the limit.
- Forgetting that the USD 400 minimum requires material participation (§469(h)).

- Using the prior-year thresholds when the return software has not been updated.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Q3-Q4 projection | Deduction and levers | CFO prepares; CPA reviews |
| Year-end (payroll) | Wage decisions by 12/31 | CFO; owner approves |
| Return preparation | Final computation, disclosures | CPA |

## Sources

- IRC §199A; Treas. Reg. §§1.199A-1 to -6; Rev. Proc. 2019-38; OBBBA P.L. 119-21 (permanence, range USD 75,000/150,000, USD 400 minimum).
- Verified 2026-12-07: thresholds USD 201,750/403,500 and range tops USD 276,750/553,500 (Spidell summary of Rev. Proc. 2025-32); range and minimum deduction (Texas CPA Society, BDO, Illinois Tax School summaries). Indexing of the USD 400/USD 1,000 amounts after 2026 differs among sources: verify current.
- `references/rates-2026.md`; research corpus `research/02-tax.md` §2.14.
