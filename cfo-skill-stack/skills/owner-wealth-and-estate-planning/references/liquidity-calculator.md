# Liquidity-at-death calculator (2026 decedent)

Worksheet for `owner-wealth-and-estate-planning` step 2. All outputs are `proposed` and exclude state estate or inheritance tax unless entered. Federal figures: basic exclusion USD 15,000,000 (§2010(c)(3)(A)); rate 40% (§2001(c)); due 9 months after death (§6075(a)).

## Inputs (enter in USD)

| # | Input | Example |
|---|---|---|
| A | Business interests (appraised, date) | 40,000,000 |
| B | Cash and marketable securities | 5,000,000 |
| C | Real estate (residence and other) | 3,000,000 |
| D | Life insurance owned by or payable to the estate (§2042) | 2,000,000 |
| E | Other assets (retirement accounts, collectibles; note income-tax drag) | 0 |
| F | Debts and personal guarantees called | 1,000,000 |
| G | Funeral and administration expenses | 1,000,000 |
| H | Charitable and marital deductions (§§2055, 2056) | 0 |
| I | Adjusted taxable gifts (prior Form 709s) | 0 |
| J | DSUE from a predeceased spouse | 0 |
| K | State estate tax (counsel; 0 = not estimated) | 0 |
| L | Buy-sell price due from entity or estate | 0 |

## Calculation

1. Gross estate = A + B + C + D + E = 50,000,000.
2. Taxable estate = gross estate − F − G − H = 48,000,000.
3. Federal estate tax = 40% × max(0, taxable estate + I − 15,000,000 − J) = 40% × 33,000,000 = 13,200,000.
4. Month-9 cash call = tax + F + G + K + L = 15,200,000.
5. Sources in the estate = B × (1 − haircut) + D + distributable business cash = 5,000,000 + 2,000,000 = 7,000,000 (haircut 0% in the base case; use 20% [H] for volatile securities).
6. Gap = cash call − sources = 8,200,000.
7. Stress: business value × 70%. A = 28,000,000; gross estate 38,000,000; taxable 36,000,000; tax 8,400,000; cash call 10,400,000; gap 3,400,000.

## Funding tools applied to the gap

| Tool | Test | Base case result |
|---|---|---|
| §6166 | A ÷ (gross estate − F − G − H) > 35% | 40 ÷ 48 = 83.3%; deferrable tax 11,000,000; cash call falls to 4,200,000; gap closed |
| §303 redemption | Stock > 35% of (gross estate − F − G); ceiling = tax + G | 14,200,000 ceiling; needs company cash or debt capacity |
| Insurance in an irrevocable trust | Trustee free to lend or buy; no obligation to pay taxes | Counts only if free (Reg. §20.2042-1(b)(1)) |
| §6161 extension | Reasonable cause | Up to 12 months at the IRS's discretion; interest runs |
| §2032A | Qualified real property; 50% and 25% tests | Capped at 1,460,000 reduction (2026) |

## Interest while deferred (§6166)

2-percent portion tax for 2026 = 40% × 1,940,000 = 776,000 at 2%; the balance at 45% of the underpayment rate. At an assumed 7% [Est] underpayment rate: 15,520 + 322,056 = about 337,576 a year on 11,000,000 deferred (declines as installments are paid).

## Checks before sending

- Every input is dated and sourced; the appraisal is the same one used in the exit model.
- Insurance owner and payer are named on each policy.
- The month-9 operator and covenant effects of death are written down.
- Acceleration: a disposition of 50% or more of the interest ends §6166 deferral (§6166(g)(1)(A)).
