---
name: debt-financing-selector
description: >-
  Matches a funding need (working capital, capex, refinancing, bridge, or business acquisition) to a debt instrument,
  sizes it on DSCR and leverage, normalizes competing offers to all-in cost, and builds the acquisition sources and uses
  with SBA 7(a), senior, unitranche, mezzanine, seller-note and equity layers. Use when a user says "how should we
  finance this", "SBA loan", "debt capacity", "sources and uses", "equity injection", "term sheet comparison", "venture
  debt", "revenue-based financing", "unitranche", or "refinance". Not for covenant testing (covenant-compliance-tracker),
  borrowing-base math (abl-borrowing-base), equity raises (equity-fundraising-playbook), or LOI price terms
  (loi-term-sheet-builder).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, cash-flow-model-builder, cost-of-capital, quality-of-earnings, lmm-valuation-and-normalization, scenario-stress-test]
  feeds: [covenant-compliance-tracker, lender-reporting-package, abl-borrowing-base, interest-rate-hedging, loi-term-sheet-builder, ma-tax-structuring, board-pack-builder]
---

# Debt Financing Selector

Produces one decision: which debt instrument(s) to raise, how much, from whom, and at what all-in cost, for an operating need or an acquisition. Output is a capacity test, a ranked instrument shortlist, a normalized term-sheet comparison, and (for deals) a sources and uses table. Audience: owner/CEO, board, prospective lenders, and the covenant tracker that inherits the signed terms. This skill merges the former `debt-financing-selector` and `deal-financing-structure`.

Principle: **match tenor to asset life, size to downside cash flow (not base case), and compare offers on all-in cost and covenant definitions, not headline rate.** Rates are always shown as a spread to a named index with an as-of date.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to debt selection. Lenses firing by default: cash and capital, tax, value (price vs debt capacity), people, risk.

- **Size to the downside liquidity, not the lender's maximum.** The lender's leverage cap is the lender's risk; size so the downside case holds minimum liquidity through 18 months at about 95% confidence, and treat the gap between that and the offered amount as unused capacity, not as a plan. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#liquidity-sizing-the-18--95-rule-and-armageddon-buffer); [FW](../../resources/secret-cfo/FRAMEWORKS.md#debt-capacity-by-four-credit-ratios))
- **Match the tenor to the cash need, one tranche at a time.** A revolver that funds the permanent working-capital floor is a refinancing risk disguised as flexibility; put the structural floor on term capital and the seasonal swing on the line. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#duration-matched-funding-and-the-eight-instruments); [FW](../../resources/secret-cfo/FRAMEWORKS.md#five-working-capital-shapes))
- **Tax lens: the after-tax cost and who deducts.** Compare offers on the cost after tax at the borrowing entity: whether interest is deductible there, whether fees amortize, whether a pass-through's owners can use the deduction; route to `ma-tax-structuring` and `tax-strategy-lens` (in build). ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Value lens: let debt capacity cap the price.** For an acquisition, compute the debt the downside cash flow supports first, then the price that fits with the equity available; stretching price to the lender's offer shifts risk to the equity and the personal guarantee. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#sources-and-uses-as-the-core-financing-document); [FW](../../resources/secret-cfo/FRAMEWORKS.md#management-buyout-structuring))
- **The borrower entity and guarantees are one-way doors.** Opco versus holdco borrower, cross-collateralization and a guarantee that does not burn off stay with the group for the loan's life; negotiate them before price, and plan the refinance well before maturity. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#refinancing-timing-and-readiness); [FW](../../resources/secret-cfo/FRAMEWORKS.md#refinancing-analysis-springing-maturity-oid-cash-floor))
- **The deal team's incentive is closing.** An advisor or broker paid on completion favours the offer most likely to close; put the five-year covenant outcome with a named owner (the CFO) and hand the signed definitions to the covenant tracker that same week. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#deal-team-model-and-advisor-management); [FW](../../resources/secret-cfo/FRAMEWORKS.md#advisor-conflict-clearance-and-warm-bench))

## When to use / when not

| Use | Route instead |
|---|---|
| New revolver, term loan, equipment line, SBA, venture debt, RBF, mezz, unitranche | Testing covenants on an existing facility → `covenant-compliance-tracker` |
| Acquisition capital stack and sources and uses | Borrowing base / availability on an ABL → `abl-borrowing-base` |
| Refinance trigger fired (see Decision rules) | Fixing or capping floating rate → `interest-rate-hedging` |
| Comparing 3-5 lender term sheets | Equity raise, SAFE, priced round → `equity-fundraising-playbook`, `equity-round-economics` |
| Debt capacity before an LOI | Seller-note, earnout, NWC peg wording in the LOI → `loi-term-sheet-builder` |
| Distressed lender negotiation | Forbearance, creditor hierarchy → `turnaround-cfo-playbook` |
| Hurdle rate of the debt vs equity | WACC and hurdle → `cost-of-capital` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Use of proceeds, amount, timing, repayment source | Client, `business-case-evaluator` | Yes | STOP. Ask. A loan with no stated repayment source is not sized. |
| TTM and 2 prior years financials; TTM EBITDA bridge | `close:*`, QBO/NetSuite | Yes | STOP and list missing periods. |
| 13-week cash forecast and 24-month base/downside | `cash-flow-model-builder`, `fpa-analyst` | Yes | STOP the sizing; offer a capacity-only screen labeled `[Est]`. |
| Existing debt schedule, liens, guarantees, covenants | Loan agreements, UCC search | Yes | STOP. Existing negative pledges can block new debt. |
| Entity type and owners (S-corp, LLC, holdco; each 20%+ owner) | `client-context-setup` | Yes for SBA | STOP for SBA; non-SBA proceeds. |
| Deal inputs: price, EBITDA/SDE basis, QoE status, seller-note proposal, rollover | `quality-of-earnings`, LOI | Yes for acquisitions | STOP. Do not size on seller-reported earnings. |
| Live Prime, SOFR, swap/Treasury quotes with date | WSJ/Fed H.15, CME Term SOFR, lender quote | Yes | Use the figures in `references/rates-2026.md` marked `[Est]` and state the as-of date. |
| Lender term sheets (3-5) | Banks, SBA lenders, non-bank | Required for step 6 | Run steps 1-5 only; mark comparison "Not produced". |

## Procedure

**Model routing:** steps 1, 4 (arithmetic), 6 (matrix population) and 9 are mechanical: script or Haiku subagent. Steps 2, 3, 5, 7, 8 are judgment (instrument fit, structural subordination, negotiation) and stay with the top model.

1. **Define the need.** Record amount, use, expected payback source, and drawdown timing. Classify: working-capital swing, growth capex, equipment, real estate, acquisition, refinancing, bridge. *Check:* a one-line need statement with a named repayment source and a date; recurring operating losses are flagged as "not financeable with term debt" unless the bridge targets a dated event.
2. **Match instrument to need (match principle).**
   - Seasonal or receivable-driven → revolver or ABL (`abl-borrowing-base`).
   - Equipment → equipment loan or lease over useful life.
   - Real estate/long-lived equipment → SBA 504 or CRE term loan (up to 25 years).
   - Acquisition or growth → term loan, SBA 7(a), unitranche, with seller note and equity.
   - Pre-profit venture-backed → venture debt sized to the last round.
   Instrument ranges are in the table below. *Check:* each need is mapped to one primary instrument and one fallback, with the reason.
3. **Capacity test on the downside case.** Compute CFADS = adjusted EBITDA − maintenance capex − cash taxes − NWC build − owner/manager replacement comp not already in EBITDA. Then:
   - Max debt (DSCR) = CFADS ÷ (target DSCR × annual constant); constant = 12·i ÷ (1 − (1+i)^−12n) for monthly pay.
   - Max debt (leverage) = band multiple × EBITDA (band table in `references/rates-2026.md`); never apply upper-middle-market multiples to LMM.
   - Rules: pro forma total leverage ≤3.5x for bank markets (≤4.5x with non-bank); DSCR ≥1.25x at base and ≥1.0x at a 20% EBITDA haircut; liquidity after funding ≥3 months of fixed charges.
   *Check:* three numbers per structure (DSCR base, DSCR at −20% and −30% EBITDA, total leverage), each [Calc].
4. **Size the capital stack (acquisitions).** Uses = price + fees (QoE, legal, RWI, lender, SBA guaranty fee) + NWC top-up + cash to balance sheet + financing costs. Sources = senior + seller note + rollover + equity (+ SBA). Seller notes: 10-20% of price, 5-7 years, 6-10% interest, subordinated, set-off for indemnity. *Check:* Sources = Uses to the dollar; every layer shows % of capitalization and cumulative multiple of EBITDA; no layer exceeds its band.
5. **SBA 7(a) screen (if applicable).** Run the eligibility and structure tests in `references/rates-2026.md` §SBA: size standard and affiliation (holdcos), US ownership, 20%+ owner guarantees, equity injection (10% for change of ownership, startups), seller-note standby, DSCR, term (10 years for acquisition, 25 for real estate), loan cap ($5M; $10M combined 7(a)+504 for loans numbered on/after 2026-07-04, Policy Notice 5000-879058), and the SOP in force for the loan-number date (50 10 8 before 2026-10-01; 50 10 8.1 on or after) [unverified at primary source: USD 10M combined 7(a)+504 limit, Policy Notice 5000-879058 and SOP 50 10 8.1 dates; sba.gov notices unreachable]. *Check:* each test shows pass/fail with the SOP section; any figure from secondary commentary is tagged `[Est]` until the SOP text is read.
6. **Collect and normalize offers.** Populate the term-sheet matrix (`references/term-sheet-matrix.md`) with 3-5 offers: amount, rate formula, floor, fees, collateral, guarantees, covenant definitions, reporting, restricted payments, dominion, MAC/MAE, defaults, cure rights, cross-default, change of control, prepayment. Compute all-in cost (Formulas). *Check:* every offer on one basis (annual %, IRR on cash flows) with fees amortized over expected life, not stated term.
7. **Negotiate the covenant package before price.** Targets: covenant cushion ≥25-30% to base case at closing; 2 equity cures in any 4 quarters (5 over life); defined add-backs with caps (non-recurring ≤10-15% of EBITDA); cash netting for leverage; MAE limited to ability to repay; unlimited S-corp/LLC tax distributions; capex basket with carry-forward; 30-day revolver clean-up; prepayment step-down 3/2/1 or none; 0% floor; guarantee burn-off after 24 months of compliance. *Check:* each ask is listed with the fallback and the cost of conceding.
8. **Structure and risk review.** Opco vs holdco borrower; structural subordination; cross-collateralization limits in a multi-entity group (model the consolidated group); floating-rate exposure above 50% of debt routes to `interest-rate-hedging`; tax distributions for pass-throughs; related tax structuring to `ma-tax-structuring`. *Check:* a one-page structure chart with guarantors and collateral by entity.
9. **Closing checklist and handoff.** Corporate authority, UCC and lien searches, control agreements (DACA), insurance endorsements (lender loss payee), landlord waivers, KYC/beneficial ownership, payoff letters, subordination/intercreditor, flood certificates, environmental and appraisal for real estate, field exam for ABL. After signing, load the covenant map into `covenant-compliance-tracker` and the reporting calendar into `lender-reporting-package`. **Stage only. Never sign, accept, or fund.** *Check:* every checklist line has an owner and date; handoff files listed.

## Instrument table

Typical LMM ranges, practitioner convention `[Est]`; show pricing as spread plus index, as-of date in `references/rates-2026.md`. Verify against live lender quotes.

| Instrument | Sizing | Pricing | Term | Key terms | Best for |
|---|---|---|---|---|---|
| Cash-flow revolver | 0.5-1.0x EBITDA or 10-25% of revenue | SOFR+2.25-4.0% (or Prime-based); unused 0.25-0.50% | 1-3 yrs | Leverage, FCCR/DSCR, 30-day clean-up | Seasonality, timing gaps |
| ABL revolver | 80-90% eligible AR; 50-65% inventory cost or 85% NOLV | SOFR+2.0-3.5% bank; non-bank materially higher | 2-5 yrs | Springing FCCR 1.0x at availability <10-12.5%; dominion; BBC | Asset-heavy, thin earnings |
| Senior term loan | 2.0-3.0x EBITDA | SOFR+2.5-4.5% | 5-7 yrs (10-25 amort for RE) | Leverage ≤3.0x, FCCR ≥1.15-1.25x | Equipment, buyouts |
| Unitranche | 3.0-5.0x total | SOFR+5.5-8.0%, OID 1-3%, call 102/101 | 5-6 yrs | Covenants 30-40% cushion | Sponsor-backed LMM |
| Mezzanine | to 4.5-5.0x total | 12-16% (cash 8-12% + PIK 2-4%) + warrants | 5-7 yrs bullet | Intercreditor | Price gap |
| SBA 7(a) | ≤USD 5M (13 CFR 120.151); guaranty 75% (>USD 150K) / 85% (≤USD 150K) (13 CFR 120.210) | Prime + max spread by size (see rates reference) | 10 yrs; 25 yrs with real estate (13 CFR 120.212) | 20%+ owner guarantees (13 CFR 120.160(a)); equity injection | Small acquisitions, owner-occupied RE |
| SBA 504 | 50% bank / 40% CDC / 10% borrower (+5% special-purpose, +5% new business; 13 CFR 120.910(a)); CDC debenture ≤USD 5M (USD 5.5M manufacturers/energy; 13 CFR 120.931) | CDC debenture fixed; bank portion market | 10/20/25 yrs | Job/public-policy goals | Real estate, heavy equipment |
| Venture debt | 20-35% of last equity round (sources range to 50%) or 3-6 months burn | Prime+2-6% (floors) or fixed ~9-14%; warrants 5-15% coverage; EOT fee 4-8% | 36-48 mo, 6-12 mo IO | MAC, investor-abandonment, minimum cash | VC-backed, pre-profit |
| RBF | 1-3 months revenue or 4-8% ARR | Factor 1.08-1.5x; APR 15-80%+ | 6-24 mo | Daily/weekly sweeps; stacking defaults | Short bridge, avoid dilution |
| Equipment finance | 80-100% of hard cost | Fixed ~ swap/Treasury + 2.5-5% | 3-7 yrs | PMSI on equipment; $1 vs FMV buyout | Machinery, vehicles |
| Seller note | 10-20% of price (to 30%) | 6-10% | 3-7 yrs | Subordinated; indemnity set-off; standby if SBA | M&A |

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Deal debt need ≤USD 5M, buyer is an individual or small holdco with liquid equity | SBA 7(a) first screen (10-year amortization, 10-15% down) |
| Holdco with platform, EBITDA >USD 3M | Conventional senior / unitranche / ABL; SBA only if affiliation and size tests pass |
| Mezz | Only where senior + seller note cannot bridge the price gap and equity IRR spread over mezz cost >8-10 points |
| Pro forma total leverage | ≤3.5x bank; ≤4.5x non-bank; above that, equity or earnout |
| DSCR | ≥1.25x base and ≥1.0x at −20% EBITDA; debt service >70% of CFADS is a red flag |
| Covenant cushion at closing | ≥25-30% (consistent with covenant-compliance-tracker Green ≥25% at closing) |
| Floating-rate debt >50% of total, or +200bp shock cuts FCCR below covenant | Route to `interest-rate-hedging` |
| Personal guarantees | Never from non-controlling owners; SBA requires 20%+ owners; seek burn-off |
| Refinance trigger (any one; identical to covenant tracker) | Maturity <12-18 months; cushion <15% for 2 quarters; leverage ≥0.5x below closing level for 2 quarters |
| Refinance economics | Proceed if payback <18 months: NPV of savings vs (prepay penalty + swap breakage + new fees + legal). SBA 7(a) prepay fee 5/3/1% in years 1-3 on terms ≥15 years, when prepayments exceed 25% of the highest balance (13 CFR 120.223; 15 U.S.C. §636(a)(4)(C)) |
| Lender count | Solicit 3-5 term sheets: relationship bank, regional bank, SBA preferred lender, non-bank |
| Cure and amendment pricing context | Amendment fee 10-50 bps plus 25-100 bps margin step-up when done pre-breach `[Est]` (from covenant tracker) |

### Secret CFO playbook additions
- **Covenant breakpoint.** Stress the plan until each covenant breaks, then ask management how likely that level is (a 1%, 5% or 40% answer changes the decision); check growth sensitivity, since ratios that work at one revenue level can cap growth at three times that. Price the flexibility premium against the chance it is used. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method)
- **Loan-to-own risk.** A special-situations lender can be a Trojan horse: the author's emergency loan at nearly 20% came with fixed and floating charges, share pledges, a cash sweep and aggressive covenants. Match facility to need (long senior for structural debt, revolver for seasonal, asset-backed for uncertain capex). (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#debt-stacking-lender-types-and-loan-to-own-risk)
- **Receivables finance test.** First ask why: timing (fits) or structural losses (does not). Fully annualised cost can be 2-3x a bank loan. Check stacked liens and MCAs, recourse and buy-back terms, and plan the exit to a bank line before signing. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#receivables-finance-fit-guardrails-and-exit)

## Formulas

- **Annual constant** (monthly pay) = 12·i ÷ (1 − (1+i)^−12n), i = annual rate ÷ 12. 10-year at 10.00% = 15.86%; at 9.75% = 15.69% [Calc].
- **Max debt (DSCR)** = CFADS ÷ (target DSCR × constant).
- **DSCR** = CFADS ÷ (cash interest + scheduled principal), including seller-note payments unless on full standby.
- **All-in annual cost** = IRR of cash flows: +net proceeds (after OID and closing fees), −interest, −principal, −fees, −end-of-term fee, −warrant cost (value at 1-3% of loan or Black-Scholes). Quote as annualized effective rate.
- **RBF effective APR** = IRR of the sweep schedule. Shortcut APR = (factor − 1) ÷ average life in years; 1.25x repaid evenly over 9 months: average life 4.5 months = 0.375 yr, shortcut 66.7%, true IRR (monthly compounding) 73.8% [Calc].
- **Equity injection** (SBA) = 10% × total project cost; standby seller note credit ≤50% of the injection.
- **SBA upfront fee** = tier % × guaranteed portion (tiers in rates reference).
- **Refinance payback (months)** = one-time costs ÷ (annual savings ÷ 12).

**Worked example: USD 4.00M acquisition, SBA 7(a), loan numbered after 2026-10-01** [Calc, Prime 7.00% `[Est]` as of 2026-12-07]:

| Item | Value |
|---|---|
| Purchase price | USD 4.00M |
| Fees (QoE, legal, RWI, lender) + NWC top-up | USD 0.15M + USD 0.10M |
| Total project cost (Uses) | **USD 4.25M** |
| Equity injection 10% | USD 0.425M; of which standby seller note max 50% = USD 0.2125M; cash equity USD 0.2125M |
| SBA 7(a) loan (Sources: loan 3.825 + seller standby 0.2125 + cash 0.2125) | **USD 3.825M** |
| Rate: Prime 7.00% + 2.75% (cap Prime+3.0% for >USD 350K) | 9.75%, 10 years, constant 15.69% |
| Annual debt service | 3.825M × 0.15692 = **USD 0.6002M** |
| CFADS required at 1.25x | USD 0.7503M; actual CFADS USD 1.00M → **DSCR 1.67x**; at −20% (USD 0.80M) **1.33x** |
| Upfront guaranty fee (guaranteed 75% = USD 2.869M): 3.5% × 1.0M + 3.75% × 1.869M | USD 0.1051M (2.75% of loan), included in fees if financed `[Est]` fee schedule; confirm FY2027 notice |
| Total leverage on EBITDA USD 1.40M | 2.73x |
| Max debt at CFADS USD 1.00M, DSCR 1.25x | 1.0 ÷ (1.25 × 0.15692) = USD 5.10M (binds at the USD 5M cap) |

Binding constraint: the seller-note standby cap (USD 0.2125M of the injection), not DSCR.

## Deliverable

1. **One-line verdict first:**
   > `Recommend SBA 7(a) USD 3.825M at Prime+2.75% (9.75% as of 2026-12-07 [Est]), 10-yr, DSCR 1.67x base / 1.33x at −20% EBITDA; binding constraint is the 5% standby-seller-note cap in the 10% equity injection. Fallback: senior term loan + 15% seller note at 3.0x.`
2. **Capacity table:** structure | debt USD | total leverage | DSCR base / −20% / −30% | liquidity after close | verdict.
3. **Sources and uses** (acquisitions) with % of capitalization and cumulative EBITDA multiple.
4. **Offer comparison matrix** (from `references/term-sheet-matrix.md`) with all-in cost and covenant-definition notes; ranked.
5. **Negotiation list:** ask, fallback, cost of concession, owner.
6. **Closing checklist** with owners; **handoff files** for the covenant tracker and reporting calendar.
7. Files: `Debt-Capacity-Model.xlsx` (formulas, not hardcodes) and `Term-Sheet-Matrix.xlsx`; labeled `proposed`.
8. **Not checked:** e.g. "SOP 50 10 8.1 text not read; DSCR and injection from secondary commentary".

House style applies: currency, units, period on every figure; [Data]/[Calc]/[Est]; conclusion first.

## Red flags

- MAC clause letting the lender call the line at discretion; investor-abandonment clause; confession of judgment.
- Rate floors above market; success fees on revolvers; prepayment fee on a change-of-control refinance.
- RBF stacking (loan-stacking default) or daily ACH sweeps on top of bank dominion.
- Cross-default or cross-collateral across unrelated affiliates; swap cross-default into the revolver.
- Seller-note payments not on standby when SBA credits it as injection; DSCR that relies on add-backs or projections.
- Debt service >70% of CFADS; floating debt >50% of total, unhedged.
- Sizing on seller-reported SDE or an EBITDA multiple applied to SDE (overstates value 20-60%, research `03`).
- Holdco debt guaranteed by every portfolio company without ring-fencing.
- Using a rate quote with no as-of date or index.

## Common mistakes

- Comparing headline rates and ignoring OID, unused fees, end-of-term fees, warrants and covenant definitions.
- Sizing to the base case; the lender and the covenant tracker will test the downside.
- Quoting SBA rules from the SOP in force at signing of the LOI, not the loan-number date; the SOP applies by loan-number date.
- Quoting the FY2026 guaranty fee schedule after 2026-10-01; the fiscal-year schedule in force at approval controls.
- Treating a seller note as free equity: only full-standby notes count toward the SBA injection, and only up to half of it.
- Forgetting 90-day aggregation of SBA loans to the same borrower and affiliates for guaranty and fee tiers.
- Ignoring that a negotiated covenant cushion of 10% will put the first quarter on Watch.
- Shopping to one lender; the relationship bank's first offer is rarely the best.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Before LOI / need date | Capacity screen | CFO |
| 6-10 weeks before funding | Term-sheet round and matrix | CFO prepares; CEO/owner decides; counsel reviews |
| Closing | Checklist; covenant map load | CFO; lender and counsel sign |
| Quarterly | Refinance-trigger scan (maturity, cushion, leverage vs closing) | CFO; fed by covenant tracker |
| Each October 1 | Refresh SBA SOP and fee notice for the new fiscal year | CFO / lender |

## Sources

- SBA SOP 50 10 8 (effective 2025-06-01) and SOP 50 10 8.1 (Information Notice 5000-880695; applies to loans numbered on/after 2026-10-01): sba.gov/document/sop-50-10. DSCR 1.25x and injection details for 8.1 verified only through secondary commentary (Lenders Cooperative, Piliero Mazza, Live Oak); read the SOP text before quoting [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, which the egress proxy blocks].
- SBA Policy Notice 5000-879058 and news releases 26-52, 26-69: USD 10M combined 7(a)+504 limit, effective 2026-07-04 [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, which the egress proxy blocks].
- SBA Information Notice 5000-872051 (FY2026 7(a) fees, effective 2025-10-01 to 2026-09-30). The FY2027 notice was not retrieved. Verify current. Statutory fee ceilings: 15 U.S.C. §636(a)(18); max rates 13 CFR 120.214(d); eCFR as of 2026-12-01.
- SBA Procedural Notice 5000-872764 (Sept 2025) and 5000-846607 (2023).
- FOMC statement 2026-10-28 (federal funds 3.75-4.00%); Prime is conventionally the top of the range + 3.00%. Verify live (WSJ Prime, CME Term SOFR).
- Research: `research/04-treasury-capital-risk.md` §2.5; `research/03-mna.md` deal financing and seller notes; LSTA, GF Data, Pepperdine PCMP for ranges `[Est]`.
- Detail tables: `references/rates-2026.md`, `references/term-sheet-matrix.md`.
