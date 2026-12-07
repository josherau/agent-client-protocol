# Books-quality evidence tests

Contents: test list; pass criteria; output format.

| # | Test | Pass criterion | Fail output |
|---|---|---|---|
| 1 | Bank recs for last 3 months, every account | Signed/dated; unreconciled items itemized and < 30 days old | Account, month, difference USD |
| 2 | AR aging total vs GL control | Difference = 0 or itemized with dates | USD difference |
| 3 | AP aging total vs GL control | Same | USD difference |
| 4 | Payroll liabilities vs 941/state returns, last 4 quarters | Within USD 1 per quarter | Quarter, difference |
| 5 | Loan balances vs lender statements | Within USD 1 | Instrument, difference |
| 6 | Equity roll-forward (owner contributions, distributions, NI) | Opening + activity = closing | Break |
| 7 | Suspense / uncategorized / ask-my-accountant balance | Zero, or < 0.5% of revenue and < 30 days old | Balance and oldest date |
| 8 | Negative balances in AR, AP, inventory, liability accounts | None, or explained | Account list |
| 9 | Round-dollar manual JEs in last 5 days of any period, last 6 periods | None unexplained | JE ids |
| 10 | Owner personal expenses / commingling | Separate accounts; reimbursements documented | Amount, period |
| 11 | Revenue cutoff: invoices dated within 5 days after period end vs delivery evidence | Sample of 10 clean | Exceptions |
| 12 | Vendor master: bank-detail changes in last 12 months with call-back evidence | 100% verified | Vendor, date |
| 13 | Payroll ghost test: employees with no timesheet or no 941 wages; bank account shared with a vendor | Zero hits | Employee ids |

Output: `diagnostic_evidence.csv` with columns test_id, account/entity, period, observed, expected, difference_usd, status (pass/fail/NS), evidence_file, date.

Not-passed handling: a failed test does not create an adjusting entry here. Route to `close:reconcile`, `close:categorize` or `close:je` and label the correction `proposed`.
