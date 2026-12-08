---
name: lease-vs-buy-and-sale-leaseback
description: >-
  Decides lease versus buy versus finance for equipment and real property on an after-tax NPV basis, with the ASC 842
  classification and the balance-sheet and covenant effects, the tax characterization (true lease versus conditional
  sale, Rev. Proc. 2001-28 guidelines), the bonus-depreciation and §179 benefit after OBBBA, and sale-leaseback
  economics including the ASC 842-40 failed-sale test and §1245 recapture. Use when a user says "lease or buy",
  "equipment financing", "sale-leaseback", "finance lease or operating lease", "does a lease hide debt", "bonus
  depreciation on a purchase", "§179 this year". Not for the lease accounting memo itself (technical-accounting-memo),
  depreciation schedules (fixed-asset-tax-depreciation) or choosing the debt facility (debt-financing-selector).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, business-case-evaluator, fixed-asset-tax-depreciation, debt-financing-selector, covenant-compliance-tracker, cost-of-capital, technical-accounting-memo]
  feeds: [debt-financing-selector, covenant-compliance-tracker, annual-budget, scenario-stress-test, lender-reporting-package, board-pack-builder, year-end-tax-close]
---

# Lease vs Buy and Sale-Leaseback

Produces the financing decision for an asset: the after-tax net present value of each route (pay cash, borrow to buy, lease), the ASC 842 classification and what it does to the balance sheet and the covenant ratios, the tax treatment each route needs to be respected, and, where cash is the goal, the cost of a sale-leaseback including its tax bill. Audience: CEO, CFO, lender (covenants), auditor (classification), CPA (tax characterization). The governing principle: **decide whether to buy the asset on the project case first, then choose the cheapest financing after tax, and read the covenant definition before the accounting label.** A lease changes who carries the residual and how the liability is reported; it does not make the obligation disappear.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to asset financing. Lenses firing by default: cash and capital, tax, risk and controls. Pricing and people lenses are omitted: the choice does not change what the customer pays or who owns a metric.

- **Project first, funding second.** If the machine does not clear the hurdle on its own cash flows, no lease rescues it; run the business case, then compare financing. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leases-are-debt-project-first-funding-second))
- **Discount at the after-tax cost of the debt you are replacing.** A lease is a secured loan with a residual option; compare it with borrowing, not with the equity hurdle. The after-tax rate is the pre-tax rate times (1 - tax rate). ([FW](../../resources/secret-cfo/FRAMEWORKS.md#discount-rate-higher-of-marginal-cost-and-post-raise-wacc))
- **Cash timing and covenant timing differ from the P&L.** Bonus depreciation moves tax cash to year 1; a lease moves EBITDA down and lease liabilities into or out of debt, depending on the credit agreement; run both before the year-end close. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))
- **Tax lens: who owns the asset for tax decides who deducts.** A true lease gives the deduction of rent to the lessee and depreciation to the lessor; a lease that is a conditional sale gives depreciation to the lessee. Bonus depreciation after OBBBA is 100% for qualified property acquired after 19 January 2025, so a purchase often beats a lease for a taxpayer with taxable income to use it. State rates and conformity are inputs, not assumptions. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Refuse leases that hide debt.** If the only reason for the lease is the covenant ratio or the headline leverage, say so, and show the ratio on the lender's definition and on an all-in basis. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leases-are-debt-project-first-funding-second))
- **One-way door.** A sale-leaseback sells the asset and its future; a purchase option at a price fixed above fair value turns the sale into a financing. Stage with the lender and auditor before the signature. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))

## When to use / when not

| Use | Route instead |
|---|---|
| Equipment: pay cash, borrow, or lease | Whether to buy the asset at all → `business-case-evaluator` |
| Sale-leaseback of equipment or a building | Full ASC 842 memo, journal entries, disclosures → `technical-accounting-memo` |
| Effect on covenants and leverage | Covenant tracking and cure → `covenant-compliance-tracker`, `debt-financing-selector` |
| Bonus depreciation or §179 election for the purchase | Depreciation schedules, cost segregation → `fixed-asset-tax-depreciation` |
| "Does the lease hide debt?" | Capital structure and hurdle rate → `cost-of-capital`, `holdco-capital-allocation` |
| Year-end purchase to use the deduction | Year-end tax planning → `year-end-tax-close` |
| Vehicles, fleets, passenger autos | §280F limits → `fixed-asset-tax-depreciation` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Asset: cost, FMV, expected useful life, expected residual at lease end, specialized or standard | Vendor quote, appraisal | Yes | STOP. |
| Lease quote: term, payments (advance or arrears), purchase option price, residual guarantee, early-termination, maintenance | Lessor | Yes | STOP; request in writing. |
| Loan quote: rate, term, amortization, down payment, fees, covenants | Bank | Yes | Use the current facility's marginal rate `[Est]` and flag. |
| Tax: federal and state rates, taxable income expected this year and next, NOLs, state conformity to bonus | CPA, `client-context-setup` | Yes | Use 21% federal plus the state rate net of federal benefit `[Est]`; flag. |
| Credit agreement: definition of Indebtedness, EBITDA, Consolidated Lease Obligations, frozen GAAP clause, capex covenant | Lender documents | Yes | STOP for the covenant step. |
| Place-in-service date, written contract date (acquisition date for bonus) | Vendor | Yes for tax | Ask; bonus applies to property acquired after 19 January 2025. |
| Sale-leaseback only: tax basis, book NBV, FMV, repurchase option terms, lease term, related-party facts | Fixed asset register, appraisal | Yes | STOP. |
| Maintenance, insurance and tax burden by route | Quotes | Preferred | Treat as equal across routes and say so. |

If `clients/<client>/CLIENT.md` is absent, ask: (1) is the company a taxpayer with income to absorb a USD 400,000-class deduction this year; (2) what do the covenants measure; (3) how long will the asset be used; (4) is cash or covenant headroom the constraint; (5) who signs for the lender.

## Procedure

**Model routing:** Steps 2-5 (NPV, covenant arithmetic, amortization tables) are mechanical: script or Haiku subagent into a workbook. Steps 1, 6-9 (decision frame, classification judgment, characterization, sale-leaseback test, recommendation) need judgment: top model.

1. **Frame the decision.** The asset need, the expected use period, the options (cash, loan, finance lease, operating lease, vendor financing, do nothing), the decider and the date (placed in service before 31 December to claim the 2026 deduction). *Check:* the project clears the hurdle before financing is compared.
2. **Set the discount rate.** After-tax cost of debt = pre-tax borrowing rate x (1 - tax rate). With 7.5% and a 25% blended tax rate `[Est]`: 7.5% x 0.75 = 5.625% [Calc]. *Check:* the rate source and the tax rate are on the model; a sensitivity at +/-1.5 percentage points is shown.
3. **Build each route's after-tax cash flows** by year (Formulas). Buy with cash: outlay, tax shield on bonus depreciation or MACRS, after-tax residual. Borrow: payments less tax shield on interest and depreciation. Lease: payments less the tax shield on rent. Put shields at the end of the tax year in which they arise. *Check:* the loan schedule ties to the quote; each route's cash flows sum to the same pre-tax asset cost less residual.
4. **Compute NPV and the breakeven residual.** Rank by NPV of net after-tax cost; solve for the residual at which buy equals lease. *Check:* NPV of the borrow route is within USD 1 of the buy route when the loan is priced at the discount rate (financing neutrality); a gap means a model error.
5. **Test the tax benefit is usable.** Bonus depreciation: 100% of adjusted basis for qualified property (§168(k)(1)(A)); the 100% rate applies to property acquired after 19 January 2025 (Pub. L. 119-21 §70301(c)(1)); used property qualifies if not used by the taxpayer before (§168(k)(2)(E)(i)). §179: 2026 limit USD 2,560,000 reduced dollar for dollar above USD 4,090,000 of §179 property placed in service (Rev. Proc. 2025-32 §4.24); the deduction is also limited to taxable income from the active conduct of a trade or business (§179(b)(3)(A)). Not usable by a noncorporate lessor of the property except in listed cases (§179(d)(5)). State conformity to bonus varies [unverified at primary source: state statutes not retrieved]. *Check:* taxable income is large enough, or the deduction becomes an NOL and its present value is cut.
6. **Characterize the lease for tax.** Rev. Proc. 2001-28 is advance-ruling guidance for leveraged leases and "do[es] not define, as a matter of law" a lease; use it as a checklist: lessor minimum unconditional at-risk investment of at least 20% of cost, no lessee right to buy below fair market value, no lessee-funded cost, and a reasonable estimate of remaining useful life at lease end of the longer of one year or 20% of the original life. A $1 buyout, a bargain purchase option, a term covering substantially all the useful life, or payments that repay the cost plus a market return make it a conditional sale: the lessee takes the depreciation and the "rent" is interest and principal. Case-law and revenue-ruling factors (Frank Lyon, Rev. Rul. 55-540) [unverified at primary source: opinion and ruling not retrievable from a primary host]. *Check:* the characterization is stated and the tax model follows it; counsel confirms any lease above USD 1,000,000.
7. **Classify under ASC 842 and show the balance sheet.** A lease is a finance lease if any of: ownership transfers; a purchase option is reasonably certain to be exercised; the term is a major part of remaining economic life (75% is a common threshold); the present value of payments and guaranteed residual is substantially all of fair value (90% is a common threshold); or the asset is so specialized it has no alternative use [unverified at primary source: FASB ASC 842-10-25-2 and 842-10-55-2 not accessible]. Otherwise operating. Lessee recognizes a right-of-use asset and a lease liability for both [unverified: ASC 842-20-25-1]. *Check:* each test is run with the numbers; the classification is signed by the controller and agreed with the auditor.
8. **Run the covenant arithmetic on the lender's definitions.** Compute leverage and fixed-charge coverage under each route: financed purchase and finance lease put the liability in debt and keep depreciation and interest below EBITDA; an operating lease puts rent in operating expense and reduces EBITDA, and the liability counts as debt only if the credit agreement says so or does not freeze GAAP. *Check:* the ratio is shown on the lender's definition and on an all-in basis (including operating lease liabilities); a route that passes only on the narrow definition is flagged.
9. **For a sale-leaseback, run the sale test and the cash cost** (see "Sale-leaseback"). **Recommend** one route, with confidence as a probability, the breakeven residual, and the trigger that reopens it (residual estimate falls below breakeven, rate moves 100 basis points, taxable income falls short). Run `deliverable-tieout-review` before it goes to the board or lender. *Check:* the verdict line, number, driver, confidence and trigger are present.

### Sale-leaseback

- **ASC 842-40 failed-sale test.** The seller-lessee accounts for a sale only if control of the asset transfers to the buyer-lessor under the revenue-recognition control criteria; a leaseback classified as a finance lease, or a repurchase option not at fair value, fails the sale; a failed sale is a financing, the asset stays on the books and the proceeds are a liability [unverified at primary source: ASC 842-40-25-1 to 25-3 not accessible]. If the price is above fair value the excess is a financing (ASC 842-40-30-1) [unverified at primary source]. *Check:* the repurchase option is at fair value at exercise, the leaseback is operating, and the price is within the appraisal range.
- **Tax cost of the sale.** Gain on equipment is ordinary income to the extent of prior depreciation (§1245(a)(1)): "the amount by which the lower of ... the recomputed basis of the property, or ... the amount realized, exceeds the adjusted basis of such property shall be treated as ordinary income". An asset expensed under bonus depreciation has a tax basis of zero, so the whole price is recapture. *Check:* the tax on sale is in the net proceeds before the cost of funds is computed.
- **Cost of funds.** Solve the internal rate of return of net proceeds (after fees and recapture tax) against lease payments and any repurchase price; compare with the marginal loan rate.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Buy NPV better than lease NPV, taxable income covers bonus or §179 | Buy (cash or loan); use the cheaper financing |
| Residual estimate below the breakeven residual | Lease: the lessor's residual risk is worth the premium |
| Taxable income would not absorb the deduction (NOL position) | Remove the tax benefit of bonus from the buy case and re-rank |
| Lease with $1 buyout or bargain option, or term near the asset life | Treat as a conditional sale: buy case with lease payments as debt service |
| Term at least 75% of remaining economic life, or PV of payments at least 90% of fair value (ASC thresholds, unverified) | Finance lease; liability counts as debt in most credit agreements |
| Specialized asset with no alternative use | Finance lease regardless of the other tests |
| Credit agreement counts operating leases as debt or does not freeze GAAP | Use the all-in ratio; the lease does not help the covenant |
| Covenant passes only if the operating lease is excluded and headroom under all-in basis is under 0.25x | Do not rely on classification; renegotiate the definition first |
| Sale-leaseback with finance leaseback or non-fair-value repurchase option | Failed sale: financing; no gain, no recapture benefit on book, cash is debt |
| Sale-leaseback of fully expensed equipment | Recapture at ordinary rates on the full price; compare after-tax proceeds with a secured loan |
| Implied sale-leaseback rate above the marginal secured loan rate by more than 150 basis points `[Est]` | Borrow instead unless the covenant or collateral position forces it |
| Lease above USD 1,000,000 or any related-party lessor | Counsel and auditor sign-off before signature |

## Formulas

- **After-tax rate** = pre-tax rate x (1 - tax rate).
- **NPV of net after-tax cost** = sum over t of cash flow(t) / (1 + after-tax rate)^t, outlays negative.
- **Buy-cash flows** = -cost at t=0; + cost x tax rate at t=1 (100% bonus); + residual x (1 - tax rate) at the sale date (basis zero, §1245).
- **Loan payment** = cost x r / (1 - (1 + r)^-n); interest tax shield = interest x tax rate.
- **Lease payment (annual, in advance)** = (cost - residual / (1 + r)^n) / (1 + sum of 1 / (1 + r)^k for k = 1 to n-1).
- **PV test** = PV of lease payments (at the lessee's incremental borrowing rate) / fair value.
- **Breakeven residual** = (lease NPV - (-cost + cost x tax rate / (1 + i))) / (( 1 - tax rate) / (1 + i)^n), i = after-tax rate.
- **Net sale-leaseback proceeds** = price - fees - (price - tax basis) x tax rate.
- **Leverage** = (debt + lease obligations counted under the credit agreement) / EBITDA.

**Worked example** (USD; C corporation, December FYE, equipment bought 2026-12; cost USD 400,000.00; 7-year MACRS property; 5-year horizon; blended tax rate 25% `[Est]`; borrowing rate 7.5%; after-tax rate 5.625% [Calc]; expected residual USD 100,000.00 `[Est]` sold at end of year 5; taxable income is large enough; tax shields at year end):

| Route | Cash flows (USD) | NPV of net after-tax cost (USD) |
|---|---|---|
| Buy with cash, 100% bonus | t0: -400,000.00; t1: +100,000.00 (400,000 x 25%); t5: +75,000.00 (100,000 x 75%, basis zero) | **-248,279.12** |
| Borrow 400,000.00 at 7.5% over 5 years, 100% bonus | Annual payment 98,865.89; interest tax shield each year; year 1 net +8,634.11 (100,000.00 bonus shield less 98,865.89 plus 30,000.00 x 25%) | **-248,279.12** (equal, as it must be: loan priced at the discount rate) |
| True lease, 5 payments of 76,000.00 in advance | t0 to t4: -76,000.00; shields +19,000.00 at t1 to t5 | **-260,767.19** |
| Buy with cash, no bonus (7-year MACRS, half-year) | Shields 14.29%, 24.49%, 17.49%, 12.49%, 8.93% of cost x 25%; residual taxed on gain over basis 89,240.00 | **-258,835.54** |

Lease build [Calc]: annuity-due factor at 7.5% over 5 years = 1 + 1/1.075 + 1/1.075^2 + 1/1.075^3 + 1/1.075^4 = 4.3493. PV of the 100,000.00 residual at 7.5% = 69,655.86. Payment = (400,000.00 - 69,655.86) / 4.3493 = 75,952.94, quoted at 76,000.00 `[Est]`. PV of payments at 7.5% = 330,548.80 = 82.6% of fair value, below 90%. Term 5 years / life 7 years = 71.4%, below 75%. With no purchase option reasonably certain and no specialized asset, operating lease under the thresholds (unverified). Total rent 380,000.00; after tax 285,000.00.

Result [Calc]: buying beats leasing by 248,279.12 vs 260,767.19 = **USD 12,488.07 of present value** because the 100% bonus pulls USD 100,000.00 of tax cash into year 1. **Breakeven residual = USD 78,108.90** [Calc]: -400,000.00 + 100,000.00 / 1.05625 + R x 0.75 / 1.05625^5 = -260,767.19, so R = 78,108.90; below that residual the lease wins. Without bonus depreciation, buying costs USD 258,835.54, only 1,931.65 better than leasing: the tax law drives the answer more than the lessor's rate.

Balance sheet and covenants [Calc] (operating classification; EBITDA before the asset USD 3,000,000.00; debt USD 6,000,000.00 before the asset): right-of-use asset 330,548.80 at commencement; lease liability 254,548.80 after the day-1 payment (unverified measurement rule); operating lease expense 76,000.00 a year straight-line, which reduces EBITDA.

| Route | Debt (USD) | EBITDA (USD) | Debt / EBITDA |
|---|---|---|---|
| Base, no asset | 6,000,000.00 | 3,000,000.00 | 2.000x |
| Borrow 400,000.00 and buy | 6,400,000.00 | 3,000,000.00 | 2.133x |
| Operating lease, liability excluded by the agreement | 6,000,000.00 | 2,924,000.00 | 2.052x |
| Operating lease, liability counted as debt | 6,254,548.80 | 2,924,000.00 | 2.139x |

On an all-in basis the lease is no better than the loan (2.139x vs 2.133x). Headroom gained by excluding the operating liability is 0.087x of leverage, bought at USD 12,488.07 of present value.

Sale-leaseback of the same machine after two years [Calc]: price 360,000.00 (FMV), fees 6,000.00, book NBV 280,000.00, tax basis 0. If the sale qualifies, book gain 80,000.00; tax: §1245 recapture 360,000.00 x 25% = 90,000.00, so net cash 354,000.00 - 90,000.00 = **264,000.00**. Leaseback 36 months at 6,900.00 a month with a repurchase option at fair value (estimated 180,000.00 at month 36 `[Est]`): the implied pre-tax cost is **9.07% nominal (9.46% effective)** [Calc], about 1.6 points above the 7.5% loan, before the recapture tax. If the repurchase option is a fixed price above fair value or the leaseback is a finance lease the sale fails: no gain, the 360,000.00 is a liability, and the asset stays on the books.

## Deliverable

1. **Verdict line first:**
   > `Buy the USD 400,000.00 machine with the 7.5% loan: after-tax NPV cost USD 248,279.12 against USD 260,767.19 to lease, a USD 12,488.07 advantage that holds while the residual stays above USD 78,108.90 and taxable income absorbs the USD 100,000.00 year-1 bonus shield. Confidence 75%. Reopen if the residual estimate falls below USD 78,100 or the rate moves 100 basis points. Placed in service by 31 December 2026.`
2. **Route table:** cash flows by year, NPV, breakeven residual, sensitivity to rate and residual.
3. **Tax characterization and benefit:** true lease or conditional sale, bonus or §179, taxable-income capacity, state conformity.
4. **Accounting and covenant page:** classification tests with numbers, balance-sheet entries `proposed`, leverage and coverage on the lender definition and all-in.
5. **Sale-leaseback page (if applicable):** sale test, recapture, net proceeds, implied rate.
6. **Not checked:** e.g., "ASC text not retrievable", "state conformity not confirmed", "lessor residual guarantee terms not received".
Files: `Lease-vs-Buy-Model.xlsx` (formulas live). Labeled `proposed`. House style applies.

## Red flags (failure modes)

- Choosing the lease because the covenant passes only on the narrow definition of debt.
- A lease whose PV of payments is just under 90% of fair value, or a term just under 75% of life: the structure was shaped to the test.
- No bonus or §179 capacity (NOL) but a buy case that counts the tax shield.
- A sale-leaseback of expensed equipment priced as if the sale were tax-free.
- A purchase option at a fixed price above fair value, or any related-party lessor, in a sale-leaseback.
- Comparing lease payments with loan payments without the tax shields, the residual and the maintenance.
- Using the equity hurdle rate to discount a financing choice.

## Common mistakes

- Comparing the lease's total payments with the loan's total payments instead of NPV after tax.
- Treating the lease classification as a covenant outcome without reading the credit agreement.
- Ignoring that bonus depreciation applies by default; an election out is needed to change it.
- Putting the tax shield in the wrong year (placed in service, not payment date).
- Forgetting §1245 recapture on sale of equipment that was fully expensed.
- Forgetting that the §179 dollar limit is reduced above the investment threshold and that the deduction cannot exceed business taxable income.
- Using the 2026 §179 amounts for a purchase placed in service in 2027 (2027: USD 2,640,000.00, reduced above USD 4,230,000.00, Rev. Proc. 2026-35).

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Per asset above the capex threshold | Route comparison and covenant check | FP&A; CFO signs |
| 30 days before year end | Placed-in-service list for bonus and §179, taxable-income capacity | Controller; CPA |
| At signature | Classification memo, lender consent where required | Controller; counsel |
| Quarterly | Lease liability roll-forward and covenant calculation | Controller |
| Annual | Discount rate, tax rate and residual assumptions refreshed | CFO |

## Sources

All verified 2026-12-08 at the primary source; log in `verification/benefits-lease-bonus-results.jsonl`.
- IRC §168(k), §179, §1245 (release point 119-154), https://uscode.house.gov; Pub. L. 119-21 §70301(c)(1) (note to §168).
- Rev. Proc. 2025-32 §4.24 (2026 §179), https://www.irs.gov/pub/irs-drop/rp-25-32.pdf; Rev. Proc. 2026-35 §3.26 (2027), https://www.irs.gov/pub/irs-drop/rp-26-35.pdf.
- Rev. Proc. 2001-28, 2001-19 I.R.B. 1156 (leveraged lease guidelines), https://www.irs.gov/pub/irs-irbs/irb01-19.pdf.
- Open items tagged `[unverified at primary source]`: ASC 842-10-25-2, 842-10-55-2, 842-20-25-1, 842-40-25 and 842-40-30 (FASB codification and ASU PDFs not accessible), Frank Lyon Co. v. United States, 435 U.S. 561 (1978), Rev. Rul. 55-540, state conformity to bonus depreciation.
