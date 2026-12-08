# Control Matrix, Vendor Change SOP, Bank Checklist and Incident Runbook

Contents
1. Payment Control Matrix template
2. Vendor bank-change SOP and callback script
3. Bank configuration checklist
4. Crime-policy crosswalk template
5. Incident runbook (BEC wire sent)
6. Tabletop scenarios
7. Maturity scoring guide

All thresholds are [Est] conventions unless a source is named. Every artifact below is a `proposed` draft until the CFO approves.

## 1. Payment Control Matrix template
| # | Control | Threat addressed | Owner | Frequency | System setting | Test evidence | Score 0-3 | Gap / fix date |
|---|---|---|---|---|---|---|---|---|
| 1 | Callback on any new vendor or bank change | BEC vendor impersonation | AP lead | Each change | AP system: bank-field edit requires second user | Callback log: name, time, number | | |
| 2 | 24-72 hour hold on first payment to new/changed bank details | BEC | Controller | Each change | Payment hold flag | Hold report | | |
| 3 | Micro-deposit test | Wrong or fraudulent account | AP | New accounts | Platform feature | Confirmation | | |
| 4 | Vendor master create/edit restricted to 2 users | Insider fictitious vendor | CFO | Quarterly | Role matrix | Entitlement export | | |
| 5 | Monthly vendor-change report reviewed outside AP | Detection | CFO / CEO | Monthly | Audit-trail report | Signed review | | |
| 6 | Create vs release separation | Single-user fraud | Treasury | Quarterly | Bank roles | Entitlement report | | |
| 7 | Dual approval bands | Large unauthorized release | CFO | Each release | Bank approval workflow | Approval logs | | |
| 8 | Bank daily limits per user / account | Limit exposure | CFO | Annual | Bank limit settings | Bank letter | | |
| 9 | Payee positive pay for checks over USD 1K | Check fraud | Controller | Daily | Issue file upload | Exception decisions | | |
| 10 | ACH debit block or filter | Unauthorized debits | Treasury | Daily review | Bank filter | Bank confirmation | | |
| 11 | MFA and dedicated device for banking | Account takeover | IT | Quarterly | Bank MFA, IP allow-list | User list | | |
| 12 | DMARC at quarantine/reject; external banner; forwarding-rule detection | Email compromise | IT | Quarterly | DNS and mail rules | DMARC lookup | | |
| 13 | Payment-run exception report | Duplicate, split, round-dollar payments | AP lead | Each run | Report | Signed report | | |
| 14 | Weekly duplicate-payment test | Duplicates | AP | Weekly | Script | Results log | | |
| 15 | Payroll direct-deposit change verification | Payroll diversion | HR | Each change | HRIS workflow | Verification record | | |
| 16 | Quarterly phishing simulation and annual AP training | Social engineering | IT / HR | Quarterly | Platform | Click-rate report | | |
| 17 | Incident runbook and tabletop | Response speed | CFO | Annual | n/a | Tabletop record | | |

## 2. Vendor bank-change SOP and callback script
**Trigger:** any request to add a vendor, change bank account, routing number, remit-to address, or payment method.

**Steps**
1. Requester (AP) logs the request: source (email, portal, phone), requester identity, date/time, vendor ID, old and new details.
2. Reject immediately if the only verification channel offered is the email thread, a number in the email signature, or a link in the email.
3. Callback by a second person, using the phone number held in the vendor master **before** this request (or the number from the original contract). Do not use numbers from the request.
4. Script: "We received a request to change your bank details for remittances. Please confirm the vendor name, the last four digits of the new account, and the name of the person who requested it." Record name and title of person reached, time, number dialed, outcome.
5. Obtain signed change form; for vendors above USD [100K] annual spend also a bank-issued letter or voided check, on bank letterhead.
6. Enter change in the system (second user approves). Payment hold flag for [24-72] hours.
7. Send notice to the old contact email: "A bank change was processed on [date]; call [number] if not requested."
8. First payment above USD 10K to changed details: CFO approval; micro-deposit test where available.
9. Retain evidence for [7] years. Monthly reviewer samples [10] changes and re-performs the callback.

**Employee / payroll changes:** HR portal with identity verification; callback to the employee at the number on file; first deposit after change held one pay cycle.

## 3. Bank configuration checklist
| Item | Setting | Confirmed by / date |
|---|---|---|
| Positive pay (checks) with payee match | On; issue file daily | |
| Reverse positive pay | If payee match not offered | |
| ACH debit block / filter | Blocked on all but collection account; allow-list by Company ID | |
| ACH credit origination | Restricted to named users | |
| Wire templates | Locked; changes dual-controlled | |
| Per-user and daily wire/ACH limits | Documented, at or below largest legitimate day | |
| Dual approval | Required above band thresholds; new beneficiary always | |
| Out-of-hours wires | Blocked | |
| MFA / hardware tokens | All users | |
| IP allow-list | Where offered | |
| Alerts | New payee, limit change, new user, large debit | |
| User entitlement review | Quarterly; leavers removed same day | |
| Bank-side callback for wires | Enabled; contact list current | |
| Payroll account | Separate, funded T-1 | |

## 4. Crime-policy crosswalk template
| Loss path | Control(s) | Policy coverage part | Limit | Retention | Verification condition | SOP meets condition (Y/N) | Largest plausible loss | Coverage ratio | Action |
|---|---|---|---|---|---|---|---|---|---|
| Vendor impersonation / changed bank details | #1-#3 | Social engineering | | | | | | | |
| CEO impersonation wire | #7, #11 | Social engineering | | | | | | | |
| Compromised email, fraudulent instruction | #11-#12 | Computer fraud / funds transfer fraud | | | | | | | |
| Employee forgery, altered checks | #9 | Forgery | | | | | | | |
| Employee theft | #5, #6 | Employee theft | | | | | | | |
| Payroll diversion | #15 | Social engineering / computer fraud | | | | | | | |
| Cyber policy "voluntary transfer" exclusion check | | Cyber | | | | | | | |

Rules: buy up when coverage ratio is under 50%. If the policy states a verification condition (for example callback to a number on file), the SOP must be equal or stricter. Confirm the named insureds include every paying entity. Route renewal mechanics to `insurance-program-review`.

## 5. Incident runbook (BEC wire sent)
**Hour 0-1**
- Call the bank's wire/fraud desk; request recall and, for international wires, SWIFT gpi recall. Give: date, amount, beneficiary, reference numbers.
- File an IC3 complaint (ic3.gov) the same hour. For wires reported quickly (the IC3 Recovery Asset Team's Financial Fraud Kill Chain covers domestic and international transfers; in 2025 it handled 3,900 incidents and froze USD 679,013,183, a 58% success rate, per the IC3 2025 report p. 17; the earlier USD 50K / 72-hour criteria are not in that report [unverified at primary source]) request FFKC action.
- Freeze further payments to the affected vendor; freeze vendor master edits.
- Notify CFO, CEO, outside counsel.

**Hour 1-24**
- Preserve email headers, mailbox audit logs; do not delete. Reset credentials; revoke sessions; remove forwarding rules; enforce MFA.
- Notify crime and cyber carriers in writing within the notice period (check each policy; often "as soon as practicable", some 30 to 60 days). Ask whether panel breach counsel should be engaged.
- Contact the receiving bank through your bank's fraud desk; ask for a hold on funds.
- Contact the real vendor by a known number; confirm invoice status; arrange re-payment only after verification.

**Hour 24-72**
- Follow up with the bank and FBI field office; assemble a timeline.
- Determine whether payroll, tax or customer data was exposed; counsel decides on notification obligations.

**After**
- Root-cause review: which control failed (callback skipped, SOP gap, limit too high). Fix, retest.
- ACH: ODFI return or reversal only for limited reasons under Nacha rules (wrong amount, duplicate, wrong account); fraud-based recall is not guaranteed. Corporate unauthorized debits: return within 2 banking days (R29).
- UCC Article 4A (§4A-204(a); §4A-202(b)): customer refund rights depend on prompt notice and on whether the bank followed an agreed commercially reasonable security procedure; counsel to advise on state law.
- Record in the fraud log; update KRI and `erm-risk-register`.

## 6. Tabletop scenarios
1. Vendor emails new bank details on the day of a USD 480K payment.
2. CEO's email requests an urgent USD 250K wire to a new beneficiary while travelling.
3. Payroll provider receives a direct-deposit change from a "new" email for the controller.
4. A fraudulent ACH debit for USD 62K posts to the operating account.
5. Approver's credentials phished; attacker creates a new beneficiary at 2 am.
Measure: minutes to bank call, minutes to carrier notice, whether callback was performed, decision log quality.

## 7. Maturity scoring guide
| Score | Meaning | Evidence expected |
|---|---|---|
| 0 | Absent | None |
| 1 | Documented but not enforced | Policy text only |
| 2 | Enforced by process | Logs or reviewer sign-offs for 3 consecutive months |
| 3 | Enforced by system setting and tested | System configuration screenshot or export plus an independent re-performance in the last 12 months |
