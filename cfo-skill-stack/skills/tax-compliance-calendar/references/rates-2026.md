# Tax compliance calendar: 2026 rates, thresholds and dates

Contents: 1 Verification key; 2 Information-return thresholds; 3 Payroll parameters; 4 Federal dates (2026 remainder and 2027 season); 5 Penalties; 6 BOI status; 7 Items to verify.

All values: as of 2026-12-07. **Verify current** against the cited primary source before any client deliverable.

## 1. Verification key
- [V] verified at primary source 2026-12-08 (statute, regulation, Rev. Proc., Federal Register or form instructions cited in the Source column).
- [K] research-file figure, not re-verified this session.
- [Est] estimate; state the assumption.

## 2. Information-return thresholds

| Item | 2026 value | Status | Source |
|---|---|---|---|
| 1099-NEC / 1099-MISC (most boxes) | USD 2,000 for payments made after 12/31/2025; indexed for inflation from 2027 | [V] | §6041(a), (h); OBBBA §70433 |
| 1099-MISC royalties / substitute payments | USD 10 (unchanged) | [V] | §6050N(a) |
| Backup withholding threshold | Backup withholding applies to reportable payments; §3406(a)(1) rate 24% | [V] | §3406(a)(1); §6041(h) |
| 1099-K | USD 20,000 AND more than 200 transactions; retroactive to 2022; not indexed | [V] | §6050W(e); OBBBA §70432 |
| Attorney gross proceeds (1099-MISC box 10) | Reportable regardless of corporate status | [V] | Reg. §1.6045-5(d)(1); §6045(f) |
| Aggregate e-file trigger | 10 or more information returns of all types | [V] | §6011(e)(5)(A)(iii); Reg. §301.6011-2(c) |
| States keeping USD 600 thresholds | [unverified at primary source: state statutes not retrieved] | verify | State DOR pages; Thomson Reuters state reporting article |

## 3. Payroll parameters used by the calendar
- Social Security wage base 2026: **USD 184,500** [V] (SSA notice, 90 FR 49047, Nov 3, 2025; FR Doc 2025-19763).
- Additional Medicare 0.9%: employer withholds on wages over USD 200,000 (§3102(f)(1); §3101(b)(2)) [V].
- Deposit rules: monthly if lookback <= USD 50,000; semiweekly otherwise; next-day at >= USD 100,000 [V] (§6302; Reg. §31.6302-1(b)(2), (c)(3)).

## 4. Federal dates, calendar-year entities (weekdays computed)

| Date | Weekday | Item |
|---|---|---|
| Dec 15, 2026 | Tue | Corporate 4th estimate (§6655(c)(2); not yet passed: due in 8 days from Dec 7) |
| Dec 31, 2026 | Thu | Placed-in-service cutoff; PTET payments in states requiring in-year payment |
| Jan 15, 2027 | Fri | Individual Q4 2026 estimate |
| Feb 1, 2027 | Mon | W-2/W-3, 1099-NEC, 1099-MISC (recipients), 941 Q4, 940, 945 (Jan 31 is Sunday) |
| Feb 10, 2027 | Wed | 941/940 when all deposits timely |
| Mar 1, 2027 | Mon | Delaware franchise tax/annual report, corporations [V: 8 Del. C. §502(a), §504(a)] |
| Mar 15, 2027 | Mon | 1065, 1120-S, K-1s; 7004 extension; S election for 2027 (Form 2553) |
| Mar 31, 2027 | Wed | 1099-MISC/1099-K IRS e-file |
| Apr 15, 2027 | Thu | 1120; 1040; 4868; first 2027 estimates |
| Apr 30, 2027 | Fri | 941 Q1 |
| May 17, 2027 | Mon | Texas franchise tax (May 15 is Saturday) [K; unverified at primary source] |
| Jun 15, 2027 | Tue | Estimates |
| Aug 2, 2027 | Mon | 941 Q2 (Jul 31 is Saturday) |
| Sep 15, 2027 | Wed | Estimates; extended 1065/1120-S |
| Oct 15, 2027 | Fri | Extended 1120/1040 |
| Nov 1, 2027 | Mon | 941 Q3 (Oct 31 is Sunday) |

Weekdays were computed with a script on 2026-12-07 [Calc].

## 5. Penalty parameters
- FTF 5%/month (4.5% when FTP also applies), max 25%; FTP 0.5%/month, max 25% (§6651(a), (c)(1)) [V]. Minimum FTF for returns required to be filed in 2027 (more than 60 days late): lesser of USD 535 or 100% of the tax (Rev. Proc. 2025-32 §4.52) [V].
- FTD 2/5/10/15% (§6656(b)(1)); 15% applies if not deposited by the earlier of 10 days after the first §6303 notice or a §6861/§6862/§6331(a) demand [V].
- §6698/§6699 per-owner monthly amount: USD 260 for returns required to be filed in 2027; USD 255 for 2026 (Rev. Proc. 2025-32 §§4.55, 4.56; Rev. Proc. 2024-40) [V].
- §6721/§6722 for returns required to be filed in 2027: USD 340 general, USD 60 corrected within 30 days, USD 130 corrected by Aug 1; intentional disregard the greater of USD 690 or 10% (Rev. Proc. 2025-32 §§4.57-4.58) [V].
- Underpayment interest rate: set quarterly; **verify the Q1 2027 rate** before computing §6654/§6655 interest.

## 6. BOI / Corporate Transparency Act
- Interim final rule Mar 26, 2025 (90 FR 13688) exempted domestic companies and US persons [V].
- Final rule RIN 1506-AB67, FR Doc 2026-16576, 91 FR 52508, published and effective Aug 14, 2026 [V]. About 28,000 total non-exempt reporting companies, of which about 13,000 had reported as of Dec 31, 2025 (FinCEN estimate in the rule) [V].
- The Customer Due Diligence rule for financial institutions is separate; a CDD NPRM (FR Doc 2026-23614, 91 FR 74514, Nov 19, 2026) is only proposed [V].
- State laws (New York LLC Transparency Act and others): scope not verified. **Verify** [?].

## 7. Items to verify before use
1. States keeping USD 600 1099 thresholds (not verified at primary source).
2. State PTET deadlines for TY2026 (see `ptet-salt-planning`).
3. Texas franchise tax date for 2027 (not verified at primary source).
4. June 30 FYE C-corp due date: Oct 15 for years beginning after 2025 (Pub. L. 114-41 §2006(a)(3)(B)) [V].
