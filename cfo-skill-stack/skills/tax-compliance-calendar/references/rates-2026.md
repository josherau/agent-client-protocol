# Tax compliance calendar: 2026 rates, thresholds and dates

Contents: 1 Verification key; 2 Information-return thresholds; 3 Payroll parameters; 4 Federal dates (2026 remainder and 2027 season); 5 Penalties; 6 BOI status; 7 Items to verify.

All values: as of 2026-12-07. **Verify current** against the cited primary source before any client deliverable.

## 1. Verification key
- [V] confirmed by web search 2026-12-07 against secondary coverage that cites the primary source (IRS/SSA/FinCEN/Federal Register pages were not opened directly).
- [K] research-file figure, not re-verified this session.
- [Est] estimate; state the assumption.

## 2. Information-return thresholds

| Item | 2026 value | Status | Source |
|---|---|---|---|
| 1099-NEC / 1099-MISC (most boxes) | USD 2,000 for payments made after 12/31/2025; indexed for inflation from 2027 | [V] | OBBBA; CPA Practice Advisor 2025-07-30; Avalara |
| 1099-MISC royalties / substitute payments | USD 10 (unchanged) | [V] | Avalara |
| Backup withholding threshold | Conformed to USD 2,000 | [V, secondary] | RSM; CPA Practice Advisor |
| 1099-K | USD 20,000 AND more than 200 transactions; retroactive to 2022; not indexed | [V] | IRS IR-2025-107 FAQs (irs.gov newsroom) |
| Attorney gross proceeds (1099-MISC box 10) | Reportable regardless of corporate status | [K] | Reg. §1.6045-5 |
| Aggregate e-file trigger | 10 or more information returns of all types | [K] | Reg. §301.6011-2 |
| States keeping USD 600 thresholds | Not verified (research open item 7) | verify | State DOR pages; Thomson Reuters state reporting article |

## 3. Payroll parameters used by the calendar
- Social Security wage base 2026: **USD 184,500** [V] (SSA announcement Oct 24, 2025; Federal Register 2025-19763).
- Additional Medicare 0.9% over USD 200,000 wages [K].
- Deposit rules: monthly if lookback <= USD 50,000; semiweekly otherwise; next-day at >= USD 100,000 [K].

## 4. Federal dates, calendar-year entities (weekdays computed)

| Date | Weekday | Item |
|---|---|---|
| Dec 15, 2026 | Tue | Corporate 4th estimate (passed as of Dec 7 only if today is later) |
| Dec 31, 2026 | Thu | Placed-in-service cutoff; PTET payments in states requiring in-year payment |
| Jan 15, 2027 | Fri | Individual Q4 2026 estimate |
| Feb 1, 2027 | Mon | W-2/W-3, 1099-NEC, 1099-MISC (recipients), 941 Q4, 940, 945 (Jan 31 is Sunday) |
| Feb 10, 2027 | Wed | 941/940 when all deposits timely |
| Mar 1, 2027 | Mon | Delaware franchise tax/annual report, corporations [K, verify] |
| Mar 15, 2027 | Mon | 1065, 1120-S, K-1s; 7004 extension; S election for 2027 (Form 2553) |
| Mar 31, 2027 | Wed | 1099-MISC/1099-K IRS e-file |
| Apr 15, 2027 | Thu | 1120; 1040; 4868; first 2027 estimates |
| Apr 30, 2027 | Fri | 941 Q1 |
| May 17, 2027 | Mon | Texas franchise tax (May 15 is Saturday) [K] |
| Jun 15, 2027 | Tue | Estimates |
| Aug 2, 2027 | Mon | 941 Q2 (Jul 31 is Saturday) |
| Sep 15, 2027 | Wed | Estimates; extended 1065/1120-S |
| Oct 15, 2027 | Fri | Extended 1120/1040 |
| Nov 1, 2027 | Mon | 941 Q3 (Oct 31 is Sunday) |

Weekdays were computed with a script on 2026-12-07 [Calc].

## 5. Penalty parameters
- FTF 5%/month (4.5% when FTP also applies), max 25%; FTP 0.5%/month, max 25% (§6651) [K].
- FTD 2/5/10/15% (§6656) [K].
- §6698/§6699 per-owner monthly amount: USD 245 for 2024 returns [K]; 2026 amount not verified: **verify Rev. Proc. for 2026 inflation adjustments** [Est].
- §6721/§6722 information-return penalty tiers: indexed annually; **verify current table** before quantifying.
- Underpayment interest rate: set quarterly; **verify the Q1 2027 rate** before computing §6654/§6655 interest.

## 6. BOI / Corporate Transparency Act
- Interim final rule Mar 26, 2025 exempted domestic companies and US persons [V].
- Final rule Aug 2026 (RIN 1506-AB67), effective Aug 14, 2026 per most sources; issuance date Aug 11 vs Aug 14 differs by source [V]. Domestic data to be deleted. About 28,000 foreign reporting companies remain in scope per FinCEN's estimate [V, secondary].
- Customer Due Diligence rule for financial institutions is separate and unchanged [V].
- State laws (New York LLC Transparency Act and others): scope not verified. **Verify** [?].

## 7. Items to verify before use
1. Per-owner late-filing penalty for 2026 filings.
2. States keeping USD 600 1099 thresholds.
3. State PTET deadlines for TY2026 (see `ptet-salt-planning`).
4. June 30 FYE C-corp due date under §6072(a) as amended.
5. Delaware and Texas franchise tax dates for 2027.
