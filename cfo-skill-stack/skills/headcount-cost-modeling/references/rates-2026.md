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
| Social Security (OASDI) wage base | USD 184,500 | SSA Automatic Determinations; Federal Register notice (3 Nov 2025) | 2026-12-07 |
| OASDI employer rate | 6.2% (employee 6.2%) | SSA | 2026-12-07 |
| Maximum employer OASDI tax per employee | USD 11,439 (6.2% × 184,500) | SSA | 2026-12-07 |
| SSA statutory calc | 1994 base USD 60,600 indexed → 184,548.71, rounded down to 184,500 | SSA | 2026-12-07 |
| Medicare (HI) employer rate | 1.45% uncapped | IRC §3111(b) | statutory |
| Additional Medicare Tax 0.9% | Employee only, above USD 200,000 wages; no employer match | IRC §3101(b)(2) | statutory; verify current |
| FUTA gross rate / credit / net | 6.0% / up to 5.4% / 0.6% on first USD 7,000 = USD 42 per employee | IRC §3301-3302 | statutory; verify current |
| "Old-law" OASDI base | USD 137,100 (SSA special minimum/Railroad Retirement only; not for payroll tax) | SSA | 2026-12-07 |

## 2. FUTA credit reduction, 2026

| Jurisdiction | Credit reduction | Effective FUTA rate | Per-employee impact | Status |
|---|---|---|---|---|
| California | 1.5% | 2.1% (0.6% + 1.5%) | USD 105 more (1.5% × USD 7,000); total USD 147 | Final per payroll industry reports of 13 Nov 2026; the DOL waived a benefit-cost-rate add-on for 2026 |
| U.S. Virgin Islands | 0.0% | 0.6% | none | Paid off its loans by the 10 Nov 2026 deadline |
| All other states | 0.0% | 0.6% | USD 42 | Per the reports above |

Caveats: one payroll provider table showed California's net FUTA at 2.1%, consistent with the calculation above. The official list is Schedule A (Form 940) for 2026, published for filing in January 2027: **verify current** before filing. The credit reduction is paid with the Form 940 filed for 2026 (due 31 Jan 2027 or 10 Feb if all deposits were timely). Route filing to `payroll-tax-compliance`.

## 3. State items

- SUTA: rate and wage base are set per employer per state each year. Take them from the state DOL rate notice. Do not use a national average. New-employer rates vary by state and industry.
- State programs that can be employer-paid: paid family leave, disability insurance (state-specific; some employee-funded only), training taxes, local payroll taxes: verify by state.
- Workers' comp: rate per USD 100 of payroll by class code and state, set by NCCI or the state bureau; carrier experience mod applies. Use policy declarations. Clerical default 0.3-1.0% `[Est]`; trades materially higher.

## 4. BLS compensation structure

| Series | Value | Source |
|---|---|---|
| ECEC, private industry, June 2026 | Total compensation USD 46.89/hour worked; wages and salaries USD 32.82 (70.0% of employer cost) | BLS ECEC release of 9 Sept 2026 |
| Implied total ÷ wages | 46.89 ÷ 32.82 = 1.429× | Calc |
| ECI, 12 months ended Sept 2026 | Private-industry compensation costs +3.4% (NSA); civilian benefit costs +3.9% | BLS ECI release of 30 Oct 2026 |
| Next ECEC | 16 Dec 2026 (September 2026 data) | BLS schedule; workers' compensation removed from ECEC starting December 2026 data, so later figures are not comparable |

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

## 6. Verification log (web, 2026-12-07)

- 2026 Social Security wage base USD 184,500: confirmed on ssa.gov and the Federal Register notice.
- FUTA 2026: California 1.5% reduction, USVI 0%: confirmed via payroll.org and Paylocity; official Schedule A pending.
- BLS ECEC June 2026 wage share 70.0%: confirmed via BLS Economics Daily and the release listing.
