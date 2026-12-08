---
name: quality-of-earnings
description: >-
  Runs a buy-side or sell-side quality of earnings (QoE) review for lower-middle-market targets: proof of cash,
  revenue cut-off and concentration tests, Adjusted EBITDA bridge with an accept/reject rule per adjustment, NWC peg
  (TTM average, seasonality, collar), and net debt with debt-like items. Use when a user says "QoE", "quality of
  earnings", "proof of cash", "adjusted EBITDA", "diligence adjustments", "NWC peg", "debt-like items", "net debt",
  "sell-side QoE", or "SBA lender wants a QoE". Not for SDE normalization of a broker listing (lmm-valuation-and-normalization),
  the generic workstream tracker (private-equity:dd-checklist), or tax structure (ma-tax-structuring).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, private-equity:dd-checklist, revenue-recognition-606, working-capital-diagnostic, sales-use-tax-compliance, payroll-tax-compliance]
  feeds: [loi-term-sheet-builder, ma-tax-structuring, debt-financing-selector, investment-banking:cim-builder, closing-funds-flow-and-true-up, exit-readiness-program]
---

# Quality of Earnings

Produces the finance-diligence workbook and memo that convert a target's reported earnings into a defensible Diligence-Adjusted EBITDA, a recommended NWC peg, and a net debt schedule, each mapped to a deal term. Buy-side mode serves the buyer, its lender and its investment committee. Sell-side mode serves the seller before launch, to pre-empt re-trades and to hand buyers a reliance-ready package.

A QoE is a consulting engagement, not an audit or review. It gives no assurance (AICPA SSCS No. 1, CS 100). This skill never states that numbers are "verified" beyond the procedures actually run.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to quality of earnings. Lenses firing by default: value, cash, tax, people (management incentives), risk.

- **Spend hours by dollar leverage.** One USD of EBITDA adjustment moves price by the multiple, while one USD of peg or debt-like item moves it once but recurs in every closing statement dispute; rank findings by price effect and the chance the other side contests them. A finding that maps to no deal term (price, peg, debt-like, indemnity, condition) goes in an appendix. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging))
- **Value lens: test the last six months for a sale-shaped trend.** Price rises booked just before LTM end, marketing or maintenance held back, and customers pulled forward make earnings look better than the business is; compare monthly steps in opex and revenue mix before accepting any run-rate adjustment. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#real-earnings-versus-exit-optics); [FW](../../resources/secret-cfo/FRAMEWORKS.md#adjusted-ebitda-bridge-review-and-mfcf-build))
- **Earnings are not cash: bring maintenance capex into the price.** Conversion below the skill's flag level, or deferred maintenance the seller skipped, means the multiple is being paid on cash the buyer will have to spend; value on maintenance-capex-adjusted cash flow and treat catch-up capex as a price item. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#valuation-with-maintenance-capex-adjusted-cash-flow); [FW](../../resources/secret-cfo/FRAMEWORKS.md#maintainable-free-cash-flow-mfcf-earn-vs-deploy))
- **Whoever prepared the adjustment is paid on it.** In sell-side mode management is rewarded on the adjusted number, and the standard gaming is an owner-compensation add-back with no replacement hire. Make the replacement cost a mandatory negative, keep rejected adjustments visible, and see that the QoE firm is not paid on the outcome. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#refusing-fraudulent-addbacks); [FW](../../resources/secret-cfo/FRAMEWORKS.md#fdd-advisor-engagement-eight-steps))
- **Tax lens: exposures are debt-like and structure decides who carries them.** Misclassification, sales-tax nexus, unpaid pre-close tax and an invalid S election land in net debt or an indemnity, and S-election validity decides whether a stock deal can deliver a step-up. Route to `ma-tax-structuring`, `sales-use-tax-compliance`, `payroll-tax-compliance`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Size concentration with the margin and the peg together.** Losing the top customer cuts EBITDA, receivables and deferred revenue at once; show the low case with that loss before the multiple is applied, and set the peg on normalized balances so the correlated drop does not also overpay the seller. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing); [FW](../../resources/secret-cfo/FRAMEWORKS.md#peg-for-project-and-cyclical-businesses))

## When to use / when not

| Use | Route instead |
|---|---|
| Buy-side QoE during exclusivity, or before LOI if data allows | Broker-listing SDE recast, multiple by size band → `lmm-valuation-and-normalization` |
| Sell-side QoE 9-12 months before launch | Whole exit program, banker choice, data room → `exit-readiness-program` |
| Lender (including SBA) requires a QoE | Sizing the debt → `debt-financing-selector` |
| NWC peg and net debt for the LOI | Drafting the LOI → `loi-term-sheet-builder` |
| Cash-basis target needing accrual conversion | Method mechanics → `accounting-foundation-setup` (cash-to-accrual reference) |
| Workstream tracker across legal/commercial/IT | `private-equity:dd-checklist` (this skill is its finance workstream) |
| Step-up, 338(h)(10), F-reorg, S-corp validity | `ma-tax-structuring` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Mode: buy-side or sell-side; deal context (LOI EBITDA, multiple, price basis) | User | Yes | STOP and ask. |
| Monthly P&L and balance sheet, 36 months + YTD, accrual basis | QBO / NetSuite / Xero / Sage Intacct | Yes | STOP. Annual-only data cannot support a peg or proof of cash. If cash-basis, convert first and label it `[Est]`. |
| Bank statements, all accounts, 24 months | Bank portals | Yes | STOP. No proof of cash, no QoE. Do not substitute book cash. |
| GL detail and trial balances by month | ERP | Yes | STOP. |
| Federal returns 3 yrs (incl. Sch. M-1/M-3) | Seller / CPA | Yes | STOP. |
| AR/AP agings monthly, invoice-level sales by customer, payroll registers, 941s | ERP, payroll provider | Yes | List gaps; limit scope in the memo. |
| Debt, lease, related-party, litigation, tax-notice lists | Seller | Yes | Treat each blank list as an open item, never as "none". |
| Management's adjustment schedule | Seller / banker | Optional | Build from GL; note the seller's schedule was not provided. |
| Template: `references/data-request-list.md` | This skill | n/a | Send on day 1. |

## Procedure

**Model routing:** Steps 2, 3 (pulls, monthly roll-ups, bank-to-book matching), the TTM math in step 8 and schedule formatting are mechanical: delegate to a Haiku subagent or script that writes workbooks to disk. Steps 4-7, 9-12 (judgment on each adjustment, revenue quality, debt-like classification, deal-term translation) stay with the top model.

1. **Scope and basis of preparation.** Record mode, LTM period end, engagement limits, who relies. Confirm basis (GAAP accrual, tax, cash). *Check:* LTM ends ≤ 60 days before the report date; a stale LTM (≥ 6 months) is a finding.
2. **Proof of cash**, monthly, 24 months (12 minimum). For each bank account and month: opening bank cash + deposits − disbursements = closing bank cash; then bridge book receipts to deposits (book revenue ± ΔAR ± Δdeferred revenue ± Δsales-tax payable − non-revenue deposits: loans, owner contributions, inter-account transfers) and book disbursements to bank disbursements (± ΔAP, ± accruals, − owner personal draws). *Check:* unexplained variance ≤ 1% of monthly revenue and no single unexplained item > USD 25K (research `03` §2.5 step 3, practitioner [Est]). Deposits > book revenue implies undisclosed funding; deposits < book revenue implies unrecorded or uncollected revenue.
3. **Reconcile book to tax return.** Tie TTM and each prior year pre-tax book income to the return via Sch. M-1/M-3. *Check:* unexplained variance > 5% of pre-tax income [Est] goes to the findings log (hidden income or cash-basis tax reporting).
4. **Revenue quality (ASC 606).**
   - Cut-off: test the last 10 and first 10 business days of each year-end and the last 3 months; 25-40 invoices per year to contract/PO/delivery evidence.
   - Credit memos issued in the 60 days after period end > 1% of period revenue is a red flag [Est].
   - Price/volume/mix bridge; recurring vs one-time split; backlog roll-forward; logo and dollar churn, NRR for subscription.
   - Concentration: top-1/5/10 customers as % revenue and gross profit, three years.
   *Check:* every revenue adjustment cites an invoice or contract. Route policy questions to `revenue-recognition-606`.
5. **Gross margin and opex.** Margin by product/customer/job; standard-to-actual cost variances; inventory reserve methodology; labor burden. Compare opex month-over-month for a step-down in marketing, maintenance or hiring in the 12 months before sale (deferral inflates EBITDA). *Check:* GM% each month within ±3 pts of TTM average, or explained.
6. **Build the EBITDA bridge** in four layers: Reported EBITDA → Management adjustments → Diligence adjustments → Pro forma adjustments → Diligence-Adjusted EBITDA. Every line gets a category, an amount, a support rating (**Supported** documented, **Reasonable** corroborated, **Unsupported** assertion) and an accept/reject decision per the table below. *Check:* bridge foots; sum of layers equals the headline; each rating has an evidence reference.
7. **Apply the accept/reject rules** (table in Decision rules). Rejected management adjustments stay visible in the bridge as "not accepted", never silently deleted. Compute the adjustment ratio and the accepted share.
8. **NWC peg.**
   - Define NWC first: current assets excluding cash, income-tax and deferred-tax assets, related-party and other non-operating items; less current liabilities excluding debt, debt-like items, income taxes payable, deferred taxes, accrued interest and transaction accruals. Attach a GL-account mapping as an exhibit.
   - Normalize 24-36 monthly balances for the same QoE corrections (cut-off, unrecorded AP and accruals, uncollectible AR above reserve, deferred revenue treatment, inventory reserve).
   - **Peg = average of the trailing 12 normalized month-end balances** (default). Use 6 months only for a business growing > 20% (cite the growth rate), or peg as % of revenue × LTM revenue.
   - **Seasonality:** if peak-to-trough range ≥ 25% of the average, set a monthly peg schedule (peg for the closing month) or use the average plus a collar. A flat average with a peak-month close overpays the seller.
   - **Collar / de minimis:** ±USD 25-100K or ±0.25-0.5% of EV [Est]; state "deductible" (only the excess adjusts) or "tipping" (all adjusts once breached).
   - Cross-check: NWC % of revenue (distribution/manufacturing 8-20%, services 5-12%, subscription near zero or negative) and DSO/DIO/DPO trends [Est, research `03` §2.4].
   *Check:* the peg recomputes from the exhibit; the same Accounting Principles hierarchy (specific policies, then consistent past practice, then GAAP) is used for peg and closing statement.
9. **Net debt and debt-like items.** Build the schedule: item, amount, support, treatment (debt / NWC / ignore), and whether the LOI definition captures it. List in Decision rules. Search for unrecorded liabilities by reviewing disbursements for 60-90 days after period end. *Check:* every balance-sheet account is classified exactly once as NWC, cash, debt-like, or non-operating.
10. **Cash conversion and capex.** Cash conversion = (Adj. EBITDA − capex − ΔNWC) ÷ Adj. EBITDA. Split maintenance vs growth capex from the fixed-asset register. *Check:* conversion < 60% is a red flag; 70-85% is the usual target band [Est].
11. **Payroll, tax and controls referral.** Reconcile payroll register to GL and 941/W-3. Flag 1099/W-2 misclassification (3 years of back taxes plus penalties), sales-tax nexus (route to `sales-use-tax-compliance`), S-election validity (route to `ma-tax-structuring`). Rate the close process (> 20 business days is a flag).
12. **Translate findings into terms.** Price = Diligence-Adjusted EBITDA × agreed multiple; peg; debt-like deductions; special indemnities and escrow sizing; closing conditions. Hand to `loi-term-sheet-builder` (buy-side) or `investment-banking:cim-builder` (sell-side: the CIM must use the QoE number). Feed `ma-tax-structuring` (S-corp status, state nexus, transaction costs) and `debt-financing-selector` (lender-basis EBITDA, DSCR input).
13. **Sell-side mode differences.** Same procedure, plus: rank findings by "would a buyer find this?" and fix the top 5 before launch; draft the management-adjustment schedule with support folders; run a mock buyer-style data request; budget a reliance letter (extra cost). Deliver a readiness score and remediation list to `exit-readiness-program`.
14. **Tie-out and release.** Run `deliverable-tieout-review` on the workbook and memo. Label the output `proposed`; the engagement partner or CFO signs.

## Decision rules & thresholds

**Adjustment accept/reject table** (buyer lens; sell-side mode uses it to predict what a buyer will reject):

| Adjustment | Accept when | Reject or haircut when |
|---|---|---|
| Owner compensation above market | Comp study or 3 comparable postings fix the market rate; owner actually exits the role; adjustment = actual − market | No replacement hire is modeled; owner stays; adjustment is the whole salary (see replacement cost below) |
| Replacement management cost (negative) | Always applied when the owner leaves a working role: fully loaded GM USD 120-250K, CEO USD 250-450K [Est] | Never omitted |
| Personal expenses through the business | GL line + receipt + return M-1 treatment; recorded in ≥ 2 of 3 years consistently | Undocumented, or "business-adjacent" (travel, vehicles) without a log |
| One-time legal, settlement, transaction cost | Dated event, invoice, no similar item in the other two years | Same category appears in ≥ 2 of 3 years: recurring, reject |
| Related-party rent to market | Broker opinion or appraisal; written lease | Market rent unsupported; below-market rent must be adjusted down |
| Non-cash items (stock comp, bad-debt true-up, FX remeasurement) | Computed and tied to the equity or reserve roll-forward | Real cash cost disguised as non-cash |
| Cut-off and revenue timing | Invoice-level proof; adjust to period of performance (ASC 606) | n/a: diligence adjustment, not optional |
| Unrecorded accruals (bonus, vacation, warranty, commissions) | Computed from policy and subsequent disbursements | n/a: always book (negative) |
| Capitalized costs that should be expensed | Compare to capitalization policy; ASC 360/350-40 | n/a |
| Cash-to-accrual conversion | Required if books are cash-basis | n/a |
| Pro forma: new hires, lost customers | Lost customer removed fully (negative); documented departures | Added run-rate for unsigned contracts |
| Pro forma: price increases, new contracts | Signed and in effect before LTM end, annualized for the months missed | Pending, verbal, or hockey-stick: reject |
| Cost savings / synergies | Excluded from closing EBITDA; track in `finance-integration-100-day` | Lenders and QoE firms exclude or cap; never part of price basis without agreement |
| COVID, PPP, ERC, grant income | Remove (negative) | ERC claims: treat unpaid refunds and clawback exposure as debt-like |
| Startup or closed-operation losses | Operation closed, costs ended, no shared overhead left | Operation continues |

**Quality metrics:**

| Metric | Green | Flag | Source |
|---|---|---|---|
| Adjustment ratio = total mgmt adjustments ÷ reported EBITDA | < 10% | 10-25% normal; > 25% line-by-line proof; > 40% re-underwrite | research `03` §2.3 [Est] |
| Accepted share of mgmt adjustments | > 80% | 50-80% typical first pass; < 50% credibility problem | [Est] |
| Proof-of-cash unexplained | ≤ 1% monthly revenue | > 2% | §2.5 [Est] |
| Top customer % revenue | < 10% | ≥ 10% flag; ≥ 25% discount or earnout | [Est] |
| Top-5 % revenue | < 40% | ≥ 50% | [Est] |
| Cash conversion | 70-85% | < 60% | [Est] |
| DSO change over LTM | ≤ 5 days | > 10 days with growing revenue | [Est] |

**Net debt classification** (default buyer position; LOI governs):

| Item | Debt-like | NWC | Ignore |
|---|---|---|---|
| Bank debt, lines, equipment notes, finance leases, accrued interest, prepayment penalties, breakage | Yes | | |
| Operating leases under ASC 842 | | | Usually excluded; include finance leases only |
| Pre-close income taxes unpaid, uncertain tax positions, deferred payroll taxes, sales-tax exposure | Yes | | |
| Earned-unpaid bonuses, severance, change-of-control and transaction bonuses plus employer taxes, cashable PTO | Yes | Regular-cycle accruals | |
| Customer deposits / deferred revenue | Negotiable: cash collected but unearned → debt for cost-to-serve | If in NWC, peg must include it | |
| Deferred purchase price, prior earnouts, owner and related-party loans, declared unpaid dividends | Yes | | |
| Self-insured medical IBNR, pension underfunding, ARO, litigation and warranty reserves not in NWC | Yes | | |
| Aged AP beyond terms (stretched) | Excess over normal DPO | | |
| Deferred maintenance / capex catch-up | Price item, not debt | | |

### Secret CFO playbook additions
- **Buying the diligence (eight steps).** Risk-assess; choose reliance vs assistance; scope in three lists (must do, do if, do not do unless); test the scope with a friendly partner; RFP; bake-off (45-60 minute slots); negotiate time-and-materials with caps and a kill fee; finalise the engagement letter. Litmus question for scope: what if we are off by 20%? Use price, seller notes and staging (light, detailed, confirmatory) as diligence for low-risk areas; most large FDDs end with a request for more fees. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#fdd-advisor-engagement-eight-steps), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging)

## Formulas

- Diligence-Adjusted EBITDA = Reported EBITDA + accepted management adjustments + diligence adjustments + accepted pro forma adjustments
- Adjustment ratio = Σ management adjustments ÷ Reported EBITDA
- Accepted share = Σ accepted management adjustments ÷ Σ management adjustments
- Price impact = (Mgmt-adjusted EBITDA − Diligence-Adjusted EBITDA) × multiple
- NWC peg = AVERAGE(trailing 12 normalized month-end NWC)
- Closing price adjustment = Closing NWC − Peg, applied outside the collar per the deductible or tipping rule
- Net debt = Σ debt and debt-like items − unrestricted cash (exclude trapped, restricted and customer-deposit cash)
- Equity value = EV − net debt

**Worked example** (USD K, TTM Q3 FY26, multiple 6.0x agreed in the LOI) [Calc]:

| Line | USD K | Rating / decision |
|---|---|---|
| Reported EBITDA | 3,200 | [Data] |
| Mgmt: owner comp above market | +310 | Supported, accept |
| Mgmt: personal expenses | +95 | Reasonable, accept |
| Mgmt: one-time legal settlement | +140 | Supported, accept |
| Mgmt: run-rate for unsigned contract | +400 | Unsupported, reject |
| **Management-adjusted EBITDA** | **4,145** | adjustment ratio 945 ÷ 3,200 = **29.5%** (> 25%: line-by-line) |
| Dil.: revenue cut-off | −180 | accept |
| Dil.: unrecorded bonus accrual | −120 | accept |
| Dil.: related-party rent below market | −60 | accept |
| Dil.: capitalized costs expensed | −90 | accept |
| **Diligence-Adjusted EBITDA** | **3,295** | 3,200 + 545 − 450 = 3,295 |
| Accepted share of mgmt adjustments | 545 ÷ 945 = 57.7% | |
| **Price impact** at 6.0x | (4,145 − 3,295) × 6.0 = **USD 5,100K** | |
| Cash conversion | (3,295 − 400 capex − 150 ΔNWC) ÷ 3,295 = 83.3% | green |

NWC peg: normalized month-end NWC, USD K, Oct to Sep: 1,020 1,060 1,110 1,180 1,250 1,300 1,280 1,210 1,140 1,090 1,050 1,030. TTM average **1,143.3** (6-month 1,133.3). Peak-to-trough range 280 ÷ 1,143 = 24.5%, just under the 25% seasonality trigger, so use the average with a USD 50K deductible collar and document that a peak-month close (1,300) would add USD 156.7K to price. Net debt: bank debt 1,800 + finance leases 220 + accrued interest 15 + deferred payroll taxes 140 + earned bonuses 120 + transaction bonuses 200 + employer tax 24.5 (7.65% × 320 [Est]) + pre-close income tax 85 + customer deposits (cost-to-serve, negotiated) 300 = 2,904.5; less unrestricted cash 390 (450 reported less 60 trapped) = **2,514.5**. EV 19,770 (3,295 × 6.0) → equity value **USD 17,255.5K**.

## Deliverable

1. **Headline first:** `Diligence-Adjusted EBITDA USD 3,295K TTM Q3 FY26 vs 4,145K management-adjusted (−USD 850K, −20.5%); price exposure USD 5,100K at 6.0x. Peg USD 1,143K; net debt USD 2,514.5K.`
2. Bridge table with category, amount, rating, decision, evidence ref; waterfall chart data.
3. Proof-of-cash schedule by month with unexplained variance.
4. Revenue quality pack: concentration, cohort, cut-off results, credit-memo test.
5. NWC workbook: mapping, 24-36 months normalized, peg, seasonality test, collar options.
6. Net debt and debt-like schedule with LOI-capture column.
7. Findings log (finance record schema: ID, severity, reference, observed vs expected, impact, correction, owner, status), open items, limitations.
8. Term implications memo for `loi-term-sheet-builder`; mapping of each finding to price, peg, debt-like, indemnity or condition.

House style applies. Label `proposed`; unsupported items shown, not hidden. List "Not checked".

## Red flags

- Proof of cash unexplained > 2%; deposits exceeding book revenue (undisclosed funding).
- Revenue up while DSO rises > 10 days; credit memos spiking after period end.
- Gross margin step-up or opex cuts in the 12 months before sale.
- Add-backs recurring across 3 years; adjustments > 25% of EBITDA; 30+ add-backs.
- Seller declines customer calls or bank access; numbers differ between CIM and QoE.
- Close > 20 business days; cash-basis books; tax return income far from book income.
- Payroll taxes unpaid; stretched DPO (+15 days); rising "other current liabilities".
- Top customer contract expiring within 12 months or terminable for convenience.

## Common mistakes

- Starting the QoE after exclusivity is nearly spent. Start at LOI signature.
- Scoping to EBITDA only and ignoring NWC and debt-like items, where the dollars often exceed EBITDA findings.
- Setting the peg from the seller's low period, or applying a flat average to a seasonal business.
- Peg built on different accounting principles from the closing statement, which creates the post-close dispute.
- Treating customer deposits or deferred revenue inconsistently between peg and debt.
- Omitting replacement management cost when accepting owner-comp add-backs.
- Letting a lender or SBA-mandated QoE (SOP 50 10 8.1 requires one for acquisitions at USD 3M or more purchase price, effective 2026-10-01, secondary sources; verify [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, blocked by the egress proxy]) substitute for the buyer's own scope.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| LOI signing (buy-side) | Data request out; QoE kickoff in 5 business days | Deal lead and CFO |
| Weeks 1-5 of exclusivity | Fieldwork, weekly issues call | CFO; QoE provider |
| Draft report at week 4-5; final before SPA signing | Report, peg, net debt | CFO signs off; IC reviews |
| Sell-side | 9-12 months pre-launch, refresh at launch | CFO/CEO; CPA firm |
| Post-close | Hand peg workbook to `closing-funds-flow-and-true-up` | Controller |

## Sources

- AICPA Statement on Standards for Consulting Services No. 1 (CS 100): consulting, no assurance. ASC 606, 842, 805. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403; AICPA CS 100 text not reachable (aicpa.org)]
- SBA SOP 50 10 8 and Procedural Notice 5000-872764 (effective 2025-09-30); SOP 50 10 8.1 (Information Notice 5000-880695, effective 2026-10-01): QoE requirement and DSCR change from secondary sources, https://www.sba.gov/document/information-notice-5000-880695-issuance-sop-50-10-81 . Verify current SOP text before quoting [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, blocked by the egress proxy].
- SRS Acquiom M&A Deal Terms Study (2025, 2026 editions): adjustment escrow median ~1% of transaction value [unverified at primary source: study PDF gated].
- Research corpus: `research/03-mna.md` §2.3-2.5; `research/00-ecosystem.md` §5.4 (CaseMark taxonomy, Anthropic dd-checklist).
- Thresholds marked [Est] are practitioner ranges; replace with client or engagement-letter values.
