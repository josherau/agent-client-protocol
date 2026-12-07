# ASC 606 contract checklist and waterfall layout

## Contents
1. One-page contract checklist
2. Pre-signature review list
3. Waterfall workbook layout
4. Disclosure draft skeleton
5. Modification decision tree

## 1. One-page contract checklist
| # | Question | Answer | Contract § | ASC |
|---|---|---|---|---|
| 1 | Approved, rights and payment terms identifiable, commercial substance, collection probable? | | | 606-10-25-1 |
| 2 | Same customer, signed within the same window, negotiated as a package? Combine? | | | 25-9 |
| 3 | Enforceable term (termination for convenience, notice period, penalty)? | | | 25-3, 606-10-55 |
| 4 | Promises listed; each capable of being distinct? Distinct in context? | | | 25-19 to 22 |
| 5 | Material rights (renewal discounts, free periods, options)? | | | 55-42 |
| 6 | Fixed price; variable pieces (usage, rebates, SLA credits, milestones, returns)? Method; constraint | | | 32-5 to 14 |
| 7 | Financing component (gap > 12 months)? Expedient used? | | | 32-15 to 20 |
| 8 | Payments to customer? | | | 32-25 |
| 9 | SSP per PO and evidence tier | | | 32-31 to 35 |
| 10 | Allocation table sums to price | | | 32-28 |
| 11 | Over time vs point in time test (a/b/c); measure of progress | | | 25-27 |
| 12 | Principal or agent per PO | | | 55-36 to 40 |
| 13 | Costs to obtain / fulfill capitalized? Amortization period | | | 340-40 |
| 14 | Related party? Side agreements? | | | 850 |
| 15 | Reviewer, date, auditor pre-clear Y/N | | | |

## 2. Pre-signature review list
Acceptance clauses; termination for convenience; contingent or milestone fees (constraint); material rights; extended payment terms (financing); side letters; rights of return; most-favored-customer; uncapped credits. Disputes concentrate at step 2 (distinctness) and step 4 (SSP allocation). Source: research/00 §5.5.

## 3. Waterfall workbook layout
Tabs: `Register` (one row per contract), `Alloc` (PO allocation), `Schedule` (months across, formulas not hardcodes), `DefRev` (opening + billings − revenue = closing), `ContractAsset`, `Commissions` (capitalized, amortization, impairment test), `GLTie` (schedule vs GL by account, difference must show, never plugged), `Mods` (modification log), `Judgments`.
Formulas only; totals row = SUM of rows; a check cell turns red if |GLTie difference| > tolerance.

## 4. Disclosure draft skeleton
- Revenue policy (five steps in brief, elections taken, with ASC cites).
- Disaggregation (by stream: subscription, usage, services, product; by timing: point in time vs over time).
- Contract balances: receivables, contract assets, contract liabilities, opening/closing, revenue recognized from opening contract liabilities.
- Significant judgments (SSP, constraint, principal/agent).
- Contract costs: capitalized amounts, amortization, impairment.
- Non-PBE omissions with paragraph cite (verify current).

## 5. Modification decision tree
1. Scope increase with distinct goods? Price reflects SSP (with appropriate adjustment)? Yes → separate contract (prospective).
2. No → are remaining goods distinct from those transferred? Yes → terminate old, new contract: remaining consideration = unrecognized original + new, reallocated.
3. No → part of a single PO partially satisfied → cumulative catch-up to revenue at modification date.
4. Mixed → apply (2) to the distinct part, (3) to the rest.
