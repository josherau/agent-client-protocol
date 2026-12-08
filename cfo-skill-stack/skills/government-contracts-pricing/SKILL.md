---
name: government-contracts-pricing
description: >-
  Prices and structures work for the federal government under the FAR: FAR Part 31 cost principles at a high level,
  contract types (firm-fixed-price, time-and-materials, cost-plus) with their margin and risk profiles, fringe,
  overhead and G&A pools and wrap rates, the TINA certified cost or pricing data threshold (FAR 15.403-4), Cost
  Accounting Standards coverage, DCAA-ready accounting system basics, fee limits, and how to price an ARPA-H
  proposal, including other transactions (OTAs) at a high level. Use when a user says "FAR", "wrap rate", "fully
  burdened rate", "indirect rates", "TINA", "cost-plus", "DCAA", "ARPA-H proposal", "OTA", "price a proposal". Not for
  grant cost rules (grants-and-federal-awards-finance).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, grants-and-federal-awards-finance, pricing-economics, internal-controls-design]
  feeds: [grants-and-federal-awards-finance, nonprofit-finance-and-compliance, equity-fundraising-playbook, board-pack-builder, audit-readiness]
---

# Government Contracts Pricing

Produces the pricing package for a government proposal: a cost build from direct labor to total price, computed fringe, overhead and G&A rates with the pools behind them, a contract-type recommendation with the margin and risk it implies, a TINA and Cost Accounting Standards screen, an accounting-system readiness checklist, and a negotiation range. For an innovation company it adds an ARPA-H view: which instrument the solicitation uses (grant, cooperative agreement, contract or other transaction), how to price under each, and what must be reported. Audience: CFO, capture or proposal manager, principal investigator, contracts counsel, and the board for bid or no-bid.

Governing principle: **in government pricing the cost build is the price, and the books must prove it.** A rate you cannot trace to a ledger is a risk, not a price; FAR cost principles decide what may be in the pools; and what is priced on a cost basis will be audited on a cost basis. Quotes in `references/far-and-cas-quotes.md`; claim log in `verification/nonprofit-govcon-results.jsonl`.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to government bids. Lenses firing by default: value (price and margin), risk and controls, cash and capital, tax, stakeholders (contracting officer, auditor, parent).

- **Price the contract type's risk, not just the cost.** A fixed-price award leaves every overrun with you, a time-and-materials award pays only the hours worked at the quoted rates, and a cost-reimbursement award pays allowable cost plus a capped fee; the same cost build deserves a different contingency and margin under each. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contract-win-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#contract-costing-sanity-check))
- **Rates are drivers; test them against the pools.** The wrap rate moves with the pools and their bases; a small change in the G&A pool or in direct labor hours moves every bid, so recompute the rates from the trial balance before each proposal and show the sensitivity. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#repricing-after-costing-errors-direct-vs-indirect); [FW](../../resources/secret-cfo/FRAMEWORKS.md#unit-economics-three-levels-and-seven-step-costing-routine))
- **Government pays on reimbursement, so fund the float.** Billing follows incurred cost on a lag, and a cost-type award caps what you can bill at the funded amount; model the cash gap before agreeing to the schedule. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast); [FW](../../resources/secret-cfo/FRAMEWORKS.md#working-capital-requirement-for-project-based-work))
- **Unallowable costs are removed by design.** Expressly unallowable items must be identified and excluded from billings and proposals, so keep unallowable accounts in the chart and test each indirect pool for them every month. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accountant-in-chief-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-control-environment))
- **Tax lens: a cost-type award changes the R&D and revenue picture.** Cost-reimbursed research is funded research for credit purposes, and award revenue timing follows the contract terms; route to `rd-expensing-and-credit` and `tax-strategy-lens` before booking. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Related-party pricing needs the same discipline as anything else.** When the nonprofit parent is a subcontractor or shares costs with the spin-out, document the basis and the allocation; a charge that moves value to an insider is also a tax-exempt-compliance problem. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#three-lines-for-ethical-grey-zones))

## When to use / when not

| Use | Route instead |
|---|---|
| Price a FAR contract or an ARPA-H contract or OT proposal | Price a grant or SBIR/STTR budget → `grants-and-federal-awards-finance` |
| Build or review fringe, overhead and G&A rates | Commercial pricing of a product → `pricing-economics` |
| TINA, CAS and DCAA readiness screens | Internal control design in general → `internal-controls-design` |
| Contract-type choice and fee negotiation | Related-party and 4958 questions → `nonprofit-finance-and-compliance` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Solicitation or broad agency announcement, instrument type, evaluation criteria | Agency portal | Yes | STOP: the instrument decides the method. |
| Statement of work, task list, labor categories, hours by task | Technical lead | Yes | STOP for the cost build. |
| Trial balance with direct and indirect accounts, by month | GL | Yes | STOP for rates. |
| Payroll register with labor distribution by project | Payroll | Yes | Use time study; label [H]. |
| Fringe, overhead and G&A pool definitions and allocation bases | Controller | Yes | Build from the chart of accounts. |
| Subcontractor quotes and consultant agreements | Procurement | If any | Excluded; note. |
| Prior audits, rate agreements, accounting-system letters | DCAA, agency | If any | State "none". |

## Procedure

**Model routing:** Steps 3, 4 and 8 (pool arithmetic, rate computation, price build) are mechanical: Haiku/script. Steps 1, 2, 5 to 7, 9 and 10 turn on the solicitation, regulation and judgment and stay with the top model, with contracts counsel review before submission.

1. **Identify the instrument.** Read the solicitation: grant or cooperative agreement (use `grants-and-federal-awards-finance`), FAR contract, or other transaction. ARPA-H may award grants and cooperative agreements, contracts (including multi-year), prizes, and other transactions, and OTs use competitive procedures to the maximum extent practicable. *Check:* instrument, governing rules and evaluation criteria are named on the first page of the bid file.
2. **Pick the contract type and price its risk.** Firm-fixed-price puts maximum risk and full responsibility for cost on the contractor and gives maximum incentive; time-and-materials pays fixed hourly rates that include wages, overhead, G&A and profit, and gives no positive profit incentive for cost control; cost-plus-fixed-fee pays allowable cost plus a fee fixed at inception. A cost-reimbursement contract needs an accounting system adequate to determine costs. Fee on experimental, developmental or research work is capped at 15% of estimated cost, 10% on other cost-plus-fixed-fee contracts, and 6% on architect-engineer design. *Check:* the contract type, the risk it assigns, the margin target and the contingency are written side by side; a typical small-company research fee target is stated as a house planning range [H], not a regulatory figure.
3. **Build the pools and the rates.** Fringe rate = fringe pool / direct labor dollars. Overhead rate = overhead pool / (direct labor + fringe) or the base the system uses. G&A rate = G&A pool / total cost input (direct plus fringe plus overhead plus other direct). Only allowable costs may sit in the pools (FAR 31.201-2: reasonableness, allocability, CAS or GAAP, contract terms, and limits); expressly unallowable costs are excluded from proposals (31.201-6); a cost treated as direct for one purpose may not be allocated as indirect for the same purpose (31.203). Bid and proposal and independent R&D costs are defined in 31.205-18. *Check:* each pool ties to the trial balance; unallowable accounts are removed; the bases are identical in the rate and the proposal.
4. **Build the price bottom-up.** Direct labor (hours x actual or approved rates) + fringe + overhead + other direct costs and subcontracts + G&A + fee or profit. Show the formula chain and the multiplier on direct labor. *Check:* the price recomputes from the rate sheet in a spreadsheet with no hard-coded totals; each labor rate is traced to payroll; executive pay is below the OFPP benchmark compensation amount [unverified at primary source: current benchmark amount not in the retrieved FAR text].
5. **TINA screen.** The threshold for certified cost or pricing data is USD 950,000 for prime contracts awarded before July 1, 2018, and USD 2.5 million for those awarded on or after that date, per the current FAR text; the 2025 inflation rule (effective October 1, 2025) raised the threshold from USD 2 million to USD 2.5 million, and some examples in the same section still show the old number. Exceptions include adequate price competition. Subcontracts at any tier follow if the contractor and each higher-tier subcontractor were required to furnish data; modifications count at the cumulative pricing adjustment. *Check:* proposal value, modifications and subcontracts are tested against the threshold, and any certification is reviewed by counsel before signing. [unverified at primary source: defective-pricing remedies not quoted]
6. **CAS screen.** CAS coverage does not apply to negotiated contracts and subcontracts not in excess of USD 35 million, nor to contracts and subcontracts with small businesses; full coverage applies where a business unit receives a single CAS-covered award of USD 100 million or more (or at least USD 100 million of net CAS-covered awards in its preceding cost accounting period). The CAS text on this point was amended at 91 FR 56060 (September 1, 2026); confirm the effective date and the threshold history before relying on it. *Check:* a one-line CAS status for the bid: exempt (small business or under the dollar threshold), modified or full.
7. **Accounting-system readiness (DCAA-ready basics).** The system must be able to separate direct from indirect cost, charge labor by project from timesheets, keep a job-cost ledger, maintain indirect pools with defined bases, identify and exclude unallowable costs, and bill from the ledger. A pre-award survey (SF 1408) tests these [unverified at primary source: SF 1408 criteria and DCAA Contract Audit Manual not retrieved]. Responsibility also requires adequate financial resources (FAR 9.104-1(a)). *Check:* a readiness checklist with owner and date; a standing monthly close step that updates pools and rates; timesheets in place before the first charge.
8. **Provisional billing and incurred cost.** Bill at provisional indirect rates and true up annually on an incurred cost submission [unverified at primary source: FAR 52.216-7 text not quoted in this build]. Keep rate backup and the unallowable-cost schedule for at least the record-retention period in the contract. *Check:* provisional rates tied to the latest annual computation; true-up calendar set.
9. **Price the ARPA-H proposal.** (a) Read the instrument: grant or cooperative agreement (publicly report indirect costs split into fixed capital, administrative overhead and labor), contract (FAR cost build above) or OT. (b) For a contract, price as steps 3 to 6, with a realism check against peers [H]. (c) For an OT, price by milestone or deliverable using the same cost build for support, then negotiate payment milestones and cost share; OTs are generally outside the FAR, CAS and TINA, so the agreement terms govern and the audit rights are negotiated [H; unverified at primary source: ARPA-H OT agreement terms not retrieved]. (d) Keep the books FAR-ready anyway, because the next award may be a contract. (e) If the nonprofit parent will be a subcontractor or the research institution partner, get its rate agreement and a subcontract budget; related-party prices go through the file in `nonprofit-finance-and-compliance`. *Check:* the cost volume, milestone schedule and indirect-reporting map agree on the total; every number traces to the rate sheet.
10. **Negotiation range and approval.** Set a target, a walk-away and a floor margin; list trades (fee for scope, milestone timing, cost share). Approve through the delegation-of-authority path, and compare to the prior-period backlog margin. *Check:* a signed bid approval with the three numbers and the assumptions.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Prime contract award value >= USD 2.5 million (awarded on or after July 1, 2018) | TINA applies unless an exception (e.g., adequate price competition) |
| Subcontract under a TINA-covered prime | Flow down data requirement |
| Acquisition <= USD 350,000 | Simplified acquisition procedures |
| Purchase <= USD 15,000 | Micro-purchase |
| Small business, award under USD 35 million | CAS exempt; FAR 31 cost principles still apply |
| CPFF for research | Fee <= 15% of estimated cost; other CPFF <= 10%; A-E design 6% |
| T&M | Hourly rates must include wages, overhead, G&A and profit; no cost-control incentive |
| Cost-type award | Accounting system must be adequate before award |
| Unallowable cost in a pool | Remove before pricing and billing |
| Executive pay above the OFPP benchmark | Unallowable above the cap |

## Formulas

- **Fringe %** = fringe pool / direct labor. **Overhead %** = overhead pool / (direct labor + fringe).
- **G&A %** = G&A pool / total cost input (direct labor + fringe + overhead + other direct costs).
- **Price** = (direct labor + fringe + overhead + other direct) x (1 + G&A %) + fee.
- **Labor multiplier** = (1 + fringe %) x (1 + overhead %) x (1 + G&A %), for labor only.

**Worked example** [Calc]: annual pools: direct labor USD 1,000,000; fringe pool USD 280,000 (28%); overhead pool USD 350,000 on labor plus fringe of 1,280,000 (27.34%); G&A pool USD 420,000 on total cost input of 1,930,000 (21.76%). Proposal: direct labor 500,000; fringe 140,000; overhead 175,000; other direct 100,000; total cost input 915,000; G&A 199,119; total cost **1,114,119**; fee at a planning 8% [H] = 89,130; price **USD 1,203,249**. The fee is well under the 15% research cap. The labor multiplier is 1.28 x 1.2734 x 1.2176 = 1.98 before fee.

### Contract-type comparison

| Type | Who bears cost risk | Profit mechanism | Pricing posture | Watch |
|---|---|---|---|---|
| Firm-fixed-price | Contractor, fully | Price less actual cost | Add contingency; price the risk of the scope | Scope creep without a change order |
| Time-and-materials | Shared; contractor bears efficiency | Fixed hourly rates with profit built in | Rates include wages, overhead, G&A and profit | Ceiling price; no cost-control incentive |
| Cost-plus-fixed-fee | Government, for allowable cost | Fee fixed at inception, capped by statute | Price realistic cost; fee negotiated within the cap | Adequate accounting system; allowability audits |
| Other transaction | Negotiated | Negotiated (milestone or fixed price) | Cost build supports milestone prices | Terms are per agreement [H] |

### Accounting-system readiness checklist

| Element | Pass test |
|---|---|
| Direct vs indirect | Written policy; same treatment on every project (FAR 31.203) |
| Timekeeping | Daily or per-period timesheets by project, approved, before the first charge |
| Labor distribution | Payroll to project ledger reconciles to GL each month |
| Indirect pools | Each pool has accounts, a base and a monthly computation |
| Unallowables | Separate accounts or flags; removed from billings and proposals (FAR 31.201-6) |
| Billing | Invoices from the ledger at provisional rates; ceiling tracked |
| Segregation | Preparer, approver and bank releaser are different people |
| Evidence | Audit trail and retention schedule per contract terms |

## Deliverable

1. **Verdict line:** `ARPA-H bid FY27: price USD 1,203,249 (cost 1,114,119, fee 8%); G&A 21.8%, overhead 27.3%, fringe 28.0%; TINA not triggered (below USD 2.5M); CAS exempt as a small business; accounting-system gaps: 3, closed before award.`
2. **Rate sheet** with pools, bases and trial-balance tie-out.
3. **Cost volume** and price build.
4. **Contract-type memo** with risk, fee and contingency.
5. **TINA/CAS screen.**
6. **Accounting-system readiness checklist.**
7. **Negotiation range** and approval record.
8. **Not checked** list.

## Red flags

- Rates computed from a budget, not from actuals and a trial balance.
- Direct labor in the proposal not traceable to payroll or a signed time record.
- An unallowable item (entertainment, fines, lobbying) inside the G&A pool.
- A parent or affiliate subcontract priced with no cost basis.
- A TINA certification signed on estimated data nobody can reproduce.
- Cost-type award accepted with only a spreadsheet and no timekeeping.
- Fee requested above the statutory cap.

## Common mistakes

- Treating the de minimis rate as available on a FAR cost-reimbursement contract (it is not).
- Using T&M hourly rates that omit G&A or profit.
- Using the old TINA number from an example paragraph instead of the current threshold.
- Assuming an OT is free of cost rules; the agreement terms still apply.
- Forgetting provisional-rate true-ups and the unallowable-cost schedule.
- Mixing bases (labor in the rate, total cost in the proposal).

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Monthly | Pool and rate update from the close | Controller |
| Each proposal | Rate sheet, TINA/CAS screen, approval | CFO, contracts lead |
| Quarterly | Accounting-system readiness review | Controller |
| Annually | Incurred cost submission, rate true-up | CFO, CPA |
| Each award | Funded-amount and billing-limit check | Grants and contracts administrator |

## Sources

- FAR 2.101, 9.104-1, 15.403-1, 15.403-4, 15.404-4, 16.202-1, 16.301-3, 16.306, 16.601, 31.201-1, 31.201-2, 31.201-6, 31.203, 31.205-6, 31.205-18; FAC 2025-06 (FAR Case 2024-001, effective October 1, 2025); 48 CFR 9903.201-1 and 9903.201-2; 42 U.S.C. 290c(g).
- Pending FAR overhaul of Part 15 (proposed rule, September 2026) [unverified at primary source: proposed rule text not retrieved in this build]. OT exemptions from FAR, CAS and TINA [H; unverified at primary source: OT authority and agreement terms not retrieved].
- Claims and quotes: `references/far-and-cas-quotes.md`; `verification/nonprofit-govcon-results.jsonl`.
