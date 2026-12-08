---
name: ap-terms-and-early-pay
description: >-
  Builds the accounts-payable terms program: vendor segmentation, terms-vs-actual days paid, terms-extension asks,
  early-payment discount ROI (simple and compounded annualized), dynamic discounting and supply-chain-finance
  screening, virtual-card rebate net of surcharge and float, and duplicate-payment recovery. Use when a user says
  "stretch payables", "extend vendor terms", "2/10 net 30", "should we take the discount", "DPO", "virtual card rebate",
  "pay vendors later", or "supply chain finance". Not for running the payment batch (route to small-business:pay-the-bills),
  invoice coding (small-business:ap-processor), or vendor-master fraud controls (payment-fraud-controls).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, working-capital-diagnostic, cash-flow-model-builder, cost-of-capital, small-business:pay-the-bills]
  feeds: [working-capital-diagnostic, cash-flow-model-builder, spend-and-vendor-optimization, payment-fraud-controls, board-pack-builder]
---

# AP Terms & Early-Pay Program

Produces the AP terms matrix (vendor, spend, contractual terms, actual days paid, target terms, action), the early-pay discount ROI table, the payment-calendar policy, and the card-rebate net-benefit analysis. Audience: CFO, controller, AP lead, and the lender (DPO drift beyond terms is a liquidity signal).

The governing principle: **pay on the due date, not before, unless the annualized return on paying early beats the cost of the cash used.** Most AP leakage is paying 10-15 days early with no discount; the second most common is stretching beyond terms and losing discounts, getting credit-held, or damaging a critical supplier.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to payables terms. Lenses firing by default: cash and capital, value (terms as price), tax (timing), risk, people.

- **Test every discount at the cash low point.** The same 2/10 offer clears the hurdle when the revolver is drawn and fails when cash is idle at a lower yield; compare the annualized return to the marginal funding cost in the week the cash is needed, and re-run the test as the 13-week forecast moves. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#discount-rate-higher-of-marginal-cost-and-post-raise-wacc); [FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast))
- **A terms extension is a one-time release.** Moving weighted days paid out by ten releases one block of cash once, and it reverses if suppliers re-tighten or sales shrink; never build a recurring funding assumption on it, and show the reversal in the downside forecast. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#negative-working-capital-and-marginal-cash-economics); [FW](../../resources/secret-cfo/FRAMEWORKS.md#supplier-terms-and-ap-as-a-cash-symptom))
- **Value lens: terms are part of the price.** A supplier financing the business for 60 days will reprice, thin service or deprioritize it, so compare total landed cost, not unit price; for a critical single-source vendor the extension is bought with forecast and volume, not taken. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#procure-to-pay-discipline); [FW](../../resources/secret-cfo/FRAMEWORKS.md#supplier-terms-and-ap-as-a-cash-symptom))
- **Tax lens: payment timing moves deductions for cash-method clients.** Accelerating or deferring payment runs across year-end changes which year a deduction lands; confirm the client's method and route timing choices to `year-end-tax-close` or `tax-planning-meeting` before setting the calendar. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Pair DPO with the supplier-health measures.** An AP lead measured on DPO will stretch indiscriminately; add on-time-to-terms share for critical vendors, credit holds and supply interruptions to the scorecard, and name the owner who signs off any stretch on a vendor with no substitute. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#seven-lessons-on-managing-banks))
- **Supply-chain finance can hide debt from the lender.** Where terms stretch through a bank program, ask how the covenant's debt definition and the lender's own view treat the balance, and tell the lender before DPO moves, not after. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#receivables-finance-fit-guardrails-and-exit); [FW](../../resources/secret-cfo/FRAMEWORKS.md#leases-are-debt-project-first-funding-second))

## When to use / when not

| Use | Route instead |
|---|---|
| Vendor terms review and extension asks | Running the payment batch, approving bills → `small-business:pay-the-bills` |
| "Take the 2/10 discount?" | Coding and matching invoices → `small-business:ap-processor` |
| Card program rebate vs surcharge | Callback verification, positive pay, vendor-master changes → `payment-fraud-controls` |
| SCF / dynamic-discount offer from a bank or customer | Cash forecast of the payment calendar → `cash-flow-model-builder` |
| Renegotiating prices, not just terms | Price, consolidation, contract renewals → `spend-and-vendor-optimization` |
| DPO within the whole cycle | `working-capital-diagnostic` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| AP payment history, 12 months: vendor, invoice date, due date, paid date, amount, discount taken | ERP, Mercury/Ramp/bank payment files | Yes | STOP. Actual-days-paid cannot be computed from the AP aging alone. |
| Vendor master with contractual terms and discount terms | ERP, contracts | Yes | STOP for vendors without terms; list them. Do not assume net 30. |
| Annual spend by vendor and category | AP ledger | Yes | STOP. |
| Cost of capital for the cash used (revolver all-in, or opportunity yield on cash) | Credit agreement, `cost-of-capital`, treasury | Yes | Use the revolver rate and label `[Est]`. |
| Cash forecast and minimum-cash covenant | `cash-flow-model-builder` | Yes before recommending a discount program | Deliver ROI table only; mark liquidity check "Not produced". |
| Card program terms: rebate tiers, billing cycle, grace days, surcharge policy | Issuer agreement | Yes for the card analysis | STOP card section. |
| Vendor criticality (single-source, strategic, commodity, tail) | Ops head | Preferred | Segment by spend only and flag. |
| Government subcontract or construction flow-down terms | Contracts | If applicable | Ask. Prompt-payment clauses may cap how long you can hold sub payments. |

## Procedure

**Model routing:** Steps 1-3 (payment-history pulls, days-paid, ROI math) are mechanical: Haiku subagent or script. Steps 4-9 (segmentation judgment, negotiation positions, SCF screening, recommendations) need the top model.

1. **Reconcile spend.** AP-paid total over 12 months ties to the GL vendor-expense and COGS accounts within USD 1 or within 0.1% (state which). *Check:* unmatched payments (card, manual wires) listed.
2. **Compute days paid by vendor.** Days paid = paid date − invoice date; also days beyond terms = paid date − due date (negative = early). Weight by USD. *Check:* weighted average reproduces the company DPO within 1 day when computed on the same basis (`working-capital-diagnostic`).
3. **Find the leak and the risk, separately.**
   - Early with no discount: Σ over invoices of (days early × amount ÷ 365) = average cash trapped; × cost of capital = annual cost of paying early.
   - Late: count and USD beyond terms; late fees; vendors that have placed credit holds or moved to prepay.
   *Check:* both lists are ranked by USD and carry the vendor's criticality tag.
4. **Segment vendors** into critical single-source, strategic, commodity, tail (<USD 10K/yr). Rules:
   - Critical single-source: never stretch beyond terms. Terms extension only by agreement, usually in exchange for volume or forecast sharing.
   - Commodity/tail: move to due-date payment immediately; consolidate payment runs.
   - Top 20 vendors typically hold ~80% of spend `[Est]`: negotiate these first.
5. **Evaluate every discount offer** with the ROI test (Formulas; table in `references/early-pay-math.md`). Take it if annualized return (compounded, to compare with an effective cost of debt) exceeds the cost of the cash used AND the cash does not breach the forecast minimum. If the revolver is the funding source, compare against the revolver rate. *Check:* decision logged with the vendor, invoice, discount USD, days accelerated, annualized %, and funding source.
6. **Negotiate terms on the top vendors.** Ask net 45/60, or pay-by-card to gain 25-55 days of float. Offer in exchange: volume commitment, forecast sharing, payment reliability (a guaranteed payment date), a longer contract. Do not unilaterally stretch past terms: risks are credit holds, loss of discounts, supply interruption, vendor insolvency among small suppliers, and prompt-payment obligations on government and construction flow-down (Prompt Payment Act, 31 U.S.C. §3901 et seq.; FAR 52.232-27 for construction; state prompt-pay statutes). *Check:* every extension is documented in the vendor master with the signed terms, not an email.
7. **Screen dynamic discounting and supply-chain finance (SCF).**
   - Dynamic discounting: sliding scale (e.g., 0.05%/day accelerated); same ROI test per invoice.
   - SCF: a bank pays suppliers early at the buyer's credit; buyer extends terms. Watch: lenders may classify SCF obligations as debt in covenant definitions (check `covenant-compliance-tracker`); buyers disclose program terms, outstanding obligations and annual roll-forward (ASC 405-50, ASU 2022-04; roll-forward effective for fiscal years beginning after 15 Dec 2023; verify current); rating agencies and auditors scrutinize extensions beyond roughly 90-120 days (practitioner view `[Est]`). [unverified at primary source: fasb.org not reachable from this environment]
8. **Card program analysis.** Net benefit = rebate + float value − any supplier surcharge passed through − fees (Formulas). Realized rebate depends mostly on how much AP the suppliers will accept on card, not the headline rate (`references/early-pay-math.md` has the ranges). Exclude vendors that surcharge above the rebate. Card payments are generally excluded from the payer's 1099-NEC/MISC reporting because the card network reports on Form 1099-K; route the reporting check to `tax-compliance-calendar`. *Check:* card spend stays inside the credit line with a full-balance-paid-monthly rule; interest on a carried balance wipes out the rebate.
9. **Controls and recovery.** Three-way match; duplicate-payment detection (recoveries typically 0.1-0.5% of spend `[Est]`; run a vendor/amount/date and fuzzy-invoice-number test over 24 months); callback verification on any bank-detail change; segregation of duties; positive pay (`payment-fraud-controls`). *Check:* duplicate test covers 24 months and lists recovered USD as `proposed` until the vendor credit or refund is received.
10. **Publish the payment calendar policy** (proposed): payment runs 1-2× per week aligned to the cash forecast; release on due date minus bank float days; early release only with a logged discount or critical-vendor exception. Execution through `small-business:pay-the-bills`. Nothing is paid, changed in the vendor master or sent to a vendor without approval.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Discount annualized (compounded) > revolver rate + 3 points and cash is available | Take it; automate in the payment run |
| Annualized discount between revolver rate and +3 points | Take it only if the revolver is undrawn and the minimum-cash test passes |
| Annualized discount < cost of capital | Decline; pay on due date |
| Vendor offers 1% for paying 10 days early on net 30 (18.4% simple) and the revolver costs 8% | Take it |
| Paying vendors ≥7 days early with no discount | Fix within 30 days: release on due date |
| Vendor wants card and surcharges more than the rebate you earn | Pay by ACH |
| Extension request on a critical single-source vendor | Offer volume or forecast; do not stretch unilaterally |
| Program extends terms beyond ~90 days via SCF | Check covenant debt definition and ASC 405-50 disclosure; involve auditor [unverified at primary source: fasb.org not reachable from this environment] |
| Tail vendors (<USD 10K/yr) number over 40% of vendor count | Consolidate and card-pay; route to `spend-and-vendor-optimization` |
| Duplicate payment found | Recover by credit memo or refund; root-cause the control failure |
| DPO above the weighted contractual terms | Treat as stretching. Quantify credit-hold and late-fee exposure. |

## Formulas

- **Simple annualized return of a discount** = d ÷ (1 − d) × 365 ÷ (net days − discount days). 2/10 net 30: 0.02 ÷ 0.98 × 365 ÷ 20 = **37.2%**.
- **Compounded annualized return (effective annual rate)** = (1 + d ÷ (1 − d))^(365 ÷ (net days − discount days)) − 1 = **44.6%** for 2/10 net 30. Use compounded when comparing with an effective annual borrowing rate; use simple when comparing with a nominal rate. State which.
- **360-day convention** (common in banking): 0.02 ÷ 0.98 × 360 ÷ 20 = 36.7%. Do not mix with 365.
- **Terms extension value** = Δ DPO days × annual COGS-and-purchases ÷ 365 (one-time cash); annual benefit = cash × cost of capital.
- **Cost of paying early** = Σ(days early × invoice amount ÷ 365) × cost of capital.
- **Card net benefit** = rebate % × card-paid spend + (average float days × card spend ÷ 365 × cost of capital) − surcharges − fees.
- **Duplicate recovery** = Σ duplicate invoices paid.

**Worked example** (USD, FY26) [Calc]:

| Item | Value |
|---|---|
| 2/10 net 30 on a USD 100,000 invoice | Pay USD 98,000 on day 10 instead of USD 100,000 on day 30: discount USD 2,000 |
| Annualized | simple **37.2%**; compounded **44.6%** (revolver 9%: take it) |
| 1/10 net 30 | simple 18.4%; compounded 20.1% |
| 2/10 net 60 | simple 14.9%; compounded 15.9% (still above a 9% revolver) |
| Terms extension: COGS 20,000,000, +10 days DPO | 10 × 20,000,000 ÷ 365 = **USD 547,945** one-time; at 9% = **USD 49,315/yr** |
| Paid-early leak: USD 3,000,000/yr to vendors paid 12 days early, no discount | 12 × 3,000,000 ÷ 365 = USD 98,630 trapped; cost at 9% = **USD 8,877/yr** |
| Card: AP 12,000,000; 40% accepts card (managed enrollment) = 4,800,000 | Rebate 1.25% × 4,800,000 = **USD 60,000**; float 30 days: 30 × 4,800,000 ÷ 365 × 9% = **USD 35,507**; surcharge 0 [Est] → net **USD 95,507/yr** |

The card result depends on 40% acceptance and no surcharge: both are `[Est]` until supplier enrollment confirms them. If acceptance is 20% (self-service enrollment), the rebate halves to USD 30,000.

## Deliverable

1. **Verdict line first:**
   > `Paying 12 days early on USD 3.0M/yr of vendor spend traps USD 98,630 (USD 8,877/yr at 9%); due-date payment is the zero-consent fix. 2/10 net 30 discounts return 44.6% compounded: take all of them. Card program est. USD 95,507/yr net at 40% acceptance [Est].`
2. **AP terms matrix:** vendor | annual spend | segment | contractual terms | actual weighted days paid | days early/late | target terms | action | owner.
3. **Discount ROI table:** vendor, offer, USD discount, days accelerated, simple %, compounded %, funding source, decision.
4. **Card analysis:** acceptance by vendor, rebate, float, surcharge, net, risk.
5. **Payment calendar policy** (`proposed`).
6. **Duplicate-payment test results** with recovery status (`proposed` until cash is received).
7. **Not checked:** e.g., "Vendor contracts not read; terms taken from the vendor master", "Card acceptance unconfirmed".
Files: `AP-Terms-Matrix.xlsx` (formulas live). House style applies (currency/units/period; `[Data]`/`[Calc]`/`[Est]`; conclusion first).

## Red flags

- Paying net 30 vendors in 10 days with no discount.
- Taking the discount after the deadline; the vendor short-pays the invoice and a dispute starts.
- DPO stretched to cover a liquidity gap; vendors on COD or credit hold; critical vendor moved to prepay.
- Multiple vendor records for the same TIN; bank-detail changes without callback.
- Card balance carried with interest; rebate chased on vendors that surcharge.
- SCF extension to 120+ days with no covenant or disclosure review.
- Missing 1099 workflow after shifting vendors from ACH to card (card payments are generally reported by the network on 1099-K, not by you; confirm per vendor).

## Common mistakes

- Comparing a simple annualized discount return with an effective annual borrowing rate (use compounded, or compare like with like).
- Stretching the largest vendor first rather than the commodity and tail vendors where there is no relationship cost.
- Counting terms extension as permanent income. It is a one-time cash release; the annual benefit is interest saved.
- Treating a headline rebate as realized income without supplier acceptance data.
- Using the DPO ratio on total AP when the denominator includes payroll-like or non-vendor costs.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Weekly | Payment run: due-date release, discount captures | AP lead prepares; controller approves; executed via `small-business:pay-the-bills` |
| Monthly | DPO by vendor class, % discounts captured, paid-early USD, card rebate | Controller; CFO reviews |
| Quarterly | Top-20 vendor terms review and extension asks | CFO |
| Annual | Card program re-bid, duplicate-payment sweep (24 months), SCF review | CFO; auditor informed of SCF |

## Sources

- FASB ASU 2022-04, Supplier Finance Programs (ASC 405-50): https://www.fasb.org — verify current effective dates. [unverified at primary source: fasb.org not reachable from this environment]
- Prompt Payment Act, 31 U.S.C. §§3901-3905, 3907 (§3906 repealed); FAR 52.232-27 (construction contracts): https://www.acquisition.gov
- Virtual-card rebate and acceptance ranges (vendor-sourced, Corpay, 2025): https://www.corpay.com/resources/blog/virtual-card-rebates — see `references/early-pay-math.md` for the verification note.
- IRS Form 1099-K / reporting of card payments: https://www.irs.gov (verify current instructions).
- Research corpus: `research/05-pricing-profit-wc.md` §2.13. Annualized discount math independently recomputed on 2026-12-07.
