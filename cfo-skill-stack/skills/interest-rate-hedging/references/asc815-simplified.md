# ASC 815 for private companies: route selection and checklist

## Contents
1. Route selection
2. Simplified approach criteria checklist
3. Journal entry templates (proposed)
4. Verification status

## 1. Route selection

| Route | Eligibility | Documentation deadline | Effectiveness | Earnings effect |
|---|---|---|---|---|
| Simplified hedge accounting approach (ASU 2014-03; ASC 815-20-25-133 to 25-138.E) | Not a public business entity; not a financial institution; pay-fixed/receive-variable swap hedging variable-rate borrowing; terms match | First annual financial statements available to be issued after inception | None assessed; swap at settlement value | Interest expense effectively fixed; swap change in OCI | [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
| General cash flow hedge | Any entity; documented hedge relationship | Non-PBE: first interim (or annual) statements available to be issued after inception (ASU 2017-12) | Initial quantitative prospective assessment at inception (excluded from the extra time per Deloitte); later qualitative if supportable | Effective portion in OCI; reclass to interest | [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
| Shortcut (ASC 815-20-25-102 to 25-117) | Strict: matching terms, fair value zero at inception, no prepayment mismatch, index is eligible | At inception | None | As above | [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
| No designation | Any | n/a | n/a | Fair value changes through earnings every period |

## 2. Simplified approach criteria checklist (confirm against the codification text)

| Criterion | Pass/fail | Evidence |
|---|---|---|
| Entity is not a public business entity or financial institution | | Entity profile |
| Derivative is a receive-variable, pay-fixed interest rate swap (plain vanilla) | | Confirmation |
| Hedged item is variable-rate borrowing; swap and debt reference the same index (Term SOFR vs daily SOFR mismatch fails) | | Loan agreement, confirmation |
| Notional ≤ principal at all times; amortization matches | | Notional schedule vs debt schedule |
| Reset dates, pay dates and maturity match (swap term ≤ debt term) | | Both documents |
| Swap fair value at inception approximately zero (non-zero only where permitted) | | Dealer valuation at trade date |
| Debt and swap settled in same period; prepayment features mirrored | | Documents |
| Hedge documentation completed by the deadline | | Dated memo |
| Disclosure ASC 815-10-50 prepared [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403] | | Draft note |

## 3. Journal entry templates (proposed, not posted)

- Swap at inception (zero FV): none. Periodic settlement: Dr Interest expense / Cr Cash for net payment (or reverse for net receipt).
- Period end, simplified approach: Dr/Cr OCI (accumulated other comprehensive income) / Cr/Dr Derivative liability or asset at settlement value.
- No designation: Dr/Cr Derivative gain or loss (earnings) instead of OCI.
- Termination: realized settlement to cash; amounts in OCI reclassified to interest expense over the remaining hedged period if the forecasted payments are still probable.
Route entry drafting and posting to `close:je`. Never post from this skill.

## 4. Verification status

Verified via search 2026-12-07 (secondary: Deloitte DART, Journal of Accountancy, CFO.com): paragraph range 815-20-25-133 to 25-138.E; documentation timing under ASU 2014-03; ASU 2017-12 timing relief for non-PBEs covers documentation only; Deloitte states the initial quantitative prospective assessment is excluded from the extra time. Not verified: full criteria text and the interplay of ASU 2018-16 (SOFR OIS benchmark) with the simplified approach; read ASC text on the FASB Codification before finalizing a memo. The shortcut method's availability for a given SOFR loan must be evaluated case by case. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
