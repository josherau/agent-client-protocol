---
name: lmm-valuation-and-normalization
description: >-
  Values lower-middle-market targets and sellers: normalizes earnings to SDE or Adjusted EBITDA, defends or rejects
  add-backs, picks the right multiple base by buyer type and size band (GF Data, DealStats, BizBuySell), and triangulates
  market, income and buyer-return views. Use when a user says "what is this business worth", "SDE", "add-backs",
  "adjusted EBITDA", "multiple for a USD 3M EBITDA company", "broker valuation", "what will buyers reject". Not for the
  full diligence procedure (quality-of-earnings), LOI terms (loi-term-sheet-builder), a DCF or LBO model
  (financial-analysis:dcf-model, financial-analysis:lbo-model), or 409A or fairness opinions.
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, cost-of-capital, financial-analysis:comps-analysis, financial-analysis:lbo-model]
  feeds: [quality-of-earnings, loi-term-sheet-builder, acquisition-strategy-and-sourcing, exit-readiness-program, holdco-capital-allocation]
---

# LMM Valuation and Normalization

Produces a valuation memo for a target or for the client's own business: normalized earnings (SDE or Adjusted EBITDA) with each add-back rated, a multiple range tied to size and quality, a three-method triangulation, and a ceiling price from the buyer's required return. Audience: the deal team, investment committee, a seller deciding whether to engage a banker, or an SBA lender reviewing price.

The central rule: **multiple and earnings base must match.** An EBITDA multiple applied to SDE overstates value by the owner-replacement cost, 19% in the worked example below and commonly 20-60%.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to valuation. Lenses firing by default: value (quality of earnings), cash and capital, tax (after-tax proceeds), people (owner dependence), stakeholders.

- **Value rests on maintainable cash, not on the headline multiple.** Run the multiple on earnings after maintenance capex and a replacement-cost owner; a business whose reported EBITDA needs deferred maintenance to hit the number is worth the cash-adjusted figure, and the buyer's lender will test it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#valuation-with-maintenance-capex-adjusted-cash-flow); [FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda))
- **Rate each add-back by who would believe it.** An add-back a buyer's QoE team will not accept is not earnings; sell-side figures use the grade a skeptical buyer would assign, and dressing EBITDA before a sale shows up as a re-trade. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#refusing-fraudulent-addbacks); [FW](../../resources/secret-cfo/FRAMEWORKS.md#real-earnings-versus-exit-optics))
- **Timing vs performance in the base year.** A spike year, a customer win that is a one-off or a cost freeze before a sale is not run-rate; normalize to the recurring pattern and show the base-year bridge so a buyer does not do it for you and price the doubt. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check))
- **Value levers other than price.** Concentration, owner dependence and customer terms move the multiple more than a rounding of EBITDA; to raise value, list the fixes (contract renewals, a second manager, a diversified customer base) with the time and cash each needs and the value effect. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist))
- **Tax lens: value is what the owner keeps.** Convert the enterprise range to after-tax proceeds at the seller's actual entity type and basis; a lower headline price on a structure with better tax character can beat a higher price taxed as ordinary income. Route to `ma-tax-structuring`, `qsbs-1202-planning`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **State confidence as a range with a trigger.** Give the probability that value lands inside the range and the event (customer loss, margin slip) that reopens it; a point estimate hides the diligence risk the memo exists to size. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor))

## When to use / when not

| Use | Route instead |
|---|---|
| Quick valuation from a CIM, teaser or broker listing | Full diligence of earnings → `quality-of-earnings` |
| Defend or attack a seller's add-back list | Price and structure in the LOI → `loi-term-sheet-builder` |
| Seller asks "what is my company worth, and what would raise it" | 12-24 month exit plan → `exit-readiness-program` |
| Setting the price ceiling for a bid | Buy box, scoring, funnel → `acquisition-strategy-and-sourcing` |
| Hurdle and discount rates | `cost-of-capital` |
| Full models | `financial-analysis:dcf-model`, `lbo-model`, `comps-analysis` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Buyer type: individual operator / SBA, holdco, PE, strategic | User | Yes | STOP: the earnings base depends on it. |
| 3 years + TTM P&L, tax returns, owner comp detail (salary, taxes, benefits, perks) | Seller, QBO/NetSuite | Yes | STOP. Never value from one year or from the CIM recast alone. |
| Add-back list with support | Seller / banker | Yes | Treat every unsupported add-back as rejected. |
| Industry, NAICS, size (revenue, EBITDA), geography | CIM | Yes | Ask. |
| Customer concentration, recurring share, owner role | CIM, interviews | Yes for adjusters | Apply no premium, and say so. |
| Market data pull (GF Data, DealStats, BizBuySell, Pepperdine) | User subscription | Optional | Use `references/benchmarks.md` rows marked [Est] and label them; ask the user to supply the report. |
| Required return / hurdle | Client | Yes for the buyer's-view ceiling | Use `cost-of-capital`; else state a 20-25% levered IRR [Est]. |

## Procedure

**Model routing:** Steps 1-2 (extract P&L lines, tax-return reconciliation, formatting the bridge) are mechanical: script or Haiku subagent. Steps 3-8 (add-back judgment, multiple selection, triangulation, ceiling) need the top model.

1. **Choose the earnings base.**
   - SDE = pre-tax income + one owner's total comp (salary + payroll taxes + benefits) + interest + D&A + non-cash, one-time and discretionary items. Use when one owner-operator is "the job" and the buyer will work in the business (typically SDE below USD 1.0-1.5M).
   - Adjusted EBITDA = SDE − market replacement cost for the owner's role(s). Use when the buyer installs management (typically EBITDA above USD 1M) or is a holdco/PE.
   - *Check:* the memo states the buyer type, base and multiple type on its first line.
2. **Reconcile the starting point.** Tie reported pre-tax income to the tax return and to the books (Sch. M-1). *Check:* variance > 5% of pre-tax income is explained before proceeding.
3. **Normalize earnings.** Apply accepted add-backs and the deductions sellers forget, each with a support grade A (documented), B (corroborated), C (assertion). Accept A and B, reject C.
   - Add-backs buyers accept with support: excess owner comp, personal expenses, one-time legal and transaction costs, related-party rent to market, non-cash items, closed-operation losses, family members paid above job value.
   - Deductions buyers insist on: replacement management cost, owner under-paid (USD 60K owner salary), below-market related-party rent, deferred maintenance, non-recurring revenue (one project, PPP-era surge, ERC), lost customers pro forma, accrual corrections (early revenue, unrecorded liabilities), expensed-vs-capitalized, cash-to-accrual.
   - Rejected: add-backs without documents; run-rate or pro forma for unsigned contracts and hypothetical synergies; "one-time" items in 2 of 3 years; owner comp add-back with no replacement cost.
   *Check:* every line in the bridge has grade, evidence reference and an A/B/C decision.
4. **Grade the adjustment load.** Adjustment ratio = Σ adjustments ÷ reported EBITDA: < 10% clean; 10-25% normal; > 25% line-by-line proof; > 40% treat as a re-underwrite. Lenders and QoE firms commonly accept only 50-80% of seller adjustments on the first pass [Est]. *Check:* ratio and accepted share both reported.
5. **Select the multiple range.** Anchor to market data by size band: sponsor-backed deals average 7.2x TTM Adjusted EBITDA in 2025 across USD 10-500M TEV (GF Data) [unverified at primary source: gfdata.com not reachable]; smaller deals price lower; sub-USD 1M EBITDA Main Street deals price on SDE at roughly 2-3.5x [Est]. Quote the exact band from the client's pull. Apply adjusters (+0.5-1.5x recurring > 60%, concentration < 10%, management in place, growth > 10%; −0.5-1.5x owner dependence, top customer > 25%, cyclicality, declining revenue, weak reporting) and keep the net adjuster within ±1.5x of the band midpoint. *Check:* each turn of adjustment is attributed to a fact.
6. **Triangulate.** (a) Market multiples (above). (b) Income: capitalized cash flow or DCF with build-up discount rate (risk-free + equity premium + size premium + company-specific premium; typically 20-30% cost of equity below USD 10M EBITDA [Est]). (c) Buyer's view: the price that delivers the required levered IRR with achievable financing (`financial-analysis:lbo-model`). Take (c) as the ceiling and (a) as the anchor. *Check:* spread between methods stated; if > 25% investigate.
7. **Cash-adjusted earnings and payback.** Cash earnings = Adj. EBITDA − maintenance capex − cash taxes − capitalized software. Payback = EV ÷ cash earnings; services target ≤ 6-7 years. *Check:* EV ÷ FCF multiple shown beside EV ÷ EBITDA.
8. **Bridge to equity and hand off.** Equity = EV − net debt − debt-like items + excess cash (net debt per `quality-of-earnings`). Pass the normalized EBITDA and range to `loi-term-sheet-builder`, and the add-back list to `quality-of-earnings` as the starting management schedule.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Buyer is an individual or SBA operator, SDE < USD 1.0-1.5M | Value on SDE × SDE multiple |
| Buyer is a holdco or PE | Value on Adjusted EBITDA × EBITDA multiple, after replacement cost |
| Multiple applied to the wrong base | Finding: overstatement = replacement cost ÷ Adj. EBITDA |
| Adjustment ratio > 25% | Line-by-line proof; price the deal on accepted adjustments only |
| Top customer ≥ 25% of revenue | Discount 0.5-1.5x or shift value into an earnout (`loi-term-sheet-builder`) |
| Single-year EBITDA spike > 20% over prior 2-year average | Value on 3-year weighted or normalized average |
| Methods diverge > 25% | Re-check normalization before negotiating |
| Seller ask exceeds comps by ≥ 1 turn | Say so; show the buyer's-view ceiling |

Benchmarks and their source, year and verification status are in `references/benchmarks.md`. SBA lenders underwrite on QoE-derived earnings for acquisitions of USD 3M or more under SOP 50 10 8.1 (effective 2026-10-01, secondary sources; verify [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, blocked by the egress proxy]) so valuation should assume lender-basis EBITDA is the lower number.

## Formulas

- SDE = pre-tax income + owner total comp + interest + D&A + non-cash + one-time + discretionary
- Adjusted EBITDA = SDE − replacement management cost (fully loaded)
- EV = multiple × TTM Adjusted EBITDA (or 3-year weighted average if volatile)
- Wrong-base overstatement % = (SDE × m − Adj. EBITDA × m) ÷ (Adj. EBITDA × m) = replacement cost ÷ Adj. EBITDA
- Adjustment ratio = Σ adjustments ÷ reported EBITDA
- Cash earnings = Adj. EBITDA − maintenance capex − cash taxes
- Equity value = EV − net debt − debt-like + excess cash
- Capitalized cash flow value = next-year cash flow ÷ (discount rate − growth)

**Worked example** (USD K, TTM Q3 FY26) [Calc]: pre-tax income 640; owner salary 350 + payroll tax and benefits 40 = 390; interest 30; D&A 60; documented personal expenses 45; one-time legal 25.
SDE = 640 + 390 + 30 + 60 + 45 + 25 = **1,190**. Replacement GM fully loaded 190 → Adjusted EBITDA = **1,000**. Holdco buyer, band midpoint 4.0x → EV **USD 4,000K**. An operator buyer at 3.0x SDE pays 3,570. Applying 4.0x to SDE gives 4,760, an overstatement of 19.0% (190 ÷ 1,000). The seller also claims +300 run-rate for an unsigned contract (grade C, rejected): seller-claimed SDE 1,490 vs accepted 1,190. Adjustment ratio excluding structural owner comp: seller claim (45 + 25 + 300) ÷ 730 = 50.7% (re-underwrite zone); accepted (45 + 25) ÷ 730 = 9.6% (clean). The rejection alone removes 300 × 4.0 = USD 1,200K of price.

## Deliverable

1. **Headline:** `EV USD 4.0M (4.0x Adjusted EBITDA USD 1.00M, TTM Q3 FY26); range USD 3.5-4.5M; SDE USD 1.19M. Ceiling at 22% levered IRR: USD 4.3M.`
2. Normalization bridge: reported → each adjustment (grade, evidence) → SDE → Adjusted EBITDA; rejected items listed separately.
3. Multiple selection table: band, source, year, adjusters with facts.
4. Football field: market, income, buyer's-view; ceiling marked.
5. Sensitivity: EV vs multiple (±1x) and EBITDA (±10%, ±20%).
6. Equity bridge, and a "Not checked" list. House style applies; all outputs `proposed`.

## Red flags

- A recast with 30+ add-backs or adjustments > 25% of reported EBITDA.
- Same "one-time" item in multiple years; owner comp add-back with no replacement hire.
- EBITDA multiple on SDE; broker "multiples" quoted without a source or year.
- Single strong year after two weak ones; revenue from a PPP-era or one-time project.
- Related-party rent far from market; deferred maintenance; owner on salary far below market.

## Common mistakes

- Using a sponsor-deal multiple (GF Data, USD 10M+ TEV) for a USD 1M EBITDA business.
- Capitalizing a pre-tax figure that already includes an owner salary at zero.
- Forgetting that lenders haircut add-backs, so the price a lender will finance is lower than the price a seller wants.
- Treating the buyer's-view ceiling as the offer rather than the walk-away.

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Each target at screen (48 hours) and at IOI | Range valuation | Deal lead; CFO reviews |
| Pre-LOI | Refresh with QoE-adjusted EBITDA | CFO |
| Annual (own businesses) | Holdco mark / seller option value | CFO to `holdco-capital-allocation` |

## Sources

- GF Data (gfdata.com) via Mercer Capital Transactions Q4 2025 and ACG release "GF Data Releases Q4 2025 M&A and Leverage Reports"; Gulfstar Group middle-market commentary H1 2025; Stanford GSB search fund study; Pepperdine Private Capital Markets Report (2026); BizBuySell Insight; DealStats; Kroll cost of capital; Damodaran.
- Research: `research/03-mna.md` §2.3. Verify current market data; tier-level GF Data multiples were not retrievable this session.
