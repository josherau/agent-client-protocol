# Leakage sampling and taxonomy

As of 2026-12-08. Statistical formulas are standard methods and are computed in the skill. Accounting and legal items that could not be retrieved at a primary source are tagged UNVERIFIED.

## Contents
1. Leakage taxonomy and the test for each type
2. Sampling design
3. Accounting and tax touchpoints
4. Exception log fields

## 1. Leakage taxonomy and the test for each type

| Type | Test: contract vs invoice | Fix forward | Typical owner |
|---|---|---|---|
| Missed price escalator | Escalator date and rate in the contract against the invoice price after that date | Schedule the escalator in billing | Billing operations |
| Expired or misapplied discount | Discount end date; still applied after the end | Expiry date in billing; monthly exception | Sales operations |
| Unbilled usage and overage | Metered usage against billed units and tier prices | Meter feed to billing; reconcile monthly | Product; billing |
| Out-of-scope work | Change orders, extra hours, extra deliveries with no invoice line | Change-order gate before work | Delivery lead |
| Minimums and commitments | Shortfall billing at period end | Calendar and trigger | Controller |
| Renewal and auto-renewal | Contract end date against billing continuing at renewed price | Renewal calendar, 120-day alert | Customer success |
| Rebates and credits | Credit memos against the program terms; over-credit is leakage too | Rebate calculation reviewed by finance | Controller |
| Payment terms and late fees | Terms billed versus contract; late fees waived | Terms in the customer master | Credit and collections |
| Pass-through and surcharge | Cost-recovery clauses against costs incurred | Quarterly pass-through reconciliation | Procurement; finance |

## 2. Sampling design

| Step | Rule | Note |
|---|---|---|
| Population | All active contracts in the test period | Reconcile to GL revenue within 2% |
| Certainty stratum | Contracts at or above the threshold tested 100% | Threshold set so the stratum is 20 to 40% of revenue |
| Sampled stratum | Random draw, recorded seed | Reserve a replacement list |
| Sample size | n = n0 / (1 + n0 / N), n0 = (2 s / E)^2 | s from a pilot of 15 to 20 contracts |
| Interval | Estimate +/- t(0.975, n-1) x SE; SE with finite-population correction | Report the interval beside the point estimate |
| Extension | If the interval includes zero or its width exceeds twice the estimate, increase n | Re-run with the pilot included |
| Low-confidence flag | n under 30 or fewer than 5 exceptions | State it on the first page |

## 3. Accounting and tax touchpoints

| Item | Treatment | Status |
|---|---|---|
| Accrual-basis income inclusion | All events test is met no later than when the item is taken into revenue in the applicable financial statement | VERIFIED: §451(b)(1)(A) |
| Bad-debt deduction | Allowed for a debt that becomes worthless within the taxable year | VERIFIED: §166(a)(1) |
| Variable consideration and constraint | Estimate and constrain; reassess each period | UNVERIFIED: ASC 606-10-32 not accessible |
| Contract modifications | Separate contract or modification of the existing one depending on price and scope | UNVERIFIED: ASC 606-10-25 not accessible |
| Error versus change in estimate | Correct prior-period error by restatement or revision; change in estimate prospectively | UNVERIFIED: ASC 250 not accessible |
| Contract asset or unbilled receivable | Right to consideration conditional on something other than time vs unconditional | UNVERIFIED: ASC 606-10-45 not accessible |
| Statute of limitations, UCC time limits, notice and dispute windows | Governed by contract and state law | UNVERIFIED: not retrieved |
| Sales-tax on back-billed taxable services | Depends on the state | UNVERIFIED: not retrieved |

## 4. Exception log fields

Contract ID; customer; stratum; test period; term tested (clause reference); expected billing (USD); actual billing (USD); difference (USD, under-billed positive); invoice and credit-memo references; leak type; root cause; recoverable (fix forward, back-bill, waive); owner; status; date found; evidence file.
