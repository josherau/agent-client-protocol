# Forecast templates and checklists

Contents: 1 Driver tree template; 2 13-week layout; 3 Collection curve; 4 Lever register; 5 Reforecast lock rules; 6 Accuracy log; 7 Hiring gate checklist. Amounts are illustrative [Est].

## 1 Driver tree template
| Line | Driver | Formula | Owner | Source system |
|---|---|---|---|---|
| Services revenue | Billable staff x hours x realized rate, by tier | sum(hours_i x rate_i) | Practice lead | Time and billing |
| Product revenue | Units x price x mix by SKU | sum(units x price) | Sales lead | ERP, CRM |
| Recurring revenue | Opening customers x retention + new x price | per `kpi-architecture` | CS lead | Billing |
| People cost | Headcount x loaded cost | salary x (1 + 7.65% + benefits load) | Department head | HRIS, payroll |
| Non-people cost | Fixed, step, variable | by behaviour | Budget owner | GL |
| Contingency | One visible line | 1.5% of revenue [Est] | CFO | Plan |

## 2 13-week layout
Rows: opening cash; receipts by customer (weeks 1-4 by invoice; 5-13 by billing x curve); other receipts; payroll and payroll taxes; vendor payments; rent and fixed; debt service; tax and owner distributions; capex; bonus and one-offs; ending cash; floor; headroom; ladder status. Columns: week-ending date, this forecast, prior forecast, actual (once landed), variance, timing/performance tag.

## 3 Collection curve (starting point [Est])
| Segment | Paid +0-30 days | +31-45 | +46-60 | +61+ |
|---|---|---|---|---|
| Large, contract | 20% | 50% | 25% | 5% |
| Small, card or ACH | 70% | 25% | 5% | 0% |
Replace with 12 months of cash application by segment; recompute quarterly.

## 4 Lever register
Lever | action | cash effect by week (cumulative) | net at week 13 | type timing/permanent | backlash | lead time | owner | pre-approved Y/N | date approved.

## 5 Reforecast lock rules
1. Plan is read-only after board approval; any change is a re-budget with approver, date and reason.
2. Forecast versions are numbered, dated and archived; no overwriting.
3. Closed months are actuals only; forecast starts at the first open month.
4. A forecast shown to a lender or board carries the version number and the covenant tests computed from that same version.
5. Re-budget triggers [Est]: acquisition or disposal; loss of a customer above 15% of revenue; covenant reset; YTD revenue outside plan by more than 10%.

## 6 Accuracy log
| Week ending | Line | Horizon (weeks ahead) | Forecast | Actual | Abs % error | Signed error |
Rolling: MAPE, WAPE and bias by line and horizon; gate: 1-4 week receipts MAPE > 10% in most of 6 weeks suspends the long forecast.

## 7 Hiring gate checklist
1. Loaded cost per month (salary x (1 + 7.65% + benefits load) / 12) and start date.
2. 13-week minimum cash with the hire >= floor + 3 months of loaded cost.
3. Covenant cushion >= 10% on each test date for the next 12 months, with the hire.
4. Revenue driver for the role: signed or in backlog, with a dated start; ramp assumption stated.
5. Named owner and a review date at 90 days.
6. If any test fails: defer the start date until the test passes, or fund the role with a named cost offset.
