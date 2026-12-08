# Tax rates and thresholds, tax year 2027 (as of 2026-12-08)

Contents: 1 Status legend | 2 Federal rates | 3 Depreciation and expensing | 4 R&E | 5 SALT and PTET | 6 QBI | 7 QSBS | 8 Retirement | 9 Payroll | 10 Other dated items | 11 Additional 2027 items | 12 Flags and corrections found while building this file | 13 Update procedure

Canonical copy: `resources/rates/rates-2027.md`. Skills hold byte-identical copies synced by `scripts/sync_rates.py`; never edit a skill copy by hand. Use this file only for tax years beginning in 2027; the 2026 file stays authoritative for 2026. No 2026 figure is carried forward into a 2027 column: a row is either verified against a 2027 primary source, derived from the statute with the cite shown, or marked pending or unverified. Every quote (40 words or fewer) is logged by Ref in `verification/rates-2027-results.jsonl`.

## 1. Status legend

| Tag | Meaning |
|---|---|
| **[V]** | Verified on 2026-12-08 against a verbatim primary-source quote (USC, OBBBA text, eCFR, Rev. Proc., Notice, Federal Register or irs.gov) logged under the Ref in the results file. |
| **[Calc]** | Derived from a [V] figure by the formula shown. |
| **[pending: not yet published as of 2026-12-08]** | The 2027 figure is issued by the IRS later; do not quote any number until it is published and logged. |
| **[unverified at primary source: reason]** | Could not be reached at a primary source in this build; confirm before client use. |

"Changed vs 2026" shows the 2027 value minus the 2026 value (or "None"). Statutory rates and unindexed amounts show "None".

Source caveat: Rev. Proc. 2026-35 as fetched from irs.gov/pub/irs-drop still carries the template text "[Release Date, 2026]" in section 1. The figures are the IRS-published 2027 amounts, but re-check against the Internal Revenue Bulletin version when it appears.

## 2. Federal rates

| Ref | Item | 2027 value | 2026 value | Changed vs 2026 | Authority / source | Status |
|---|---|---|---|---|---|---|
| R27-2.01 | C-corp rate | 21% flat | 21% flat | None | IRC §11(b) | [V] |
| R27-2.02 | Top individual ordinary rate | 37%; bracket starts over USD 793,650 (MFJ) | 37%; over USD 768,700 (MFJ) | Rate unchanged; MFJ threshold +USD 24,950 | IRC §1(j)(2); Rev. Proc. 2026-35 §3.01 Tables 1, 3 | [V] |
| R27-2.03 | Top individual rate, single threshold | Over USD 661,375 (single) | Over USD 640,600 | +USD 20,775 | Rev. Proc. 2026-35 §3.01 Tables 2-3 | [V] |
| R27-2.04 | Long-term capital gain / qualified dividend, top | 20%; 15% rate ends at USD 633,600 (MFJ) / USD 563,200 (single); 0% rate ends at USD 102,100 (MFJ) / USD 51,050 (single) | 20%; USD 613,700 / USD 545,500; USD 98,900 / USD 49,450 | Rate unchanged; 15% ceiling +USD 19,900 (MFJ) / +USD 17,700 (single); 0% ceiling +USD 3,200 / +USD 1,600 | IRC §1(h)(1)(D); Rev. Proc. 2026-35 §3.03 | [V] |
| R27-2.05 | Top LTCG rate, statutory | 20% | 20% | None | IRC §1(h)(1)(D) | [V] |
| R27-2.06 | NIIT | 3.8% | 3.8% | None (§1411 thresholds USD 200,000 / 250,000 are not indexed) | IRC §1411(a)(1) | [V] |
| R27-2.07 | Collectibles / §1202 non-excluded gain rate | 28% | 28% | None | IRC §1(h)(1)(F), (h)(4), (h)(7) | [V] |
| R27-2.08 | Unrecaptured §1250 gain | 25% | 25% | None | IRC §1(h)(1)(E), (h)(6) | [V] |
| R27-2.09 | Corporate charitable floor and ceiling | Deduction only above 1% of taxable income; 10% ceiling | Same | None | IRC §170(b)(2)(A); OBBBA §70426 | [V] |
| R27-2.10 | Excess business loss §461(l) threshold | USD 264,000 single / USD 528,000 joint | USD 256,000 / USD 512,000 | +USD 8,000 single / +USD 16,000 joint | IRC §461(l)(3)(A)(ii)(II); Rev. Proc. 2026-35 §3.33 | [V] |
| R27-2.11 | Excess business loss §461(l) sunset | No sunset (permanent) | No sunset | None | IRC §461(l); OBBBA §70601 | [V] |

## 3. Depreciation and expensing

| Ref | Item | 2027 value | 2026 value | Changed vs 2026 | Authority / source | Status |
|---|---|---|---|---|---|---|
| R27-3.01 | Bonus depreciation, property acquired after 1/19/2025 | 100%, permanent | 100% | None | IRC §168(k)(1); OBBBA §70301 | [V] |
| R27-3.02 | Bonus on property acquired on or before 1/19/2025 | 0% (former §168(k) covers only property placed in service before 1/1/2027) | 20% for property placed in service in 2026 | -20 percentage points | Rev. Proc. 2026-15 §2.02; former IRC §168(k)(6)(A) | [V] |
| R27-3.03 | §179 limit | USD 2,640,000 | USD 2,560,000 | +USD 80,000 | IRC §179(b)(1); Rev. Proc. 2026-35 §3.26 | [V] |
| R27-3.04 | §179 phase-out begins / ends | Begins USD 4,230,000; fully phased out at USD 6,870,000 | USD 4,090,000 / USD 6,650,000 | +USD 140,000 / +USD 220,000; end of range [Calc] 2,640,000 + 4,230,000 | IRC §179(b)(2); Rev. Proc. 2026-35 §3.26 | [V]; [Calc] where marked |
| R27-3.05 | §179 cap, SUV over 6,000 lb GVWR | USD 33,100 | USD 32,000 | +USD 1,100 | IRC §179(b)(5)(A); Rev. Proc. 2026-35 §3.26 | [V] |
| R27-3.06 | §280F passenger auto limits, year 1 (with and without bonus), years 2-4+ | [pending: not yet published as of 2026-12-08] | USD 12,300 / USD 20,300 / USD 19,800 / USD 11,900 / USD 7,160 (Rev. Proc. 2026-15) | Pending | IRC §280F(a); annual Rev. Proc. (2026 amounts were Rev. Proc. 2026-15, issued early 2026; no 2027 Rev. Proc. found in irs-drop rp-26-xx through rp-26-45) | [pending: not yet published as of 2026-12-08] |
| R27-3.07 | De minimis safe harbor, no AFS | USD 2,500 per item/invoice (not indexed) | USD 2,500 | None | Notice 2015-82 §1; Treas. Reg. §1.263(a)-1(f)(1) | [V] |
| R27-3.07b | De minimis safe harbor, with AFS | USD 5,000 per invoice/item (not indexed) | USD 5,000 | None | Treas. Reg. §1.263(a)-1(f)(1)(i)(D) | [V] |
| R27-3.08 | Small taxpayer safe harbor, buildings: average receipts | At or below USD 10,000,000 (not indexed) | USD 10,000,000 | None | Treas. Reg. §1.263(a)-3(h)(3)-(5) | [V] |
| R27-3.08b | Small taxpayer safe harbor: UBIA | At or below USD 1,000,000 (not indexed) | USD 1,000,000 | None | Treas. Reg. §1.263(a)-3(h)(1), (h)(4) | [V] |
| R27-3.08c | Small taxpayer safe harbor: repair cap | Lesser of 2% of UBIA or USD 10,000 (not indexed) | Same | None | Treas. Reg. §1.263(a)-3(h)(1) | [V] |
| R27-3.09 | Mid-quarter convention | More than 40% of depreciable basis placed in service in Q4 | Same | None | IRC §168(d)(3)(A) | [V] |
| R27-3.10 | Qualified production property §168(n) | 100% election; construction begins after 1/19/2025 and before 1/1/2029; placed in service before 1/1/2031 | Same | None (construction-start window still open in 2027) | IRC §168(n)(1), (2)(A)-(C); OBBBA §70307 | [V] |

## 4. Research and experimental (R&E)

| Ref | Item | 2027 value | 2026 value | Changed vs 2026 | Authority / source | Status |
|---|---|---|---|---|---|---|
| R27-4.01 | §174A domestic R&E: current deduction | Currently deductible | Same | None | IRC §174A(a), (c); OBBBA §70302 | [V] |
| R27-4.01b | §174A elective amortization | Election of not less than 60 months; by return due date including extensions | Same | None | IRC §174A(c)(1)-(2) | [V] |
| R27-4.02 | Foreign R&E | 15-year amortization from midpoint of the tax year | Same | None | IRC §174(a)(2)(B) | [V] |
| R27-4.03 | Unamortized domestic 2022-2024 balance | No remaining catch-up window for calendar-year filers after 2026 (deduct in 2025 or ratably 2025-2026) | Deduct in first tax year after 12/31/2024 or ratably over that year and the next | Window closes with the 2026 return | OBBBA §70302(f)(2)(A)-(B); Rev. Proc. 2025-28 | [V] |
| R27-4.04 | Small business retroactive election (SBR) | Closed: amended-return deadline was July 6, 2026 | Closed as of 2026-12-07 | Closed | Rev. Proc. 2025-28 §3.03(3)(a) | [V] |
| R27-4.05 | §41 ASC credit | 14% x (QREs minus 50% of avg prior 3-yr QREs); 6% if any prior year had no QREs | Same | None | IRC §41(c)(4)(A)-(B) | [V] |
| R27-4.06 | §41 regular credit | 20% x (QREs minus base amount) | Same | None | IRC §41(a)(1), (c) | [V] |
| R27-4.07 | §280C(c) reduced credit | Credit x (1 minus 21%) | Same | None | IRC §280C(c)(2)(B)-(C) | [V] |
| R27-4.08 | Payroll tax offset (§41(h)): small-business test | Gross receipts under USD 5,000,000 (not indexed); annual cap: see 4.08b | Same | None | IRC §41(h)(1)(B), (3)-(4), §3111(f) | [V] |
| R27-4.08b | Payroll tax offset: annual cap | [unverified at primary source: USD 250,000 OASDI + USD 250,000 Medicare cap not located in the cached §41/§3111 text] | USD 500,000/yr | n/a | IRC §3111(f) | [unverified at primary source: cap amounts not located in cached USC text of §41(h) or §3111(f)] |

## 5. SALT and PTET

| Ref | Item | 2027 value | 2026 value | Changed vs 2026 | Authority / source | Status |
|---|---|---|---|---|---|---|
| R27-5.01 | SALT cap | USD 40,804 (USD 20,402 MFS) | USD 40,400 (USD 20,200 MFS) | +USD 404 (+1%) [Calc] 40,400 x 1.01 | IRC §164(b)(7)(A)(iii) | [V]; [Calc] where marked |
| R27-5.02 | SALT phase-down threshold (MAGI) | USD 510,050 (USD 255,025 MFS); reduction 30% x (MAGI minus threshold) | USD 505,000 (USD 252,500 MFS) | +USD 5,050 (+1%) [Calc] 505,000 x 1.01 | IRC §164(b)(7)(B)(i)-(ii) | [V]; [Calc] where marked |
| R27-5.03 | SALT floor | USD 10,000 (USD 5,000 MFS); reached at MAGI about USD 612,730 [Calc] | USD 10,000; MAGI about USD 606,333 | Floor unchanged; floor-reaching MAGI +USD 6,397 [Calc: (40,804 - 10,000) / 0.30 + 510,050] | IRC §164(b)(7)(B)(iii) | [V]; [Calc] where marked |
| R27-5.04 | SALT cap after 2029 | Reverts to USD 10,000 for tax years beginning after 2029 (not 2027) | Same | None for 2027 | IRC §164(b)(7)(A)(iv) | [V] |
| R27-5.05 | PTET | Entity-level state tax deduction outside the individual SALT cap; state rules vary | Same | None | Notice 2020-75; IRC §164(b)(6) | [unverified at primary source: state PTET statutes not retrieved at primary source] |

## 6. §199A (QBI)

| Ref | Item | 2027 value | 2026 value | Changed vs 2026 | Authority / source | Status |
|---|---|---|---|---|---|---|
| R27-6.01 | §199A deduction | 20%, permanent | 20% | None | IRC §199A(a), (b)(2); OBBBA §70105 | [V] |
| R27-6.02 | Threshold taxable income, MFJ | USD 416,600 | USD 403,500 | +USD 13,100 | IRC §199A(e)(2); Rev. Proc. 2026-35 §3.28(1) | [V] |
| R27-6.02b | Threshold taxable income, single | USD 208,300 | USD 201,750 | +USD 6,550 | IRC §199A(e)(2); Rev. Proc. 2026-35 §3.28(1) | [V] |
| R27-6.02c | Threshold taxable income, MFS | USD 208,325 | USD 201,775 | +USD 6,550 | IRC §199A(e)(2); Rev. Proc. 2026-35 §3.28(1) | [V] |
| R27-6.03 | Phase-in range (OBBBA) | USD 75,000 single / USD 150,000 joint | Same | None | IRC §199A(b)(3)(B), (d)(3)(A); OBBBA §70105(a) | [V] |
| R27-6.04 | Top of phase-in range | USD 283,300 single (MFJ USD 566,600; MFS USD 283,325) | USD 276,750 / USD 553,500 | +USD 6,550 single / +USD 13,100 MFJ | Rev. Proc. 2026-35 §3.28(1) | [V] |
| R27-6.05 | Minimum deduction | USD 415 where total active QBI is at least USD 1,030 | USD 400 where QBI at least USD 1,000 | +USD 15 deduction / +USD 30 QBI floor | IRC §199A(i)(1)-(2); Rev. Proc. 2026-35 §3.28(2) | [V] |
| R27-6.06 | Wage/UBIA limit | Greater of 50% W-2 wages, or 25% W-2 wages + 2.5% UBIA | Same | None | IRC §199A(b)(2)(B) | [V] |
| R27-6.07 | Real estate safe harbor | 250 hours of rental services | Same | None | Rev. Proc. 2019-38 §3.03 | [V] |

## 7. QSBS (§1202) and §1045

| Ref | Item | 2027 value | 2026 value | Changed vs 2026 | Authority / source | Status |
|---|---|---|---|---|---|---|
| R27-7.01 | Exclusion by holding period (stock issued after 7/4/2025) | 50% at 3 yrs; 75% at 4 yrs; 100% at 5 yrs | Same | None | IRC §1202(a)(1)-(5) | [V] |
| R27-7.02 | Per-issuer cap (stock issued after 7/4/2025) | Greater of USD 15,480,000 or 10x basis (indexed for tax years beginning after 2026) | USD 15,000,000 or 10x basis | +USD 480,000 | IRC §1202(b)(1), (b)(4)(B); Rev. Proc. 2026-35 §3.42(1) | [V] |
| R27-7.03 | Per-issuer cap, stock issued on/before 7/4/2025 | USD 10,000,000 or 10x basis (not indexed) | Same | None | IRC §1202(b)(1) | [V] |
| R27-7.04 | Gross-asset test (stock issued after 7/4/2025) | USD 77,390,000 | USD 75,000,000 | +USD 2,390,000 | IRC §1202(d)(1)(A)-(B), (b)(4); Rev. Proc. 2026-35 §3.42(2) | [V] |
| R27-7.05 | Gross-asset measurement | Cash plus aggregate adjusted bases of other property; contributed property at FMV | Same | None | IRC §1202(d)(2) | [V] |
| R27-7.06 | Non-excluded gain on 50%/75% tiers | 28% + 3.8% NIIT | Same | None | IRC §1(h)(1)(F), (h)(4), (h)(7); §1411 | [V] |
| R27-7.07 | §1045 rollover | Sell after more than 6 months; reinvest in replacement QSBS within 60 days | Same | None | IRC §1045(a) | [V] |
| R27-7.08 | State conformity (CA, NJ, PA, MS, AL, HI) | Do not conform; verify per state | Same | n/a | State statutes | [unverified at primary source: state statutes not retrieved at primary source] |

## 8. Retirement plans

| Ref | Item | 2027 value | 2026 value | Changed vs 2026 | Authority / source | Status |
|---|---|---|---|---|---|---|
| R27-8.01 | §402(g) deferral | USD 25,500 | USD 24,500 | +USD 1,000 | Notice 2026-66 | [V] |
| R27-8.02 | Catch-up, age 50+ | USD 8,500 | USD 8,000 | +USD 500 | Notice 2026-66; IRC §414(v)(2)(B)(i) | [V] |
| R27-8.03 | Super catch-up, age 60-63 | USD 11,750 (replaces the 8,500, not additive) | USD 11,250 | +USD 500 | Notice 2026-66; IRC §414(v)(2)(E)(i) | [V] |
| R27-8.04 | §415(c) DC limit | USD 75,000 | USD 72,000 | +USD 3,000 | Notice 2026-66 | [V] |
| R27-8.05 | Roth catch-up wage threshold | Prior-year (2026) FICA wages over USD 155,000: catch-up must be Roth | USD 150,000 | +USD 5,000 | Notice 2026-66; IRC §414(v)(7) | [V] |
| R27-8.06 | Roth catch-up final regulations (T.D. 10033) | Apply to contributions in taxable years beginning after 12/31/2026, so 2027 is the first year the final rules govern | Good-faith standard applies in 2026 | Final rules apply from 2027 | T.D. 10033 (Fed. Reg. doc. 2025-17865) | [V] |
| R27-8.07 | §401(a)(17) compensation limit | USD 375,000 | USD 360,000 | +USD 15,000 | Notice 2026-66 | [V] |
| R27-8.08 | §415(b) DB limit | USD 300,000 | USD 290,000 | +USD 10,000 | Notice 2026-66 | [V] |
| R27-8.09 | SIMPLE IRA deferral | USD 17,500 | USD 17,000 | +USD 500 | Notice 2026-66; IRC §408(p)(2)(E)(i)(III) | [V] |
| R27-8.10 | IRA contribution limit | USD 7,500 | USD 7,500 | None | Notice 2026-66; IRC §219(b)(5)(A) | [V] |
| R27-8.11 | Startup credit §45E (SECURE 2.0) | 50% of qualified startup costs (100% if 50 or fewer employees per §45E(e)(4)); cap see 8.11b; first 3 years | Same | None | IRC §45E(a), (b), (e)(4) | [V] |
| R27-8.11b | Startup credit per-year cap | Greater of USD 500 or lesser of (USD 250 x non-HCE eligible employees, or USD 5,000) | Same | None | IRC §45E(b) | [V] |
| R27-8.11c | Startup credit per-year cap, USD 5,000 alternative | USD 5,000 (not indexed) | USD 5,000 | None | IRC §45E(b)(1)(B)(ii) | [V] |

## 9. Payroll and information reporting

| Ref | Item | 2027 value | 2026 value | Changed vs 2026 | Authority / source | Status |
|---|---|---|---|---|---|---|
| R27-9.01 | Social Security wage base | USD 192,300 | USD 184,500 | +USD 7,800 | SSA notice, 91 FR 67380 (Fed. Reg. doc. 2026-21796, Oct 26, 2026) | [V] |
| R27-9.02 | FICA OASDI rate, employee | 6.2% to the wage base | 6.2% | None | IRC §3101(a), §3111(a) | [V] |
| R27-9.02b | FICA OASDI rate, employer | 6.2% to the wage base (12.4% combined) | 6.2% | None | IRC §3111(a) | [V] |
| R27-9.03 | Medicare, each side | 1.45% employee + 1.45% employer (2.9% combined), no wage cap | Same | None | IRC §3101(b), §3102(f)(1) | [V] |
| R27-9.03b | Additional Medicare, employee | 0.9% over USD 200,000 single / USD 250,000 MFJ (not indexed) | Same | None | IRC §3101(b)(2), §3102(f)(1) | [V] |
| R27-9.03c | Additional Medicare MFJ threshold | USD 250,000 (not indexed) | Same | None | IRC §3101(b)(2)(A) | [V] |
| R27-9.04 | 1099-NEC / MISC reporting threshold | USD 2,100 for payments made in calendar 2027 | USD 2,000 | +USD 100 | IRC §6041(a), (h); Rev. Proc. 2026-35 §3.52 | [V] |
| R27-9.05 | IRS standard mileage rate (business) | [pending: not yet published as of 2026-12-08] | 76 cents (from 2026-07-01; 72.5 cents Jan-Jun 2026) | Pending | IRS standard mileage rates page | [pending: not yet published as of 2026-12-08] |
| R27-9.06 | §448(c) small-business gross receipts | USD 33,000,000 | USD 32,000,000 | +USD 1,000,000 | IRC §448(c); Rev. Proc. 2026-35 §3.32 | [V] |
| R27-9.07 | FUTA rate | 6.0% (0.6% net after maximum 5.4% state credit) | Same | None | IRC §3301(2) | [V] |
| R27-9.07b | FUTA wage base | USD 7,000 per employee (not indexed) | USD 7,000 | None | IRC §3306(b)(1) | [V] |

## 10. Other dated items

| Ref | Item | 2027 value | 2026 value | Changed vs 2026 | Authority / source | Status |
|---|---|---|---|---|---|---|
| R27-10.01 | OZ 1.0 deferred gain recognition | 12/31/2026 (past; no OZ 1.0 inclusion event in 2027) | 12/31/2026 | Event passes with the 2026 return | IRC §1400Z-2(b)(1) | [V] |
| R27-10.02 | OZ 2.0 designations | New QOZs effective January 1, 2027 (decennial determination) | Designation process opens July 1, 2026 | Takes effect in 2027 | IRC §1400Z-1; OBBBA §70421; Notice 2026-67 | [V] |
| R27-10.03 | §338(h)(10) Form 8023 | 15th day of 9th month after the month of the acquisition date | Same | None | Treas. Reg. §1.338(h)(10)-1(c)(3) | [V] |
| R27-10.04 | S election Form 2553 | 2 months 15 days after start of tax year | Same | None | IRC §1362(b)(1) | [V] |
| R27-10.05 | C-corp Q4 estimate (calendar year) | 12/15/2027 | 12/15/2026 | Dates only; statute unchanged | IRC §6655(c)(2) | [V] |
| R27-10.06 | Individual Q4 estimate | 1/15/2028 | 1/15/2027 | Dates only; statute unchanged | IRC §6654(c)(2) | [V] |

## 11. Additional 2027 items (not in the 2026 file)

| Ref | Item | 2027 value | 2026 value | Changed vs 2026 | Authority / source | Status |
|---|---|---|---|---|---|---|
| R27-11.01 | Standard deduction, MFJ | USD 33,200 | USD 32,200 | +USD 1,000 | IRC §63(c)(2); Rev. Proc. 2026-35 §3.15(1) | [V] |
| R27-11.02 | Standard deduction, single (HoH USD 24,925) | USD 16,600 | USD 16,100 | +USD 500 | IRC §63(c)(2); Rev. Proc. 2026-35 §3.15(1) | [V] |
| R27-11.03 | Estate and gift basic exclusion amount / GST exemption | USD 15,480,000 | USD 15,000,000 | +USD 480,000 | IRC §2010(c)(3); Rev. Proc. 2026-35 §3.44 | [V] |
| R27-11.04 | Annual gift exclusion | USD 20,000 per donee | USD 19,000 | +USD 1,000 | IRC §2503(b); Rev. Proc. 2026-35 §3.46(1) | [V] |
| R27-11.05 | HSA contribution limit, self-only / family | USD 4,500 / USD 9,000 | USD 4,400 / USD 8,750 | +USD 100 / +USD 250 | IRC §223(b)(2); Rev. Proc. 2026-24 §3.01(1) | [V] |
| R27-11.06 | HDHP minimum deductible, self-only / family | USD 1,750 / USD 3,500 | USD 1,700 / USD 3,400 | +USD 50 / +USD 100 | IRC §223(c)(2)(A); Rev. Proc. 2026-24 §3.01(3) | [V] |
| R27-11.07 | HDHP out-of-pocket maximum, self-only / family | USD 8,700 / USD 17,400 | USD 8,500 / USD 17,000 | +USD 200 / +USD 400 | IRC §223(c)(2)(A)(ii); Rev. Proc. 2026-24 §3.01(3) | [V] |
| R27-11.08 | Health FSA salary-reduction limit | USD 3,500 (carryover up to USD 700) | USD 3,400 | +USD 100 | IRC §125(i); Rev. Proc. 2026-35 §3.16 | [V] |
| R27-11.09 | Transit / parking monthly exclusion | USD 350 transit pass | USD 340 | +USD 10 | IRC §132(f)(2); Rev. Proc. 2026-35 §3.18 | [V] |
| R27-11.10 | QSEHRA annual limit | USD 6,700 self-only / USD 13,550 family | USD 6,450 / USD 13,100 | +USD 250 / +USD 450 | IRC §9831(d); Rev. Proc. 2026-35 §3.68 | [V] |
| R27-11.11 | Partnership late-filing penalty (§6698), per partner per month | USD 265 for returns required to be filed in 2028 (2027 tax year) | USD 260 (returns filed in 2027) | +USD 5 | IRC §6698(b)(1); Rev. Proc. 2026-35 §3.60 | [V] |
| R27-11.12 | S corporation late-filing penalty (§6699), per shareholder per month | USD 265 for returns required to be filed in 2028 | USD 260 | +USD 5 | IRC §6699(b)(1); Rev. Proc. 2026-35 §3.61 | [V] |
| R27-11.13 | Information return penalty §6721 general rule, per return (receipts over USD 5M) | USD 360 (max USD 4,327,500); USD 70 if corrected within 30 days; USD 140 if corrected by Aug 1, 2028 | USD 340 (max USD 4,191,500); USD 60; USD 130 | +USD 20 / +USD 10 / +USD 10 | IRC §6721(a)(1), (b); Rev. Proc. 2026-35 §3.62(1) | [V] |
| R27-11.14 | Payee statement penalty §6722 general rule, per statement (receipts over USD 5M) | USD 360 (max USD 4,327,500) for statements required to be furnished in 2028 | USD 340 (max USD 4,191,500) | +USD 20 | IRC §6722(a)(1); Rev. Proc. 2026-35 §3.63(1) | [V] |
| R27-11.15 | §179D deduction | Not available for property whose construction begins after 6/30/2026 | Available for construction beginning on or before 6/30/2026 | Terminated for new projects | IRC §179D(i) | [V] |
| R27-11.16 | §45L new energy efficient home credit | Not available for homes acquired after 6/30/2026 | Available through 6/30/2026 | Terminated for homes acquired after 6/30/2026 | IRC §45L(h) | [V] |

## 12. Flags and corrections found while building this file

1. The 2026 canonical file shows the IRS mileage rate as 72.5 cents (Notice 2026-10). The IRS standard-mileage page now lists 76 cents per mile for business use from 2026-07-01 to 2026-12-31 (IR-2026-29) and 72.5 cents for January to June 2026. The 2026 file was not changed here; mid-year 2026 mileage claims need the split rate. The 2027 rate is pending.
2. The 2026 file describes the 2027 SS wage base and SALT figures only as pointers; both are now verified here (Rows R27-9.01, R27-5.01 to R27-5.04).
3. The 2027 SALT floor is reached at a higher MAGI than in 2026 because both the cap and the threshold step up 1%; see R27-5.03.
4. Bonus depreciation for property acquired on or before 1/19/2025 falls to 0% for property placed in service in 2027 (R27-3.02), the end of the former phase-down.
5. Section 280F passenger-auto caps for 2027 are issued in a separate annual Rev. Proc. that was not in irs-drop through rp-26-45 on 2026-12-08 (R27-3.06). The standard mileage rate is also pending (R27-9.05).
6. The USD 250,000 plus USD 250,000 payroll-tax-offset cap in the 2026 file could not be located in the cached text of §41(h) or §3111(f) in this build (R27-4.08b).

## 13. Update procedure

When the pending rows publish (280F Rev. Proc., standard mileage notice), quote the primary text, add the row to the results file, set the row to [V], then run `python3 scripts/sync_rates.py` to push the file to every skill copy and `python3 scripts/sync_rates.py --check` to confirm. Each January, repeat for the next tax year, add the new year to `scripts/check_canonical_facts.py`, and bump `as_of` in the skills' frontmatter.
