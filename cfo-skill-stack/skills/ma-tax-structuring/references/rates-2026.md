# Tax rates and thresholds, tax year 2026 (as of 2026-12-07)

Contents: 1 Status legend | 2 Federal rates | 3 Depreciation and expensing | 4 R&D | 5 SALT and PTET | 6 QBI | 7 QSBS | 8 Retirement | 9 Payroll | 10 Other dated items | 11 Corrections to the research file | 12 Update procedure

Swap this file each January. Skills never hard-code these numbers in prose; they read this file.

## 1. Status legend

| Tag | Meaning |
|---|---|
| **[V]** | Verified 2026-12-08 against the primary source in the Authority column: USC release point 119-154, OBBBA (P.L. 119-21) text, eCFR, Rev. Proc. 2025-32, IRS notices and form instructions, Federal Register. |
| **[Calc]** | Derived arithmetically from a [V] figure by the formula shown. |
| **[U]** | Unverified at primary source; the reason is in the row. Do not rely on it in a client deliverable. |

## 2. Federal rates

| Item | 2026 value | Authority | Status |
|---|---|---|---|
| C-corp rate | 21% flat | IRC §11(b) | [V] §11(b): "21 percent of taxable income" |
| Top individual ordinary rate | 37% | IRC §1(j)(2) as made permanent by OBBBA §70101 | [V] |
| Long-term capital gain / qualified dividend, top | 20% | IRC §1(h)(1)(D) | [V] |
| NIIT | 3.8% | IRC §1411(a)(1) | [V] |
| Collectibles / §1202 non-excluded gain rate | 28% | IRC §1(h)(1)(F), (h)(4) | [V] |
| Unrecaptured §1250 gain | 25% | IRC §1(h)(1)(E), (h)(6) | [V] |
| Corporate charitable floor | Deduction only above 1% of taxable income; 10% ceiling; 5-yr carryforward | IRC §170(b)(2)(A), (d)(2)(B); OBBBA §70426 | [V] |
| Excess business loss §461(l) | Permanent (no 2028 sunset); 2026 threshold USD 256,000 single / USD 512,000 joint | OBBBA §70601; Rev. Proc. 2025-32 §4.31 | [V] |

## 3. Depreciation and expensing

| Item | 2026 value | Authority / source | Status |
|---|---|---|---|
| Bonus depreciation | 100%, permanent, property **acquired and placed in service after 1/19/2025**. "Acquired" = date of written binding contract; self-constructed property = construction start. | IRC §168(k); OBBBA §70301(c); Notice 2026-11 §3.03 (2026-6 I.R.B. 491) | [V] |
| Bonus on property acquired on or before 1/19/2025 | Phase-down continues: 40% (2025), 20% (2026) | Former IRC §168(k)(6); Rev. Proc. 2026-15 §2.02 (20% for 2026) | [V] |
| §179 limit | USD 2,560,000 | IRC §179(b)(1); Rev. Proc. 2025-32 §4.24 | [V] |
| §179 phase-out begins | USD 4,090,000; fully phased out at USD 6,650,000 | IRC §179(b)(2); Rev. Proc. 2025-32 §4.24 | [V] limit and threshold; [Calc] 2,560,000 + 4,090,000 = 6,650,000 |
| §179 cap, SUV >6,000 lb GVWR | USD 32,000 (applies to §179 only; 100% bonus is not capped by it) | IRC §179(b)(5)(A); Rev. Proc. 2025-32 §4.24 | [V] |
| §280F passenger auto limit, year 1 | USD 12,300 without bonus; USD 20,300 with bonus | **Rev. Proc. 2026-15** Tables 2 and 1 (not Rev. Proc. 2025-32) | [V] |
| De minimis safe harbor | USD 2,500 per item/invoice without AFS; USD 5,000 with AFS | Treas. Reg. §1.263(a)-1(f)(1); Notice 2015-82 (USD 2,500, effective 2016) | [V] |
| Small taxpayer safe harbor, buildings | Avg receipts ≤ USD 10M; UBIA ≤ USD 1M; repairs ≤ lesser of USD 10,000 or 2% UBIA | Treas. Reg. §1.263(a)-3(h) | [V] |
| Mid-quarter convention | >40% of depreciable basis placed in service in Q4 (nonresidential real property and residential rental property excluded; basis expensed under §179 excluded; bonus basis still counts) | IRC §168(d)(3); Treas. Reg. §1.168(d)-1(b)(4) | [V] |
| Qualified production property §168(n) | 100% of nonresidential real property used in manufacturing; election; construction begins after 1/19/2025 and before 1/1/2029; placed in service before 1/1/2031 | IRC §168(n); OBBBA §70307 | [V] |

## 4. Research and experimental (R&E)

| Item | Value | Authority / source | Status |
|---|---|---|---|
| §174A domestic R&E | Currently deductible for tax years beginning after 12/31/2024; may elect to capitalize and amortize over at least 60 months (§174A(c)) or §59(e) 10-yr | IRC §174A(a), (c); §59(e)(2)(B); OBBBA §70302 | [V] |
| Foreign R&E | 15-yr amortization | IRC §174(a)(2)(B) | [V] |
| Unamortized domestic 2022-2024 balance | Deduct all in 2025 or ratably 2025-2026 | OBBBA §70302(f); Rev. Proc. 2025-28 | [V] |
| Small business retroactive election (SBR) | Average annual gross receipts ≤ USD 31M (§448(c), 2025 test year); apply §174A to tax years beginning after 12/31/2021. Statement election, not Form 3115; §481(a). | OBBBA §70302(f)(1)(A); Rev. Proc. 2025-28 §3.03 | [V] |
| SBR amended-return deadline | **July 6, 2026** (one year after enactment, 7/4/2026, was a Saturday). **Closed as of 2026-12-08.** | OBBBA §70302(f)(1)(A); Rev. Proc. 2025-28 §2 | [V] |
| §41 ASC credit | 14% × (QREs − 50% of avg prior 3-yr QREs); 6% × QREs if no QREs in any of 3 prior years | IRC §41(c)(4) | [V] |
| §41 regular credit | 20% × (QREs − base amount) | IRC §41(a) | [V] |
| §280C(c) reduced credit | Credit × (1 − 21%) | IRC §280C(c)(2) | [V] |
| Payroll tax offset | Gross receipts < USD 5M and no gross receipts before 5 tax years ago; up to USD 500,000/yr (USD 250,000 against OASDI tax + additional USD 250,000 against Medicare tax, years beginning after 12/31/2022) | IRC §41(h)(4)(B), §3111(f) | [V] |

## 5. SALT and PTET

| Item | 2026 value | Authority / source | Status |
|---|---|---|---|
| SALT cap | USD 40,400 (USD 20,200 MFS); 101% annual growth through 2029 | IRC §164(b)(7) | [V] |
| Phase-down threshold | MAGI USD 505,000 (USD 252,500 MFS); reduction = 30% × (MAGI − 505,000) | IRC §164(b)(7) | [V] |
| Floor | USD 10,000 (USD 5,000 MFS); reached at MAGI ≈ USD 606,333 | IRC §164(b)(7) | [V]; [Calc] (40,400 − 10,000) ÷ 0.30 + 505,000 = 606,333 |
| Later years | 2027 USD 40,804 / 510,050; 2028 USD 41,212 / 515,151; 2029 USD 41,624 / 520,303; **reverts to USD 10,000 in 2030** | IRC §164(b)(7) | [V] 2025 USD 40,000/500,000, 101% growth to 2029, USD 10,000 from 2030; [Calc] rounded dollar figures (statute states no rounding rule) |
| Marginal-rate band | Between MAGI 505,000 and 606,333 each USD 1 of income removes USD 0.30 of deductible SALT: effective federal rate = 37% × 1.30 = **48.1%** when state tax exceeds the cap | | [Calc] |
| PTET | Entity-level deduction outside the cap; Notice 2020-75; OBBBA left it intact | Notice 2020-75 | [V] federal notice; [U] state PTET rules: state DOR sites not reachable |

## 6. §199A (QBI)

| Item | 2026 value | Authority / source | Status |
|---|---|---|---|
| Deduction | Permanent, 20% | IRC §199A(a); OBBBA §70105 | [V] |
| Threshold, taxable income | USD 201,750 single / USD 403,500 MFJ / USD 201,775 MFS | Rev. Proc. 2025-32 §4.26 | [V] |
| Phase-in range (OBBBA) | USD 75,000 single / USD 150,000 MFJ (was 50,000 / 100,000), effective tax years beginning after 12/31/2025 | IRC §199A(b)(3)(B), (d)(3)(A); OBBBA §70105(a) | [V] |
| Top of range | USD 276,750 single / USD 553,500 MFJ | | [Calc] 201,750 + 75,000; 403,500 + 150,000 |
| Minimum deduction | USD 400 where total QBI from active businesses (material participation, §469(h)) ≥ USD 1,000; both amounts indexed after 2026 | IRC §199A(i); Rev. Proc. 2025-32 §4.26 (OBBBA §70105 note) | [V] |
| Wage/UBIA limit | Greater of 50% W-2 wages, or 25% W-2 wages + 2.5% UBIA | IRC §199A(b)(2)(B) | [V] |
| Real estate safe harbor | 250 hours of rental services | Rev. Proc. 2019-38 §3.03 | [V] |

## 7. QSBS (§1202) and §1045

| Item | Stock issued after 7/4/2025 | Stock issued on/before 7/4/2025 | Status |
|---|---|---|---|
| Exclusion by holding period | 50% at ≥3 yrs; 75% at ≥4 yrs; 100% at ≥5 yrs | 100% at >5 yrs (stock acquired after 9/27/2010) | [V] IRC §1202(a)(1), (a)(4), (a)(5); OBBBA §70431 |
| Per-issuer cap | Greater of USD 15M or 10x aggregate adjusted basis; USD 15M indexed for tax years beginning after 2026 | USD 10M or 10x basis | [V] IRC §1202(b)(1), (b)(4) |
| Gross-asset test | USD 75M, indexed after 2026 | USD 50M | [V] IRC §1202(d)(1) |
| Gross-asset measurement | Statute silent on carrying forward the adjusted-basis method for the USD 75M | | [U] no primary guidance exists; treat as contribution at FMV for property; monitor Treasury guidance |
| Non-excluded gain on 50%/75% tiers | 28% rate + 3.8% NIIT | | [V] IRC §1(h)(1)(F), (h)(4); §1411 |
| §1045 rollover | Sell after >6 months; reinvest in replacement QSBS within 60 days; defer gain; holding period tacks (§1223(13)). Whether replacement stock gets the new tier rules on the old clock is **open**. | | [V] mechanics, IRC §1045(a), §1223(13); [U] tier interaction: no primary guidance |
| State | California never conformed; also NJ, PA, MS, AL, HI do not conform (verify per state) | | [U] state conformity: state DOR sites not reachable |

## 8. Retirement plans

| Item | 2026 | Source | Status |
|---|---|---|---|
| §402(g) deferral | USD 24,500 (2025: 23,500) | Notice 2025-67 §III | [V] |
| Catch-up, age 50+ | USD 8,000 (2025: 7,500) | Notice 2025-67 | [V] |
| Super catch-up, age 60-63 | USD 11,250 (replaces the 8,000, not additive) | Notice 2025-67; IRC §414(v)(2)(B), (E) | [V] |
| §415(c) DC limit | USD 72,000 (2025: 70,000), excluding catch-up | Notice 2025-67 | [V] |
| Roth catch-up wage threshold | Prior-year FICA wages > USD 150,000 (2025 wages for 2026): catch-up must be Roth (2025: 145,000). Final regs T.D. 10033 apply to taxable years beginning after 12/31/2026 (good-faith standard before). | Notice 2025-67; IRC §414(v)(7); T.D. 10033 (Federal Register doc. 2025-17865, 9/16/2025) | [V] |
| §401(a)(17) compensation limit | USD 360,000 | Notice 2025-67 | [V] |
| §415(b) DB limit | USD 290,000 | Notice 2025-67 | [V] |
| SIMPLE IRA | USD 17,000 | Notice 2025-67 | [V] |
| IRA | USD 7,500 | Notice 2025-67 | [V] |
| Startup credit, SECURE 2.0 | 50% of eligible admin cost, or 100% if ≤50 employees; per-year cap is the greater of USD 500 or the lesser of USD 250 per non-highly-compensated employee or USD 5,000; first 3 years | IRC §45E(a), (b), (e)(4) | [V] |

## 9. Payroll and information reporting

| Item | 2026 | Status |
|---|---|---|
| SS wage base | USD 184,500 (2027: USD 192,300) | Federal Register doc. 2025-19763 (published 11/3/2025); 2027 figure: doc. 2026-21796 | [V] |
| FICA | 12.4% OASDI to wage base; 2.9% Medicare; +0.9% additional Medicare over USD 200,000 single / 250,000 MFJ (employee side) | IRC §3101(a), (b), §3111, §3101(b)(2) | [V] |
| 1099-NEC / MISC threshold | USD 2,000 for payments after 12/31/2025 | IRC §6041(a), as amended by OBBBA §70433 | [V] |
| IRS mileage rate | 72.5 cents (2026) | Notice 2026-10 §3 | [V] |
| §448(c) small-business gross receipts | USD 32M for 2026 (USD 31M for 2025) | Rev. Proc. 2025-32 §4.30 | [V] |

## 10. Other dated items

| Item | Date | Status |
|---|---|---|
| OZ 1.0 deferred gain recognized | **12/31/2026** (tax due with the 2026 return) | IRC §1400Z-2(b)(1)(B) | [V] |
| OZ 2.0 permanent rolling designations | New designations from 1/1/2027 | OBBBA §70421 | [V] |
| §338(h)(10) Form 8023 | 15th day of 9th month after the month of the acquisition date | Form 8023 instructions; Treas. Reg. §1.338(h)(10)-1(c)(3) | [V] |
| S election Form 2553 | 2 months 15 days after start of tax year | IRC §1362(b)(1); Form 2553 instructions | [V] |
| C-corp Q4 estimate | 12/15/2026 (calendar year) | IRC §6655(c)(1)(A), (i) | [V] |
| Individual Q4 estimate | 1/15/2027 | IRC §6654(c)(2) | [V] |

## 11. Corrections to research/02-tax.md

1. §280F auto caps are in Rev. Proc. 2026-15, not Rev. Proc. 2025-32.
2. The SBR election deadline was July 6, 2026 (Rev. Proc. 2025-28 §2), not July 4; either way it is closed.
3. SALT 2026 USD 40,400 / USD 505,000 and §199A USD 201,750 / 403,500 are verified at the statute and Rev. Proc. 2025-32.

## 12. Update procedure

Each January: pull Rev. Proc. (inflation), Notice (plan limits), SSA wage base, IRS mileage notice; re-verify every row against the primary source; bump `as_of` in the skills' frontmatter.
