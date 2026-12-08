---
name: exit-readiness-program
description: >-
  Runs a 12-24 month sell-side readiness program for an owner or holdco subsidiary: value-driver scorecard, finance
  clean-up timeline, sell-side QoE, data room, banker selection and fee negotiation (Lehman and Double Lehman
  formulas, retainers, tails), process timeline, and after-tax net-proceeds walk-away number. Use when a user says "get
  ready to sell", "exit readiness", "sell-side QoE", "data room", "choose a banker", "Lehman fee", "double Lehman",
  "what will I net after tax", or "when should I sell". Not for the CIM or teaser itself (investment-banking:cim-builder),
  the QoE procedure (quality-of-earnings), asset vs stock tax structure (ma-tax-structuring), or QSBS mechanics (qsbs-1202-planning).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, quality-of-earnings, lmm-valuation-and-normalization, ma-tax-structuring, qsbs-1202-planning, entity-selection-conversion, audit-readiness, kpi-architecture]
  feeds: [investment-banking:cim-builder, investment-banking:teaser, investment-banking:buyer-list, investment-banking:process-letter, loi-term-sheet-builder, board-pack-builder]
---

# Exit Readiness Program

Produces a readiness scorecard (0-100) with owners and dates, the 12-24 month remediation timeline, a sell-side QoE plan, a data room tracker, a banker RFP and fee comparison, a process timeline, and the owner's after-tax walk-away number. Audience: the owner or holdco CEO and board, the CPA, and the banker. The aim is to raise the multiple and shorten the process by fixing what buyers will find before they find it.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to exit readiness. Lenses firing by default: tax, value, cash and capital, people, risk.

- **Tax lens: the walk-away number is after tax, in the structure a buyer will use.** Ask whether the sale is of assets or stock, whether QSBS or a rollover changes the owner's net, what the entity form and state do to proceeds, and what must be elected or restructured before launch; route to `ma-tax-structuring`, `entity-selection-conversion` and `qsbs-1202-planning`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Rank gaps by value at stake and by time to fix.** Some gaps (customer concentration, owner dependence) cannot be closed in twelve months; for those, plan structure (earnout, transition consulting) in place of remediation, and spend the time on gaps that move the multiple inside the window. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#sell-now-or-fix-first-credibility-gap); [FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist))
- **Value lens: fix price and terms before the trailing period closes.** Price below value, discount leakage and missing renewal indexation show up in trailing EBITDA a buyer will pay a multiple on; make only fixes that persist after sale, because a buyer discounts anything that reverses. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium); [FW](../../resources/secret-cfo/FRAMEWORKS.md#real-earnings-versus-exit-optics))
- **Owner dependence is the gap money cannot buy fast.** The owner's relationships, pricing authority and approvals need a named successor and a documented handover; test whether the improvement survives the owner stepping back for a quarter. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#durability-test-and-redeploying-disruptive-talent); [FW](../../resources/secret-cfo/FRAMEWORKS.md#founder-transition-design))
- **Set the working-capital method before the QoE starts.** The peg and net-debt definitions are price terms; settle the seasonal peg method, the cash-to-accrual conversion and the debt-like items with the sell-side QoE, so the buyer's team does not set them first. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#ev-to-equity-bridge-and-working-capital-peg))
- **A failed process is a one-way door.** A launch that stalls or re-trades leaves the business marked; launch only at the readiness threshold, keep the circle small and write the leak and walk-away conditions before engaging a banker. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#conduct-guardrails-when-ceo-runs-a-confidential-sale); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))

## When to use / when not

| Use | Route instead |
|---|---|
| "Should I sell and when?" 12-24 months out | Buy-side diligence → `quality-of-earnings` (buy-side mode) |
| Pre-launch clean-up, data room, banker RFP | Writing the CIM, teaser, buyer list, process letter → `investment-banking:cim-builder`, `investment-banking:teaser`, `investment-banking:buyer-list`, `investment-banking:process-letter` |
| Net proceeds and walk-away number | Asset vs stock vs F-reorg structure and tax law → `ma-tax-structuring` |
| C-corp stock holding period and §1202 | `qsbs-1202-planning` |
| Entity conversion before sale | `entity-selection-conversion` |
| Reviewed or audited statements | `audit-readiness` |
| Comparing LOIs | `loi-term-sheet-builder` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Owner goals: net after-tax number needed, timing, role after sale, employee priorities | Owner interview | Yes | STOP: without a target number the program has no finish line. |
| 3 years + TTM financials, monthly, with accounting basis | QBO, NetSuite, CPA | Yes | STOP; if cash-basis, plan accrual conversion as month-1 work. |
| Entity type, cap table, shareholder agreements, tax basis in the equity | Owner, CPA | Yes | STOP for the net-proceeds model. |
| Customer and contract data: top 20, terms, change-of-control clauses | CRM, contracts | Yes | Flag the concentration score as unscored. |
| Preliminary valuation or banker feedback | `lmm-valuation-and-normalization`, bankers | Optional | Produce a range from the skill, labeled [Est]. |
| Management team and key-employee agreements | HR | Yes | Score owner dependence at 0 and flag. |

## Procedure

**Model routing:** Steps 4 and 9 (tracker setup, data-room indexing, fee arithmetic, proceeds model) are mechanical: Haiku subagent or script. Steps 1-3, 5-8, 10 (scoring, trade-offs, banker choice, sell-vs-hold) need the top model.

1. **Decide sell, recap or hold (T-24 to T-18).** Capture the owner's after-tax target, then back-solve required price using the proceeds model (step 9). Get a non-binding valuation range. *Check:* a one-page decision memo with the required EV and the gap to the current range.
2. **Score value drivers** (weights sum to 100; each scored 0-5; score = Σ weight × score ÷ 5): recurring revenue share 12; customer concentration 12; owner dependence and management depth 15; financial reporting quality 15; growth and margin consistency 10; contracts and legal cleanliness 10; tax and structure 8; HR, IP and compliance 8; data-room readiness 5; valuation-expectation alignment 5. Evidence thresholds: recurring > 60% premium; top customer < 10-15% and top-5 < 40%; management runs the business 90+ days without the owner; three years of reviewed or audited statements; monthly close within 10 business days; contracts assignable with no change-of-control triggers. *Check:* every score cites evidence; two scorers.
3. **Rank by value at stake.** Value impact of a gap = weight × (5 − score) ÷ 5, then convert to turns using the multiple adjusters in `lmm-valuation-and-normalization` (±0.5-1.5x). Fix the top 3 detractors first. *Check:* a ranked list with dollar impact per item.
4. **Run the timeline.**
   - T-24 to T-18: strategy; structure review (C vs S; QSBS holding period under `qsbs-1202-planning`); estate planning; fix top 3 detractors.
   - T-18 to T-12: accrual GAAP; CPA review or audit (audit adds USD 30-150K [Est] but widens the buyer pool and speeds diligence); monthly close to BD8; KPI pack and 13-week cash flow; clean the cap table and related-party transactions (market-rate written leases); extend key contracts; management incentives (phantom equity or stay bonus tied to closing, `equity-incentive-design`).
   - T-12 to T-9: sell-side QoE; resolve findings; fix HR documents (offer letters, non-compete, IP assignment, misclassification); legal clean-up; insurance review; compliance (OSHA, Phase I if real estate, SOC 2 for software).
   - T-9 to T-6: data room, management presentation, 3-5 year projections tied to drivers, CIM and teaser, banker selection, buyer list.
   - T-6 to close: auction (step 8).
   *Check:* each milestone has an owner, date, and completion evidence.
5. **Commission the sell-side QoE** (`quality-of-earnings`, sell-side mode): EBITDA bridge, proof of cash, NWC peg and net debt, tax. Purpose: cut re-trades and defend Adjusted EBITDA with a third party. Cost USD 30-100K [Est]; reliance letters cost extra. Practitioners cite frequent post-diligence price changes without one (30-50% of LMM deals [Est, unverified]). *Check:* findings are fixed or disclosed before launch; the CIM EBITDA equals the QoE EBITDA.
6. **Build the data room** (index in `references/data-room-and-banker.md`): ten folders, three disclosure tiers, Q&A log with 48-hour response. *Check:* every document has an owner and a status; contracts have change-of-control clauses flagged.
7. **Select the banker.** Issue an RFP to 3 firms; score on sector deals (3+ of similar size in 24 months), buyer relationships, named senior team, references, valuation realism, fees. Fee formulas: Lehman 5-4-3-2-1 (5% of first USD 1M down to 1% above USD 4M); Double Lehman 10-8-6-4-2. Negotiate retainer credit, tail scope, escalators, definition of consideration. *Check:* a fee comparison on the same price points (see Formulas); fee on rollover is excluded.
8. **Run the process** (6-9 months engagement to close): prep 8-12 weeks, launch, IOIs weeks 4-6, management presentations weeks 6-8, LOIs weeks 8-10, exclusivity and confirmatory diligence weeks 10-18, close weeks 16-24 [Est]. Stage disclosure by tier. Compare bids on certainty, structure, NWC and debt-like definitions, and after-tax proceeds using `loi-term-sheet-builder`.
9. **Model after-tax proceeds and the walk-away number.** Net = price − debt − banker, legal and QoE/tax fees − taxes − escrows and holdbacks. Taxes: federal long-term capital gain rate plus NIIT where applicable (NIIT may not apply to an active S-corp owner's gain on an active interest under IRC §1411), state, ordinary-income recapture in asset sales (§1245), installment treatment for notes and earnouts (§453). Structure choice goes to `ma-tax-structuring`. *Check:* walk-away EV = the price at which net proceeds equal the owner's target.
10. **Post-signing readiness.** Hand peg and net debt to `closing-funds-flow-and-true-up`; plan transition (6-24 months consulting), management retention, and seller note or rollover documentation.

### Pre-sale sequencing: charitable remainder trusts and gifts before a binding sale

Added 2026-12-08 from the tax strategy atlas (entries 80 and 92, Capital "Charitable remainder trusts" and "Substance over form and the step transaction doctrine"; quotes verified in `resources/tax-strategy-atlas/_work/claims-2.jsonl`). Spotted by `tax-strategy-lens`; it belongs on the T-24 to T-12 timeline (step 4) because these options close when a sale becomes binding.

- **CRT rule (§664).** A CRAT pays "not less than 5 percent nor more than 50 percent of the initial net fair market value" (§664(d)(1)(A)); a CRUT pays "a fixed percentage (which is not less than 5 percent nor more than 50 percent) of the net fair market value of its assets, valued annually" (§664(d)(2)(A)); the charity's remainder must be at least "10 percent of the initial net fair market value" (§664(d)(1)(D)). The trust sells without immediate tax; the donor is taxed as payouts arrive.
- **Worked example [Calc].** Founder moves USD 5,000,000 of stock with USD 500,000 basis into a 5% CRUT before the sale: 4,500,000 × 23.8% = USD 1,071,000 of immediate capital gains tax avoided, deferred through payouts (year-1 payout USD 250,000). Charitable deduction = PV of the remainder (typically 20-40% of funding at these terms [Est]).
- **Sequencing.** The common-law tests (binding commitment, mutual interdependence, end result) can collapse a gift or CRT funding into the sale; a "transaction" "includes any series of steps carried out as part of a plan" (Reg. §1.6011-4(b)(1)). Example from the atlas [Calc]: QSBS gifted to a non-grantor trust on Monday and sold under a binding agreement on Tuesday leaves the USD 1,190,000 tax on a USD 5,000,000 gain with the founder, plus a 20% penalty of USD 238,000 if disallowed. Fund the CRT or complete the gift before an LOI with exclusivity, record the independent reason for each step, and keep each step exposed to real risk. Funding after a binding sale triggers assignment of income (Rev. Rul. 78-197 line) [unverified at primary source: ruling not fetched].
- **Never-list.** CRAT plus commercial annuity arrangements are a listed transaction effective July 9, 2026; certain CRT distributions (Reg. §1.643(a)-8) are listed and sales of CRT interests (Notice 2008-99) are a transaction of interest. A CRT that follows the §664(b) tier rules is unaffected.
- **Substantiation file.** Trust instrument (IRS sample forms), qualified appraisal for non-traded stock (Form 8283), dated step plan showing no binding commitment at funding, annual Form 5227, trustee records.
- **Tier.** PLANNING; CORE when funded with marketable securities before a binding sale; AGGRESSIVE when steps are compressed.
- **Routing.** CRT drafting and estate work: counsel and `claude-for-financial-advisors:estate-and-tax-brief`; QSBS interaction (§1202 stock gifted to a CRT): `qsbs-1202-planning`; deal structure: `ma-tax-structuring`.
- *Check:* funding date earlier than any LOI with exclusivity; appraisal dated within the funding window; payout and remainder tests computed.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Readiness score < 60 | Do not launch; 12-24 month remediation |
| Readiness 60-79 | Fix top detractors; launch in 6-12 months |
| Readiness ≥ 80 | Launch-ready |
| Top customer > 30% | Remediate or plan earnout; deal-risk red flag |
| Books on cash basis | Convert to accrual before QoE |
| Statements unreviewed and EBITDA > USD 3M | Plan review or audit |
| EV < USD 5M | Business broker (8-12%) vs banker minimum fee; compare net |
| EV USD 10-50M | Banker, 2-5% of EV, minimum USD 250-500K [Est] |
| Seller expectation exceeds comps by ≥ 1 turn | Reset before launch |
| LTM EBITDA declining at launch | Delay launch if feasible |
| Fee proposal lacks escalator, tail limit or retainer credit | Counter-propose |

### Secret CFO playbook additions
- **Real earnings vs exit optics.** Do not starve the business to dress EBITDA: diligence discounts anything that reverses or that the buyer must restore. Invest where the return clears a buyer's hurdle (20-25% IRR cited), document genuine one-offs, and sell sustainable earnings. If there is a credibility gap, choose between selling now with structure (earn-out, rollover, seller finance) and fixing first. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#real-earnings-versus-exit-optics), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#sell-now-or-fix-first-credibility-gap)

## Formulas

- Readiness score = Σ(weight_i × score_i) ÷ 5, weights sum to 100
- Gap value (points) = weight × (5 − score) ÷ 5
- Lehman fee (P in USD M) = 5% × min(P,1) + 4% × clamp(P−1, 0, 1) + 3% × clamp(P−2, 0, 1) + 2% × clamp(P−3, 0, 1) + 1% × max(P−4, 0), where clamp limits the value to the stated range, result in USD M
- Double Lehman fee = 2 × Lehman fee (10-8-6-4-2)
- Net proceeds = Price − debt payoff − fees − taxes − escrows held
- Taxable gain = equity proceeds − fees − tax basis in equity
- Walk-away EV = EV at which net proceeds = owner target

**Worked example** (USD K, owner of an S-corp, TTM Q3 FY26) [Calc]. Readiness scorecard, scores 0-5 against weights: recurring 3 (12), concentration 2 (12), owner dependence 2 (15), reporting 3 (15), growth 4 (10), contracts 3 (10), tax 3 (8), HR/IP 4 (8), data room 2 (5), expectations 3 (5). Σ = 36 + 24 + 30 + 45 + 40 + 30 + 24 + 32 + 10 + 15 = 286; ÷ 5 = **57.2**: below 60, so remediate 12-24 months. Largest gap: owner dependence, 15 × 3 ÷ 5 = 9.0 points; then concentration 7.2; then reporting 6.0.
Banker fee at USD 10,000K: Lehman = 50 + 40 + 30 + 20 + 1% × 6,000 = 60 → **200** (2.0%); Double Lehman = **400** (4.0%). At EV 12,000K: 220 and **440** (3.7%). Net proceeds at EV 12,000: debt 1,500 → equity 10,500; fees Double Lehman 440 + legal 180 + QoE/tax 60 = 680; tax basis 1,200; gain = 10,500 − 680 − 1,200 = 8,620; tax at 20% federal + 5% state [Est] = 25% × 8,620 = 2,155; **net = 10,500 − 680 − 2,155 = 7,665**. If the owner needs USD 8,500K net, walk-away EV is higher: each USD 1 of EV above adds (1 − 0.25) = 0.75 net before fee escalation, so required ΔEV ≈ (8,500 − 7,665) ÷ 0.75 = USD 1,113K, i.e., EV ≈ 13,113 (fee changes ignored in this approximation, [Calc]).

## Deliverable

1. **Headline:** `Readiness 57.2/100 (below 60): do not launch yet. Top gaps: owner dependence (9.0 pts), concentration (7.2). At EV USD 12.0M net proceeds USD 7.67M; owner target USD 8.5M requires EV about USD 13.1M.`
2. Readiness scorecard with evidence and owners; ranked remediation list with dollar impact.
3. 12-24 month timeline (Gantt) and sell-side QoE scope and budget.
4. Data room tracker and index; Q&A protocol.
5. Banker RFP matrix and fee comparison at three price points.
6. After-tax proceeds model with scenarios (stock sale, asset sale via `ma-tax-structuring`).
7. Process timeline. Everything `proposed`; the owner decides.

## Red flags

- Top customer > 30% or the owner is the key relationship.
- Negative NWC trend; books on cash basis; no CPA-prepared statements.
- Unresolved sales-tax nexus or worker misclassification.
- EBITDA declining in the LTM before launch; seller expectation ≥ 1 turn above comps.
- CIM numbers differ from the QoE; add-backs recurring three years.
- Banker valuation far above comps to win the mandate.

## Common mistakes

- Starting at launch instead of 18-24 months out; the multiple moves on the fixes.
- Hiring the QoE only after buyers' diligence begins.
- Comparing banker fees on percentage alone instead of dollars at several prices and tail terms.
- Ignoring the tax model until the LOI; structure may cost more than a turn of multiple.
- Using headline price for bid comparison rather than certainty and after-tax proceeds.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Quarterly from T-24 | Readiness rescore | CFO; owner reviews |
| T-12 | Sell-side QoE complete | CFO; CPA |
| T-9 | Banker engaged, data room live | Owner and CFO |
| During process | Weekly status, bid comparison | Banker; CFO; owner decides |
| Post-signing | Handoff to closing | Controller |

## Sources

- GF Data (2025 average 7.2x TTM Adjusted EBITDA, USD 10-500M TEV) via Mercer Capital [unverified at primary source: gfdata.com not reachable]; Gulfstar commentary (USD 100-250M about 10x H1 2025); Stanford and Yale research on recurring revenue (titles verified).
- Banker fee structures, retainers, tails, process durations and re-trade rates: practitioner [Est]; confirm via a banker RFP and IBBA / M&A Source market pulse.
- IRC §§1202, 1245, 1411, 453 (confirm current law; OBBBA changes to §1202 are in `qsbs-1202-planning`).
- Research: `research/03-mna.md` §2.11. Verify current: after-tax rates and state rate, QSBS limits.
