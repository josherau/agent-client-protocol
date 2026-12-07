# KPI dictionary template

Contents: columns; example rows; change log.

## Columns (one row per KPI)
| Field | Rule |
|---|---|
| id | `KPI-001` stable, never reused |
| name | Plain name, no abbreviations unless defined |
| layer | 1 outcome / 2 driver / 3 input |
| formula | Numerator / denominator written with units and period |
| source system and table | Where each term comes from (for example NetSuite saved search `GP_by_location`; Gusto payroll register hours) |
| basis | GAAP / non-GAAP (with reconciliation line) / operational |
| refresh cadence | Weekly (Mon 09:00) / monthly (BD10) |
| owner | A named person |
| target and basis | Plan value and where it comes from (budget version) |
| RAG thresholds | Green >= 100% plan (cost: <=); amber 90-99%; red < 90%; or absolute bands for ratios |
| lag to outcome / r | For Layer 2-3: weeks and correlation |
| caveats | Known data issues, exclusions |
| first date of definition | YYYY-MM-DD; changes require a new row and restated history |

## Example rows
| id | name | formula | source | owner | target |
|---|---|---|---|---|---|
| KPI-001 | Utilization % | Billable hours / available hours, TTM month | Timesheet system / payroll | COO | 78% |
| KPI-002 | DSO (days) | Ending AR / trailing-quarter revenue x 91 | GL AR control, GL revenue | Controller | 42 |
| KPI-003 | Gross margin % | (Revenue - COGS) / revenue, GAAP | GL | CFO | 36% |

## Change log
date | KPI id | old definition | new definition | reason | restated through | approved by
