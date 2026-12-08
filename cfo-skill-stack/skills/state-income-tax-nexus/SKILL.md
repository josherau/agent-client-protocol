---
name: state-income-tax-nexus
description: >-
  Runs a state income and franchise tax nexus and apportionment study: physical, economic and factor-presence
  nexus, P.L. 86-272 protection (including the MTC internet-activities statement), remote employees, combined
  reporting for holdcos, pass-through withholding, exposure by state and the register / VDA / accept-risk decision.
  Use when a user says "state nexus", "do we owe income tax in", "apportionment", "86-272", "remote employee
  nexus", "franchise tax exposure", "voluntary disclosure". Not for sales and use tax (sales-use-tax-compliance),
  payroll withholding registration (payroll-tax-compliance), PTET elections (ptet-salt-planning) or ASC 740 (income-tax-provision).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, income-tax-provision, payroll-tax-compliance, sales-use-tax-compliance, ptet-salt-planning]
  feeds: [tax-compliance-calendar, income-tax-provision, ma-tax-structuring, tax-controversy-and-risk, year-end-tax-close]
---

# State Income Tax Nexus

Produces a state-by-state nexus conclusion, an apportionment view, a ranked exposure table and a recommendation (register prospectively, file a voluntary disclosure for look-back, or accept risk with a documented position). Audience: CFO, CPA, and the buyer's diligence team (state nexus is a standard quality-of-earnings and tax-diligence item; route to `quality-of-earnings`).

Governing principle: **nexus is a legal conclusion per state per tax type per year.** Income/franchise nexus is separate from sales tax nexus and from payroll nexus; a conclusion in one does not carry to the others. State rules change yearly; every conclusion cites the state statute or regulation and the date checked. Reference table: `references/rates-2026.md`.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to state income tax nexus. The skill is the tax lens, so the bullets give the cash, structure and exit consequences. Lenses firing by default: tax, cash, people (hiring and owners), risk.

- **Every remote hire, inventory move and new rep is a nexus event.** The people deciding them are in HR, operations and sales, not tax; add a nexus check to the hiring approval and the 3PL or fulfillment decision, so the cost of a state per employee is known before the offer goes out. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#scale-up-guardrails-and-the-purchase-order-firebreak))
- **Unfiled years stay open and the disclosure window can close.** Delay does not shrink exposure; it adds years and interest, and a state contact can end the option of an anonymous approach. Put the decision date before that risk, with the CFO as decider and the exposure sized in USD per state. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case); [FW](../../resources/secret-cfo/FRAMEWORKS.md#vulnerability-analysis-and-the-pre-approved-ripcord))
- **Combined reporting makes structure a tax decision.** In unitary states one affiliate's activity can pull in the group, so moving intercompany services, IP or a holdco charge changes the base in every such state; model state tax before any restructuring is agreed. Route to `intercompany-transfer-pricing`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Whoever signs the accept-risk memo owns the position.** The CFO's memo should name the authority level (protected solicitation, no factor presence), the evidence and a re-test date, and the activity that would void it. A memo without those is an undocumented risk acceptance. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-lines-for-ethical-grey-zones); [FW](../../resources/secret-cfo/FRAMEWORKS.md#forecast-co-signer-test))
- **Clear the exposure before a sale or raise.** Unfiled states reach a buyer or lender as debt-like items and a reserve question, so sequence disclosure ahead of diligence, and set triggers for the re-test: a new employee location, a state threshold crossed, or a state letter. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda))

## When to use / when not

| Use | Route instead |
|---|---|
| Entity sells or has people/property in more than its home state | Collect sales tax, taxability, VDA for sales tax → `sales-use-tax-compliance` |
| Remote hire in a new state | Withholding, SUI, registration → `payroll-tax-compliance` |
| Diligence request for a nexus study | PTET election → `ptet-salt-planning` |
| Combined reporting for a holdco | Federal consolidated return or provision → `income-tax-provision`, `holdco-consolidation-pack` |
| M&A structuring (state step-up, apportionment) | → `ma-tax-structuring` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Entity list and classification (C, S, partnership, disregarded), owners and their states | `client-context-setup` | Yes | STOP. |
| Gross receipts by state by year, by product/service line (billing and delivery/use location) | GL, billing, Stripe, NetSuite | Yes | STOP. A state-level sales file is required. |
| Employees and contractors by state with start dates, role (sales, support, engineering) | HRIS, Gusto, QBO Payroll | Yes | STOP for remote-worker section. |
| Property: owned/leased, inventory in 3PL, Amazon FBA, consignment, trade-show assets | Fixed assets, 3PL reports | Yes | List as unknown. |
| Activities in-state: installation, repair, post-sale support, training, events, customer visits, cookies/apps | Operations, sales | Yes | Ask the five intake questions below. |
| Prior returns filed by state; notices received | CPA | Yes | List as unknown. |
| Pre-tax income by entity and year | Closed financials | Yes | STOP on exposure quantification. |

Five intake questions if CLIENT.md is absent: (1) What do you sell (goods, services, SaaS, leases)? (2) Where are customers, employees, inventory? (3) Any remote employees or contractors working in a state other than the office? (4) Which states have you filed income/franchise returns in? (5) Any notices or nexus questionnaires received?

## Procedure

**Model routing:** Steps 1 and 7 (data pulls, factor tables) are mechanical: Haiku/script. Steps 2 to 6 need judgment and stay with the top model.

1. **Build the nexus questionnaire and data set.** For each year open (no statute of limitation if no return filed): sales by state, payroll by state, property by state, employees and agents by state, in-state activities. *Check:* state sales total reconciles to total revenue within 0.5%.
2. **Test physical presence first.** Any of: employee or independent agent working in the state (even one remote employee), owned or leased property, inventory (including FBA/3PL), installation or repair crews, in-state events beyond de minimis. One employee creates nexus for income/franchise tax and for payroll, and usually for sales tax. *Check:* a row per state with Y/N and evidence.
3. **Test economic and factor-presence nexus** state by state. Types: bright-line receipts (for example California indexes its threshold yearly, USD 735,019 for 2024 per research [unverified at primary source: California FTB site not reachable]), property/payroll/sales factor presence (MTC model: property USD 50,000, payroll USD 50,000, receipts USD 500,000, or 25% of total [unverified at primary source: mtc.gov not reachable]), and gross-receipts tax states (WA B&O, OH CAT, TX margin, NV commerce tax). *Check:* each state's threshold is cited from the DOR page with date; flag at 80% of threshold.
4. **P.L. 86-272 (15 U.S.C. §381) analysis.** Protection applies only if all hold (15 U.S.C. §381(a)(1)): (a) the sales are of **tangible personal property**; (b) the only in-state activity is **solicitation of orders**; (c) orders are sent outside the state for approval and, if approved, filled by shipment or delivery from outside the state; (d) the tax is a **net income** tax. The statute does not protect services, SaaS, leases or digital goods (it covers only sales of tangible personal property), nor taxes that are not net income taxes; it does not apply to a corporation incorporated in the taxing state or an individual domiciled there (§381(b)).
   - The MTC Statement of Information (revised Aug 2021) lists internet activities that go beyond solicitation: post-sale customer support by chat/email, installing or maintaining apps or cookies that gather in-state data in a way beyond solicitation, in-state product return handling, and certain contract fulfilment. Many states follow it [unverified at primary source: mtc.gov and state sites not reachable]. 2026 developments: the New York Appellate Division (May 2026) held NY's regulation applying 86-272 is not preempted; the New Jersey Tax Court (Oct 2026) upheld MTC-modeled rules [unverified at primary source: court opinions not reachable; secondary reports only]. Treat protection as eroding: document each activity.
   - An MTC statement on remote work and 86-272: a source specific to remote employees was **not found** in the 2026-12-07 search; the California FTB position is that a telecommuter creates nexus unless the individual's activities are themselves protected solicitation [unverified at primary source: California FTB site not reachable]. Treat a non-sales remote employee (engineering, support, finance) as unprotected. **Verify current** before relying.
   *Check:* a protected/unprotected conclusion per state with the activity list.
5. **Remote employees and pass-through owners.** A remote employee creates income/franchise nexus, withholding, SUI and often sales tax nexus. "Convenience of the employer" states (NY, PA, DE, NE, plus CT retaliatory, NJ reciprocal) tax nonresident remote wages; reciprocity pairs exempt some border states (verify per pair) [unverified at primary source: state DOR sites not reachable]. Pass-through entities: nonresident withholding on owners' share (typically 5% to 10% [unverified at primary source: state DOR sites not reachable]) or composite return; partner-level nexus; PTET (route `ptet-salt-planning`). *Check:* each remote employee has a state row and a registration status.
6. **Choose the filing method and apportionment.**
   - Separate vs combined/unitary: combined reporting states (CA, IL, NY, MA, TX, others) require all unitary affiliates regardless of their own nexus; water's-edge elections where available. Holdcos: test unitary business, then the combined group's apportionment.
   - Apportionment: most states use single sales factor; sales of services/intangibles are sourced to the customer (market-based) in most states, cost-of-performance in a few; throwback/throwout in a minority [unverified at primary source: state statutes not reachable]. Use the receipts file by customer location. *Check:* state factors sum to 100% across all states (including sales assigned nowhere).
7. **Quantify exposure per state.** Exposure = open years x pre-tax income x state sales factor x state rate + minimum/franchise taxes + penalties + interest. Rank states by exposure. *Check:* totals tie to a summary; each assumption labeled [Est].
8. **Decide and document.** Options:
   - **Register prospectively** and file going forward where exposure is small or the position is weak.
   - **Voluntary disclosure (VDA)** for look-back: anonymous through counsel/CPA before state contact; lookback typically 3 to 4 years; penalty waiver; interest sometimes waived; not available once the state has made contact (and trust-fund taxes collected but not remitted generally disqualify) [unverified at primary source: state VDA terms vary and state DOR sites not reachable]. MTC National Nexus Program handles many states in one process [unverified at primary source: mtc.gov not reachable]. Route controversy to `tax-controversy-and-risk`.
   - **Accept risk** only with a memo to file citing the authority (protected solicitation, no factor presence) and the 'more likely than not' or 'substantial authority' level, plus a re-test date.
   *Check:* each state has a decision, an owner and a date; the memo is signed by the CFO.
9. **Hand off:** registrations and filings go to `tax-compliance-calendar`; provision effect to `income-tax-provision` (ASC 740-10 uncertain tax positions: record an unrecognized tax benefit if the position is not more likely than not [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]).

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Employee or inventory in state | Treat as nexus; register for income/franchise, withholding, and test sales tax |
| Sales into state >= 80% of bright-line threshold | Early warning; monitor quarterly |
| Sales >= threshold and goods only, solicitation only, no services/leases | 86-272 may protect; document; check state franchise/gross-receipts taxes (not protected) |
| SaaS/services/digital sales into state | 86-272 does not apply; test economic nexus |
| Exposure per state < USD 5,000/year | Register prospectively; no VDA needed unless penalties accrue |
| Exposure per state >= USD 25,000 or multiple years open | VDA through counsel before any state contact |
| State contacted the company | VDA generally closed; respond via `tax-controversy-and-risk` |
| Unitary group in combined-report state | File combined; include non-nexus affiliates |

## Formulas

- **Single sales factor** = state receipts / total receipts (market-sourced).
- **Apportioned income** = pre-tax income x factor. **Tax** = apportioned income x state rate.
- **Annual exposure** = apportioned tax + minimum tax; **total exposure** = sum over open years x (1 + penalty %) + interest.
- **Early-warning flag** = receipts / threshold >= 0.80.

**Worked example** [Calc]: S-corp wholesale software reseller, pre-tax income USD 4.0M per year, total receipts USD 12.0M. State X receipts USD 0.6M per year (5.0%); rate 6.5% (C-corp equivalent; entity-level franchise exposure), 4 open years, penalty 10%, interest [Est] 6% simple on average 2 years.

| Item | Amount |
|---|---|
| Factor = 0.6 / 12.0 | 5.0% |
| Apportioned income = 4,000,000 x 5.0% | USD 200,000 |
| Annual tax = 200,000 x 6.5% | USD 13,000 |
| 4 years | USD 52,000 |
| Penalty 10% | USD 5,200 |
| Interest 6% x 2 yrs x 52,000 | USD 6,240 |
| **Total exposure (no VDA)** | **USD 63,440** |
| With VDA (penalty waived, 3-year lookback, interest still due): 39,000 tax + 4,680 interest (6% x 2 x 39,000) | USD 43,680 |

A VDA that waives penalty and limits lookback to 3 years cuts exposure by about USD 19,760 (31%). Recompute with the state's actual rate and lookback.

## Deliverable

1. **Verdict line:** `Nexus conclusion: 11 states with filing obligation, 4 unfiled. Unfiled exposure USD 412,000 across CA, NY, IL, MA (look-back 3 to 4 yrs); recommend VDA in 3, register prospectively in 1.`
2. **Nexus matrix:** state | physical | economic | factor presence | 86-272 protected? | tax types | filing status | authority and date.
3. **Apportionment tab** with factors and sourcing method.
4. **Exposure table** ranked, with penalty and interest assumptions, labeled [Est].
5. **Decision memo** per state (register / VDA / accept) and a 90-day action list.
6. **Not checked** list: states not researched; remote workers without start dates.

## Red flags

- FBA or 3PL inventory in 20+ states with no registrations.
- Remote employees in states with no payroll registration.
- SaaS revenue sourced by billing address rather than use location.
- Relying on 86-272 for a company that sells services or provides post-sale chat support.
- Combined-reporting state nexus ignored because the sub has no activity there.
- Passthrough nonresident withholding or composite returns missed.
- Nexus questionnaire received and not answered (no VDA after contact).

## Common mistakes

- Applying sales tax thresholds to income tax nexus (different tests).
- Treating USD 100,000 / 200 transactions as the income tax test.
- Treating all remote workers as protected.
- Forgetting that a franchise or gross-receipts tax is not an income tax for 86-272.
- Looking back only 3 years when no return was filed (no SOL).
- Failing to carry apportionment data (sales/payroll/property) into the year-end package.

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Annually (Q4) | Full study refresh | CFO, CPA |
| Quarterly | Threshold monitoring (80% flag), new-hire state check | Controller |
| Event: hire, 3PL, acquisition, new product | Re-test the affected states | CFO |
| Before any acquisition or exit | Diligence-ready nexus summary | CFO |

## Sources

- 15 U.S.C. §381 (P.L. 86-272), verified against the USC text 2026-12-08; MTC Statement of Information Concerning Practices of MTC and Signatory States under P.L. 86-272 (rev. 2021) [unverified at primary source: mtc.gov not reachable].
- New York Appellate Division (May 2026) and New Jersey Tax Court (Oct 2026) 86-272 rulings: [unverified at primary source: court opinions not reachable].
- *Wayfair* (2018, 585 U.S. 162) is a sales tax case; do not use it for income tax thresholds [unverified at primary source: supremecourt.gov not reachable].
- ASC 740-10 (uncertain tax positions). Research `02-tax.md` §2.7. Verify each state rule on the DOR site on the date of use.
