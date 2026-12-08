# Three-year contract model: hospital AI add-on

Contents: 1. Inputs · 2. Price schedule · 3. Forecast, committed and cash · 4. Shortfall and waiver · 5. Contribution · 6. Pilot · 7. Shared-savings kicker · 8. Value test and stress · 9. Reproduce.

All inputs are hypothetical `[Est]`. Unit: one completed study. Period: contract years 1-3 after a 90-day pilot. Every figure USD.

## 1. Inputs

| Input | Value |
|---|---|
| Platform fee, year 1 | 120,000 per year |
| Per-study fee, year 1 | 12.00 |
| Escalator | 3% per year, both fee lines, rounded to USD 0.01 |
| Forecast studies | 30,000 / 40,000 / 45,000 |
| Minimum studies | 24,000 per contract year |
| Variable cost at p90 | 6.80 per study |
| Rails cost | 60,000 per site-year |
| Minimum CM | 40% units; 30% rails |
| Pilot fee / credit | 30,000 / 15,000 against the year-1 platform invoice |

## 2. Price schedule

| | Year 1 | Year 2 | Year 3 |
|---|---|---|---|
| Platform fee | 120,000.00 | 123,600.00 | 127,308.00 |
| Per-study fee | 12.00 | 12.36 | 12.73 |

12.00 x 1.03 = 12.36; 12.36 x 1.03 = 12.7308, rounded to 12.73 (stated rule: round half up at each step to the cent).

## 3. Forecast, committed and cash

| | Year 1 | Year 2 | Year 3 | Total |
|---|---|---|---|---|
| Per-study revenue (forecast units x fee) | 360,000 | 494,400 | 572,850 | 1,427,250 |
| Forecast value (platform + per-study) | 480,000 | 618,000 | 700,158 | 1,798,158 |
| Minimum per-study (24,000 x fee) | 288,000 | 296,640 | 305,520 | 890,160 |
| Committed value (platform + minimum) | 408,000 | 420,240 | 432,828 | 1,261,068 |

Cash over the term, forecast: pilot 30,000 - credit 15,000 + 1,798,158 = 1,813,158. Committed cash: 30,000 - 15,000 + 1,261,068 = 1,276,068. Forecast minus committed = 537,090 = usage above the minimum (6,000 x 12.00 + 16,000 x 12.36 + 21,000 x 12.73 = 72,000 + 197,760 + 267,330 = 537,090).

## 4. Shortfall and waiver (volume 15,000 studies per year)

| | Year 1 | Year 2 | Year 3 | Total |
|---|---|---|---|---|
| Shortfall studies (24,000 - 15,000) | 9,000 | 9,000 | 9,000 | 27,000 |
| Shortfall true-up (x fee) | 108,000 | 111,240 | 114,570 | 333,810 |
| Billed revenue as written (platform + minimum) | 408,000 | 420,240 | 432,828 | 1,261,068 |
| Revenue if minimum waived (platform + 15,000 x fee) | 300,000 | 309,000 | 318,258 | 927,258 |

Waived case: Year 1 120,000 + 180,000 = 300,000; Year 2 123,600 + 15,000 x 12.36 (185,400) = 309,000; Year 3 127,308 + 15,000 x 12.73 (190,950) = 318,258; total 927,258. Committed 1,261,068 - 927,258 = 333,810 = shortfall total.

Contribution, Year 1, volume 15,000: billed as written 408,000 - 102,000 (15,000 x 6.80) - 60,000 = 246,000. Waived 300,000 - 102,000 - 60,000 = 138,000 (46.0% of 300,000).

## 5. Contribution at forecast (p90 cost, rails 60,000)

| | Year 1 | Year 2 | Year 3 | Total |
|---|---|---|---|---|
| Revenue | 480,000 | 618,000 | 700,158 | 1,798,158 |
| Variable cost (units x 6.80) | 204,000 | 272,000 | 306,000 | 782,000 |
| Rails | 60,000 | 60,000 | 60,000 | 180,000 |
| Contribution | 216,000 | 286,000 | 334,158 | 836,158 |

Floors: 6.80 / 0.60 = 11.33; 60,000 / 0.70 = 85,714. Purchasing-organisation test at 3%: 12.00 x 0.97 = 11.64; headroom 0.31 per study. Platform 120,000 x 0.97 = 116,400, above the rails floor.

## 6. Pilot

Cost: 4,000 studies x 6.80 = 27,200 + onboarding 18,000 = 45,200. Revenue net of credit: 30,000 - 15,000 = 15,000. Net investment 30,200 = 3.6% of three-year contribution (30,200 / 836,158). The pilot fee (30,000) exceeds the pilot's variable cost (27,200).

## 7. Shared-savings kicker

Cohort 6,000 admissions; baseline length of stay 4.50 days; post 4.35 (change -0.15); control change -0.05; attributable -0.10 days x 6,000 = 600 bed-days. Value per bed-day USD 900 (hospital-finance-validated variable cost). Verified saving = 540,000 (above the 150,000 threshold). Share 20% = 108,000; cap 60,000; payment 60,000 per year. Cap = 60,000 / 480,000 = 12.5% of year-1 forecast value. Three-year upside 180,000, outside committed value.

## 8. Value test and stress (not a price input)

CY2027 OPPS 0764T national unadjusted USD 150.50 (row 63): 7,500 Medicare outpatient billable studies (25% of 30,000) x 150.50 = 1,128,750; year-1 fees 480,000 = 42.5%. At CY2026 USD 135.93 (row 65): 1,019,475; 47.1%. At half the CY2027 payment: 564,375; 85.0%. Wage index, coinsurance and billing conditions are not modelled `[unverified]`.

## 9. Reproduce

```python
from decimal import Decimal as D, ROUND_HALF_UP
q = lambda x: x.quantize(D("0.01"), ROUND_HALF_UP)
plat, fee = [D(120000)], [D("12.00")]
for _ in range(2):
    plat.append(q(plat[-1] * D("1.03"))); fee.append(q(fee[-1] * D("1.03")))
vol, mn = [30000, 40000, 45000], 24000
forecast = sum(p + f * v for p, f, v in zip(plat, fee, vol))
committed = sum(p + f * mn for p, f in zip(plat, fee))
```
