# Instrument matrix by entity type

## Contents
1. Matrix
2. S-corp constraints
3. Leaver terms
4. Verification status

## 1. Matrix

| Instrument | Entity | Tax to holder at grant | Tax to holder later | Company deduction | 409A | QSBS | ASC 718 class |
|---|---|---|---|---|---|---|---|
| Profits interest | LLC (partnership) | None if Rev. Proc. 93-27 / 2001-43 met; protective 83(b) | Capital gain/loss and K-1 allocations; SE tax may apply | None at grant (condition of 2001-43) | Generally outside if a bona fide partner interest `[counsel confirm]` | No (until C-corp conversion) | Typically equity, within scope after ASU 2024-01 analysis [unverified at primary source: fasb.org returned HTTP 403] |
| ISO | C-corp | None | AMT on exercise spread; capital gain if qualifying disposition | None if qualifying disposition | Exempt if strike ≥ FMV | Stock issued on exercise | Equity |
| NSO | C-corp | None | Ordinary income at exercise | At exercise | Exempt if strike ≥ FMV | Stock issued on exercise | Equity |
| Restricted stock + 83(b) | C-corp | Income = FMV less price (often zero) | Capital gain | At 83(b) inclusion | n/a | Clock starts at transfer | Equity |
| Phantom equity | Any | None | Ordinary W-2 at payment | At payment | Applies: short-term deferral or compliant plan | No | Liability, remeasured |
| SAR | Any | None | Ordinary W-2 at exercise/payment | At payment | Exempt if strike ≥ FMV on service-recipient stock | No | Liability if cash-settled |

## 2. S-corp constraints
- Second class of stock turns on governing provisions (Reg. §1.1361-1(l)(1)-(2)). Deferred-comp phantom or SAR plans are not outstanding stock if: no voting rights, unfunded and unsecured promise to pay, issued to an employee or independent contractor in connection with services (and not excessive), under a plan where the holder is not taxed currently (Reg. §1.1361-1(b)(4)(i)-(iv)).
- Call options are a second class only if substantially certain to be exercised and strike is substantially below FMV; strike at least 90% of FMV is a safe harbor (Reg. §1.1361-1(l)(4)(iii)(C)).
- Restricted stock is not outstanding stock until the 83(b) election or vesting (Reg. §1.1361-1(b)(3)).
- Profits interests are unavailable to a corporation.

## 3. Leaver terms
- Good leaver (death, disability, without-cause): keep vested; repurchase at FMV.
- Bad leaver (cause, breach of restrictive covenant, voluntary resignation before a date): forfeit unvested; repurchase vested at lower of cost and FMV, or a stated discount.
- Repurchase funding: check the credit agreement restricted-payments basket first (`distributions-and-payout-policy`).

## 4. Verification status
- QSBS tiers and caps: verified in 26 U.S.C. §1202 (release point 119-154). §1045: more than 6 months, 60-day replacement.
- ASU 2024-01 non-PBE date (annual periods beginning after 15 Dec 2025): [unverified at primary source: fasb.org returned 403]; confirm in the ASU.
- Reg. §1.1361-1 paragraph cites: verified against eCFR (2026-12-01 version).
