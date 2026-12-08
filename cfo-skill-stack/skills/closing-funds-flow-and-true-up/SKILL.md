---
name: closing-funds-flow-and-true-up
description: >-
  Builds the closing funds flow memo (sources and uses, payee wire schedule, seller waterfall), reviews the seller's
  estimated closing statement, and runs the post-close purchase price adjustment true-up: closing statement
  preparation, dispute log and independent-accountant timeline. Use when a user says "funds flow", "closing checklist",
  "closing statement", "working capital true-up", "post-closing adjustment", "purchase price adjustment dispute",
  "payoff letters", or "wire instructions for closing". Not for the legal closing checklist
  (corporate-legal:closing-checklist), peg design (quality-of-earnings, loi-term-sheet-builder), or accounting for the deal (purchase-price-allocation).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, quality-of-earnings, loi-term-sheet-builder, corporate-legal:closing-checklist, payment-fraud-controls]
  feeds: [purchase-price-allocation, finance-integration-100-day, ma-tax-structuring, debt-financing-selector]
---

# Closing Funds Flow and True-Up

Produces the two documents that move the money: the pre-close funds flow memo that every party signs, and the post-close true-up workbook that settles the working-capital, cash, debt and transaction-expense adjustments to the purchase price. Audience: buyer CFO, seller, lender, escrow agent, counsel, and later the auditor (the final adjustment changes the opening balance sheet).

**This skill stages the memo and workbook. It never releases a wire, signs a closing document, or approves a payment.** Release belongs to the CFO and the escrow agent.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to deal closing and settlement. Lenses firing by default: cash and capital, tax, value (price leakage), risk and controls.

- **The true-up is price, so the accounting principles are a price term.** Every difference between the peg's policies and the closing statement's policies moves price dollar for dollar without any change in performance; the accounting principles exhibit decides who wins the true-up, so fix it before the peg is argued. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#ev-to-equity-bridge-and-working-capital-peg); [FW](../../resources/secret-cfo/FRAMEWORKS.md#peg-for-project-and-cyclical-businesses))
- **Value lens: the definitions carry the price.** Indebtedness, debt-like items (accrued bonuses, deferred revenue, unpaid taxes) and seller transaction expenses decide how much of the headline price survives to closing; settle the definition list with the diligence findings and not at the funds-flow stage. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging); [FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda))
- **Plan day-one liquidity, not only the wires.** Sources and uses balances at close, but the buyer then funds a 60-to-120-day true-up and any negative working-capital swing from its own usable cash; show liquidity at the first 13-week low point after closing. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#sources-and-uses-as-the-core-financing-document); [FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash))
- **Closing day is the fraud pretext.** Urgency and many wires make a changed instruction by email look routine; the person who stages the memo never releases, and the callback is to a number sourced independently, whoever pushes. A wire is a one-way door. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response))
- **Size the escrow on the reasonable worst case.** Test AR re-aging, inventory reserve and unrecorded liabilities on the buyer's view of the estimated statement, and compare the likely adjustment to the escrow; an adjustment above the escrow means chasing sellers. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **Tax lens: the adjustment changes the allocation and who deducts.** A post-close true-up adjusts purchase price and basis allocation, and transaction expenses may be deductible at one party only; confirm the treatment with the tax advisers before the memo is signed, and route structure questions to `ma-tax-structuring` (and `tax-strategy-lens`, in build). ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))

## When to use / when not

| Use | Route instead |
|---|---|
| T-30 to T+7 closing mechanics | Legal conditions, signature pages, officer certificates → `corporate-legal:closing-checklist` |
| Reviewing the estimated closing statement | Defining the peg and debt-like items → `quality-of-earnings`, `loi-term-sheet-builder` |
| Post-close adjustment statement and dispute | Opening balance sheet and allocation → `purchase-price-allocation` |
| Wire fraud controls | `payment-fraud-controls` |
| Tax treatment of the adjustment | `ma-tax-structuring` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Executed purchase agreement or LOI economics: price, definitions, Accounting Principles, collar, escrows, waterfall | Counsel, `loi-term-sheet-builder` | Yes | STOP: the funds flow must recompute the agreement's waterfall. |
| Illustrative NWC calculation and peg | `quality-of-earnings` | Yes | STOP. |
| Estimated closing statement with support (NWC, cash, debt, seller expenses) | Seller, T-5 | Yes | STOP; do not accept a statement without trial balance support. |
| Payoff letters with per-diem and lien-release terms | Lenders | Yes | STOP for any seller debt without a letter. |
| Payee invoices and wire instructions | Banker, counsel, QoE, escrow agent | Yes | STOP on any wire without an independently verified instruction. |
| Sources: lender funding notice, equity commitments, seller note, rollover | Lender, investors | Yes | STOP. |
| Closing balance sheet from the books at the closing date | Controller, ERP | Yes for true-up | Block until closing trial balance exists. |

## Procedure

**Model routing:** Steps 1-3 and 6 (arithmetic, schedules, ledger pulls, formatting) are mechanical: script or Haiku subagent. Steps 4-5 and 7-9 (reviewing seller positions, applying Accounting Principles, dispute strategy) need the top model.

1. **Recompute the waterfall from the agreement.** EV − Indebtedness − Seller transaction expenses + Cash ± (Estimated NWC − Peg, outside the collar) − Indemnity escrow − Adjustment escrow − Seller note − Rollover = cash to sellers. *Check:* the memo reproduces the agreement's own example to the dollar.
2. **Build sources and uses.** Sources: senior loan, SBA loan, buyer equity, lender fees netted, plus non-cash items shown separately (seller note, rollover). Uses: seller debt payoffs per letters, seller transaction expenses (banker, legal, bonuses with employer taxes through payroll), cash to sellers, indemnity escrow, adjustment escrow, RWI premium, buyer expenses (legal, QoE, financing fees), working capital funding to the company. *Check:* Σ sources = Σ uses; difference is zero, never plugged.
3. **Schedule every wire:** payee, bank, ABA, account last 4, amount, reference, verification date, verifier initials. *Check:* each payee amount ties to an invoice or letter.
4. **Review the estimated closing statement.** Apply the Accounting Principles exactly as used in the peg; re-age AR, rerun the inventory reserve, search for unrecorded liabilities, confirm debt-like items against the QoE schedule. Quantify each disagreement; agree an estimate or note the dispute for the true-up. *Check:* every line ties to the closing-date trial balance or a payoff letter.
5. **Control gate (T-2).** Callback verification for all wires; two-person review; payoff letters ≤ 10 days old with per-diem to the actual closing date; lien releases and UCC-3s in escrow; wire instruction change in the last 24 hours restarts verification. *Check:* signed control sheet attached to the memo.
6. **Day-of tracking.** Record Fed reference numbers, release time, confirmations; no change without all-party re-approval. Staged only: the CFO releases.
7. **Prepare the closing statement (post-close, buyer).** Within the agreed window (60-120 days, typically 60-90) recompute NWC, cash, Indebtedness and Transaction Expenses from the closing balance sheet using the peg's Accounting Principles. Compare to the estimate. Deliver with support. *Check:* peg calculation and closing calculation differ only by period, not by method.
8. **Run the dispute clock.** Seller review 30-60 days; dispute notice must specify items and amounts (undisputed items become final); good-faith negotiation 30 days; independent accountant as expert (not arbitrator) limited to disputed items and within the range of positions, decision in 30-60 days; payment within 5-10 business days; fees split inversely to success. Total 4-8 months [Est]. *Check:* a calendar with each deadline and the notice text required by the agreement.
9. **Settle and book.** Pay or receive per the final determination, from the adjustment escrow first. Treat as a purchase price adjustment for tax; file supplemental Form 8594 if an asset deal and the allocation changes (route to `purchase-price-allocation`). Record the measurement-period adjustment to the opening balance sheet (ASC 805-10-25-13 to 25-19 [unverified at primary source: ASC codification is login-only and fasb.org returned HTTP 403]) and hand to `finance-integration-100-day`. *Check:* the opening balance sheet equals the final closing statement; unreconciled differences are listed, not forced.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Wire instruction arrives or changes by email | Callback to an independently sourced number; no exceptions |
| Payoff letter > 10 days old | Re-request; recompute per-diem |
| Closing statement lacks trial-balance support | Reject; do not fund on an unsupported estimate |
| Estimated NWC differs from buyer view by > collar | Negotiate before close; otherwise carry to true-up with a reservation |
| Adjustment > adjustment escrow | Recourse to sellers (check agreement); alert counsel |
| Peg and closing statement use different policies | Finding: stop, align to the Accounting Principles |
| Adjustment escrow ≈ 1% of transaction value | Sizing prior (SRS Acquiom median) [unverified at primary source: study PDF gated; srsacquiom.com gives 1.23% for lower-middle-market deals] |
| Dispute unresolved after negotiation window | Send to independent accountant; do not litigate the accounting |

## Formulas

- Cash to sellers = EV − Indebtedness − Seller expenses + Cash + (Estimated NWC − Peg) − escrows − notes − rollover
- Total price adjustment = (Final NWC − Peg) + (Final Cash − Estimated Cash) − (Final Debt − Estimated Debt) − (Final Seller Expenses − Estimated)
- Deductible collar adjustment = diff + collar if diff < −collar; diff − collar if diff > collar; else 0
- Tipping collar adjustment = diff if |diff| > collar; else 0
- True-up payable = Total price adjustment − adjustment already paid at closing

**Worked example** (USD K; same deal as `loi-term-sheet-builder`) [Calc]. Sources and uses at close: EV 12,000; payoffs 1,900; seller expenses 350; indemnity escrow 1,200; adjustment escrow 120; cash to sellers 8,850. Seller-side uses = 1,900 + 350 + 1,200 + 120 + 8,850 = 12,420 = EV 12,000 + cash 500 − 80 NWC. Buyer costs: legal 180, QoE 65, financing fees 120, working-capital funding 250 = 615. Total uses **13,035**; sources: senior loan 7,000 + buyer equity 6,035 = **13,035**.
True-up: final NWC 1,012 vs peg 1,170 → −158; already paid at close −80 (estimate 1,090 vs peg); additional **−78**. Final debt 1,925 vs 1,900 estimated: −25. Final cash 490 vs 500: −10. Total sellers owe **113**, paid from the 120 adjustment escrow, returning **7** to sellers. Under a USD 50K deductible collar the estimate-stage adjustment would be −30 and the final −108: the incremental NWC true-up is still −78, but the total NWC price reduction is 108 rather than 158. Seller disputes a 60 AR reserve: if sustained, true-up falls to 53 (113 − 60).

## Deliverable

1. **Headline:** `Funds flow USD 13,035K balanced (sources = uses); cash to sellers USD 8,850K; 14 wires verified. Post-close true-up USD 113K owed by sellers from the USD 120K escrow.`
2. Funds flow memo: sources and uses, waterfall, wire schedule with verification column, control sheet.
3. Estimated closing statement review: line, seller number, buyer view, difference, support.
4. True-up workbook: peg vs closing calculation by GL account, collar mechanics, debt, cash, expenses.
5. Dispute log (item, amount, position, evidence, next step, deadline) and calendar.
6. All outputs `proposed`; release by the CFO and escrow agent only. List "Not checked".

## Red flags

- Wire instruction changes by email; payoff letters stale; missing lien releases.
- Closing statement without support; peg and closing statement on different policies.
- Seller delivers estimate with NWC far above the peg in a seasonal business.
- Transaction expenses omitted from the waterfall (banker success fee, bonuses with employer tax).
- Buyer statement late, which can forfeit adjustment rights under some agreements.

## Common mistakes

- Funding on a plugged balance instead of resolving the difference.
- Applying GAAP "fresh" in the closing statement when the agreement requires past practice.
- Missing the dispute-notice deadline or notice content; undisputed items become final.
- Forgetting that the final adjustment changes the opening balance sheet and tax allocation.
- Treating the true-up as a legal exercise when it is an accounting one: the independent accountant decides on the Accounting Principles, so document them.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| T-30 to T-5 | Checklist, statement review | Controller; CFO |
| T-2 | Funds flow sign-off | CFO, seller, lender, escrow agent, counsel |
| T-0 | Release | CFO and escrow agent |
| T+60 to T+120 | Closing statement | Controller; CFO signs |
| Through final determination | Dispute calendar | CFO |

## Sources

- SRS Acquiom M&A Deal Terms Study (2025/2026): adjustment escrow median about 1% of transaction value. Frequency and size of adjustments were not retrieved: verify current.
- ABA Private Target Deal Points Study; AICPA; ASC 805-10-25-13 to 25-19 (measurement period). [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
- Research: `research/03-mna.md` §2.7. Timelines [Est] unless the agreement states them.
