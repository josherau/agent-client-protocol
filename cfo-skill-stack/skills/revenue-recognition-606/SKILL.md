---
name: revenue-recognition-606
description: >-
  Performs ASC 606 contract analysis for private companies: the five steps, SaaS/license/services/product playbooks,
  principal vs agent, variable consideration and the constraint, contract modifications, ASC 340-40 commissions, and
  the rev-rec waterfall that ties deferred revenue to the GL. Use when a user says "ASC 606", "how do we recognize
  this contract", "deferred revenue schedule", "gross vs net", "contract modification", "capitalize commissions",
  "multi-element deal", "rev rec memo", or an auditor challenges revenue. Not for leases (technical-accounting-memo
  asc-842), pricing strategy (pricing-economics), or posting entries (close:je, close:adjust).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, accounting-foundation-setup, close:adjust, close:je]
  feeds: [technical-accounting-memo, audit-readiness, close-process-design, quality-of-earnings, deliverable-tieout-review]
---

# Revenue Recognition (ASC 606)

Produces a contract-level 606 conclusion (five steps, with ASC paragraph cites), a recognition schedule that rolls deferred revenue and contract assets to the GL, and the draft disclosure. Audience: controller, auditor, lender, buyer's QoE team. Revenue recognition is a presumed fraud risk under AU-C 240, so every conclusion must be traceable to contract language.

Principle: **the enforceable contract terms decide the answer, not the invoice, the billing system default, or "how we have always done it."** Revenue recognized on invoice date by habit is the most common error in private companies.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to revenue recognition. No tax or pricing bullet: this skill sets accounting treatment, not commercial terms.

- **Decide the judgment calls once, before the number is used.** Principal vs agent, the variable-consideration constraint and SSP allocation each move reported revenue or its timing before a covenant, ARR figure or valuation multiple reads it; write the conclusion in the contract register, signed by the controller, before the quarter's package is drafted. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accountant-in-chief-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#accounting-policy-changes-not-mid-year))
- **Gross vs net changes revenue, not profit.** A principal conclusion on pass-through freight, ad resale or staffing lifts revenue and shrinks margin percent while gross profit dollars stay put; show gross profit dollars beside revenue, and check any covenant or earnout defined on a revenue or margin percentage. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reporting-for-public-investors-versus-internal-metrics); [FW](../../resources/secret-cfo/FRAMEWORKS.md#commodity-surcharge-pass-through-governance))
- **The waterfall is the bridge from profit to cash.** Annual upfront billing puts cash ahead of revenue (deferred revenue), usage billed in arrears puts revenue ahead of cash (contract asset); report billings and cash collected beside revenue, and flag any customer whose contract asset grows faster than their payments. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#subscriber-cash-lifecycle-versus-cac-payback); [FW](../../resources/secret-cfo/FRAMEWORKS.md#profit-versus-cash-worked-example-ccc-maths))
- **Tag catch-ups as timing.** A modification or a changed constraint estimate books a cumulative catch-up in one period; show reported revenue, less the catch-up, as underlying revenue, and three consecutive catch-ups in the same line are a run-rate estimating problem. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor))
- **Quarter-end terms are where revenue is moved.** Reps trade extended terms, termination-for-convenience clauses, side agreements and free periods for a signature; require non-standard terms to clear the deal desk and a controller read before signing, and ask sales operations to attest there are no side agreements on contracts above a set size. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#balance-sheet-fraud-scan))
- **Test new price models for recognition before launch.** Usage tiers, bundles and free periods change the number of performance obligations and when revenue lands; route the proposal through this skill while the price book is still a draft, with `value-pricing-and-packaging`. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))

## When to use / when not

| Use | Route instead |
|---|---|
| New or changed contract type; pre-signature review | Lease, stock comp, debt, business combination, CECL, VIE, software capitalization → `technical-accounting-memo` |
| Building or tying the deferred revenue / rev-rec waterfall | Booking the entries → `close:je`, `close:adjust` (this skill stages the schedule, they post) |
| Principal vs agent, variable consideration, modification, bundling | Price levers, discount governance → `pricing-economics`, `discount-governance-deal-desk` |
| Capitalized commission roll-forward (ASC 340-40) | SaaS ARR/NRR metrics → `private-equity:unit-economics` |
| Cash-basis client moving to GAAP revenue | Whole-company conversion → `accounting-foundation-setup` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Signed contracts: MSA, order forms, SOWs, amendments, side letters | Contract repo, CRM, e-sign | Yes | STOP. List contracts missing. Do not infer terms from invoices. |
| Billing schedule and invoice register | Billing system, QBO/NetSuite | Yes | STOP for the schedule build. |
| SSP evidence: price lists, recent standalone sales, cost-plus data | Pricing, CPQ | Yes if >1 performance obligation | Use observable-price hierarchy; flag as [Est] and a judgment item. |
| Usage data, credit memos, refund and return history | Product, AR | If variable consideration | Constrain to the amount not subject to significant reversal; label [Est]. |
| Commission plan and payout register | Sales ops, payroll | If commissions exist | Cannot test 340-40; list as open. |
| Prior policy, elections (expedients taken) | `accounting-foundation-setup` election register | Optional | Ask; do not assume an election was made. |
| Entity gate: PBE or non-PBE | `client-context-setup` | Yes | Ask (drives disclosure exemptions). |

## Procedure

**Model routing:** contract extraction into the register, billing tie-outs and waterfall arithmetic are mechanical (Haiku subagent or script). Distinctness, principal/agent, constraint, modification classification and SSP selection are judgment: top model.

1. **Contract register.** One row per contract: customer, ID, start/end, enforceable term, TCV, billing frequency, payment terms, termination-for-convenience clause, renewal terms, performance obligations (POs), SSP, pattern. *Check:* every row cites a contract section; TCV ties to the signed document within USD 1.
2. **Step 1, identify the contract (606-10-25-1).** Approved, rights identifiable, payment terms identifiable, commercial substance, collection probable. Combine contracts signed at or near the same time with the same customer if negotiated as a package, price depends on the other, or goods are a single PO (606-10-25-9). *Enforceable term* is the period of enforceable rights and obligations: a termination-for-convenience right without substantive penalty shortens the term to the notice period. *Check:* collectibility is not used to defer revenue where the real issue is a price concession.
3. **Step 2, identify POs (606-10-25-14 to 22).** A promise is distinct if capable of being distinct and separately identifiable in context (no significant integration, no significant customization, not highly interdependent). Disregard immaterial promises (606-10-25-16A). Assess material rights (options at a discount, free renewal months beyond ordinary). *Check:* integration/interdependence analysis is written down for every implementation-plus-software bundle.
4. **Step 3, transaction price (606-10-32-2 to 27).** Fixed + variable consideration. Variable: expected value (many similar contracts) or most likely amount (binary), then the **constraint**: include only to the extent it is probable that a significant reversal will not occur (32-11). Financing component: skip if payment-to-transfer gap ≤ 1 year (32-18 expedient). Consideration payable to customer reduces revenue unless for a distinct good (32-25). Sales tax: net presentation election (32-2A). *Check:* every rebate, SLA credit, usage tier and refund right has a variable-consideration line with method and constraint note.
5. **Step 4, allocate (606-10-32-28 to 41).** Relative SSP. Hierarchy: observable standalone price; adjusted market assessment; expected cost plus margin; residual only if the price is highly variable or uncertain (32-34). Allocate discounts proportionately unless observable evidence ties them to specific POs (32-37). Variable consideration goes entirely to one PO or distinct period only if terms relate specifically and the result meets the allocation objective (32-39/40, the series guidance). *Check:* allocation sums to transaction price exactly; rounding to cents posted to the largest PO.
6. **Step 5, recognize (606-10-25-23 to 37).** Over time if (a) the customer simultaneously receives and consumes, (b) the customer controls the asset as created, or (c) no alternative use AND enforceable right to payment for performance to date. Else point in time (indicators: right to payment, title, possession, risks and rewards, acceptance). Over-time measure: output or input (cost-to-cost, hours) consistent with the transfer pattern; T&M may use the right-to-invoice expedient (55-18). *Check:* each PO has a method statement and a start date.
7. **Apply the industry playbook** (below). *Check:* the playbook conclusion appears in the contract register row.
8. **Principal vs agent (606-10-55-36 to 40).** Ask whether the entity controls the specified good or service before it transfers. Indicators supporting control: primarily responsible for fulfillment, inventory risk, discretion in pricing. Document by clause: who is the customer's counterparty, who bears credit risk, who can redirect the service. Principal → gross; agent → net. *Check:* any change in gross/net presentation versus prior year has a memo (route to `technical-accounting-memo`).
9. **Contract modifications (606-10-25-10 to 13).** (1) Adds distinct goods at SSP-reflecting price → separate contract, prospective. (2) Remaining goods distinct from those already delivered → terminate and create new, prospective, reallocate remaining consideration. (3) Not distinct (integrated) → cumulative catch-up. Price-only changes are usually (2) or (3). Unpriced change orders: estimate if enforceable, else constrain. *Check:* modification log with date, classification and catch-up amount.
10. **Contract costs (ASC 340-40).** Incremental costs to obtain (commissions): capitalize if expected benefit > 1 year; expense expedient if ≤ 1 year (340-40-25-4) [unverified at primary source: ASC login-only; fasb.org unreachable]. Amortize over expected customer life when renewal commissions are not commensurate (typically 3-5 years for SaaS [Est]; document, do not default to contract term). Fulfillment costs: capitalize if directly related, generate resources, recoverable. Impairment when carrying amount > remaining consideration less remaining costs. *Check:* roll-forward opening + additions − amortization − impairment = closing, tied to GL.
11. **Build the waterfall.** Monthly: opening deferred revenue + billings − revenue recognized = closing deferred revenue; unbilled / contract asset schedule; tie to GL (tolerance USD 1 for a single-contract set; USD 100 for portfolios). *Check:* GL difference line is shown even when zero; no plug.
12. **Quarterly re-test.** Constraint re-estimated, modification log reviewed, top-10 contracts and any contract > 10% of revenue re-read for new terms. Cut-off: billing data frozen BD+1, waterfall tied BD+3 [H].
13. **Disclosure draft.** Disaggregation, contract balances (opening/closing contract assets and liabilities, revenue recognized from opening liability), significant judgments, and policy elections. Non-PBEs may omit certain disclosures (e.g., remaining performance obligation detail where an expedient applies; interim 606 disclosures): confirm current text in ASC 606-10-50 before omitting [unverified at primary source: ASC text is login-only and fasb.org returned HTTP 403]. *Check:* each omission cites the paragraph that allows it.

## Industry playbooks

- **SaaS / subscription.** Hosted access with no right to take possession (ASC 985-20-15-5 [unverified at primary source: ASC login-only; fasb.org unreachable]) is a service, recognized ratably from the date access is provided. On-premise functional license: point in time when the customer can use and benefit; PCS separately over time. Implementation: distinct only if it can be done by others or is not significantly integrated with the platform; otherwise combine with subscription and recognize ratably. Usage fees: variable consideration allocated to the period of usage. Ramp deals and free months: straight-line total consideration over the enforceable term unless value delivery clearly differs. Multi-year prepay: contract liability, no financing component if purpose is not financing.
- **Professional services.** T&M: right-to-invoice expedient. Fixed fee: over time, cost-to-cost or hours, estimate-at-completion reviewed monthly. Loss contracts: assess ASC 450 / 340-40 impairment (606 has no onerous-contract provision). [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403] Retainers: stand-ready, ratable.
- **Product.** Point in time on control transfer per shipping terms (FOB shipping point vs destination) and acceptance. Right of return: refund liability plus return asset (55-22 [unverified at primary source: ASC login-only; fasb.org unreachable]). Bill-and-hold only if substantive reason, separately identified, ready for transfer, cannot be redirected (55-83 [unverified at primary source: ASC login-only; fasb.org unreachable]). Rebates and volume discounts: variable consideration at expected rate, true-up quarterly. Warranty: assurance-type → ASC 460 accrual; separately priced → separate PO.
- **Marketplaces, freight, ad resellers, staffing pass-throughs, software resale:** principal/agent battlegrounds; apply step 8 per contract.

## Decision rules & thresholds

| Condition | Rule | Authority |
|---|---|---|
| Commission benefit period ≤ 12 months | Expense as incurred (expedient) | 340-40-25-4 |
| Payment-to-transfer gap ≤ 12 months | No financing component | 606-10-32-18 |
| Variable consideration | Constrain unless significant reversal not probable | 606-10-32-11 |
| Modification adds distinct goods at SSP | Separate contract | 606-10-25-12 |
| Contract > 10% of revenue or new non-standard term | Memo plus auditor pre-clear before booking | `technical-accounting-memo` trigger |
| Waterfall vs GL difference > USD 1 (single set) / USD 100 (portfolio) | Do not close; trace difference | house rule [H] |
| Capitalized commissions amortized over contract term when renewals are not paid commensurately | Finding: use expected customer life | 340-40-35-1 |
| Deferred revenue not tied to billing system | Red; stop sign-off | |

## Formulas

- Allocated price to PO i = Transaction price × SSP_i ÷ Σ SSP.
- Ratable revenue per month = allocated price ÷ months in enforceable term (daily convention if start date is mid-month: price × days in month ÷ total days).
- Cost-to-cost % complete = cost incurred to date ÷ total estimated cost; revenue to date = % × allocated price; period revenue = to-date − prior to-date.
- Expected-value variable consideration = Σ (probability × amount).
- Commission amortization per year = capitalized amount ÷ expected customer life (years).
- Closing deferred revenue = opening + billings − revenue recognized.

**Worked example** (USD, FY26) [Calc]. Customer signs one contract: 12-month SaaS subscription, price USD 120,000 list, plus implementation, total consideration USD 150,000 (discount applied to the bundle). Standalone: subscription USD 120,000, implementation USD 40,000 (observable when sold alone). Implementation is distinct (customer's other vendors perform it), delivered in months 1-2.

| PO | SSP | Allocation | Pattern |
|---|---|---|---|
| Subscription | 120,000 | 150,000 × 120/160 = **112,500** | Ratable, 9,375 per month |
| Implementation | 40,000 | 150,000 × 40/160 = **37,500** | Cost-to-cost over months 1-2 |
| Total | 160,000 | 150,000 | |

Billing: USD 150,000 invoiced at signing (month 1). End of month 1: subscription revenue 9,375; implementation 50% complete [Est] → 18,750; revenue 28,125; deferred revenue = 150,000 − 28,125 = **USD 121,875**. Commission paid USD 12,000, renewal commission 2% so benefit period is the expected 3-year customer life: capitalize 12,000, amortize 4,000 per year (333.33 per month). Month-1 asset 12,000 − 333.33 = USD 11,666.67. Allocating the discount proportionately (not all to implementation) is the default; allocating it all to one PO needs observable evidence (32-37).

**Worked example 2, modification** (USD) [Calc]. Original: 100 seats at USD 1,200 per seat-year = USD 120,000, 12 months, ratable USD 10,000 per month. At the end of month 6 the customer adds 20 seats for the remaining 6 months.

| Case | Price for 20 seats × 6 months | Test | Treatment | Monthly revenue, months 7-12 |
|---|---|---|---|---|
| A | USD 12,000 (20 × 600, equals SSP for 6 months) | Distinct goods at SSP (25-12) | Separate contract, prospective | 10,000 + 2,000 = **12,000** |
| B | USD 8,000 (20 × 400, discounted) | Not at SSP; remaining service distinct (25-13a) | Terminate and create new: (60,000 unrecognized + 8,000) ÷ 6 | **11,333.33** |

Case B shifts USD 1,333.33 per month versus keeping the old rate for 100 seats; total revenue months 7-12 = 68,000 in both framings of B, versus 72,000 in case A (60,000 + 12,000). The test is whether the added price tracks SSP, not whether the customer got "a deal."

## Deliverable

1. **Verdict first:** `Contract <ID>: 2 POs; revenue USD 112,500 subscription ratable over 12 months, USD 37,500 implementation over 2 months; no variable consideration; commission asset USD 12,000 over 3 years.`
2. Contract checklist (one page per contract, `references/contract-checklist-and-waterfall.md`).
3. Judgment log: each judgment, alternative considered, effect in USD if the alternative were chosen.
4. Waterfall workbook: contract register, monthly schedule, contract asset/liability roll-forward, commission roll-forward, GL tie-out tab. Label `proposed`.
5. Draft disclosure and draft entries (proposed, never posted).
6. **Not checked:** contracts not provided, side letters not confirmed, SSP not tested.

House style applies (conclusion first; currency/units/period; [Data]/[Calc]/[Est]).

## Red flags

- Revenue by invoice date; deferred revenue not reconciled to billing.
- Side letters, free trials, termination-for-convenience clauses shortening the term.
- Channel stuffing or spikes in the last 5 days of a quarter; credit memos issued early next period.
- Commissions expensed when benefit > 1 year (auditors test this).
- Gross/net switch without a memo; related-party revenue; unpriced change orders recognized in full.
- Bundled implementation recognized at go-live when it is integrated with the subscription.

## Common mistakes

- Treating the discount as belonging to one PO without observable evidence.
- Using contract term for commission amortization when renewal commissions are lower.
- Recognizing usage minimums ratably and overage at invoice without a variable-consideration analysis.
- Applying the constraint once at signing and never re-testing it.
- Assuming non-PBE status exempts the recognition model. It exempts some disclosures only.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Pre-signature, contracts > 10% of revenue | Contract checklist | Controller; CFO signs |
| Monthly BD+3 | Waterfall tie-out | Revenue accountant prepares; controller reviews |
| Quarterly | Constraint and modification review | Controller; CFO |
| Annual | Policy and election refresh; auditor memo set | CFO |

## Sources

- FASB ASC 606-10, 340-40, 985-20-15-5, ASC 460; FASB TRG papers; AICPA Revenue Recognition Audit & Accounting Guide. All ASC paragraph cites in this skill (606-10-25-23 to 37, 55-36 to 40, 55-42, 340-40-25-1, 25-4, 35-1 and others): [unverified at primary source: ASC login-only; fasb.org unreachable]. Verify paragraph cites against the Codification before issuing a memo (law as of 2026-12-07).
- Deloitte DART and KPMG revenue roadmaps (dart.deloitte.com; kpmg.com/us/en/frv).
- Research: `research/01-accounting-audit-controls.md` §2.3; `research/00-ecosystem.md` §5.5 (pre-signature review list: acceptance clauses, termination for convenience, milestone fees, material rights, extended terms, side letters; collectibility is not a substitute for a price-concession analysis).
