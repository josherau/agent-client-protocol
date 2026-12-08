---
name: treasury-investment-policy
description: >-
  Designs the corporate treasury policy and investment policy statement (IPS): safety-liquidity-yield hierarchy,
  sized operating/reserve/strategic cash tiers, eligible instruments and limits, Rule 2a-7 money market fund rules,
  T-bill ladders, and the idle-cash yield review (bond-equivalent and state-tax tax-equivalent yield, negative carry
  vs revolver, ECR breakeven). Use for "investment policy", "IPS", "how much cash should we hold", "idle cash",
  "where to park cash", "T-bill ladder", "money market fund", "treasury policy", "yield on cash". Not for bank
  counterparty/FDIC mapping (bank-counterparty-risk), the 13-week forecast (cash-flow-model-builder), payment
  controls (payment-fraud-controls), or distributions (distributions-and-payout-policy).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, cash-flow-model-builder, bank-counterparty-risk, covenant-compliance-tracker]
  feeds: [bank-counterparty-risk, payment-fraud-controls, board-pack-builder, holdco-capital-allocation, scenario-stress-test]
---

# Treasury Investment Policy and Idle-Cash Yield Review

Produces a board-approvable Treasury Policy and IPS (template in `references/ips-template.md`) plus a one-page Cash Yield Review that prices, in USD per year, the gap between where cash sits and where policy says it should sit. Audience: CEO/owner, board or audit committee, lender (permitted-investments definition), auditor (cash and cash-equivalent classification, ASC 230-10-20) [unverified at primary source: ASC codification login-only; fasb.org unreachable].

Governing principle: **safety, then liquidity, then yield, in writing.** Yield is optimized only inside the tier and counterparty limits. The credit agreement's "Permitted Investments" and "Unrestricted Cash" definitions override this policy.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to treasury policy. Lenses firing by default: cash and capital, risk and controls, people (who is paid on yield). No tax or pricing bullet: this skill sets liquidity and counterparty policy, and after-tax yield is a display line, not the decision.

- **Test paydown before yield.** If a revolver or prepayable loan is outstanding, cash above the liquidity tiers earns its best risk-free return by retiring debt, so the Cash Yield Review should show carry against the debt's cost first and treat any investment above the tiers as the second-best use. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leverage-priority-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#seven-lessons-on-managing-banks))
- **Benchmark the treasurer on the Treasury MMF, not on a number.** Anyone measured on yield above a risk-free index will reach for credit, term or a thinly traded fund; set the benchmark at the Treasury or government fund index, report the drag against the best eligible alternative, and prohibit reaching in writing. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#treasury-policy-buried-risk-and-the-flip-chart-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Count the lender as a counterparty.** If the operating bank is also the lender, or the MMF sponsor is the same institution, one failure or one setoff right hits cash, the line and the fund together; size the exposure as one correlated number, not three separate limits. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing); [FW](../../resources/secret-cfo/FRAMEWORKS.md#insurance-reality-check))
- **Term and penalty-bearing instruments are one-way doors.** A CD or ladder rung that cannot be broken without penalty converts into cash only at maturity, so the rungs should match known outflows rather than a view on rates, and anything beyond the liquidity tiers needs the 13-week trough to cover it first. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#duration-matched-funding-and-the-eight-instruments); [FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast))
- **Make the monthly scorecard drive an action.** Each line of the scorecard should end in a named move (shift X from the operating account to the Treasury fund, ladder a rung, review a bank) with an owner and a date, or be dropped. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#what--why--so-what--now-what-commentary); [FW](../../resources/secret-cfo/FRAMEWORKS.md#monthly-cash-note-and-mbr-lite))

## When to use / when not

| Use | Route instead |
|---|---|
| New or refreshed treasury policy / IPS | Which banks, FDIC/ICS exposure, sweep diligence → `bank-counterparty-risk` |
| "How much cash do we need, and what do we do with the rest?" | 13-week forecast build → `cash-flow-model-builder`, `advisory:cashflow` |
| Rate shopping, MMF vs T-bill vs CD, ladder build | Payment release and fraud controls → `payment-fraud-controls` |
| Revolver vs cash carry decision | Debt selection / ABL → `debt-financing-selector`, `abl-borrowing-base` |
| Tier 3 earmarks for M&A / capex | Capital allocation across a holdco → `holdco-capital-allocation` |
| Owner tax distributions funding | `distributions-and-payout-policy` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Trailing-12-month cash disbursements by week (payroll, AP, taxes, debt service) | QBO/NetSuite/Xero cash report, bank CSV | Yes | STOP. Tiers cannot be sized without it. |
| 13-week forecast with downside case; minimum-cash week | `cash-flow-model-builder` | Yes | STOP, or size Tier 1 on disbursements only and label "13-week trough not tested". |
| Credit agreement: permitted investments, minimum liquidity, cash dominion, DACA | Data room | Yes if any debt | STOP for the instrument list; policy cannot be finalized. |
| Account list with balances, APY/7-day yield, bank, entity | Mercury MCP (`getAccounts`, `getTreasury`, `getAutoTransferRules`), Ramp, statements | Yes | STOP and list unmapped accounts. |
| Entity type, federal and state rates, states of operation | `client-context-setup`, CPA | Yes for TEY | Skip state-tax overlay; label "federal-only, state not tested". Never assume a rate. |
| Revolver balance and rate | Loan statement | If drawn | Skip carry test; list as not checked. |
| Owner risk tolerance, board restrictions | Interview | Optional | Use template defaults, labeled [Est]. |

Intake if no CLIENT.md (≤5 questions): entity and state(s); debt and covenants; largest known outflow in the next 12 months; who can move money today; existing investment accounts.

## Procedure

**Model routing:** Steps 1, 2 and 8 (data pulls, disbursement math, rate tables, ladder arithmetic) are mechanical: Haiku or a script. Steps 3, 4, 5, 6, 7 and 9 need judgment: top model.

1. **Write the objectives hierarchy.** Safety of principal, liquidity, yield, in that order, with yield stated as subordinate. Survey support: AFP 2025 Liquidity Survey, safety named top objective by 61% of organizations, liquidity 35%, yield 5% (secondary report; sums to 101%, treat as approximate). *Check:* the IPS text contains the ranked list and a sentence that no yield pickup justifies a breach of a tier or counterparty limit.
2. **Measure the liquidity need.** Compute (a) average monthly cash disbursements, including debt service and tax payments, excluding non-cash items; (b) 13-week forecast trough, downside case; (c) covenant minimum liquidity, per the agreement's definition (does it include revolver availability, exclude restricted cash?); (d) peak-to-trough seasonal swing. *Check:* each of the four is a stated number with a source row, or marked "not available".
3. **Size the three tiers** ([Est] conventions, not regulation; adjust by client):

| Tier | Purpose | Sizing rule | Horizon | Eligible vehicles |
|---|---|---|---|---|
| 1 Operating | Payroll, AP, debt service, taxes | Greatest of: 1.0–1.5 × average monthly disbursements; 13-week downside trough × 1.20; covenant minimum liquidity | 0–30 days | Operating DDAs, insured sweep/ICS, government or Treasury MMF |
| 2 Reserve | Shock absorber: late AR, customer loss, seasonality | Tiers 1+2 = 3 months of operating disbursements (stable, diversified service co.); 4–6 months (cyclical, project-based, concentrated customers, burn-funded) | 1–12 months | Government/Treasury MMF, T-bills ≤12 mo, laddered insured CDs, reciprocal deposits |
| 3 Strategic | Earmarked: M&A, capex, tax reserve, year-end distributions | Only cash above Tiers 1+2 that is earmarked or surplus. Never funded from money needed inside 12 months | 12–36 mo | Treasuries/agencies ≤3 yr, insured CDs, optional IG corporates via SMA with board approval |

   Bump Tier 2 up one band if any customer >30% of revenue, or a lender covenant is within 15% cushion (see `covenant-compliance-tracker`). If the 13-week trough is below Tier 1, stop: no Tier 2/3 investing until the shortfall is funded. *Check:* Tier 1 = max(a,b,c) shown with all three candidates; Tiers 1+2 reconcile to the months-of-opex target.
4. **Set eligible instruments and limits** (template values, [Est]; edit in the IPS):
   - Permitted: US Treasury bills/notes; Treasury and government MMFs registered under Rule 2a-7; agency discount notes; FDIC-insured CDs within coverage; reciprocal deposit networks; Tier 3 only: commercial paper A-1/P-1 (prefer A-1+/P-1), corporates A-/A3 or better, ≤3 years.
   - Prohibited: equities, crypto and stablecoins as treasury assets, structured notes, auction-rate securities, leveraged/inverse ETFs, derivatives other than approved hedges (`fx-risk-policy`, `interest-rate-hedging`), anything below the policy minimum rating, private credit or real estate funds.
   - Limits: Treasuries/government MMF up to 100%; single bank above FDIC coverage per `bank-counterparty-risk`; ≤5% of portfolio per corporate issuer; ≤10% per CD issuer within coverage; ≤50% of Tier 3 in any non-government sector; portfolio WAM ≤90 days; Tier 2 single position ≤12 months; Tier 3 maximum single maturity 36 months; MMF with ≥USD 1B fund assets.
   - Downgrade rule: exit within 10 business days of a downgrade below minimum unless the CFO documents a hold.
   *Check:* every limit is a number with a unit and a measurement basis (par, market, % of which total).
5. **Embed Rule 2a-7 facts** (SEC Release IC-34959 [release number unverified at primary source: Federal Register body page blocked], 88 FR 51404, Aug. 3, 2023, rule effective Oct. 2, 2023; 17 CFR 270.2a-7, eCFR current to 2026-12-01 and last amended 88 FR 51521):
   - Daily liquid assets minimum 25% (not applicable to tax exempt funds), weekly liquid assets minimum 50% (17 CFR 270.2a-7(d)(4)(ii)-(iii); raised from 10% and 30%, prior levels unverified at primary source). WAM ≤60 days, WAL ≤120 days (270.2a-7(d)(1)(ii)-(iii)).
   - Institutional prime and institutional tax-exempt funds: floating NAV (270.2a-7(c)(1)(ii)), and a **mandatory liquidity fee** when daily net redemptions exceed 5% of net assets or a smaller board-set amount (270.2a-7(c)(2)(ii); no fee if the estimate is under 0.01%, default 1% if costs cannot be estimated, (c)(2)(iii)(C)-(D)), compliance from Oct 2, 2024 [compliance date unverified at primary source: Federal Register body page blocked]. Redemption gates were removed (no gate provision remains in the eCFR text), and the link between weekly liquid assets and fees was removed. Discretionary fee up to 2% remains available to the board (270.2a-7(c)(2)(i)); it does not apply to government funds.
   - Government and retail funds keep the stable USD 1.00 NAV (270.2a-7(c)(1)(i)); government funds hold ≥99.5% in cash, government securities and fully collateralized repo (270.2a-7(a)(14)) and are not subject to mandatory fees (270.2a-7(c)(2)(ii) applies only to funds that are not government or retail).
   - Policy default: government or Treasury MMFs only for Tier 1 and 2. Institutional prime funds need board approval and a stated rationale (fee and NAV-float risk).
   - Status check 2026-12-08: the eCFR text of 17 CFR 270.2a-7 current to 2026-12-01 still contains the 2023 framework (mandatory fees, 25%/50% liquidity minimums, no gates). Re-verify before citing.
   *Check:* IPS language names the fund types allowed and cites the release.
6. **Build the maturity ladder** (Tier 2/3). Rungs match known outflows (quarterly estimates, annual insurance premium, debt amortization, bonuses). Rule: no rung matures later than the earliest date the funds could be needed in the downside 13-week case. Example in Worked example. Rungs with original maturity > 3 months are short-term investments, not cash equivalents (ASC 230-10-20) [unverified at primary source: ASC codification login-only; fasb.org unreachable]; check the covenant's "Unrestricted Cash" definition before counting them. *Check:* sum of rungs = tier balance; every rung has a use-of-funds label.
7. **Authority matrix.** CFO/controller invests within policy; two-person rule (initiator, approver) for any transfer to an investment account; transfers >USD 250K or >10% of the Tier 1 target need CEO co-approval; exceptions, new instrument classes and new counterparties go to CEO and board/owner; annual re-approval by board. *Check:* signature block names roles, not just individuals.
8. **Yield review** (formulas below). For each account compute: net yield, after-state-tax yield, annual USD drag vs best eligible alternative, and carry vs revolver. Rank vehicles by safety, then net after-tax yield, then operational friction (settlement T+0 vs T+1, cutoffs, wire capability). *Check:* every yield is labeled APY, 7-day SEC yield, discount rate or BEY, and net of fees; promotional bonus APY is excluded.
9. **Lender overlay.** Align permitted investments to the credit agreement (often only Treasuries, lender CDs, AAA-rated MMFs). Confirm cash dominion accounts, DACAs, and whether covenant "Unrestricted Cash" excludes the account types in Tier 3. Where the agreement is narrower than the IPS, the agreement controls and the IPS says so.
10. **Reporting and review.** Monthly one-page scorecard (balances by tier and counterparty, % FDIC-covered, yield vs 3-month T-bill and Treasury MMF index, WAM, maturities in next 90 days, exceptions, limit utilization); quarterly to board; annual policy re-approval. *Check:* scorecard has an exceptions line even when "none".

Never initiate, approve or execute a transfer or purchase. All recommendations are `proposed`.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Total liquidity <USD 250K | Single insured bank with sweep. Yield optimization costs more time than it earns. |
| USD 250K–2M | Operating bank + one government/Treasury MMF (same-day liquidity) + optional 3–6 month bills. |
| >USD 2M | Ladder + two banks + MMF; run the state-tax math. |
| Yield pickup >50 bp over same-maturity T-bill for Tier 1/2 | Requires a named reason (credit, term, liquidity). Otherwise treat as a red flag. |
| 13-week trough < Tier 1 target | No Tier 2/3 investing; fund shortfall first. |
| Revolver drawn and carry < −150 bp and redraw within 1 business day | Sweep excess to paydown; keep Tier 1 plus 1 month. Check unused fee (25–50 bp) and prepayment terms. |
| S-corp/LLC owner tax distributions due within 60 days | Earmark in Tier 3. |
| State income tax rate >5% and Treasury-eligible balance >USD 1M | Run TEY; below that, rank on safety and convenience. |
| 0%-income-tax state | TEY adjustment = 0; choose highest net yield. |

Allocation context (AFP Liquidity Survey, fielded March 2026, 309 US treasury professionals; reported via AFP press release and secondary coverage, full report member-only): bank deposits about 42% of short-term balances, lowest since 2011 (one trade article reports 45%; unresolved); government/Treasury MMFs 19.5% (−0.9 pp vs 2025); bank deposits + MMFs + Treasuries about 83% combined (80% in 2025). Use only as a peer reference, never as a limit.

### Secret CFO playbook additions
- **Reported cash to usable cash bridge.** Treat functional cash as zero until proven otherwise. Bridge reported cash through restricted and escrow balances, trapped foreign cash, cash collateral for guarantees and letters of credit, operating floats and minimum balances, and uninsured balances. Source case: about USD 100m reported, about USD 20m restricted and most of the rest trapped. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash)
- **Minimum-liquidity test beside the tier sizing.** Check the operating and reserve tiers against the 18 & 95 test (survive a reasonable downside for 18 months at about 95% confidence) and its drivers: usable credit, revenue quality, working-capital intensity, seasonality, intra-month volatility, operating leverage. Set amber and red levels with pre-agreed actions. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#liquidity-sizing-the-18--95-rule-and-armageddon-buffer)
- **Smaller plate for operating companies.** In a group, let each operating company hold only about 4-8 weeks of expenses and sweep the rest to the centre, so units have a forcing function to self-fund. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#eat-from-a-smaller-plate-operating-company-cash-cap)

## Formulas

- **T-bill price** P = 100 − d × t/360 (d discount rate, t days to maturity).
- **Bond-equivalent yield (BEY)** = (100 − P)/P × 365/t (for t ≤ 182 days).
- **Net MMF yield** = 7-day SEC yield (already net of fees). Compare net to net.
- **Effective state rate** t_s,eff = t_s × (1 − t_f) for entities that deduct state tax federally. For pass-through owners facing the SALT cap, use t_s with no offset (OBBBA cap USD 40,400 for 2026 (USD 40,000 for 2025), indexed +1%/yr through 2029, phase-down above MAGI USD 505,000 for 2026; verify current).
- **After-state-tax yield, fund with state-exempt fraction p**: y_net = y × [1 − t_s,eff × (1 − p)].
- **Tax-equivalent yield** of a fully state-exempt Treasury vs a fully state-taxable alternative: TEY = y_T ÷ (1 − t_s,eff). Authority: 31 U.S.C. §3124 (state tax exemption for interest on US obligations; franchise taxes excepted). Funds pass the exemption through only above a state-specific threshold (commonly 50% of assets at quarter-ends in some states; confirm per state) [unverified at primary source: state pass-through thresholds are state-specific; state revenue guidance not retrieved]; repo and many agency securities do not qualify. Use the fund's annual state-exempt percentage table.
- **Negative carry** = yield on cash − borrowing rate. Annual cost = balance × carry.
- **ECR breakeven balance** = monthly analysis fees ÷ ((MMF yield − ECR) ÷ 12).
- **Idle-cash drag** = (balance above Tier 1 target) × (best eligible yield − actual yield).

**Worked example** [Calc]. Client: C-corp, state rate 7.0%, federal 21%, USD 6.0M of invested cash above Tier 1 (Tier 2 = 5.40 − 2.70 = USD 2.70M; the other USD 3.30M is Tier 3 only if earmarked, else surplus), monthly disbursements USD 1.8M, 13-week downside trough USD 1.9M, covenant minimum liquidity USD 1.0M.

| Item | Calc | Result |
|---|---|---|
| Tier 1 | max(1.5 × 1.8 = 2.70; 1.20 × 1.9 = 2.28; 1.0) | **USD 2.70M** |
| 13-week bill, 4.00% discount | P = 100 − 4.00 × 91/360 | 98.9889; BEY = 1.0111/98.9889 × 365/91 = **4.097%** |
| Effective state rate | 0.07 × (1 − 0.21) | 5.53% |
| TEY of a 4.00% Treasury MMF | 4.00 ÷ (1 − 0.0553) | **4.234%**; state-tax benefit 23.4 bp = USD 2,341 per USD 1M per year |
| Fund with 60% exempt fraction | 4.00 × (1 − 0.0553 × 0.4) | 3.911% after state tax |
| Negative carry on USD 1M | 3.6% − 7.3% | **−3.7% = −USD 37,000/yr** (sweep to revolver paydown) |
| ECR breakeven (assumes USD 1,200/month analysis fees, 1.0% ECR [Est]) | 1,200 ÷ ((4.0% − 1.0%) ÷ 12) | **USD 480,000** balance |

Reserve ladder for USD 6.0M, one-sixth (USD 1.0M) each in 1, 2, 3, 6, 9 and 12-month bills, rolling each maturity into the 12-month point unless the outflow it was matched to arrives. Annual premium due month 9 and Q2 estimates due month 3 are named uses.

## Deliverable

1. **Verdict line:** `Tier 1 target USD 2.70M, Tiers 1+2 USD 5.40M (3.0 months; Tier 2 USD 2.70M), Tier 3 USD [x]M earmarked. Current idle-cash drag USD [x]K/yr at 3.6% vs 4.10% best eligible. Policy exceptions: [n].`
2. `Treasury-Policy-IPS.docx` (proposed; sections per `references/ips-template.md`) with approval signature block unsigned.
3. `Cash-Yield-Review.xlsx` (formulas live): account | tier | balance | yield and type | net after-tax yield | recommended vehicle | annual USD impact | approval needed.
4. Ladder schedule (rung, maturity, amount, expected BEY, use of funds).
5. Assumptions box: tax rates, yield dates and sources, fund state-exempt percentages.
6. Not checked list.

House style: currency, units, period; [Data]/[Calc]/[Est]; conclusion first. Rates are pulled live (Treasury.gov daily bill rates, FRED, fund 7-day yields) and stamped with the pull date; none are carried from this file.

## Red flags

- Cash above USD 250K at one bank with no sweep (see `bank-counterparty-risk`).
- Sweep or fund yielding >50 bp above same-maturity T-bills with no explanation.
- "High-yield savings" via a fintech whose program banks are not disclosed.
- Institutional prime MMF in the operating tier.
- No tier definitions, so nobody can say what "excess" is.
- IPS never approved by the board; policy older than 12 months.
- Covenant minimum liquidity parked in a non-qualifying account (e.g., T-bill ETF not on the permitted list).
- Claiming a state-tax exemption on repo-heavy funds.
- Tier 3 funded with cash that the 13-week downside shows is needed inside 12 months.

## Common mistakes

- Ranking on headline APY including promotional bonuses, or comparing a gross yield with a net MMF yield.
- Treating T-bill ETFs as Rule 2a-7 funds. They are not; price moves are small but nonzero and the IPS must permit them explicitly.
- Applying a state-tax overlay to a 0%-tax state, or forgetting the federal deduction (t_s,eff).
- Paying down nothing while holding cash at 3.6% against a 7%+ revolver.
- Ignoring settlement timing: some sweeps are T+1, so payroll funding must be pre-positioned the prior day.
- Building a ladder rung that matures after the downside-case need date.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Monthly | Scorecard; yield review if balances >USD 2M | Controller prepares; CFO reviews |
| Quarterly | Tier re-sizing against fresh 13-week; limit utilization; board report | CFO |
| Annual | Policy re-approval; MMF state-exempt table refresh (after fund tax info) | Board / audit committee |
| Event | New debt, acquisition, covenant change, rate move >100 bp | CFO; IPS amendment to board |

## Sources

- SEC Release IC-34959, "Money Market Fund Reforms", 88 FR 51404 (Aug. 3, 2023); 17 CFR 270.2a-7 (eCFR 2026-12-01).
- 31 U.S.C. §3124; state revenue department guidance on US-obligation interest.
- TreasuryDirect bill yield definitions; Treasury.gov daily bill rates; FRED.
- AFP Liquidity Surveys 2025 and 2026 (financialprofessionals.org), press-release level only.
- GFOA investment policy best practice (three-tier structure analog).
- FASB ASC 230-10-20 (cash equivalents: original maturity ≤3 months). [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
- Research corpus: `research/04-treasury-capital-risk.md` §2.1–2.2, §4. Web verification log: `references/verification-log.md`.
