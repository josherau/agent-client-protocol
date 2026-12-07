# 12-domain rubric (v1.0, 2026-12-07)

Contents: scale; domain anchors; Level-3 evidence tests; face mapping.

## Scale
0 absent | 1 ad hoc, person-dependent | 2 defined, repeatable, manual | 3 measured, reviewed on a calendar, owner named | 4 optimized, automated, used in decisions. Level 3 and 4 need every Level-3 test below to pass; any failed test caps the domain at 2.

## Domain anchors and Level-3 tests

| # | Domain (weight) | 0 | 2 | 4 | Level-3 evidence tests (all must be true) |
|---|---|---|---|---|---|
| 1 | Accounting integrity & close (3) | Books > 60 days behind; unreconciled cash | Close by BD20; major accounts reconciled monthly | Close by BD7-10; all BS accounts reconciled and reviewed; < 3 post-close adjustments | Closed by BD10 (BD15 multi-entity); close checklist with owner and sign-off; recs done for cash, AR, AP, debt, equity and every account > USD 10,000; no suspense item older than 30 days |
| 2 | Cash & treasury (3) | No forecast; owner learns of shortfalls from the bank | Monthly cash forecast; minimum cash informal | Weekly 13-week, variance tracked, minimum-cash policy, sweep/ladder | 13-week refreshed weekly; minimum cash stated in USD and weeks of opex; covenant headroom monthly |
| 3 | Reporting & KPIs (2) | Statements only at tax time | Monthly P&L/BS > 10 days after month end, no KPIs | Package by BD10, weekly KPI scorecard, budget vs actual with owners | Package by BD12 at latest; every KPI has one owner and a dictionary entry; variance > 10% explained |
| 4 | Planning (2) | None | Annual budget, static | Driver-based rolling forecast, scenarios, 3-year plan | Budget, rolling forecast and 3-year plan reconcile; forecast accuracy tracked |
| 5 | Controls & fraud risk (3) | One person does everything; no approvals | Approval matrix exists, partly followed | SoD enforced, bank call-back, dual approval, reviewed access, annual COSO-based self-assessment | Initiate/approve/record/reconcile separated or compensated by review; call-back on bank-detail changes; dual approval above threshold; access review twice a year |
| 6 | Working capital (2) | No aging review | Monthly aging review | Weekly collections cadence, DSO/DPO targets, credit policy, counts reconciled | Aging ties to GL; DSO/DPO targets set; credit limits exist; inventory counts reconciled where applicable |
| 7 | Payroll, HR, classification (2) | Late deposits; misclassification risk | Deposits timely; 1099 process informal | Payroll reconciled each cycle to GL and 941; I-9 and classification reviewed annually | Each quarter's payroll ties to 941 within USD 1; deposits on schedule; contractor list reviewed annually |
| 8 | Tax & compliance (3) | Missed filings; no calendar | Filed on extension; reactive | Calendar owned; quarterly planning; nexus reviewed; good standing verified | Filing calendar with owner; estimates planned quarterly; sales-tax nexus reviewed in last 12 months; payroll deposits verified monthly |
| 9 | Systems & data (1) | Spreadsheets only; shared logins | QBO + bank feeds + a few apps; manual transfers | Integrated stack; SSO/MFA; documented data flows; backups | System of record per data domain; MFA on all finance systems; no critical process only in one spreadsheet |
| 10 | People & org (1) | Key-person single point of failure | Bookkeeper + outside CPA; unclear roles | Role scorecards; backups; hiring plan tied to growth | Backup named for every critical task; SOPs exist |
| 11 | Debt, capital, lenders (2) | Covenants unknown; documents unfiled | Covenants known; tested at year end | Quarterly compliance with headroom; lender calls scheduled; maturity ladder | Covenant map exists; tests at least quarterly; maturity ladder current |
| 12 | Governance & legal entity (1) | Not in good standing; no minutes | Minutes sometimes; agreements dated | Calendar, minutes, intercompany agreements, clean cap table | Good standing verified in last 90 days; minutes/consents for annual actions; cap table reconciles to ledger |

## Four Faces mapping

| Face | Domains | Note |
|---|---|---|
| Steward | 1, 2, 5, 8, 12 | Protect and preserve; gate domains are 1, 2, 5, 8 |
| Operator | 6, 7, 9, 10 | Run finance efficiently; add cost-of-finance (see `finance-org-design`) as a supplementary row |
| Strategist | 4, 11 | Planning and capital structure; supplementary rows: capital allocation (hurdle rates, 12-month post-investment review), pricing/unit economics (contribution by product/customer known; pricing reviewed annually) |
| Catalyst | 3 | KPI ownership; supplementary rows: business partnering (3-7 owned metrics per department head, monthly 30-minute review), incentives (bonus/commission tied to scorecard KPIs), decision memos for spend > the client's threshold |

Supplementary rows are scored 0-4 with the same evidence rule, shown in the face average but excluded from the weighted index.
