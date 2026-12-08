---
name: related-party-and-concentration
description: >-
  Identifies related parties and defends their prices, then sizes and plans down customer concentration. Covers the
  ASC 850 related-party definition, arm's-length evidence (comparable uncontrolled price, cost-plus, Reg. 1.482-1 and
  -9 for services), disinterested approval, disclosure, tax exposure (IRC 482, 267 timing and loss disallowance, 4958
  excess benefit with disqualified persons and the Reg. 53.4958-6 presumption when a tax-exempt organization is a
  party), audit risk (PCAOB AS 2410, AU-C 550), and concentration math: top-customer share, HHI, revenue at risk,
  valuation discount and the lender view. Use when a user says "related-party customer", "78% of revenue is one
  customer", "founder's other company buys from us", "concentration risk", "arm's length price file". Not for
  recurring management fees (intercompany-transfer-pricing) or the Form 990 file (nonprofit-finance-and-compliance).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, intercompany-transfer-pricing, nonprofit-finance-and-compliance, technical-accounting-memo, customer-product-profitability, lmm-valuation-and-normalization, covenant-compliance-tracker]
  feeds: [audit-readiness, board-pack-builder, lender-reporting-package, abl-borrowing-base, equity-fundraising-playbook, exit-readiness-program, tax-controversy-and-risk, scenario-stress-test]
---

# Related-Party Transactions and Customer Concentration

Produces: (1) a related-party register (who, why they qualify, every transaction in USD per year); (2) a price-defence file per transaction (comparable evidence, method, the arm's-length range and where the actual price sits); (3) an approval record by disinterested decision-makers; (4) a disclosure and audit-readiness checklist; (5) a tax-exposure estimate (§482, §267, §4958) in USD; (6) a concentration scorecard (top-customer %, HHI, revenue and contribution at risk, runway after loss, valuation discount, lender view); and (7) a de-concentration plan with targets by quarter. Audience: the CEO and CFO, the board or its disinterested directors, the auditor, lenders and investors.

Governing rules: **a related-party price is only as good as the stranger's price you can show for it**, and **a customer you cannot lose is a customer you cannot price.** Legal and tax figures are quoted in `references/legal-and-audit-sources.md`; every claim is logged in `verification/relparty-healthstruct-results.jsonl`. Items tagged `[unverified at primary source: ...]` must not be relied on. This is a finance work product, not legal or tax advice; counsel and the auditor sign off at the gates below.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to insider dealings and dependence on one buyer. Lenses firing by default: risk and controls (approval, disclosure, counterparty and concentration), tax (price, timing, exempt-organization limits), stakeholders (auditor, lender, investors, disinterested directors), cash and capital (runway after the loss of the customer).

- **Price the stranger's deal.** A price set by the family looks generous or stingy depending on who is looking. Build the file from what unrelated buyers pay, show the range, and show where the actual price sits in it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium))
- **Law and the auditor are lines, not ranges.** Under the doctrine's three lines, an undisclosed related-party transaction or a backdated approval is refused, not negotiated. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-lines-for-ethical-grey-zones))
- **Concentration is a cash question first.** Show the runway after the loss of the top customer in months, not a percentage. Size the loss together with the correlated risks (the same insider may own the customer, a board seat and a loan). ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Downside case before the plan.** Base case plus the reasonable worst case (customer lost, price reset to arm's length, lender excludes the receivable), then a kill condition. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#downside-case-test-for-large-strategic-bets))
- **Tax lens.** The same price can be attacked from both sides: too low a price for the startup under §482, too high a price paid by an exempt customer under §4958. Defend a range. State no rate that does not come from a rates-2026 file ([entity-selection-conversion](../entity-selection-conversion/references/rates-2026.md) for §11(b)).
- **Stakeholders.** No surprises: the board, the auditor and the lender hear the concentration number from us, with the plan, before they compute it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line))

## When to use / when not

| Use | Route instead |
|---|---|
| A customer, supplier, lender or landlord is owned, controlled or materially influenced by an officer, director, owner or their family | Recurring intercompany charges inside one group → `intercompany-transfer-pricing` |
| One customer (related or not) is 20% or more of revenue; lender, investor or buyer asks about concentration | Customer profitability and cost-to-serve → `customer-product-profitability` |
| Price defence file, disinterested approval record, disclosure checklist | Form 990, Schedule L, §4958 register of the exempt party → `nonprofit-finance-and-compliance` |
| De-concentration plan and runway after loss | 13-week cash and stress cases → `scenario-stress-test` |
| Concentration discount in a valuation or QoE | Normalization and add-backs → `lmm-valuation-and-normalization`, `quality-of-earnings` |
| Carving a line out of a parent | → `spin-out-and-carve-out-finance` |
| Healthcare referral relationships (AKS, Stark) | → `healthcare-entity-structuring`, `healthcare-pricing-and-reimbursement` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Ownership and board map: every officer, director, 10%+ holder, family member and their other entities | Cap table (Carta), D&O questionnaire, `client-context-setup` | Yes | STOP. Assume a relationship exists until cleared. |
| Revenue by customer, trailing 12 months and by quarter, with contract terms (term, renewal, termination for convenience) | Billing system, contracts | Yes | STOP. No customer list, no concentration math. |
| Price, volume and terms of every related-party transaction, plus third-party transactions for the same product | Contracts, invoices | Yes | Name the gap; do not infer a price. |
| Gross margin and cost to serve per unit; fixed operating cost per month; cash balance | Ledger, `customer-product-profitability` | Yes for runway | Show concentration only; mark runway missing. |
| Receivable balance by customer; credit agreement terms (eligibility, concentration limits, covenants) | AR aging, loan documents | If any debt | Treat affiliate receivables as ineligible until the document says otherwise `[Est]`. |
| Tax status of every party (C, S, partnership, 501(c)(3)/(4)) | Counterparty, Form 990 | Yes | Run Step 6 as if exempt. |
| Reporting regime (private, SEC registrant), auditor | Engagement letter | Yes | Assume private; apply registrant rules if filing is planned. |

## Procedure

**Model routing:** Steps 4 and 7 (HHI, share and runway arithmetic) are mechanical: script or Haiku. Steps 1-3, 5, 6 and 8-10 (relationship judgment, price evidence, tax and disclosure) need the top model, and conclusions go to counsel and the auditor.

1. **Frame the decision and who decides.** Options include "keep the arrangement as is", "reprice to arm's length", "restructure", "wind down", and "do nothing". Name the decider (disinterested directors, or the sole owner if no one else exists), the deadline (audit fieldwork, financing close, filing date) and who is conflicted. *Check:* the conflicted persons are listed and excluded from the decision.
2. **Identify related parties.** The accounting definition lives in ASC 850-10-20 (affiliates, principal owners, management and their immediate families, entities they control or can significantly influence, and parties that can prevent the entity from pursuing its own interests) `[unverified at primary source: FASB codification is login-only]`. Tax uses different tests: §482 reaches organizations "owned or controlled directly or indirectly by the same interests" (§482), and the regulation defines control to include "any kind of control, direct or indirect, whether legally enforceable or not" (Reg. §1.482-1(i)(4)). §267(b) uses ownership thresholds (an individual and a corporation more than 50 percent owned by that individual; a person and an exempt organization the person controls). §4958 uses "disqualified person" (substantial influence in the prior 5 years, family, and 35-percent controlled entities). Build one register and tag each party under each test; the tests do not coincide. *Check:* each register row shows the party, the test(s) met, annual USD flow and the source document.
3. **Gather arm's-length evidence, best method first.** For goods or services sold to the related party: (a) comparable uncontrolled price (what unrelated customers pay for the same product at similar volume and terms; the reg. calls the services version the comparable uncontrolled services price method, Reg. §1.482-9(c)); (b) cost plus (gross markup on cost against the markup earned from unrelated customers, Reg. §1.482-9(e)); (c) for support services only, the services cost method at cost with no markup, if eligible (Reg. §1.482-9(b)). Adjust for volume, term, payment terms, warranties, exclusivity and credit risk. Record the range (low, median, high), not one point. *Check:* at least three comparables, or a stated reason for fewer; adjustments shown in USD per unit.
4. **Place the actual price in the range and size the exposure.** Exposure in USD per year = (arm's-length price at the unfavourable end of the range − actual price) × units. Convert to tax with the rate from the rates-2026 file, then add interest and penalties as a separate line `[Est]`. For an exempt counterparty, test the other direction: price paid above the top of the range is an excess benefit if a disqualified person is on the receiving side. *Check:* two exposure numbers (underpricing for the startup, overpayment for an exempt buyer) or an explicit "not applicable" for each.
5. **Obtain independent approval, before the first transaction.** Approval by directors with no interest in the matter, with the material facts disclosed to them, on the comparables. Delaware's safe-harbour statute conditions relief on disclosure or knowledge of "the material facts as to the director's or officer's relationship or interest" and approval by the disinterested board or committee (8 Del. C. §144(a)(1)); other states differ `[unverified at primary source: other state statutes not fetched]`. If an exempt organization is a party, follow the §4958 presumption procedure (Step 6). *Check:* minutes show who recused, what comparables were shown, the vote and the date; approval predates performance.
6. **Run the tax screens.** (a) **§482:** if the parties are under common control, the IRS may reallocate income between them; the arm's-length standard is that of "a taxpayer dealing at arm's length with an uncontrolled taxpayer" (Reg. §1.482-1(b)(1)). (b) **§267:** no deduction for a loss on a sale or exchange between related persons (§267(a)(1)); and an accrued expense owed to a related cash-method payee is deductible only when the payee includes it (§267(a)(2)). (c) **§4958:** applies when the counterparty is a 501(c)(3), (4) or (29) organization. Initial taxes are 25% of the excess benefit on the disqualified person and 10% on a knowing manager (capped at USD 20,000 per transaction), and 200% if not corrected in the taxable period. A 35-percent controlled entity of a disqualified person is itself a disqualified person. The rebuttable presumption needs advance approval by a conflict-free body, reliance on comparability data and concurrent documentation (Reg. §53.4958-6(a)), with records prepared by the later of the next meeting or 60 days. Full procedure: `nonprofit-finance-and-compliance`. *Check:* each of §482, §267 and §4958 is marked applies / does not apply / counsel to confirm, with the fact that decides it.
7. **Compute the concentration scorecard.** Top-customer share, top-3 share, HHI (sum of squared percentage shares, 0 to 10,000), effective number of customers (10,000 ÷ HHI), revenue at risk (revenue of the customer × probability of loss `[Est]`), contribution at risk (× gross margin), operating result and runway after loss (cash ÷ monthly burn after loss). Show related and unrelated customers separately. *Check:* shares sum to 100% of trailing-12-month revenue and tie to the ledger.
8. **Value and lender view.** Valuation: apply the buyer's likely haircut to the concentrated revenue (retention probability or a lower multiple for the single customer) and show the enterprise value change in USD; no published discount table is relied on `[unverified at primary source: market practice]`. Lender: affiliate and over-concentrated receivables are commonly excluded from the borrowing base, and a concentration limit may be a covenant or an eligibility rule; read the credit agreement and run `abl-borrowing-base` or `covenant-compliance-tracker` with the receivable excluded `[Est]`. *Check:* both views show the USD effect, not an adjective.
9. **Disclosure and audit readiness.** Private-company GAAP: related-party transactions need disclosure of the relationship, the transactions and amounts, and balances due (ASC 850-10-50) and an arm's-length statement only if it can be substantiated `[unverified at primary source: ASC 850-10-50-5 login-only]`; concentrations and major customers are disclosed under ASC 275 and ASC 280-10-50-42 `[unverified at primary source: login-only]`. SEC registrants: related-party amounts on the face of the statements (Reg. S-X Rule 4-08(k)(1)); related-person transactions above USD 120,000 under Item 404(a) of Regulation S-K; business description must cover "dependence on revenue-generating activities, key products, services, product families or customers" (Item 101(c)(1)(i)). Auditors identify and test related parties under PCAOB AS 2410 (public) or AU-C 550 (private) `[unverified at primary source: standards text not reachable]`; expect a request for the register, board minutes and the price file. *Check:* the register is complete before fieldwork; every item the auditor will ask for exists.
10. **Build the de-concentration plan and the recommendation.** Targets by quarter for the top-customer share, third-party revenue, new logos and runway; funded in the 13-week cash view; owner per target; the trigger that reopens it (share above target two quarters in a row, or the customer gives notice). State one recommendation, a confidence as a probability, and the kill condition. *Check:* every target has an owner, a date and a measure that ties to the ledger.

## Decision rules & thresholds

**Related-party transaction decision table**

| Situation | Method / test | Passes when | Action if it fails |
|---|---|---|---|
| Related party buys the same product third parties buy | Comparable uncontrolled price | Actual price inside the adjusted third-party range | Reprice to the median at the next term; document why (volume, term) |
| Related party buys a product nobody else buys | Cost plus or unspecified method, valuation | Markup within the markup earned elsewhere; valuation on file | Independent valuation before the next invoice |
| Related party provides support services to us | Services cost method (no markup) or cost plus | Eligible services at cost, or markup within comparables | Cap charges at documented cost; add a budget cap |
| Loss on a sale of property to a related person | §267(a)(1) | No loss claimed | Defer; do not deduct |
| Accrued but unpaid expense owed to a related cash-method party | §267(a)(2) | Paid within the matching period | Pay by year-end or defer the deduction |
| Exempt-organization counterparty with a disqualified person on our side | §4958 and Reg. §53.4958-6 | Conflict-free advance approval, comparables, concurrent minutes | Stop payments; correct the excess benefit; counsel |
| Public registrant, related person above USD 120,000 | Reg. S-K Item 404(a) | Disclosed with all required items | Amend filing; audit committee review |

**Concentration thresholds (internal, `[Est]`; replace with the lender's or investor's own terms)**

| Metric | Green | Amber | Red |
|---|---|---|---|
| Top-customer share of revenue | < 20% | 20% to 35% | > 35% |
| HHI of customer revenue | < 1,500 | 1,500 to 2,500 | > 2,500 |
| Runway after loss of top customer | > 18 months | 12 to 18 months | < 12 months |
| Top customer related and share > 20% | not applicable | disclose and approve | price file, lender and auditor sign-off |

**Gates (a yes on any blocks the next step until signed):**

| Gate | Trigger | Sign-off |
|---|---|---|
| R1 | Any party on the register without a price file | CFO |
| R2 | Any approval after performance began | Disinterested directors, counsel |
| R3 | Exempt-organization counterparty (§4958) | Tax counsel |
| R4 | Top customer > 35% of revenue or runway after loss < 12 months | Board |
| R5 | Related-party receivable in a borrowing base or covenant | Lender relationship owner |

## Formulas

- **Share** s_i = customer revenue ÷ total revenue (percentage points). **HHI** = Σ s_i². **Effective customers** = 10,000 ÷ HHI.
- **Revenue at risk** = customer revenue × P(loss). **Contribution at risk** = revenue at risk × gross margin.
- **Runway after loss (months)** = cash ÷ [(fixed operating cost − remaining gross profit) ÷ 12].
- **Price exposure (USD per year)** = (arm's-length price − actual price) × units. **Excess benefit** = value given − value received (§4958(c)(1)).
- **Risk-adjusted enterprise value** = (third-party revenue + retention probability × concentrated revenue) × multiple.

**Worked example** `[Est]` inputs, `[Calc]` outputs. A software startup, trailing 12 months revenue USD 4,000,000. One customer, controlled by a founder-director's other company, buys 52,000 units at USD 60 = USD 3,120,000 (78% of revenue). Nine unrelated customers pay USD 880,000 combined. Gross margin 70%; fixed operating cost USD 3,000,000 per year; cash USD 6,000,000; revenue multiple 4.0x.

*Concentration scorecard.* Shares in percentage points: 78, 6.0, 4.0, 3.0, 2.5, 2.0, 1.5, 1.25, 1.0, 0.75. HHI = 78² + 6² + 4² + 3² + 2.5² + 2² + 1.5² + 1.25² + 1² + 0.75² = 6,084 + 36 + 16 + 9 + 6.25 + 4 + 2.25 + 1.5625 + 1 + 0.5625 = **6,161** (effective customers 10,000 ÷ 6,161 = 1.6). Red on every concentration threshold above.

*Revenue at risk.* Loss probability 40% `[Est]`: revenue at risk = 0.40 × 3,120,000 = **USD 1,248,000**; contribution at risk = 1,248,000 × 0.70 = **USD 873,600**. Full loss: gross profit falls from 4,000,000 × 0.70 = 2,800,000 (operating result 2,800,000 − 3,000,000 = −USD 200,000) to 880,000 × 0.70 = 616,000 (operating result −USD 2,384,000 per year). Monthly burn = 2,384,000 ÷ 12 = USD 198,667; runway = 6,000,000 ÷ 198,667 = **30.2 months** before cost action. Runway is adequate; independence is not: the customer sets the price, the terms and the exit.

*Valuation.* Headline EV = 4.0 × 4,000,000 = USD 16,000,000. Retention probability 60%: risk-adjusted revenue = 880,000 + 0.60 × 3,120,000 = 2,752,000; EV = 4.0 × 2,752,000 = USD 11,008,000, a **31.2% discount (USD 4,992,000)**.

*Price-defence file.* Unrelated customers pay USD 56 to USD 66 per unit after volume and term adjustment (median USD 62; three comparables at 10,000 to 20,000 units, volume curve extended to 52,000 units) `[Est]`. The related party pays USD 60: inside the range, USD 2 below the median. Exposure at the top of the range = (66 − 60) × 52,000 = **USD 312,000 of income per year**; at the 21% §11(b) rate (rates-2026 file, entity-selection-conversion) = USD 65,520 of tax per year before interest and penalties. Cost-plus cross-check: cost to serve USD 18 per unit; related markup = (60 − 18) ÷ 18 = 233%; unrelated median markup = (62 − 18) ÷ 18 = 244%. The file also needs the executed agreement, the price list history, the three comparables and the volume-tier analysis. If the customer were instead a 501(c)(3) paying USD 66 against a fair price of USD 60, excess benefit = 6 × 52,000 = USD 312,000; the 25% tax on the disqualified person = USD 78,000, the manager tax 10% = USD 31,200 capped at USD 20,000, and 200% (USD 624,000) if uncorrected `[Calc]`. One file, two ceilings.

*Lender view.* Receivables USD 520,000, of which USD 390,000 is the related party `[Est]`. At an 85% advance rate, eligible AR with affiliates excluded = 130,000, availability USD 110,500 against USD 442,000 if included: **USD 331,500 less liquidity** `[Est: advance rate and exclusion per the credit agreement]`.

*De-concentration plan.* Hold related-party revenue flat at USD 780,000 per quarter at the defended price; grow third-party revenue from USD 220,000 per quarter:

| Quarter | Third-party revenue (USD) | Related-party share | Target |
|---|---|---|---|
| Q4 2026 (now) | 220,000 | 78.0% | baseline |
| Q1 2027 | 300,000 | 72.2% | ≤ 73% |
| Q2 2027 | 400,000 | 66.1% | ≤ 67% |
| Q3 2027 | 520,000 | 60.0% | ≤ 61% |
| Q4 2027 | 680,000 | 53.4% | ≤ 55% |

Required: third-party annualized revenue from 880,000 to 2,720,000 = +USD 1,840,000; at USD 100,000 average contract value that is **19 new customers** (about 5 per quarter). HHI at Q4 2027 ≈ 2,940 if the 19 new customers are equal-sized (amber). The next step is below 50% by Q2 2028, with a related-party contract term, notice period and price reset clause renegotiated now while the customer wants the product. Conclusion: reprice nothing yet, file the price evidence now, approve through disinterested directors, and fund the 19-logo plan.

## Deliverable

1. **Verdict first:** `The related-party customer is 78% of revenue (USD 3,120,000 of USD 4,000,000, TTM); HHI 6,161; loss of the customer leaves 30.2 months of runway and cuts risk-adjusted value by 31.2% (USD 4,992,000). The price (USD 60 per unit) sits inside the defended range USD 56 to 66 [Est]; approval by disinterested directors dated <date>; target 53.4% by Q4 2027 with 19 new customers; revisit if the share is above target for two quarters or the customer gives notice.`
2. **Related-party register:** party | test met (ASC 850, §482, §267, §4958) | annual USD | document.
3. **Price-defence file index:** method, comparables, adjustments, range, actual price, exposure in USD.
4. **Approval record:** disinterested approvers, recusals, materials, date.
5. **Concentration scorecard:** top-1, top-3, HHI, revenue and contribution at risk, runway after loss, EV change, lender view.
6. **De-concentration plan:** quarterly targets, owners, funding, trigger.
7. **Disclosure and audit checklist** and gate log R1 to R5.
8. **Not checked:** ASC 850, 275 and 280 text, PCAOB AS 2410 and AU-C 550 text, other states' interested-director statutes, valuation discount practice, the credit agreement. Status `proposed`.

## Red flags

- A related-party price with no third-party comparable, or "same as everyone" with no evidence.
- Approval after the first invoice, or by a body that includes the interested party.
- A related-party customer or supplier missing from the register because "it is a small amount".
- Revenue from a related party counted as recurring ARR in an investor deck without disclosure.
- Related-party receivables in a borrowing base; unpaid accrued fees owed to a related cash-method payee at year-end.
- A concentrated customer that can terminate for convenience on short notice with no minimums.
- Exempt-organization customer paying above the range with a founder on the receiving side.
- Concentration reported as a percentage with no runway or contribution number.

## Common mistakes

- Treating one definition of "related" as the only one: ASC 850, §267, §482 and §4958 reach different people.
- Defending a single price point rather than a range, and defending only the downside the startup fears (the IRS can attack from either side).
- Using cost-plus when comparables exist; the comparable price is the better evidence where it can be adjusted.
- Computing HHI on revenue by product instead of by customer, or leaving the related party out of the denominator.
- Counting the loss of a customer as a revenue loss only; the loss is contribution, and fixed cost stays.
- Disclosing the relationship but not the amounts and balances; or asserting "arm's length" without support.
- Applying the 35% or 20% thresholds as law; they are internal red lines unless the credit agreement says so.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Before any related-party transaction | Steps 2 to 6; approval | CFO; disinterested directors |
| Annually (before audit fieldwork) | Register refresh via D&O questionnaire; price file refresh | Controller; CFO signs |
| Quarterly | Concentration scorecard; plan vs target | FP&A; CFO |
| Each lender compliance date | Eligibility and concentration limits | Treasurer; CFO |
| On customer notice, price change or ownership change | Re-run Steps 2, 4, 7 | CFO; board informed |

## Sources

- Claims log: `verification/relparty-healthstruct-results.jsonl`. Detail and quotes: `references/legal-and-audit-sources.md`; model: `references/concentration-model.md`.
- IRC §§482, 267, 4958, 11(b) (OLRC release point 119-154); Reg. §§1.482-1, 1.482-9, 53.4958-6 (eCFR as of 2026-12-01); 17 CFR 210.4-08(k), 229.101(c), 229.404(a); 8 Del. C. §144.
- ASC 850, 275, 280; PCAOB AS 2410; AICPA AU-C 550. [unverified at primary source: login-only or not reachable from the build environment]
- Verify current as of 2026-12-08: statute and regulation text; lender terms and valuation discounts are deal-specific.
