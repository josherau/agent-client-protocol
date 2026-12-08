# PBC list keyed to the risk-and-control matrix

## Contents
1. How the PBC list is generated
2. RCM ID prefixes
3. PBC items by group
4. Tracker columns and delivery rules

## 1. How the PBC list is generated
Each key control row in the RCM (`internal-controls-design/references/rcm-template.md`) names an evidence artifact. That artifact is a PBC item. Items without a control (confirmation authorizations, count sheets, legal letters) are added by account. Every item: owner, due date, tie-out, RCM ID (or "balance"). The RCM and the PBC list share one ID column so a change in a control updates the evidence request.

## 2. RCM ID prefixes
ENT entity-level; FIN close and financial reporting; REV revenue/O2C; P2P procure-to-pay; PAY payroll; TRS treasury/cash; INV inventory; FA fixed assets and software; LSE leases; DEB debt; EQU equity and stock comp; TAX; ITG IT general controls; JE journal entries; FRD fraud.

## 3. PBC items by group (typical for USD 5-100M private companies)
**A. Foundations**
1. Final TB (closing and prior year), full-year GL detail in Excel, chart of accounts, adjusting-entry log; consolidated and consolidating workbooks. [FIN]
2. Org chart; legal-entity chart with ownership; formation documents, operating agreements, bylaws; board and committee minutes including written consents; shareholder/partner agreements; cap table with grants. [ENT, EQU]
3. Policy manual; prior-year financials; prior management letter and status; prior-year uncorrected misstatements (SUD). [FIN]
4. System list (ERP, billing, payroll, CRM, expense), data-flow diagram, IT environment (SAS 145): application owners, hosting, user and admin access lists, change-management evidence, SOC reports, backup/DR. [ITG] [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
**B. Cash**
5. Bank statements all accounts for the year plus the following month; 12 months of reconciliations; outstanding-check list; cutoff statement (first 10 days after year-end); authorized signers; card, lockbox and merchant processor statements. [TRS]
6. Bank, debt, insurance and custody confirmation authorizations. [TRS, DEB]
**C. Revenue and AR**
7. Revenue by customer, product, month; top-20 customer contracts; rev-rec schedule and memo; modification log; deferred revenue roll-forward; unbilled revenue; credit memo listing; returns; SSP support; commissions and capitalized contract-cost roll-forward. [REV]
8. AR aging tied to GL; subsequent receipts (60-90 days); allowance methodology; write-offs; confirmation list (top 20-30 customers, 50-70% coverage); related-party AR. [REV]
9. Sales-tax nexus analysis and filings. [TAX]
**D. Inventory**
10. Count sheets and instructions, observation schedule; perpetual-to-GL tie; costing support (BOMs, standard vs actual variance, capitalized overhead); excess and obsolete analysis; in-transit and consigned; cutoff documents (last 10 receipts and shipments); LCNRV test. [INV]
**E. Fixed assets, intangibles, leases**
11. Fixed-asset roll-forward; additions invoices (all above performance materiality plus sample); disposals; depreciation lives; capitalized software and time sheets; impairment indicators. [FA]
12. Lease register, contracts, ROU and liability schedules, discount-rate election memo; sale-leaseback documents. [LSE]
13. Goodwill and intangibles: acquisition documents, PPA, amortization/impairment. [FA]
**F. Liabilities**
14. AP aging tied; unrecorded-liabilities search (60 days of disbursements; invoices received after year-end); top-10 vendor statements; accrual detail with support; PTO and bonus accruals; related-party AP; vendor-master change log and bank-detail callback log. [P2P]
15. Debt agreements and amendments, lender statements, amortization schedules, covenant calculations and compliance certificates, waivers, fee schedules, interest tie. [DEB]
16. Attorney list and letters; contingencies; legal spend; settlements; insurance claims. [ENT]
17. Federal and state returns, provision and deferred schedules, IRS notices, nexus filings, payroll tax filings, sales-tax returns, PTET election filings. [TAX]
**G. Payroll and equity**
18. Payroll registers (12 months), payroll-to-GL reconciliation, W-3, 941 reconciliation, benefit plan statements, Form 5500 and plan audit, PTO policy, executive compensation, commissions. [PAY]
19. Stock comp: plan, grants, board approvals, valuation reports, expense schedule, exercises. [EQU]
20. Equity roll-forward, distributions, capital contributions, redemptions. [EQU]
**H. Estimates and other**
21. Memos: revenue, leases, business combinations, impairment, taxes, stock comp, contingencies, going concern; subsequent-events evidence through report date. [FIN]
22. Related-party list (owners, family, affiliates, loans, leases, fees) and documents. [ENT, FRD]
23. JE listing (manual vs automated, preparer, approver), top-side and post-closing entries; list of users able to post. [JE]
24. Fraud inquiries: management, board, legal; whistleblower reports; known or suspected fraud; related controls. [FRD]
25. Insurance schedule; key contracts (customers/vendors above 5%); concentration analysis. [ENT]
26. Rep letter draft; management's draft statements and disclosure checklist. [FIN]
27. Multi-entity: IC reconciliations and eliminations. [FIN]

## 4. Tracker columns and delivery rules
Item #, description, RCM ID, owner, due date, date delivered, auditor status (open, provided, follow-up), tie-out Y/N, comments. Three tranches: A 30 days before year-end, B BD10-15, C by T+30. Daily 15-minute stand-up in fieldwork; weekly status email. Request SLA: 24 hours simple, 72 hours complex.
