---
name: interest-rate-hedging
description: >-
  Decides whether and how to fix or cap floating-rate debt: quantifies rate sensitivity and covenant impact, sets the
  hedge ratio and amortizing notional, compares swap, cap, collar and fixed-rate loan on cost and flexibility,
  estimates breakage, and documents ASC 815 treatment including the private-company simplified hedge accounting
  approach. Use when a user says "swap", "interest rate cap", "hedge our term loan", "floating rate exposure",
  "SOFR swap", "fix the rate", "swap breakage", "hedge accounting", "simplified method", or "rate shock". Not for FX
  (fx-risk-policy), choosing the loan (debt-financing-selector), covenant tests (covenant-compliance-tracker), or tax
  provision (income-tax-provision).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, debt-financing-selector, covenant-compliance-tracker, cash-flow-model-builder, technical-accounting-memo]
  feeds: [lender-reporting-package, covenant-compliance-tracker, scenario-stress-test, board-pack-builder, treasury-investment-policy]
---

# Interest Rate Hedging

Produces a hedge decision memo: exposure, shock impact on cash and covenants, recommended instrument and notional schedule, indicative cost and breakage, the ASC 815 accounting path, and the documentation to stage. Audience: CEO/owner, board (hedging requires authorization), lender (swaps are usually with the lender), auditor.

Principle: **a hedge is risk reduction, not a rate forecast.** Justify it by covenant and liquidity impact under a rate shock, not by a view on direction. Any notional above the debt actually outstanding is speculation and a P&L problem.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to rate hedging. Lenses firing by default: cash and capital, risk. No tax or pricing bullet: this skill reduces rate risk on existing debt, not commercial terms.

- **Hedge the covenant and the cash floor, not a rate view.** The question is whether a rate shock breaks a covenant or the liquidity floor in the weakest quarter; if the unhedged downside holds, document that and skip the hedge. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hedging-method-exposure-first-instrument-second))
- **Breakage is the one-way door.** A swap that cannot be unwound without a cash payment ties the company to the debt it hedges; test breakage against usable cash and against a sale or refinancing in the next two to three years before fixing a term. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#refinancing-analysis-springing-maturity-oid-cash-floor); [FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash))
- **Match instrument duration to the debt's real life.** A swap sized to the contractual maturity when prepayment is likely creates an over-hedge the day the loan is repaid; use a cap or amortizing notional and re-size after each prepayment. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#debt-stacking-lender-types-and-loan-to-own-risk))
- **Stress rates with the rest of the downside.** Rates rising usually accompany weaker EBITDA and tighter credit; run the shock together with a revenue miss and a working-capital build, not in isolation. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing))
- **Counterparty terms can add cross-default.** A swap with the lender may cross-default or cross-collateralize into the revolver; negotiate the carve-out before signing and tell the lender and board the hedge cost and breakage up front. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#acquisition-financing-after-a-covenant-breach-six-steps))
- **A named person checks notional against balance.** After each prepayment someone confirms the hedge is not above the debt outstanding; over-hedge is speculation that lands in the P&L. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#treasury-policy-buried-risk-and-the-flip-chart-test))

## When to use / when not

| Use | Route instead |
|---|---|
| Floating term loan or revolver draws with SOFR or Prime exposure | FX exposure, forwards → `fx-risk-policy` |
| Lender requires or offers a swap at closing | Selecting the loan itself → `debt-financing-selector` |
| Covenant squeezed by a rate shock | Covenant mechanics → `covenant-compliance-tracker` |
| Swap vs cap vs collar vs fixed-rate loan | Investing cash at higher rates → `treasury-investment-policy` |
| ASC 815 designation and documentation | Complex accounting memo → `technical-accounting-memo` |
| Reporting the swap to lenders | → `lender-reporting-package` |
| Hedging a commodity or crypto exposure | Out of scope; escalate |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Debt schedule: each floating facility, index (Term SOFR, daily SOFR, Prime), margin, floor, reset and pay dates, amortization, maturity, prepayability | Loan agreements | Yes | STOP. |
| Covenant map (FCCR/DSCR/leverage definitions; whether swap breakage and hedge payments are in Interest Expense or excluded) | `covenant-compliance-tracker` | Yes | STOP: breakage treatment can swing leverage. |
| Base and downside forecast (EBITDA, capex, taxes, distributions) | `cash-flow-model-builder`, `fpa-analyst` | Yes | STOP for the shock test; screen only, labeled `[Est]`. |
| Live quotes: swap fixed rate, forward curve, cap premium, with date and counterparty | Lender, dealer | Yes for pricing | Show structure only; no cost figures. Use `[Est]` illustrations marked as such. |
| Probability of prepayment, refinance or sale in 2-3 years | Owner, `holdco-capital-allocation` | Yes | Ask; default to cap if >50% or unknown. |
| Board policy on hedging authority | Entity governance records | Yes | Draft a policy resolution (staged) before execution. |
| Entity status for accounting (public business entity or not; financial institution) | `client-context-setup` | Yes | STOP: eligibility for the simplified approach depends on it. |

## Procedure

**Model routing:** steps 1, 3 and 7 (sensitivity tables, notional schedules, monitoring pulls) are mechanical: script or Haiku subagent. Steps 2, 4, 5, 6 and 8 (instrument choice, accounting eligibility, documentation, counterparty terms) need judgment and stay with the top model.

1. **Quantify exposure.** Floating principal by facility × 100 bps = annual interest per 100 bps (USD 8.0M → USD 80,000). Include revolver average draw, floors (a 0% floor makes the first rate decline irrelevant), and index basis (Term SOFR vs daily SOFR vs Prime). *Check:* a table of exposure by facility, with the floored and unfloored sensitivity and the next reset date.
2. **Test the shock on the covenants, not only on EBITDA.** Run +100 and +200 bps. Hedge is warranted if either: (a) the +200 bps shock moves any covenant EBITDA cushion from Green into Watch (<15%) or from Watch into Alert (<8%) per `covenant-compliance-tracker`; or (b) the shock consumes >10% of EBITDA. *Check:* the cushion before and after each shock for every test, with the binding test named.
3. **Set the hedge ratio and notional schedule.** Target 50-75% of floating term debt for 3-5 years (the policy range; use the lower end if prepayment is plausible). The notional schedule amortizes with the loan: hedge ratio × scheduled balance each period. Never exceed the expected outstanding balance (over-hedge). Revolver: hedge only the permanent core. *Check:* notional ≤ expected balance every period in base and in the prepay-early downside; the schedule is reproduced in the hedge confirmation.
4. **Choose the instrument.**
   - Pay-fixed swap (receive SOFR): converts floating to fixed; no premium; termination value is mark-to-market and can be a large payable if rates fall; quoted rate = mid swap + credit charge (typically 25-75 bps embedded `[Est]`); lender swaps usually share loan collateral and use credit line, no margin posting.
   - Cap: upfront premium (illustratively 1-3% of notional for 2-3 years at 100-200 bps out of the money `[Est]`; get live quotes); no termination liability; keeps downside benefit.
   - Collar: buy cap, sell floor; low or zero premium but gives up lower rates and the sold floor can be a liability.
   - Fixed-rate loan: simplest, no ISDA, no accounting; compare embedded spread; prepayment penalty applies.
   Decision: swap if amortization is certain, hold period ≥ tenor, and the lender relationship benefits; cap if probability of prepay/sale in 2-3 years >50% or if upside is valued. *Check:* a comparison table with all-in fixed or max rate, upfront cost, breakage sensitivity at −100 bps, and covenant effect under +200/−100 bps.
5. **Estimate breakage and liquidity.** Swap breakage ≈ PV of (swap rate − current market rate for the remaining tenor) × remaining notional. Show at −100, −200 bps and at year 2 and year 3. Confirm treatment in the loan agreement (excluded from Funded Debt? from Fixed Charges?). *Check:* a breakage table; the worst case compared to available liquidity.
6. **Accounting path (ASC 815).** Decide the route before executing, because documentation deadlines run from inception:
   - **Simplified hedge accounting approach** (ASU 2014-03; ASC 815-20-25-133 through 25-138.E): available to non-public-business entities that are not financial institutions, for a receive-variable, pay-fixed swap hedging variable-rate borrowing, where terms match (index, notional, reset and pay dates, maturity), the swap's fair value at inception is approximately zero, and debt and swap are settled in the same period. Swap measured at settlement value (nonperformance risk may be ignored), effective portion in OCI, no ineffectiveness assessment. Documentation due by the date the first annual financial statements are available to be issued after inception. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   - **General cash flow hedge model** (if criteria fail): ASU 2017-12 gives non-PBEs until the date the first interim (or annual, if none) financial statements are available to be issued to complete hedge documentation (timing relief only, not content). Commentary (Deloitte DART) says the initial quantitative prospective assessment is excluded from that relief, so complete it at inception; later assessments may be qualitative if supportable. Verify ASC 815-20-25-3 and 25-79. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   - **No designation:** change in fair value through earnings each period; volatile; covenant-visible.
   - Shortcut method remains in ASC 815-20-25-102 to 25-117 with strict conditions; do not assume it applies to a Term SOFR loan with a daily SOFR swap. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   *Check:* the eligibility memo lists each criterion with pass/fail and the document reference; the documentation due date is on the calendar. Verify the paragraph text on fasb.org before the memo is final.
7. **Document and stage execution.** ISDA Master with Schedule (or loan-embedded hedge terms), confirmation matching the notional schedule, board resolution authorizing hedging within policy, designation memo, tax identification. **Never execute.** Tax: identify the hedge on the day entered into to get ordinary treatment (IRC §1221(a)(7); Treas. Reg. §1.1221-2(f)(1) same-day identification of the hedging transaction, (f)(2) substantially contemporaneous identification of the hedged item; timing under §1.446-4). *Check:* checklist complete with signers; "proposed" label.
8. **Monitor.** Monthly mark-to-market from the counterparty; notional vs balance after each prepayment; covenant impact; counterparty credit; hedge effectiveness memo quarterly if not simplified. Re-run the shock test whenever the loan is amended. *Check:* the monthly log shows MTM, notional/balance ratio ≤100%, and next reset.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| +200 bps shock moves any cushion Green→Watch or Watch→Alert | Hedge 50-75% of floating term debt |
| Shock consumes >10% of EBITDA | Hedge |
| Floating debt >50% of total debt, unhedged | Route finding to `debt-financing-selector` and board |
| Prepay/sale probability >50% in 2-3 years | Cap, not swap |
| Amortization certain, hold to maturity, lender bundles swap | Swap (amortizing notional) |
| Notional > expected balance in any scenario | Reject; over-hedge |
| Loan on Prime or SBA 7(a) variable | SOFR swap leaves basis risk and no simplified approach; prefer the fixed-rate option on the loan if offered |
| Swap breakage at −100 bps >25% of unrestricted liquidity | Reduce notional or choose cap |
| Hedge documentation not complete by deadline | Hedge accounting lost; MTM through earnings |
| Covenant effect | If breakage counts in Interest Expense or Funded Debt, re-run covenants with MTM at −100 bps |
| Cross-default/cross-collateral from swap into revolver | Negotiate carve-out before signing |
| Refinance trigger fired (maturity <12-18 months, cushion <15% for 2 quarters, leverage ≥0.5x below closing for 2 quarters) | Revisit hedge term and notional before refinancing; breakage is part of payback in `lender-reporting-package` |

## Formulas

- Sensitivity = floating principal × Δrate (bps ÷ 10,000).
- Hedged interest = unhedged principal × (index + margin) + hedged notional × (swap fixed + credit charge + margin) + unhedged principal × shock.
- Hedge ratio = notional ÷ expected principal; ≤100% in every period.
- FCCR = (EBITDA − unfinanced capex − cash taxes − distributions) ÷ (cash interest + scheduled principal). EBITDA at breach = Required × fixed charges + deductions; cushion = 1 − EBITDA at breach ÷ EBITDA (same definitions as `covenant-compliance-tracker`).
- Swap breakage ≈ Σ (fixed rate − new market rate) × notional_t ÷ (1 + r)^t.
- Cap breakeven rate = strike + premium ÷ (notional × years) (approximate, undiscounted).

**Worked example** (illustrative inputs: Term SOFR 3.90% `[Est]` from Fed range 3.75-4.00%, pull live; 5-year swap 3.70% and 0.50% credit charge are illustrative, not quotes) [Calc]:

| Item | Value |
|---|---|
| Term loan USD 8.0M, SOFR+3.00%, USD 0.8M/yr amortization; EBITDA USD 3.0M; capex + taxes + distributions USD 0.9M; FCCR minimum 1.25x | |
| Interest at 6.90% | USD 552,000; fixed charges USD 1,352,000 |
| Base FCCR | (3.0 − 0.9) ÷ 1.352 = **1.55x**; EBITDA at breach 1.25 × 1.352 + 0.9 = 2.59 → **cushion 13.7% (Watch)** |
| +200 bps unhedged | interest 712,000; fixed charges 1,512,000; FCCR **1.39x**; EBITDA at breach 2.79 → **cushion 7.0% (Alert)** |
| Shock as % of EBITDA | 160,000 ÷ 3.0M = 5.3% (rule (b) not triggered; rule (a) triggered) |
| Hedge 75% of balance with an amortizing swap (6.0M, 5.4M, 4.8M, 4.2M, 3.6M) | fixed all-in on hedged part 3.70 + 0.50 + 3.00 = 7.20%, +30 bps vs floating today |
| Base interest with swap | 552,000 + 6.0M × 0.30% = 570,000 |
| +200 bps with swap (25% unhedged: 2.0M × 2%) | interest 610,000; fixed charges 1,410,000; EBITDA at breach 2.6625 → **cushion 11.3% (Watch, not Alert)** |
| Breakage if swap rate falls 100 bps after year 2 (remaining notional 4.8, 4.2, 3.6M) | ≈ **USD 121,000** payable `[Calc, simplified annual discounting]` |
| Cap alternative: 5.50% strike on USD 6.0M, premium 1.5% | USD 90,000 upfront `[illustrative]`; no breakage |

Decision: hedge. The reason is the covenant cushion (Watch → Alert under +200 bps), not the interest dollars. Choose cap if sale or refinance in ≤3 years is more likely than not; otherwise the amortizing swap at a cost of USD 18,000/yr (+30 bps on USD 6.0M) today.

## Deliverable

1. **One-line verdict first:**
   > `Hedge USD 6.0M (75%) of the USD 8.0M SOFR term loan with an amortizing 5-year swap: unhedged +200 bps drops FCCR cushion from 13.7% to 7.0% (Alert); hedged it holds 11.3% (Watch). Cost USD 18,000/yr vs floating today; breakage about USD 121,000 at −100 bps after year 2.`
2. **Exposure and shock table:** facility | principal | USD per 100 bps | floor | next reset | cushion at +100/+200 bps.
3. **Instrument comparison** (swap, cap, collar, fixed loan): all-in rate, upfront cost, breakage, flexibility, covenant effect.
4. **Notional schedule** vs expected balance (base and prepay-early).
5. **Breakage table** at −100/−200 bps by year.
6. **Accounting memo:** simplified-approach criteria pass/fail, documentation due date, fallback model, journal entry templates (proposed).
7. **Documentation checklist** (ISDA/confirmation, resolution, designation memo, tax identification), labeled `proposed`; no execution.
8. **Monitoring plan:** monthly MTM and covenant re-run.
9. **Not checked:** e.g. "Swap quotes not obtained; costs illustrative"; "Lender's treatment of breakage in Funded Debt not read".

House style applies: currency, units, period on every figure; [Data]/[Calc]/[Est]; conclusion first.

## Red flags

- Swap notional above the outstanding balance after a prepayment: speculative, MTM to P&L.
- Breakage and credit charge not disclosed in the term sheet.
- Swap cross-default or cross-collateral into the revolver; swap termination upon any loan default.
- Hedge designation after the documentation deadline; mismatch of Term SOFR loan vs daily SOFR swap breaking the simplified approach.
- Hedging a Prime-based loan with a SOFR swap and claiming hedge accounting.
- Swap executed with no board authority or policy.
- Rate shock never run against covenants; hedge sized to "feel safe".
- Breakage counted as Funded Debt or Interest Expense without the covenant re-run.
- Collar with a sold floor that becomes a large liability after a rate decline.

## Common mistakes

- Treating the swap as a bet on rates.
- Hedging 100% of floating debt on a loan likely to be refinanced in 18 months.
- Forgetting that a floor makes small declines irrelevant: unfloored sensitivity overstates benefit.
- Using the shortcut method assumptions for a non-matching swap.
- Ignoring SBA variable-rate loan structure and prepayment fee when choosing between fixed loan and swap.
- Not asking for a competing cap/swap quote from a second bank.
- Pricing the swap at "mid" and ignoring the embedded credit charge.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Before new floating facility signs | Shock test and instrument decision | CFO; board authorizes |
| Within documentation deadline after inception | ASC 815 designation memo [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403] | CFO with auditor concurrence |
| Monthly | MTM, notional vs balance, covenant re-run | Controller prepares; CFO reviews |
| Quarterly | Hedge effectiveness memo (if not simplified); counterparty credit | CFO |
| On amendment, prepayment or refinance | Re-size or terminate; breakage payback | CFO |
| Annual | Board hedging report; disclosure under ASC 815-10-50 [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403] | CFO |

## Sources

- FASB ASC 815-20-25-133 to 25-138.E (simplified hedge accounting approach, ASU 2014-03; paragraph range confirmed via Deloitte DART/Journal of Accountancy summaries, 2026-12-07; the research note's "25-131 to 25-139" range is superseded). ASU 2017-12 (documentation timing for non-PBEs; qualitative assessments). ASU 2018-16 (OIS rate based on SOFR as eligible benchmark). ASC 815-20-25-102 to 25-117 (shortcut method). Verify current on fasb.org. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
- IRC §1221(a)(7); Treas. Reg. §1.1221-2(f)(1) (hedging transactions; same-day identification); Treas. Reg. §1.446-4 (timing).
- ISDA Master Agreement; CME Term SOFR conventions; ARRC.
- FOMC statement 2026-10-28 (federal funds 3.75-4.00%). Live Term SOFR and swap curve not retrieved; pull at runtime.
- Research: `research/04-treasury-capital-risk.md` §2.9. Detail: `references/asc815-simplified.md`.
