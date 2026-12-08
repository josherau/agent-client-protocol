# 2026 payroll-tax and loaded-cost rates (swap each January)

## Contents
1. Federal payroll taxes, 2026
2. FUTA credit reduction, 2026
3. State items (SUTA, workers' comp, state programs)
4. BLS compensation structure
5. Defaults used in worked examples (all `[Est]`)
6. Verification log

## 1. Federal payroll taxes, 2026

| Item | 2026 value | Source | Verified |
|---|---|---|---|
| Social Security (OASDI) wage base | USD 184,500 | SSA notice, Federal Register Doc. 2025-19763 (3 Nov 2025), "contribution and benefit base ... $184,500 for remuneration paid in 2026" | 2026-12-08, primary |
| OASDI employer rate | 6.2% (employee 6.2%) | IRC §3111(a); §3101(a) | statutory, 2026-12-08 |
| Maximum employer OASDI tax per employee | USD 11,439 (6.2% × 184,500) | IRC §3111(a) × SSA base | calc 2026-12-08 |
| SSA statutory calc | 1994 base USD 60,600 indexed → 184,548.71, rounded down to 184,500 | Fed. Reg. 2025-19763 (SSA) | 2026-12-08, primary |
| Medicare (HI) employer rate | 1.45% uncapped | IRC §3111(b) | statutory, 2026-12-08 |
| Additional Medicare Tax 0.9% | Employee only; employer withholds on wages above USD 200,000; no employer match | IRC §3101(b)(2); §3102(f)(1) | statutory, 2026-12-08 |
| FUTA gross rate / credit / net | 6.0% / up to 5.4% / 0.6% on first USD 7,000 = USD 42 per employee | IRC §3301(2); §3302(a)-(c); §3306(b)(1); Form 940 (2026) instructions | statutory, 2026-12-08 |
| "Old-law" OASDI base | USD 137,100 (used by the Railroad Retirement program, not for payroll tax) | Fed. Reg. 2025-19763 (SSA) | 2026-12-08, primary |

## 2. FUTA credit reduction, 2026

| Jurisdiction | Credit reduction | Effective FUTA rate | Per-employee impact | Status |
|---|---|---|---|---|
| California | 1.5% | 2.1% (0.6% + 1.5%) | USD 105 more (1.5% × USD 7,000); total USD 147 | Schedule A (Form 940) 2026 instructions: "The credit reduction rate for California is 0.015 (1.5%)" |
| U.S. Virgin Islands | 0.0% | 0.6% | none | Not a credit reduction state for 2026 per IRS: "California is the only credit reduction state" |
| All other states | 0.0% | 0.6% | USD 42 | Form 940 (2026) instructions: California is the only credit reduction state |

Source: the official list is Schedule A (Form 940) for 2026 and the 2026 Instructions for Form 940 (both IRS, created 17 Nov 2026). The credit reduction is paid with the Form 940 filed for 2026, due 1 Feb 2027 (31 Jan 2027 is a Sunday), or 10 Feb 2027 if all FUTA deposits were timely. Route filing to `payroll-tax-compliance`.

## 3. State items

- SUTA: rate and wage base are set per employer per state each year. Take them from the state DOL rate notice. Do not use a national average. New-employer rates vary by state and industry.
- State programs that can be employer-paid: paid family leave, disability insurance (state-specific; some employee-funded only), training taxes, local payroll taxes: verify by state.
- Workers' comp: rate per USD 100 of payroll by class code and state, set by NCCI or the state bureau; carrier experience mod applies. Use policy declarations. Clerical default 0.3-1.0% `[Est]`; trades materially higher.

## 4. BLS compensation structure

| Series | Value | Source |
|---|---|---|
| ECEC, private industry, June 2026 | Total compensation USD 46.89/hour worked; wages and salaries USD 32.82 (70.0% of employer cost) | BLS ECEC release of 9 Sept 2026 [unverified at primary source: bls.gov unreachable from this environment (no connection)] |
| Implied total ÷ wages | 46.89 ÷ 32.82 = 1.429× | Calc |
| ECI, 12 months ended Sept 2026 | Private-industry compensation costs +3.4% (NSA); civilian benefit costs +3.9% | BLS ECI release of 30 Oct 2026 [unverified at primary source: bls.gov unreachable] |
| Next ECEC | 16 Dec 2026 (September 2026 data) | BLS schedule; workers' compensation removed from ECEC starting December 2026 data, so later figures are not comparable [unverified at primary source: bls.gov unreachable] |

## 5. Defaults used in worked examples (all `[Est]`, replace with client actuals)

| Item | Default |
|---|---|
| Employer medical share | USD 9,600/yr per employee |
| 401(k) match | 3% of base |
| Workers' comp (clerical) | 0.8% of payroll |
| Equipment/software/seat | USD 3,000 per hire |
| SUTA | 3.0% × USD 9,000 |
| Agency recruiting fee | 20% of base (range 15-25%) |
| Productive hours | 1,780 (2,080 − 120 PTO − 80 holidays − 100 other) |
| Medical trend | +8-10%/yr |
| Vacancy factor | 3-5% |

## 6. Verification log (primary sources, 2026-12-08)

- 2026 Social Security wage base USD 184,500, 1994 base, 184,548.71 calculation and old-law base USD 137,100: read in the Federal Register notice (Doc. 2025-19763, govinfo PDF).
- FUTA 2026: California 1.5% and no other credit reduction state: read in the IRS 2026 Schedule A (Form 940) instructions and 2026 Instructions for Form 940.
- IRC §§3101, 3102, 3111, 3301, 3302, 3306: read in the US Code, release point 119-154.
- BLS ECEC and ECI figures: not verified (bls.gov unreachable); labeled in section 4.
