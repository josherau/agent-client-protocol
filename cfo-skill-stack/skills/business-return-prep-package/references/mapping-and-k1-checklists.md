# Mapping templates and checklists

Contents: 1 Trial-balance-to-return map; 2 K-1 review checklist; 3 K-2/K-3 worksheet; 4 CPA handoff checklist; 5 Review checklist.

## 1. Trial-balance-to-return map (template)

| GL account | Account name | Book balance (USD, FY2026) | Tax adjustment (USD) | Tax amount (USD) | Return line group | Support |
|---|---|---|---|---|---|---|
| 4000 | Revenue | | | | Gross receipts or sales | Revenue subledger |
| 5000 | COGS | | | | Cost of goods sold (Form 1125-A) | Inventory count |
| 6100 | Officer wages | | | | Compensation of officers (Form 1125-E) | Payroll register |
| 6200 | Salaries and wages | | | | Salaries and wages (net of credits) | 941 / W-3 tie |
| 6500 | Depreciation (book) | | | | Depreciation (Form 4562) | Tax register |
| 1000 | Cash | | | | Schedule L | Bank rec |

Rules: every GL account maps once; unmapped = USD 0.00; tax amount = book + documented adjustment (from `year-end-tax-close`); Schedule L total assets = balance sheet total assets at Dec 31, 2026; differences are listed, not plugged.

## 2. K-1 review checklist (per owner)

| Check | 1065 | 1120-S |
|---|---|---|
| TIN and owner type verified (W-9 on file) | Yes | Yes |
| Ownership % by day of year and any transfer | Yes | Yes (per-share, per-day; one class of stock) |
| Opening basis (prior-year ending) | Outside basis worksheet | Form 7203 stock and debt basis |
| Capital account | Tax-basis method (Item L) | n/a |
| Distributions vs basis | Yes | Yes (AAA and basis) |
| Loss limits: basis, at-risk, passive | §704(d), §465, §469 | §1366(d), §465, §469 |
| §199A statement | Box 20 code Z | Box 17 code V |
| SE earnings | Box 14 | None (wages instead) |
| Guaranteed payments / owner wages | Box 4 | W-2 (route to `s-corp-owner-compensation`) |
| Foreign items | Schedule K-3 or exception documented | Same |
| State: PTET election, composite, withholding | Route to `ptet-salt-planning` | Same |

## 3. K-2/K-3 worksheet (domestic filing exception)

| Criterion | Evidence | Met? |
|---|---|---|
| 1 No foreign activity, or passive-category only with at most USD 300 foreign tax on a payee statement | GL scan; Forms 1099-DIV | |
| 2 Direct owners all U.S. citizens or residents or listed domestic estates and trusts | Owner questionnaire; W-9s | |
| 3 Notification sent with K-1 | Copy of notice | |
| 4 No K-3 request by the 1-month date | Request log with dates | |

## 4. CPA handoff checklist
Closed trial balance and GL detail; bridge and M-1/M-3; depreciation register; owner register and K-1 data; prior-year returns; basis schedules; K-2/K-3 memo; estimated payment log; state apportionment data; open-items list with owner and date; authorization gate: nothing filed or elected until the CFO approves.

## 5. Review checklist (before sign-off)
Net income per return ties to the books plus the bridge; Schedule L balances; K-1 totals equal Schedule K; ending capital agrees to the rollforward; no K-1 with loss lacks a basis flag; extension and payment status recorded; late-filing exposure computed; e-file mandate checked; every `proposed` item has an approver.
