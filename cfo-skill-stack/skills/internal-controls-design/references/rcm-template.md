# Risk-and-control matrix (shared with the audit PBC list)

## Contents
1. Columns
2. Seed rows by process
3. How the PBC list and auditor requests consume the RCM
4. Test sample sizes
5. Maintenance rules

## 1. Columns
RCM ID | Process | Risk (what could go wrong) | Assertion (E existence, C completeness, A accuracy, V valuation, R rights/obligations, P presentation, CO cutoff) | Control description (who, what, when, evidence) | Type (P/D; M/A) | Frequency | Key (Y/N) | Owner | System | Evidence artifact | PBC item # | SAS 145 flag (SR significant risk, JE, SI substantive-insufficient, ITGC) | SoD note | Test sample | Last tested | Result | Deficiency ID. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
One ID per control. The PBC tracker holds the same ID. A control change edits one row; the evidence request follows.

## 2. Seed rows (adapt per client; owner roles, not names)
| ID | Process | Risk | Assertion | Control | Type / freq | SAS 145 | PBC [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
|---|---|---|---|---|---|---|---|
| ENT-01 | Entity | Tone and ethics not set | all | Code of conduct and conflict disclosures signed annually; owner personal expenses reviewed by board chair | P,M / annual | | 2 |
| ENT-02 | Entity | No independent oversight | all | Quarterly board financial review; auditor meeting twice a year | D,M / quarterly | | 2 |
| REV-01 | O2C | Revenue recognized without enforceable contract | E, CO | Contract checklist and approval before first invoice (`revenue-recognition-606`) | P,M / per contract | SR | 7 |
| REV-02 | O2C | Rev-rec waterfall wrong | A, CO | Waterfall tied to GL and billing at BD+3 by someone other than the preparer | D,M / monthly | SR | 7 |
| REV-03 | O2C | Credit memos conceal fraud or lapping | E | Credit memos above USD 1,000 or 2% of invoice approved by manager; monthly review of listing | P,D / monthly | | 7 |
| REV-04 | O2C | Uncollectible AR | V | Quarterly allowance method review against aging and write-off history | D,M / quarterly | | 8 |
| P2P-01 | Procure-to-pay | Payment for goods not received | E | Three-way match above threshold; approval per DOA in the AP tool | P,A / per invoice | | 14 |
| P2P-02 | Procure-to-pay | Unrecorded liabilities | C | Search for unrecorded liabilities each close (60 days of disbursements) | D,M / monthly | | 14 |
| P2P-03 | Procure-to-pay | Fraudulent vendor or bank-detail change | E | Callback to number on file, two-person log, signed form, 24-72 hour hold; vendor-master change report reviewed monthly outside AP | P,D / per change, monthly | SR | 14 |
| P2P-04 | Procure-to-pay | Duplicate payment | A | Weekly duplicate-payment test; recovery log | D,A / weekly | | 14 |
| PAY-01 | Payroll | Ghost employees, unauthorized raises | E, A | HR changes pay data; CEO or CFO signs payroll register each run; quarterly headcount-to-payroll reconcile | P,D / per run | SR | 18 |
| PAY-02 | Payroll | Payroll tax errors | A | 941 and W-3 reconciled to GL quarterly | D,M / quarterly | | 18 |
| TRS-01 | Treasury | Cash misappropriation | E | Owner or independent reviews bank statements online monthly; bank reconciliations by non-signer; positive pay | D,M / monthly | SR | 5 |
| TRS-02 | Treasury | Unauthorized wires | E | Bank-side dual approval above threshold; wire templates locked | P,A / per wire | | 5 |
| FIN-01 | Close | Misstatement from late entries | all | Close calendar, recon sign-offs for High accounts (`close-process-design`) | D,M / monthly | | 1 |
| FIN-02 | Close | Estimates biased | V | Estimate memo and back-test reviewed by CFO | D,M / quarterly | SR | 21 |
| JE-01 | Journal entries | Manipulation by override | E, A | Manual JEs above threshold approved by second person; monthly JE listing to CEO/CFO; top-side and post-close entries reviewed | P,D / monthly | JE, SR | 23 |
| FA-01 | Fixed assets | Improper capitalization | V | Capitalization threshold; additions above USD X reviewed against invoices | D,M / quarterly | | 11 |
| INV-01 | Inventory | Shrink, misstatement | E, V | Cycle counts by non-custodian; shrink analysis; E&O reserve reviewed quarterly | D,M / weekly, quarterly | | 10 |
| LSE-01 | Leases | Unrecorded leases | C | Lease inventory refreshed at renewal and annually; embedded-lease scan | D,M / annual | | 12 |
| DEB-01 | Debt | Covenant breach undetected | P, C | Monthly covenant calculation with forward view (`covenant-compliance-tracker`) | D,M / monthly | | 15 |
| EQU-01 | Equity | Grants without approval | R | Board approval before grant; cap table (Carta) reconciled to minutes quarterly | P,D / quarterly | | 19 |
| TAX-01 | Tax | Missed filings, nexus | C | Compliance calendar; nexus review annually | D,M / annual | | 17 |
| ITG-01 | IT | Unauthorized access | all | Access provisioning and termination within 24 hours; quarterly access review with sign-off; MFA | P,D / quarterly | ITGC | 4 |
| ITG-02 | IT | Unauthorized change | all | ERP configuration changes approved and logged; privileged access reviewed | P,D / per change | ITGC | 4 |
| FRD-01 | Fraud | Fraud undetected | E | Annual fraud-risk assessment; quarterly analytics; third-party hotline reviewed by board | D,M / quarterly | SR | 24 |

## 3. Consumption by the PBC list and auditor
`audit-readiness` generates the PBC tracker by reading the PBC column and the SAS 145 flag; walkthrough narratives come from the Process and Control columns; the IT inventory and access lists come from ITG rows. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]

## 4. Test sample sizes [H, standard SOX methodology; SMB uses low end]
Annual 1; quarterly 2; monthly 2-5; weekly 5-15; daily 20-40; multiple per day 25-60; automated: one instance plus ITGC effectiveness (route large programs to `finance:sox-testing`).

## 5. Maintenance rules
Review after each audit letter, new system, new entity or acquisition. Deficiency ID links to `audit-close-out`. Retire rows only with a note and date.
