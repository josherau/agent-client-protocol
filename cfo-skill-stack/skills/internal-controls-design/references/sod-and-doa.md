# Segregation of duties and delegation of authority

## Contents
1. Duty families
2. High-risk conflict matrix
3. Small-team compensating controls (ranked)
4. DOA matrix structure and scaling
5. Testing

## 1. Duty families
Authorization (approve), custody (handle cash or assets, release payments), recording (post), reconciliation/review (verify). One person should not hold more than one family for the same transaction chain.

## 2. High-risk conflict matrix [H]
| Conflict | Risk | Minimum compensating control |
|---|---|---|
| Create/change vendors + release payments | Fictitious vendor payments | Monthly vendor-master change report reviewed by CEO or non-AP person; callback on bank changes |
| Enter AP invoices + approve payments | Fake invoices | Dual approval over threshold; owner reviews payment register weekly |
| Receive cash + record AR + reconcile bank | Lapping, skimming | Lockbox/ACH only; owner reviews bank statements directly; independent monthly reconciliation |
| Bank reconciliation preparer = check signer | Concealed theft | Reviewer outside cash handling; statements to owner or outsourced CFO |
| Payroll setup/rate change + approval + distribution | Ghost employees, raises | HR changes pay data; CEO/CFO approves register; quarterly headcount reconcile; direct-deposit callback |
| JE preparation + approval + posting | Manipulation | Approval workflow by another person; monthly review of top-side and post-close JEs; listing to CEO |
| Billing + credit memos + cash application | Fictitious revenue, write-offs | Credit memos above USD 1,000 or 2% approved by manager; monthly review |
| System admin + end user in ERP | Override of controls | Separate admin account; logging; quarterly privileged-access review |
| Inventory custody + inventory records | Theft, shrink | Weekly cycle counts by non-custodian; shrink analysis |
| Expense approver = submitter (executives) | Personal-expense abuse | CEO expenses approved by board chair or CFO; card statements to a board member |

## 3. Small-team compensating controls (ranked) [H]
1. Owner or independent party views bank statements online monthly; reviews checks, wires, unusual transfers.
2. Positive pay plus payee match; bank-side dual authorization above threshold.
3. Independent review of vendor-master changes; callback to known number.
4. Monthly JE listing reviewed by CFO or owner; manual JE approval over threshold.
5. Payroll register signed by CEO each run; headcount reconcile to HR; audit of bank-detail changes.
6. Mandatory vacation or job rotation: 5 consecutive days off for anyone handling cash; someone else processes (ACFE associates both with lower loss and shorter duration).
7. Card statements reviewed by someone other than the cardholder; receipts required.
8. Surprise reviews: quarterly outsider cash or inventory counts; sampled invoice-to-contract vouching.
9. Outsourced controller or fractional CFO review layer for bank recs and flux, with sign-off evidence.
10. Third-party whistleblower hotline covering employees, vendors, customers.
11. Workflow tools (Bill.com, Ramp, Mercury approvals) enforcing dual approval and logging; restricted ERP admin; MFA.
12. Annual outside fraud-focused review or agreed-upon procedures on cash, AP, payroll (USD 5,000-15,000 [H]).

## 4. DOA matrix structure and scaling
Rows: decision types (spend, contract signing by value, term, auto-renewal, uncapped liability, exclusivity, IP assignment; customer discounts; credit terms beyond Net 60; credit memos and write-offs; hiring and comp; expenses including executives; capex; payments; new accounts and signers; debt, guarantees, liens; equity; related-party; settlements; tax elections; policy exceptions; insurance; donations; JEs). Columns: Manager, Director/VP, CFO, CEO, Board or investor consent; USD limits; dual-approval flag; "must not approve own."
Scaling [H]: tier 1 about 0.02-0.05% of revenue; tier 2 0.1-0.25%; CEO 0.5-1% (one-off); above that board. USD 20M revenue example: manager 5,000; VP 25,000; CFO 50,000; CEO 150,000; board above 150,000 or any related-party, debt or equity item. Adjust for industry (construction and commodities need higher limits). Rules: no self-approval; related-party and executive comp need independent director or investor consent; sub-delegation documented; limits cumulative across related spend over 30 days; annual board approval; delegates when out of office; bank signer lists match the DOA; AP workflow mirrors it.

## 5. Testing
Quarterly sample of 25 transactions against the DOA; breaches logged and reported to the board.
