# Legal guardrails for healthcare pricing (verified cites only)

Contents: 1. Anti-Kickback Statute · 2. AKS safe harbors · 3. FMV and commercial reasonableness · 4. Stark · 5. Florida fee-splitting, kickbacks, licensure · 6. Beneficiary inducement · 7. IRC 4958 and private benefit · 8. HIPAA and pricing data · 9. Unverified (counsel to confirm).

Every quote is ≤ 40 words from a VERIFIED row in `resources/pricing-research/_claims.jsonl` ("row N" = line N). Primary sources: OLRC US Code release point 119-154; eCFR as of 2026-12-01; Florida Statutes 2026 at flsenate.gov. This is a pricing-design input, not legal advice; counsel signs off at the gates in SKILL.md.

## 1. Anti-Kickback Statute, 42 USC 1320a-7b(b)

| Rule | Cite | Quote | Row |
|---|---|---|---|
| Receiving remuneration is a felony (up to USD 100,000 and 10 years) | (b)(1) | "knowingly and willfully solicits or receives any remuneration (including any kickback, bribe, or rebate) directly or indirectly, overtly or covertly, in cash or in kind" | 1 |
| Offering or paying is equally covered | (b)(2) | "knowingly and willfully offers or pays any remuneration ... to any person to induce" | 2 |
| Covers arranging for or recommending | (b)(1)(B), (b)(2)(B) | "in return for purchasing, leasing, ordering, or arranging for or recommending purchasing, leasing, or ordering any good, facility, service, or item" | 3 |
| Statutory discount exception | (b)(3)(A) | "a discount or other reduction in price ... if the reduction in price is properly disclosed and appropriately reflected in the costs claimed or charges made" | 4 |
| No specific intent required | (h) | "a person need not have actual knowledge of this section or specific intent to commit a violation of this section" | 5 |
| Tainted claims are false claims | (g) | "a claim that includes items or services resulting from a violation of this section constitutes a false or fraudulent claim" | 6 |
| CMP for AKS acts | 42 USC 1320a-7a(a) | "$100,000 for each such act" (plus up to 3x remuneration; inflation adjustment not checked) | 24 |

Pricing implication: any value given to a party that bills federal programmes, or that can recommend federally payable services, is analysed as remuneration. A fee that rises with positive findings pays for recommending downstream services.

## 2. AKS safe harbors, 42 CFR 1001.952

| Safe harbor | Key conditions | Row |
|---|---|---|
| (c) Equipment rental | Signed writing covering all equipment; "The term of the lease is for not less than one year."; aggregate rent set in advance, FMV, not volume/value-based; not more than reasonably necessary | 7 |
| (c) FMV note | Rent "shall not be adjusted to reflect the additional value one party ... would attribute to the equipment as a result of its proximity or convenience to sources of referrals" | 8 |
| (d)(1) Personal services and management | Signed writing, term ≥ 1 year; "methodology for determining the compensation ... is set in advance, is consistent with fair market value in arm's-length transactions"; not volume/value; commercially reasonable | 9 |
| (d)(2) Outcomes-based payments | Outcome measures "Are selected based on clinical evidence or credible medical support"; written terms; methodology set in advance | 10 |
| (h)(5)(ii) Discount exclusion: bundling | Excludes "Supplying one good or service without charge or at a reduced charge to induce the purchase of a different good or service, unless the goods and services are reimbursed by the same Federal health care program" (same methodology, fully disclosed) | 11 |
| (h)(5)(iii) Discount exclusion: one payer | Excludes "A reduction in price applicable to one payer but not to Medicare, Medicaid or other Federal health care programs" | 12 |
| (h)(5)(i), (vi) Discount exclusions | Cash payments, and "Services provided in accordance with a personal or management services contract" | 13 |
| (ee)-(hh) Value-based | Care coordination; substantial downside risk; full risk; patient engagement | 14 |

Design consequences:
- "Free platform, pay per read": the platform is a different service from the read, so (h)(5)(ii) does not protect it. Charge the platform at FMV.
- Equipment with a read commitment: separate FMV rent, at least one year, fixed in advance, own invoice.
- Per-read fees to readers or from buyers: methodology set in advance under (d)(1), not linked to referrals.
- Outcome terms: (d)(2) only; never per positive finding.

## 3. FMV and commercial reasonableness

- FMV (Stark definition, 42 CFR 411.351): "The value in an arm's-length transaction, consistent with the general market value of the subject transaction." (row 21)
- Commercially reasonable (42 CFR 411.351): "An arrangement may be commercially reasonable even if it does not result in profit for one or more of the parties." (row 22)
- FMV file contents: cost build; comparable quotes; reimbursement anchors (`rates-2026.md`); commercial-reasonableness memo; independent valuation for any element above or below market.

## 4. Stark, 42 USC 1395nn

| Rule | Quote | Row |
|---|---|---|
| Referral and billing prohibition | "the physician may not make a referral to the entity for the furnishing of designated health services for which payment otherwise may be made" | 15 |
| DHS list (statute) names radiology, lab, outpatient hospital services; not ECG by name | "Radiology services, including magnetic resonance imaging, computerized axial tomography scans, and ultrasound services." | 16 |
| DHS (regulation) | "Inpatient and outpatient hospital services." | 17 |
| FMV exception | "The arrangement would be commercially reasonable even if no referrals were made between the parties." | 19 |
| Rental formula bars | "Per-unit of service rental charges, to the extent that such charges reflect services provided to patients referred by the lessor to the lessee." Percentage-of-revenue formulas are also barred | 20 |

Applicability: ECG reads billed by a physician practice are not named DHS. When a hospital bills them as outpatient hospital services, they are DHS, and physician relationships with that hospital are in scope. The CMS code list was not verified (row 18).

## 5. Florida fee-splitting, kickbacks, licensure (Florida Statutes 2026)

| Statute | Quote | Row |
|---|---|---|
| 458.331(1)(i) fee-splitting / kickback (discipline ground) | "Paying or receiving any commission, bonus, kickback, or rebate, or engaging in any split-fee arrangement in any form whatsoever with a physician, organization, agency, or person" (for patients referred) | 74 |
| 458.331(1)(i) carve-out | "shall not be construed to prevent a physician from receiving a fee for professional consultation services." | 75 |
| 456.054 kickbacks | "It is unlawful for any health care provider or any provider of health care services to offer, pay, solicit, or receive a kickback ... for referring or soliciting patients." | 76 |
| 817.505 patient brokering | Third-degree felony; "shall be ordered to pay a fine of $50,000" (higher tiers at 10+ patients) | 77 |
| 458.327(1)(a) unlicensed practice | "The practice of medicine or an attempt to practice medicine without a license to practice in Florida." (third-degree felony) | 78 |
| 400.9935(1)(c) clinic director | "Review any patient referral contracts or agreements executed by the clinic." | 79 |
| 458.331(1)(w) delegation | "Delegating professional responsibilities to a person when the licensee ... knows or has reason to know that such person is not qualified" | 80 |

MSO-PC pricing: the MSO charges a flat or per-unit FMV fee for administrative and technology services. The PC prices and bills the professional read. No split of fees for referred patients. Whether Florida permits a percentage MSO fee is not settled in the verified set: gate G4.

## 6. Beneficiary inducement, 42 USC 1320a-7a(a)(5)

CMP for remuneration to a beneficiary "that such person knows or should know is likely to influence such individual to order or receive from a particular provider" (row 23). Consequence: no free reads, devices or gift cards tied to choosing the billing provider. Exceptions (nominal value, access to care) were not analysed: counsel.

## 7. IRC 4958 and private benefit

| Rule | Detail | Row |
|---|---|---|
| First-tier taxes | 25% of excess benefit on the disqualified person; 10% on a knowing manager | 25 |
| Second-tier tax | "200 percent of the excess benefit involved" if not corrected | 26 |
| Excess benefit | Benefit "exceeds the value of the consideration (including the performance of services) received" | 27 |
| Rebuttable presumption | Advance approval by a conflict-free body; comparability data; concurrent documentation; covers property transfers and compensation | 28 |
| Small-organisation comparables | Gross receipts under USD 1 million: three comparables (stated for compensation) | 29 |
| Documentation timing | Before the later of the next meeting or 60 days after final action | 30 |
| Non-fixed payments | Presumption arises "only after the exact amount of the payment is determined, or a fixed formula ... is specified" | 31 |
| Private benefit, 501(c)(3) | Must serve "a public rather than a private interest" | 32 |

Direction test: a nonprofit paying above FMV to a related vendor, or selling below FMV to a related for-profit, is the excess-benefit case. Form 990 Schedule L detail was not verified (row 33).

## 8. HIPAA and pricing data

- "a covered entity or business associate may not sell protected health information." (45 CFR 164.502(a)(5)(ii), row 34). No discount in exchange for PHI or training rights without an authorisation or exclusion confirmed by counsel.
- A business associate is out of compliance if it knew of a subcontractor's pattern of breach and did not act (45 CFR 164.504(e)(1), row 35). Every inference or cloud subprocessor needs a BAA; its cost belongs in the compliance line of the cost stack.
- Invoice by study ID, not patient name.

## 9. Unverified (counsel to confirm; never state as fact)

Florida CPOM case law and any general CPOM rule (row 81); the CMS DHS code list for ECG codes (row 18); Form 990 Schedule L instructions (row 33); the AKS "one purpose" case-law test; free-trial treatment under any safe harbor; inflation-adjusted penalty amounts; Fla. Stat. 456.053 self-referral details; other states' fee-splitting and CPOM rules.
