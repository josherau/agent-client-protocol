# Outbound Payment Withholding Decision Tree

Contents: tree; payment-type source rules; documentation; reporting.

1. Is the payee a US person (W-9 on file)? Yes: no 1441 withholding; 1099 rules apply (see payroll-tax-compliance). No: continue.
2. Is the payment US-source? Services: where performed; compensation for services performed outside the US is foreign-source (§862(a)(3)). Other categories (royalties, interest, rent, dividends): read §861 and §862 for the source rule before concluding. [unverified at primary source: §861 and §862 other than (a)(3) not re-read in this build]
3. Is it effectively connected with a US trade or business of the payee, with a W-8ECI on file? Yes: no withholding on that payment; the payee reports on its own return.
4. Otherwise it is US-source FDAP. Statutory rate 30% (§1441(a) for non-corporate payees, §1442(a) for foreign corporations).
5. Is a treaty rate claimed on a complete, current W-8 (BEN or BEN-E)? Yes: apply the treaty rate to the extent the article covers the income. No: 30%.
6. Is the payee a foreign financial institution or non-financial foreign entity with no FATCA documentation? §1471(a) 30% on withholdable payments.
7. Deposit; file 1042-S per payee and Form 1042 by March 15 (Reg. §1.1461-1(b)-(c)); Form 8809 gives 30 days for 1042-S.

## Documentation

| Form | Used for |
|---|---|
| W-9 | US person, TIN certification, and §1446(f) non-foreign certification (Reg. §1.1446(f)-2(b)(2)) |
| W-8BEN, W-8BEN-E | Foreign individual or entity, treaty claim |
| W-8ECI | Income effectively connected with a US business |
| W-8EXP | Foreign government, tax-exempt organization |
| W-8IMY | Intermediary, flow-through |

Validity: until the last day of the third calendar year after the year of signing (Reg. §1.1441-1(e)(4)(ii)(A)). Example: signed Sep 30, 2026 is valid through Dec 31, 2029.

## Worked example

A US company pays a foreign corporation USD 80,000 for a software licence used in the US, no W-8 on file. Rate 30%: withhold USD 24,000; payee receives USD 56,000; Form 1042-S due March 15, 2027 [Calc].
