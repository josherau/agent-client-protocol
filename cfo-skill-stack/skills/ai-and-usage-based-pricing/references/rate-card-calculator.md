# Rate-card calculator (per unit: cost → floor → value ceiling → recommended price)

Contents: 1. Input sheet · 2. Calculation chain · 3. Output tables · 4. Python reference implementation · 5. Checks.

The worked-example inputs are hypothetical `[Est]` values for an AI diagnostic-read service. Replace every one with client data and tag it `[Data]`.

## 1. Input sheet (one cell per driver, blue font for inputs)

| Driver | Cell | Example | Tag |
|---|---|---|---|
| Inference + infra USD per unit | infra | 0.40 | [Est] |
| Review rate (share of units a human touches) | rr | 40% | [Est] |
| Minutes per reviewed unit, p50 / p90 | m50 / m90 | 3 / 7 | [Est] |
| Loaded reviewer cost USD per minute | rate | 2.00 | [Est] |
| Support USD per unit | sup | 0.30 | [Est] |
| Compliance USD per unit | comp | 0.25 | [Est] |
| Fixed rails cost USD per site-month | railcost | 600 | [Est] |
| Min CM% reads / rails | cm_r / cm_p | 40% / 30% | [Est] |
| Reference cost to buyer USD per unit | ref | 14.00 | [Est] |
| Positive / negative differentiation USD per unit | pos / neg | 4.00 / 1.00 | [Est] |
| Customer share of surplus | s | 40% | [Est] |
| Rails price USD per site-month | rails | 1,200 | decision |
| Expected units per site-month (p10 / p50 / p90) | vol | 250 / 1,000 / 4,000 | [Est] |

## 2. Calculation chain

1. HITL50 = rr × m50 × rate = 2.40; HITL90 = rr × m90 × rate = 5.60.
2. VC50 = infra + HITL50 + sup + comp = 3.35; VC90 = 6.55.
3. Read floor = VC90 ÷ (1 − cm_r) = 10.92. Rails floor = railcost ÷ (1 − cm_p) = 857.14.
4. EVC = ref + pos − neg = 17.00.
5. Target all-in = ref + (1 − s) × (EVC − ref) = 15.80.
6. Read price (raw) = target all-in − rails ÷ vol50 = 14.60 → price point 14.50. Check ≥ read floor (10.92): pass. Rails 1,200 ≥ rails floor 857: pass.
7. Margin by line at vol50: rails CM 600 (50.0%); reads CM 11,150 (76.9%) at p50 and 7,950 (54.8%) at p90; blended 11,750 (74.8%) at p50.

## 3. Output tables

Volume scenarios (read price 14.50, rails 1,200):

| Units per site-month | All-in USD per unit | Revenue USD | Blended CM % p50 | Blended CM % p90 | All-in ≤ EVC? |
|---|---|---|---|---|---|
| 250 | 19.30 | 4,825 | 70.2 | 53.6 | No: small-site rails tier |
| 500 | 16.90 | 8,450 | 73.1 | 54.1 | Yes (thin) |
| 1,000 | 15.70 | 15,700 | 74.8 | 54.5 | Yes |
| 2,000 | 15.10 | 30,200 | 75.8 | 54.6 | Yes |
| 4,000 | 14.80 | 59,200 | 76.4 | 54.7 | Yes: consider a read volume band |

Sensitivity, read CM % at p50 minutes (review rate × USD per minute):

| Review rate | 1.50 | 2.00 | 3.00 |
|---|---|---|---|
| 20% | 87.2 | 85.2 | 81.0 |
| 40% | 81.0 | 76.9 | 68.6 |
| 60% | 74.8 | 68.6 | 56.2 |

Sensitivity, read CM % (review rate × p90 minutes at USD 2.00):

| Review rate | 5 min | 7 min | 10 min |
|---|---|---|---|
| 20% | 79.7 | 74.1 | 65.9 |
| 40% | 65.9 | 54.8 | 38.3 |
| 60% | 52.1 | 35.5 | 10.7 |

## 4. Python reference implementation

```python
infra, rr, m50, m90, rate, sup, comp = 0.40, 0.40, 3, 7, 2.00, 0.30, 0.25
railcost, rails, cm_r = 600, 1200, 0.40
ref, pos, neg, s = 14.0, 4.0, 1.0, 0.40
vc = lambda m: infra + rr * m * rate + sup + comp
floor = vc(m90) / (1 - cm_r)
evc = ref + pos - neg
target = ref + (1 - s) * (evc - ref)
price = 14.50  # price point chosen at or below target - rails/1000 and >= floor
for vol in (250, 500, 1000, 2000, 4000):
    rev = rails + price * vol
    print(vol, round(price + rails / vol, 2),
          round((rev - railcost - vc(m50) * vol) / rev * 100, 1),
          round((rev - railcost - vc(m90) * vol) / rev * 100, 1))
```

## 5. Checks

- The model reproduces the pilot's actual cost per unit within 5% before pricing.
- Every input cell is tagged; there are no hardcoded totals.
- The floor is computed at p90; the p50 figure is shown only beside it.
- Rounding is to a price point at or below the raw price and never below the floor.
