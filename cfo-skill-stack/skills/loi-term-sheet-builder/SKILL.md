---
name: loi-term-sheet-builder
description: >-
  Drafts and negotiates the economics of a letter of intent or term sheet for a lower-middle-market acquisition: price
  basis, cash-free debt-free definitions, NWC peg, escrow and holdback, indemnity, RWI economics, earnout, seller note
  and SBA standby, rollover, exclusivity, non-compete and closing conditions, with a term matrix of our ask, their
  ask and fallback. Use when a user says "LOI", "term sheet", "NWC peg in the LOI", "earnout structure", "seller note",
  "exclusivity", "indemnity cap", "escrow", "R&W insurance". Not for the QoE itself (quality-of-earnings), the purchase
  agreement (corporate-legal:closing-checklist), tax structure (ma-tax-structuring), or the debt package (debt-financing-selector).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, quality-of-earnings, lmm-valuation-and-normalization, ma-tax-structuring, debt-financing-selector, client-context-setup]
  feeds: [closing-funds-flow-and-true-up, purchase-price-allocation, finance-integration-100-day]
---

# LOI and Term Sheet Builder

Produces the economic term sheet and negotiation matrix for the LOI: what is paid, in which form, on which definitions, with which protections. Audience: the deal team, the seller and banker, the lender, and counsel who will convert it into the purchase agreement. Finance owns the definitions, since **terms left to SPA drafting are terms the buyer tends to lose**.

Counsel drafts binding legal language. This skill drafts economics and definitions and flags where a lawyer must act.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to LOI economics. Lenses firing by default: cash and capital, tax (consideration form), value (price vs structure), risk, stakeholders.

- **Price is the headline; definitions are the money.** Indebtedness, cash and the NWC peg move proceeds by more than a quarter-turn of EBITDA; write them as dollar sensitivities beside the EV so the deal team negotiates the large definitions first. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#ev-to-equity-bridge-and-working-capital-peg); [FW](../../resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging))
- **Earnouts pay for what the buyer does not control.** The seller's behaviour after closing is shaped by the metric: an EBITDA earnout rewards cost cuts and deferred investment, a revenue one rewards discounting; choose the metric that the seller can influence and the buyer would still want, and fix overhead allocation and add-on treatment in the definition. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Cash at close and over time.** Rank terms on cash timing: escrow, seller notes, holdbacks and earnouts each lock cash away from the seller or demand it from the buyer; the buyer's lender and the equity check must cover the closing outflow plus the first-year contingent payments. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#acquisition-financing-after-a-covenant-breach-six-steps); [FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash))
- **Tax lens: consideration form changes both sides' after-tax result.** Whether a payment is purchase price, rollover, note interest or compensation changes who is taxed and when; ask the question before the LOI fixes the form, and route to `ma-tax-structuring`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Value lens: use structure where price will not close the gap.** A valuation gap from customer concentration is cheaper to bridge with an earnout tied to retention than with a higher fixed price; show the fixed-price alternative and the break-even retention. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#real-earnings-versus-exit-optics))
- **Signing is a one-way door; stage conditionality.** Keep exclusivity short, tie funding to binding commitment letters and define the re-trade triggers up front; "subject to QoE" without a stated EBITDA basis hands the buyer a free option. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging); [FW](../../resources/secret-cfo/FRAMEWORKS.md#conduct-guardrails-when-ceo-runs-a-confidential-sale))

## When to use / when not

| Use | Route instead |
|---|---|
| Drafting or reviewing an LOI or IOI economics | Full purchase agreement, legal closing → `corporate-legal:closing-checklist` |
| Setting NWC peg, debt-like items, escrow, earnout | Computing the peg and net debt from data → `quality-of-earnings` |
| Choosing earnout vs seller note vs rollover | Structure choice for tax (asset vs stock, F-reorg) → `ma-tax-structuring` |
| SBA seller-note standby and equity injection | Sizing the capital stack → `debt-financing-selector` |
| Price range for the offer | `lmm-valuation-and-normalization` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Valuation range and Adjusted EBITDA basis | `lmm-valuation-and-normalization` | Yes | STOP: an LOI price needs a stated EBITDA basis. |
| QoE findings (peg, debt-like, adjustments) | `quality-of-earnings` | Yes for definitions | Draft definitions in brackets and mark "pre-QoE: peg to be set". Do not invent a peg. |
| Financing source and lender term sheet | `debt-financing-selector`, lender | Yes | Include a financing contingency and state the source type. |
| Structure preference (asset, stock, F-reorg, rollover) | `ma-tax-structuring` | Yes | Ask. |
| Seller objectives: cash at close, role, employees, timing | Owner conversation | Yes | Ask; do not assume. |
| Buyer EV, deal size, RWI appetite | Deal team | Yes | Ask. |

## Procedure

**Model routing:** Steps 1 and 9 (populating tables, escrow arithmetic, formatting) are mechanical: script or Haiku subagent. Steps 2-8 and 10 (definitions, trade-offs, negotiation positions) require judgment and stay with the top model.

1. **Fix the price basis.** State EV on a cash-free, debt-free basis with normalized NWC, name the Adjusted EBITDA it rests on (amount, period, QoE or seller figure), and add a re-trade trigger: price adjusts by the multiple × the shortfall if diligence TTM EBITDA falls more than 5% below the LOI figure. *Check:* EV ÷ stated EBITDA equals the multiple the memo quotes.
2. **Define Indebtedness and Cash.** Indebtedness = borrowed money, finance leases, deferred purchase price, prior earnouts, pre-close income taxes unpaid, deferred comp, unfunded pension, declared dividends, transaction bonuses with employer taxes, accrued interest, prepayment penalties, deferred payroll taxes, owner loans; customer deposits by negotiation. Cash excludes trapped or restricted cash and nets outstanding checks. Cap cash credit if the seller may leave excess. *Check:* every debt-like item from the QoE schedule is captured or consciously excluded.
3. **Set the NWC mechanism.** Contractual definition with GL mapping exhibit, Accounting Principles hierarchy (specific policies, consistent past practice, GAAP), peg = TTM average of normalized month-end NWC (monthly peg if seasonality range ≥ 25% of average), collar (USD 25-100K or 0.25-0.5% of EV, state deductible vs tipping), estimated closing statement 3-5 business days pre-close. Attach the illustrative calculation. *Check:* the exhibit recomputes the peg from QoE data.
4. **Size escrows.** Adjustment escrow ≈ 1% of transaction value (SRS Acquiom median; all-deal median gated, lower-middle-market PPA escrow median 1.23% per srsacquiom.com) [unverified at primary source: study PDF gated]. Indemnity escrow: non-RWI deals median 10.0% of value for 12-18 months (SRS Acquiom; 10% median for traditional indemnification escrows confirmed on srsacquiom.com, 2026-edition figure gated and unverified at primary source); RWI deals set seller exposure at 0.5% of EV (half of retention) for 12 months plus special-indemnity escrows for known issues. *Check:* escrow dollars, release dates and who controls release are in the matrix.
5. **Decide RWI vs negotiated escrow.** RWI: limit ≈ 10% of EV, rate on line high-2% to mid-3% of limit (Hub 2026), retention ≈ 0.5% of EV stepping down, underwriting fee USD 40-50K [Est], surplus lines tax 3-5% [Est]. Fixed costs make it uneconomic when EV < USD 15-20M: use a 5-10% escrow or seller-note set-off instead. RWI requires third-party QoE, legal and tax diligence, and excludes the purchase price adjustment, NWC, known issues, pending litigation, underfunded pensions, often wage-and-hour and parts of cyber. *Check:* a cost comparison table (see worked example).
6. **Indemnity package.** Basket 0.5-1.0% of EV deductible; mini-basket USD 10-25K; general cap about 10% (non-RWI); general survival 12-18 months; fundamental and tax survival to statute of limitations + 60 days; materiality scrape (double scrape buyer-friendly); express pro-sandbagging clause; exclusive remedy except fraud; set-off right against seller note (must be express). Benchmarks in `references/deal-terms-benchmarks.md`.
7. **Choose consideration form.**
   - Earnout when the valuation gap is 0.5-1.0x EBITDA or more, concentration drives the gap, or projections are hockey-stick. SRS Acquiom: 24% of 2025 non-life-sciences deals (verified, srsacquiom.com earnout trends page); median potential 34% of closing payment [unverified at primary source: gated study]. Prefer revenue or gross profit metrics (EBITDA invites overhead-allocation disputes); 12-36 months; cap 20-40% of total consideration.
   - Seller note 5-20% of price, 5-7 years, 6-10% interest, subordinated, interest-only years 1-2.
   - Rollover 10-30% (PE) or 20-50% (holdco), tax-deferred under IRC 351/721 if structured properly (confirm with `ma-tax-structuring`); seller gets the same security class or a documented preferred/common mix; drag/tag/ROFR/information rights; put/call at fair value after 3-5 years.
   *Check:* the consideration table sums to total consideration and shows cash at close %.
8. **Earnout drafting rules.** Attach a worked "Earnout EBITDA" or revenue calculation. Define: treatment of add-on acquisitions, corporate overhead allocation (fixed or excluded), purchase-accounting effects, bonuses to seller employees, intercompany. Seller protections: operate in good faith, separate books, accounting policies consistent with pre-close, information rights, acceleration on sale. Dispute mechanism: independent accountant as expert, 30-day objection, 30-day negotiation, decision in 30-45 days, costs by success proportion. Accounting: contingent consideration to selling owners is recognized at acquisition-date fair value (ASC 805-30-25-5); if payment is forfeited on termination of employment it is compensation expense (ASC 805-10-55-25) [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]. Tax: installment method (IRC 453) and imputed interest (IRC 483/1274). *Check:* a numeric example with three outcomes (miss, mid, max) is attached.
9. **SBA overlay (if SBA 7(a)).** Equity injection minimum 10% of project cost for change of ownership; a seller note counts only on full standby for the life of the loan, subordinated, up to 50% of the required injection [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, blocked by the egress proxy]. Under SOP 50 10 8.1 (effective 2026-10-01, secondary sources, verify) DSCR for initial acquisitions is reported at 1.25x and a QoE is required at USD 3M or more purchase price [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, blocked by the egress proxy]. Cumulative 7(a)+504 limit USD 10M from 2026-07-04 [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, blocked by the egress proxy]. *Check:* seller-note payments in the model are zero while on standby.
10. **Exclusivity, conditions, non-compete.** Exclusivity 45-75 days with 15-day extension; diligence 45-60 days; close 75-120 days from LOI (SBA deals 60-90 days after commitment). Binding only: exclusivity, confidentiality, expenses, governing law. Non-compete 5 years and 50-100 miles typical; sale-of-business covenants remain state-law enforceable (FTC rule vacated 2024, appeal dropped 2025-09-05; verify state). Transition 6-24 months consulting at defined pay. *Check:* every date has a calendar entry.
11. **Build the term matrix** and negotiation memo: for each term, our ask, their likely ask, fallback and walk-away, with the dollar value of each concession. Label `proposed`; counsel reviews binding provisions.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Valuation gap ≥ 0.5x EBITDA, concentration cause | Earnout on revenue or GP, 12-36 months, cap ≤ 30-40% of consideration |
| Seller leaves at close, no operating influence | Seller note with set-off or holdback, not an earnout |
| EV < USD 15-20M | Negotiated escrow 5-10% or note set-off rather than RWI |
| EV ≥ USD 25M with third-party diligence | Price RWI; seller exposure 0.5% EV |
| Top customer ≥ 25% | Earnout or price re-trade tied to retention |
| Seasonal NWC range ≥ 25% of average | Monthly peg |
| Exclusivity > 75 days | Require milestone dates and automatic expiry |
| "Price subject to QoE" | Reject; require the EBITDA basis and re-trade trigger |
| SBA with seller note | Model on full standby; counts ≤ 50% of injection |

### Secret CFO playbook additions
- **Conditional LOI discipline.** Respect the process letter; reduce conditionality at each stage; move funding to binding commitment letters by the final LOI; state the EV-to-equity mechanics (debt, debt-like items, cash, peg). Treat deferred revenue as debt-like or working capital depending on churn and renewals; facilities that survive change of control (floorplan, revolver) are debt-like. Normalise the peg only for conditions existing at closing. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#four-stage-buy-side-process), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#ev-to-equity-bridge-and-working-capital-peg)

## Formulas

- Cash to sellers at close = EV − Indebtedness − Seller transaction expenses + Cash ± (Estimated NWC − Peg, outside the collar) − Indemnity escrow − Adjustment escrow − Seller note − Rollover value
- Earnout potential % = max earnout ÷ closing payment
- RWI cost = premium + underwriting fee + surplus lines tax + broker fee; premium = limit × rate on line
- RWI retention = % × EV
- SBA injection credit from seller note ≤ 50% × (10% × total project cost)
- Gap in turns = (Seller ask − Buyer value) ÷ Adjusted EBITDA

**Worked example** (USD K, EV 12,000, Adjusted EBITDA 2,000 → 6.0x) [Calc]:

| Line | USD K |
|---|---|
| EV | 12,000 |
| Less indebtedness | (1,900) |
| Less seller transaction expenses | (350) |
| Plus cash | 500 |
| NWC estimated 1,090 vs peg 1,170 | (80) |
| **Pre-escrow equity price** | **10,170** |
| Indemnity escrow, non-RWI, 10% × EV | (1,200) |
| Adjustment escrow, 1% × EV | (120) |
| **Cash to sellers at close** | **8,850** |

RWI test at EV 12,000: limit 1,200 (10% of EV); premium 3.25% × 1,200 = 39.0; underwriting fee 45 [Est]; surplus lines tax 4% × 39.0 = 1.6 [Est]; total 85.6 before broker fee and extra third-party diligence, or 7.1% of the limit. RWI would cut seller exposure from 1,200 (10% escrow) to about 60 (0.5% × 12,000). EV 12,000 is below the USD 15-20M line, so propose a 5% negotiated escrow (600) or note set-off and keep RWI as a trade the seller can buy. Earnout: seller asks 7.0x, buyer value 6.0x; gap 1.0x × 2,000 = 2,000, so earnout up to 2,000 = 16.7% of the 12,000 closing payment, inside the SRS Acquiom median of 34%.

## Deliverable

1. **Headline:** `Offer USD 12.0M EV (6.0x USD 2.0M Adjusted EBITDA, TTM Q3 FY26), cash to sellers at close USD 8.85M; up to USD 2.0M earnout on 24-month gross profit; 5% indemnity escrow.`
2. Term matrix: term | our draft | seller's likely ask | fallback | dollar value | owner.
3. Consideration and funds table (cash, note, rollover, earnout, escrows).
4. NWC exhibit and definitions schedule (Indebtedness, Cash, Transaction Expenses, Accounting Principles).
5. Earnout worked example (miss/mid/max) and dispute mechanism.
6. RWI vs escrow comparison and SBA overlay if relevant.
7. Counsel flag list. Everything labeled `proposed`.

## Red flags

- NWC undefined or "to be agreed"; debt-like items left to SPA drafting.
- Earnout on EBITDA with no overhead-allocation definition; seller loses control of the lever it is paid on.
- Exclusivity > 75 days without milestones; financing contingency waived without committed financing.
- Seller refuses document access; seller note payments scheduled while SBA standby is required.
- Peg set from a low-NWC period; closing statement principles differ from peg principles.

## Common mistakes

- Treating the LOI as non-binding on economics and then discovering the definitions anchor the SPA.
- Copying RWI economics from large deals into a USD 10M deal.
- Using an earnout with a seller who exits at close, which guarantees a dispute.
- Counting the earnout as price in the multiple quoted to the IC.
- Forgetting that earnouts and seller notes are debt-like in the lender's covenant definitions (`covenant-compliance-tracker`).

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Pre-IOI | Range and structure | CFO and deal lead |
| LOI draft (day 0) | Term matrix, definitions | CFO; counsel reviews |
| After QoE draft (exclusivity week 4) | Update peg, debt-like, indemnity | CFO |
| SPA drafting | Definitions handed to counsel | CFO; legal sign-off |

## Sources

- SRS Acquiom M&A Deal Terms Study 2025 and 2026 editions (srsacquiom.com); DealLawyers and Fasken summaries (2026); Seyfarth Middle Market M&A SurveyBook (2026); ABA Private Target Deal Points Study.
- Hub International 2026 transactional risk briefing; Lockton Transaction Liability Market Update 2025; Marsh via Insurance Business (2025).
- SBA SOP 50 10 8, Procedural Notice 5000-872764, Information Notice 5000-880695 (SOP 50 10 8.1), SBA news release 26-69.
- FTC final rule removing the Non-Compete Clause Rule, 91 FR 6507 (Feb. 12, 2026); FTC press release 2025-09 "Files to Accede to Vacatur of Non-Compete Clause Rule" [unverified at primary source]; Ryan LLC v. FTC.
- ASC 805-30-25-5, 805-10-55-25; IRC 351, 453, 483, 721, 1274. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
- Research: `research/03-mna.md` §2.4. Verify current: RWI minimums, earnout dispute rates.
