---
name: turnaround-cfo-playbook
description: >-
  Runs the CFO side of a distressed situation: 72-hour cash triage, creditor payment hierarchy with trust-fund-tax
  exposure, root-cause diagnosis, quantified turnaround plan, stakeholder communication map, lender negotiation and
  forbearance term checklist, liquidation-value test, options tree (out-of-court, sale, ABC, Chapter 11/Subchapter V,
  Chapter 7) and exit criteria. Use when a user says "we're running out of cash", "we're going to miss payroll",
  "covenant breach", "lender is calling the loan", "forbearance", "turnaround", "restructuring", "Subchapter V", or
  "can't pay the IRS". Not for a covenant test (covenant-compliance-tracker), the 13-week cash build
  (cash-flow-model-builder), non-distressed stress testing (scenario-stress-test), or legal advice (restructuring counsel).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, cash-flow-model-builder, covenant-compliance-tracker, scenario-stress-test, customer-product-profitability, kpi-architecture]
  feeds: [lender-reporting-package, board-pack-builder, investor-update-writer, exit-readiness-program]
---

# Turnaround CFO Playbook

Produces the operating package for a company in or near distress: control of cash within 72 hours, a ranked creditor plan, a quantified turnaround plan, a lender package and forbearance term sheet checklist, a communication plan, and a decision memo on the path (operate through, sell, restructure, file, liquidate). Audience: CEO, board or managers, lenders, restructuring counsel. This skill supports counsel; it does not replace it. Legal positions below are stated with their authority, and every document that binds the company needs restructuring counsel review before signing.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to turnaround work. Lenses firing by default: cash and capital, risk, tax, value, people, stakeholders.

- **Value lens: find margin by segment before touching price.** In distress a whole-book price rise accelerates churn from customers with the weakest switching cost, while some segments are underpriced against cost-to-serve; reprice those segments with a floor, and use `customer-product-profitability` before any across-the-board move. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#repricing-after-costing-errors-direct-vs-indirect); [FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium))
- **Cuts have second-order costs: name them.** A freeze or layoff that removes the people who collect cash, serve the best customers or know the product turns a cash problem into a revenue problem; cut by lever, protect revenue-generating roles, and use a retention agreement for the few people the plan depends on. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#value-leakage-case-against-blanket-cuts); [FW](../../resources/secret-cfo/FRAMEWORKS.md#retention-bonus-in-distress))
- **Tax lens: price every concession after tax.** A creditor write-down or debt exchange can create cancelled-debt income for the entity and, for a pass-through, for the owners, while an asset sale carries its own character and basis consequences; model the tax cost of each option and of any trust-fund tax left unpaid before choosing. Route to `tax-controversy-and-risk` and `ma-tax-structuring`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cfads-fork-financial-vs-operational-restructuring))
- **Pay for early bad news, not for hitting the forecast.** Managers who are judged on the 13-week variance will hide a miss until it is large; review forecast against the prior forecast each week, and treat an early flag as the behavior to reward. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#forecast-reliability-gate); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid))
- **Do the two-way moves first; they buy time.** Freezes, terms, a forbearance standstill and vendor agreements can be reversed, while an asset sale, a sale-leaseback, a release of claims or an equity exchange cannot; take the reversible steps in the first weeks, and require counsel and a higher confidence level before the one-way ones. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#early-cash-levers-buy-time); [FW](../../resources/secret-cfo/FRAMEWORKS.md#turnaround-gono-go-and-risk-appetite-guardrails))
- **Give the lender the downside before they ask.** Credit wants the bad case: lead the package with the reasonable worst case, the covenant breakpoint and the actions already taken, with the same numbers to every creditor at the same time. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#seven-lessons-on-managing-banks); [FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))

## When to use / when not

| Use | Route instead |
|---|---|
| Cash <12 weeks, covenant Alert or Breach, lender reservation of rights, missed payroll taxes | Routine covenant test → `covenant-compliance-tracker` |
| Preparing for forbearance or amendment | Pre-distress downside planning → `scenario-stress-test` |
| Deciding between sale, restructuring and filing | Building the 13-week → `cash-flow-model-builder` |
| Owner asks about personal exposure | Tax controversy detail → `tax-controversy-and-risk`; personal legal advice → counsel |
| Sale process | `exit-readiness-program`, `investment-banking:process-letter` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| All bank accounts, signers, balances today | Banks, Mercury | Yes | STOP. Cash control cannot start without the account inventory. |
| 13-week cash forecast (or the data to build it) | `cash-flow-model-builder` | Yes | Build it first; this is day-1 work. |
| Credit agreements, security agreements, guarantees, UCC filings, DACAs, default notices | Counsel, lender | Yes | STOP on the lender plan. List the documents needed. |
| AP/AR aging, payroll calendar, tax deposit status (941, state withholding, sales tax) | Systems, Gusto, tax portals | Yes | STOP on the payment hierarchy. |
| Asset schedules for liquidation test (AR, inventory, equipment, real estate) | GL, appraisals | Yes | Use ranges `[Est]` and flag. |
| Leases, key vendor contracts, customer contracts with change-of-control or termination rights | Contract files | Yes | Ask. |
| Insider transactions, last 12 months | GL | Yes | Ask. Needed for preference exposure. |
| Insurance (D&O, crime) | Broker | Optional | Ask. |

## Procedure

**Model routing:** data pulls, aging analyses and the weekly variance report are mechanical: script or Haiku subagent. Everything involving creditor priority, negotiation positions, forbearance terms and path choice needs the top model and counsel.

**Phase 0: Triage (days 0-3)**

1. **Take control of cash.** Inventory every account and signer; revoke stale signers; daily cash report to the CEO by 9:00; the CFO or owner approves every disbursement above USD 1,000 (threshold adjustable `[Est]`). *Check:* reported book balance equals bank balance for every account at the prior close.
2. **Build the 13-week cash forecast with weekly variance reporting; stress it with the downside.** Output runway in weeks and the first date cash < 0. *Check:* week-1 forecast ties to the bank; variance report starts from week 2.
3. **Creditor payment hierarchy for survival** (operational ordering, not legal advice): (i) trust-fund taxes, i.e. withheld payroll taxes and collected sales tax: responsible persons are personally liable for 100% of the unpaid trust-fund portion under IRC §6672(a) (Trust Fund Recovery Penalty); (ii) net payroll (state wage laws can create officer liability); (iii) critical vendors whose stoppage halts revenue; (iv) secured debt service as negotiated; (v) rent and leases; (vi) unsecured vendors; (vii) insiders last. Preference risk: transfers to non-insiders within 90 days, and to insiders within 1 year, before a bankruptcy filing are avoidable under 11 U.S.C. §547(b). *Check:* each disbursement in the 13-week is tagged with its tier; insider payments over the last 12 months are listed with dates.
4. **Stop-the-bleeding actions:** hiring and discretionary spend freeze; capex halt; hold distributions, bonuses and owner draws; cancel unused subscriptions; review commitments; collect AR aggressively; stop shipping on credit to credit-risk customers. *Check:* each action in the savings tracker with owner, date, USD per week.
5. **Engage restructuring counsel early**, ideally ≥30 days before an expected default, to preserve privilege and document board or manager decisions (business judgment). Near or in insolvency, directors' and managers' duties run to the enterprise, and creditors can bring derivative claims on insolvency (Delaware: *North American Catholic Educational Programming v. Gheewalla*, 930 A.2d 92 (Del. 2007) [unverified at primary source: opinion not fetched]). Avoid distributions while insolvent (fraudulent transfer risk, 11 U.S.C. §548 and state UFTA/UVTA). *Check:* counsel engaged, engagement letter date logged; board minutes scheduled.

**Phase 1: Stabilize (weeks 1-4)**

6. **Diagnose the root cause:** revenue (volume, price, mix, customer loss), margin (cost inflation, discounting), working capital, overhead, capital structure (too much debt, maturity wall), or a single event (litigation). Build a 12-month trailing contribution-margin waterfall by product, customer and location; find the 20% of activities causing >100% of the losses. *Check:* the waterfall ties to the P&L; losses and profits sum to total EBITDA.
7. **Turnaround plan with quantified levers:** revenue, gross margin, SG&A/headcount, working-capital release, asset sales. Each lever: owner, date, annualized and in-year savings, execution cost (severance, termination fees). Weekly savings tracker vs plan; target an EBITDA run-rate bridge. *Check:* sum of in-year savings less execution cost reconciles to the 13-week.
8. **Stakeholder communication map** (below; principles: be first with bad news; say what is known, unknown, next step and when you will update; never promise what cannot be funded; one source of truth = the CFO's weekly report).

| Stakeholder | Need | Cadence | Messenger |
|---|---|---|---|
| Lenders | Honest 13-week, plan, ask | Weekly call + written report | CEO + CFO |
| Employees | Facts on job security, plan, expectations | Weekly note; all-hands at major decisions | CEO |
| Key customers | Continuity, service levels | Direct call within 48 hours of a decision | CEO/sales lead |
| Critical vendors | Payment plan, COD/cash-in-advance terms | Direct call, written terms | CFO/COO |
| Investors/board | Cash, plan, decisions | Weekly written; call every 1-2 weeks | CEO |
| Landlords | Rent deferral/abatement | As needed | CFO |
| Tax authorities | Installment agreement, penalty abatement | As needed | CFO/tax counsel |

**Phase 2: Negotiate (weeks 2-8)**

9. **Lender negotiation sequence.** (a) Know the documents: covenants, events of default, cross-defaults, liens and collateral, guarantees, cash dominion/DACA, default interest (typically +2%), cure periods, reservation-of-rights letters. (b) Approach **before** breach, 60-90 days ahead, per `covenant-compliance-tracker`. (c) Deliver: 13-week cash, turnaround plan, covenant forecast, collateral coverage (liquidation analysis), management credibility plan (possibly a CRO). (d) Request: waiver or amendment (reset/holiday), PIK interest, term-out, payment deferral, overadvance, additional collateral (owner guarantees only with counsel). (e) Expect asks: fees of 1-2%, higher rate, milestones (CRO, sale process, minimum liquidity, weekly disbursement variance ≤10-15%), cash dominion, tighter reporting, equity infusion or equity cure, guarantees, board observer. *Check:* the lender package contains the 13-week, the plan and the liquidation test; the ask is quantified in USD and dates.
10. **Forbearance agreement.** Use the term checklist in `references/forbearance-and-liquidation.md`. Lender counsel drafts; company counsel negotiates; **do not sign without restructuring counsel**. Key tests: acknowledgment of debt and defaults (no defenses/counterclaims), forbearance period of 30-120 days, milestones, fees, default interest, budget approval, **general release of lender claims** (counsel review), termination events, cross-default alignment, no waiver unless in writing. *Check:* every milestone is measurable from the weekly report.
11. **Other creditors:** critical-vendor agreements (arrears over 8-26 weeks in exchange for terms), landlord concessions, IRS installment agreement (Form 433-F/433-A; verify current payment-plan limits on irs.gov), state sales-tax payment plan, discounted settlements for unsecured trade (commonly 40-70 cents on the dollar [Est]).
12. **Capital options:** insider subordinated loans (with subordination agreement), new money from existing investors with seniority or premium, ABL, sale-leaseback, factoring, down-round equity (anti-dilution effects).

**Phase 3: Decide the path (weeks 4-12)**

13. **Liquidation test** (`references/forbearance-and-liquidation.md`): estimate net recovery by collateral class (AR 70-85%, inventory 30-60%, equipment 20-50% of book [Est]) and compare with secured debt and with the plan's value. *Check:* shortfall to the secured lender stated in USD.
14. **Options tree:** operational turnaround (cash-flow positive within the 13-week plan); sale (out-of-court M&A 3-6 months, or §363 sale); out-of-court restructuring or exchange (near-unanimous holders); assignment for the benefit of creditors (state-law liquidation, faster and cheaper than bankruptcy); Chapter 11 (plan confirmation 3-9 months) with DIP financing; Subchapter V for small business debtors; Chapter 7. **Subchapter V debt limit:** the temporary USD 7.5M limit expired June 21, 2024, reverting to about USD 3.0M, adjusted to USD 3,424,000 on April 1, 2025 [unverified at primary source: the §104 adjustment notice was not fetched; superseded for cases filed on or after Nov 10, 2026]. Pub. L. 119-142 (Nov 10, 2026; 11 U.S.C. §1182(1)(A), amended by §2(a)) restores a USD 7.5M limit for cases commenced on or after Nov 10, 2026 (Pub. L. 119-142 §3); the codified text carries no sunset note. Debt computation: noncontingent liquidated secured and unsecured debts, excluding debts owed to affiliates or insiders, with at least 50% arising from business activities (§1182(1)(A)). **Confirm the debt computation with counsel before any filing decision.** Decision rule: pursue the path with the highest recovery net of time and cost; compare plan NPV vs liquidation value; engage an investment banker early if a sale is an option.
15. **Kill criteria:** two consecutive weeks of >20% negative variance to the 13-week, or a missed lender milestone, forces an options decision within 7 days. *Check:* trigger is on the weekly dashboard.

**Phase 4: Execute and rebuild**

16. Weekly steering committee (CEO, CFO, COO, counsel as needed); KPI scorecard: cash, EBITDA run-rate, savings achieved, customer retention, headcount; lender reporting weekly. **Exit criteria:** 13-week cash positive for 4+ consecutive weeks; covenants met 2 consecutive quarters; liquidity ≥ minimum cash policy; restructuring plan completed. Rebuild: capex backlog, key-employee retention plans (cliff vesting), customer repair.
17. **Roles:** CFO leads cash, lender and reporting; CEO leads strategy and people; consider a Chief Restructuring Officer if the lender requires it or leadership credibility is low (typical fee USD 25-75k per month [Est]); restructuring counsel; investment banker; tax counsel.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Runway <8 weeks | Phase 0 now; engage counsel same week; stop all insider payments |
| Unpaid trust-fund taxes | Pay first; each unpaid dollar creates personal §6672 exposure for responsible persons |
| Weekly cash variance >20% adverse, two weeks running | Options decision within 7 days |
| Lender milestone missed | Notify lender before the date, not after |
| Liquidation recovery < secured debt | Lender holds leverage; plan must beat liquidation or lender consents to a deal |
| Plan value > liquidation value by ≥ cost and time of the process | Prefer reorganization/forbearance route |
| Insider payments within 12 months | List and review with counsel before any filing |
| Personal guarantee requested | Counsel review; never as a condition accepted in the same meeting |
| Subchapter V considered | Verify debt limit as of filing date (see step 14) |

### Secret CFO playbook additions
- **Diagnose before curing.** Bad business (no moat, weak fundamentals), bad management (strategy or execution) or bad balance sheet (wrong or too much debt)? Test gross margin first: giving product away is structural, not timing. Teach the CEO cash and working capital before asking them to own the plan. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#three-bucket-failure-diagnosis)
- **CFADS fork.** Compute cash flow available for debt service excluding one-off working-capital releases and supplier stretch. Healthy CFADS eaten by debt service = financial restructuring; thin or negative CFADS = operational restructuring ("turn off the minuses": fix, sell or close products, customers, sites that consume more cash than they return). The 13-week monitors the patient; it does not cure it. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#cfads-fork-financial-vs-operational-restructuring)
- **Phases and 7Cs.** CPR, intensive care, rehab across cash, creditors, costs, core, culture, customers, communication. Triage the core into profitable, fixable and unfixable; fix bucket 2 early, close bucket 3. Make the cut once and deep: the source case needed a second 10% cut six months after a 15% cut. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#three-phases-and-the-7cs)
- **Cash-first sequence.** Accept about 12 months of cash-driven management, run top-down cash control, return to growth only when cash is safe. Build a 12-month cash model with the CEO over a weekend; set fix-or-close deadlines on loss-making units, defer non-essential capex 12 months, cull range, reverse term concessions. Model any customer term change in the 13-week first (a 30-day extension for the largest customer absorbed almost USD 50m for about USD 8m of EBITDA). Early levers (asset sales, capex freeze, supplier plans, settlement discounts) buy time; only P&L correction fixes it. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#cash-first-crisis-sequence)
- **Bad-news clock.** Escalate when the issue is verified, not on a hunch (a 20% chance of a covenant default next quarter already qualifies). Decide whose news it is, go to that executive first with a clock, reach the CEO within 48 hours, open with the fact and the impact, and leave accountability to a second step. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line)
- **No-regret cash sequence (manufacturer with weak controls).** Own a weekly 13-week personally; chase overdue AR, shorten terms, stretch suppliers carefully, liquidate slow and obsolete stock, trim safety stock, sell idle assets, stop loss-making products or customers; hire a controller with standard-costing, cycle-count and cut-off experience; simplify SKUs. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#no-regret-cash-sequence-for-an-uncontrolled-manufacturer)
- **War room.** Run a parallel structure with a full-time coordinator reporting to the CEO, a few simple outcomes, controlled external messaging and fast reporting: a rough five-minute answer beats a polished five-hour model. Keep the CFO lane to cash, funding and stakeholders. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#war-room-operating-model)
- **Go/no-go for the CFO or adviser.** Stay only if there is a viable core, unit economics work at a price customers will pay, and you have the authority and backing to force change; write risk-appetite guardrails (for example, reject a project whose downside NPV is below minus USD 2M; test what happens if the plan is 20% wrong). (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#turnaround-gono-go-and-risk-appetite-guardrails)

## Formulas

- **Runway (weeks)** = cash ÷ average weekly net cash burn, 13-week forecast basis
- **Liquidation recovery** = Σ (book value × recovery %) − costs of liquidation; **secured shortfall** = secured debt − recovery
- **Weekly variance %** = (Actual disbursements − Forecast) ÷ Forecast
- **TFRP exposure** = 100% of unpaid trust-fund taxes (IRC §6672)
- **Savings tracker** = realized run-rate ÷ plan run-rate

**Worked example** (USD M) [Calc]: cash 0.60, average net burn 0.085 per week → runway 0.60 ÷ 0.085 = **7.1 weeks** (below the 8-week trigger). Collateral: AR 3.00 × 75% = 2.25; inventory 2.00 × 45% = 0.90; equipment 1.50 × 35% = 0.525; recovery **3.675** before costs. Secured debt 4.50, so the secured shortfall is **0.825** and unsecured creditors would recover nothing. Unpaid payroll withholding of USD 0.12M creates trust-fund exposure of USD 0.12M for each responsible person (collectible once from the group). Conclusion: pay the 0.12M first, offer the lender a plan that returns more than 3.675 over the forbearance period, and prepare the sale option in parallel.

## Deliverable

1. **Verdict first:** `Runway 7.1 weeks (cash USD 0.60M, burn USD 0.085M/week). Liquidation value USD 3.675M vs secured debt USD 4.50M. Recommended path: forbearance with milestones plus parallel sale process; decision gate in 7 days if weekly variance >20%.`
2. Triage checklist and creditor payment-priority ladder (tiered 13-week disbursements).
3. 13-week cash (from `cash-flow-model-builder`) and weekly variance report.
4. Turnaround plan and savings tracker.
5. Lender package; forbearance term checklist with positions marked accept/negotiate/reject.
6. Stakeholder comms plan and scripts.
7. Options tree memo with liquidation test and kill criteria.
8. All documents `proposed`; counsel-review items listed; **Not checked** list.

## Red flags

- Paying insiders first; moving cash to the owner; unexplained transfers.
- Late payroll taxes; trust-fund taxes used for operations.
- Hiding or delaying disclosure of a covenant breach; missing lender reporting dates.
- Giving personal guarantees without counsel.
- Hope-based forecasts: revenue recovery with no named customers or contracts.
- Forbearance with no release analysis and no milestone check.
- Distributions made while insolvent.
- Debt classification: waiver shorter than 12 months leads the auditor to classify the debt current (ASC 470-10-45-11); going-concern evaluation under ASC 205-40. [unverified at primary source: ASC text is login-only]

## Common mistakes

- Starting with strategy instead of cash control.
- Treating the 13-week as a one-time forecast rather than a weekly variance tool.
- Approaching the lender after the breach; fees and margin are materially higher [Est].
- Cutting the revenue-producing staff first.
- Telling different stakeholders different stories.
- Assuming a bankruptcy chapter's eligibility limits without verifying the date and the debt computation.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Daily (Phase 0-1) | Cash report | Controller; CFO |
| Weekly | 13-week variance, savings tracker, lender report, steering committee | CFO; CEO |
| Every 1-2 weeks | Board/investor call | CEO |
| Gate (7-day trigger) | Options decision | Board with counsel |
| Quarterly after exit | Covenant compliance 2 quarters | CFO |

## Sources

- IRC §6672; 11 U.S.C. §§547, 548, 363, Chapter 11 Subchapter V (§§1181-1195); *Gheewalla*, 930 A.2d 92 (Del. 2007); ASC 470-10-45-11; ASC 205-40. [unverified at primary source: ASC codification is login-only, fasb.org returned HTTP 403, and the Delaware reporter text was not reachable]
- Subchapter V limit: Pub. L. 119-142, Nov 10, 2026, 140 Stat. 1112-1113; 11 U.S.C. §1182(1)(A) (USD 7,500,000), applies to cases commenced on or after Nov 10, 2026 (verified in the U.S. Code release current through P.L. 119-154).
- Consistent with `skills/covenant-compliance-tracker` (Alert <8% cushion, lender engagement 60-90 days ahead, breach notice often within 5 business days, cure and amendment cost ranges); research `04` §2.7 and `06` §2.21.
- Recovery rates, CRO fees and settlement ranges are practitioner ranges [Est].
