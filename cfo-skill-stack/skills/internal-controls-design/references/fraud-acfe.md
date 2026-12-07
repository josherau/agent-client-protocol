# Fraud risk assessment and ACFE data

## Contents
1. ACFE Report to the Nations: latest edition and verification status
2. Fraud triangle and diamond
3. Annual assessment process
4. Analytics tests
5. Response protocol and insurance
6. Vendor and payment controls (BEC)

## 1. ACFE: Occupational Fraud 2026 (cases Jan 2024-Sep 2025) and 2024 comparator
The 2026 edition exists (acfe.com/rttn). The PDF host was blocked in this session; figures below come from the ACFE press release and secondary summaries returned by web search on 2026-12-07 [V-secondary]. Quote externally only after checking the PDF.
| Measure | 2026 edition | 2024 edition (comparator) |
|---|---|---|
| Cases / countries | 2,402 / 143 | 1,921 / 138 [M] |
| Total losses | above USD 3.4B | above USD 3.1B [M] |
| Median loss per case | USD 104,000 | USD 145,000 [V] |
| Mean loss | above USD 1.4M (USD 1.457M in one summary) | about USD 1.7M [M] |
| Median duration | 12 months | 12 months [V] |
| Detection by tip | 43% (more than half from employees; about one-third from vendors and customers) | 43% [V] |
| Internal audit / management review / external audit | about 15% / 13% / 2% | 14% / 13% / 3% [M] |
| Corruption share of cases | 45% | about 48% [M] |
| Financial-statement fraud | 6% of cases, median USD 1M | about 5%, median USD 766,000 [M] |
| Asset misappropriation | about 90%, median USD 100,000 (secondary blog) | about 89%, median USD 120,000 [M] |
| Organizations under 100 employees: median loss | USD 126,000 (vs USD 123,000 at over 10,000 employees) | higher per-capita loss, fewer anti-fraud controls [M] |
| Formal reporting mechanism | median USD 100,000, detected in 11 months, vs USD 150,000 without | similar direction [M] |
| Duration effect | under 6 months: median USD 40,000; over 5 years: over USD 1.1M | n/a |
Caveats: medians are not predictions for one company; the lower 2026 median does not prove fraud declined (case-mix changes); 2024 comparator items other than the three [V] figures are from working knowledge; a claim that surprise audits halve loss and management review cuts loss 55% and speeds detection 44% appeared in one secondary blog only: not adopted until verified in the PDF.

## 2. Fraud triangle and diamond
Pressure/incentive, opportunity, rationalization (Cressey); diamond adds capability. Controls attack opportunity; culture attacks rationalization.

## 3. Annual assessment process (COSO/ACFE Fraud Risk Management Guide)
1. Scheme inventory by process: cash (skimming, larceny, check tampering, lapping), billing (shell company, personal purchases, pass-through), payroll (ghost employees, falsified hours), expense reimbursement, inventory and assets, revenue (fictitious sales, channel stuffing, side letters, bill-and-hold, premature recognition), corruption (kickbacks, conflicts), financial statements (aggressive estimates, reserves, capitalization), cyber-enabled (BEC, payroll diversion, account takeover).
2. Rate likelihood and impact 1-5; document controls and residual; add controls where residual ≥ 12.
3. Management override always assessed (AU-C 240).
4. Anti-fraud program: code and training; third-party hotline; management review; surprise audits; proactive data monitoring; job rotation or mandatory vacation; fraud policy; background checks; external audit.

## 4. Analytics tests (quarterly)
Duplicate payments (vendor, amount, invoice number, fuzzy date); Benford first-digit deviation on invoices and expenses; vendors with PO boxes, bank accounts or addresses matching employees, no tax ID, sequential or round invoices, amounts clustering above 80% of an approval limit; payroll: terminated employees paid, duplicate bank accounts, unusual overtime, no withholding; JEs: weekends, holidays, post-close, round amounts, same user create and approve, executive entries to revenue, cash, equity; revenue spikes in the last 5 days of the quarter, credit memos early next period; cash voids, deposits delayed over 3 days, lapping test via payment application dates; expenses: weekends, round amounts, repeat merchants, split charges below limit.

## 5. Response protocol and insurance
Preserve evidence (images, logs); restrict access; involve counsel (privilege); do not confront alone; notify the insurer (crime policy and fidelity bond claim windows often 30-60 days); forensic accountant; HR; law-enforcement decision; board notification; recovery; remediation. Insurance: crime/fidelity limit at least the maximum plausible loss; employee dishonesty, funds-transfer fraud and social-engineering endorsements (often sub-limited to USD 100,000-250,000 [H]).

## 6. Vendor and payment controls (BEC)
Threat data: FBI IC3 2024 Internet Crime Report, BEC about 21,000 complaints and about USD 2.77B adjusted losses, total reported cybercrime about USD 16.6B [?, from working knowledge; verify at ic3.gov before quoting]. Controls: onboarding (W-9, IRS TIN match, OFAC/SDN, existence checks, vendor-employee conflict match, creator ≠ approver ≠ payer); bank-detail change protocol (callback to number on file, two-person log, signed form, 24-72 hour hold, pennies test, notify old contact, CFO approval for first payment above USD 10,000 [H]); payment release (dual approval; thresholds USD 10,000 or USD 25,000 by size [H]; locked wire templates; daily wire caps; positive pay; no out-of-hours wires; hardware tokens/MFA); payment-run pre-review (new vendors, changed details, payments above threshold, duplicates, one-time vendors, just-under-limit, round amounts); weekly duplicate test; vendor-master hygiene (deactivate after 18-24 months idle, unique TIN, two write-access users, field-level change log reviewed outside AP); email hygiene (MFA, SPF/DKIM/DMARC, external banner, forwarding-rule detection, quarterly phishing tests); payroll direct-deposit changes via HR with callback and a one-cycle hold; BEC incident response: call bank for recall within hours, file IC3 within 72 hours (improves chance of a freeze), notify insurer and law enforcement, preserve headers, rotate credentials, review mailbox rules. Metrics: dual approval 100% above threshold; callback evidence on 100% of changes; duplicate recoveries; vendor-master changes per month; exception resolution time. Tooling and detailed design: `payment-fraud-controls`.
