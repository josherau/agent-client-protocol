# Close calendar template (BD0 = last day of month)

## Contents
1. Calendar
2. Quarterly and year-end add-ons
3. Owner and reviewer matrix
4. Hand-off fields to close:close-setup

## 1. Calendar
| BD | Task | Owner | Reviewer | System of record |
|---|---|---|---|---|
| −5 | Accrual estimates, bonus/commission files, cutoff notices to AP/AR/sales, IC confirmation schedule | Controller | CFO | Close tracker |
| −1 | IC balance confirmations out; inventory count if applicable | Staff accountant | Controller | ERP |
| 0 (night) | Billing period lock; bank feeds final | Revenue accountant | Controller | Billing system |
| 1 | Cash and card categorization sweep (`close:categorize`); payroll posted; AR/AP subledgers closed | AP/AR specialists | Controller | ERP |
| 2 | High-risk bank/card reconciliations (`close:reconcile`); IC matrix agreed; rev-rec waterfall tied (`revenue-recognition-606`) | Staff accountant | Controller | ERP, workbook |
| 3 | Recurring JEs: accruals, prepaids, depreciation, leases, stock comp, tax accrual (`close:adjust`); consolidation draft | Staff accountant | Controller | ERP |
| 4 | All High-account recons complete with reviewer sign-off; first-pass flux (`advisory:flux`) | Preparers | Controller | Recon tool |
| 5 | Statements drafted; flux commentary; flash KPI pack to CEO | Controller | CFO | Report pack |
| 6-7 | CFO review; final adjustments; subledger lock; management package (`close:deliver`) | Controller | CFO | |
| 8-10 | Board/lender package; covenant calc (`covenant-compliance-tracker`); lessons-learned log | CFO | CEO | |

## 2. Add-ons
Quarterly: +3 BD (tax provision update, audit-type adjustments, disclosures). Year-end: BD15-30 per audit plan (`audit-readiness`).

## 3. Owner and reviewer matrix
One column per person; no preparer is also reviewer on High accounts. Name a backup per task. Map each control task to an RCM ID (`internal-controls-design`).

## 4. Hand-off fields
Entity list; FYE; materiality basis and thresholds; flux X and Y; manual JE threshold; recon register (account, rating, frequency, preparer, reviewer); calendar; KPI targets.
