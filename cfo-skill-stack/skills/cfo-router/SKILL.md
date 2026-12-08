---
name: cfo-router
description: >-
  Front door for the CFO skill stack. Classifies any CFO, COO or holdco-CEO request (accounting, audit, tax prep, tax
  strategy, pricing, profitability, working capital, treasury, financing, risk, M&A, board/investor reporting, capital
  allocation), loads the client context, sequences the right new and existing skills in order, enforces the house
  answer style, and sends every external deliverable through tie-out review. Use when a request spans more than one
  finance domain, when it is unclear which skill applies, or for "what should I be focused on", "prep me for the board",
  "get this client ready for a sale/audit/raise/refi", "year-end", "CFO review of <client>".
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, deliverable-tieout-review]
  feeds: [all stack skills]
---

# CFO Router

Turns a request into an ordered skill chain, applies the operating doctrine, enforces house style, and stops a deliverable from leaving until it is tied out. The router does no domain work itself. It decides **how the problem is framed, which work, in what order, for which entity**.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to routing. Lenses firing by default: risk and controls, stakeholders and communication. No tax or pricing bullet: the router frames and sequences work, it computes nothing itself.

- **Set depth from reversibility and size, not from the wording.** A one-line question about a lender term sheet or an acquisition is Full depth; a long extraction is Light. Misclassifying depth is the router's main error: a Full decision handled as Light skips the pre-mortem, and a Light task handled as Full burns the client's hours. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#forecast-purpose-test-default-to-no-re-forecast))
- **Balance sheet before strategy is the steward gate.** Controllership, then FP&A, then strategy: a strategy output built on a close, cash view, control set or tax position scored 0 is provisional, and the remediation skill joins the chain first. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accountant-in-chief-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#inherited-finance-function-first-look-diagnostics))
- **Put dependencies and decisions in the first line.** When a chain needs a lender's, auditor's or CPA's consent inside 48 hours, say so before the analysis; when a number is missing, list it rather than let a step fill it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line); [FW](../../resources/secret-cfo/FRAMEWORKS.md#what--why--so-what--now-what-commentary))
- **Route a lens only where it changes the answer.** Each extra skill in the chain spends context and client time; a lens fires when it can move the recommendation by more than materiality, and a Full-depth answer lists the lenses scanned and not firing in one line. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules); [FW](../../resources/secret-cfo/FRAMEWORKS.md#four-information-buckets-head-fingertips-radar-bin))
- **When two routed skills disagree, show the assumption that differs.** A tax answer and a pricing answer that point opposite ways go to the decider as a labeled fact (the figure) and a labeled judgment (which assumption to trust), with the router's recommendation and confidence. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#what--why--so-what--now-what-commentary); [FW](../../resources/secret-cfo/FRAMEWORKS.md#intent-hierarchy-and-the-eight-political-faces))

## When to use / when not

Use for multi-domain or ambiguous requests and for event-driven programs (raise, sale, acquisition, audit, refinancing, year-end). For a clearly single-skill request ("compute our FCCR"), call that skill directly.

## Inputs

| Input | Source | If missing |
|---|---|---|
| Client / entity in scope | User message, `clients/*/CLIENT.md` | Ask which client. Never assume the last one discussed. |
| Client context | `clients/<client>/CLIENT.md` | Run `client-context-setup` first |
| Finance health score | `finance-health-diagnostic` output | For strategy requests on a client with no diagnostic, run it (or its 1-hour lite version) first |
| Deadline / audience | User | Ask once. Default audience is the owner/CEO. |

## Procedure

0. **Apply `cfo-operating-doctrine` (mandatory, every request).** Set the depth: Light (mechanical), Standard (analysis informing a decision) or Full (a decision on capital, price, structure, people or an outside stakeholder; any one-way door; impact ≥ 10× materiality). Frame the decision, the options and the decider before choosing skills; challenge the premise if the data contradicts it. Scan the lens triggers below and add the routed skill for every lens that fires. *Check:* the chain plan's first line states depth, decision and decider; a Standard or Full answer opens with the doctrine frame.
1. **Identify the client, entity, and period.** Load `CLIENT.md`. If `last_verified` is >90 days old or an event has occurred since, re-verify the fields this chain uses.
2. **Classify the request** with the routing table below. When a request matches an event program, use the program chain.
3. **Apply the steward gate.** If the diagnostic shows a score of 0 in close quality, cash visibility, controls, or tax compliance, strategy outputs (board strategy, capital allocation, M&A, pricing redesign) are labeled **provisional**. The chain then starts with the remediation skill for that domain. The user can override; record the override.
4. **Model routing — choose the model per step.** Data pulls, extraction, tagging and formatting go to a Haiku subagent or a script writing to disk. Routine drafting goes to Sonnet. Positions, synthesis, recommendations and board/investor/lender/auditor text stay with the top model.
5. **Run the chain.** Each skill's output file path is passed to the next. Do not re-read bulk data that a prior step already summarized to disk.
6. **Tie out.** Every external deliverable goes through `deliverable-tieout-review` in a fresh context. A `FAIL` verdict blocks the send.
7. **Answer in house style** (below) and list the next 1–3 actions with owner and date.

## Routing table

| Request pattern | Chain (→ = then) |
|---|---|
| "Should we…", "pressure-test this", "what am I missing", "CFO view on" | `cfo-operating-doctrine` (Full) → skills for each lens that fires → `deliverable-tieout-review` if the answer goes outside |
| "After-tax answer / tax angle on a strategic decision" | `tax-strategy-lens` → the executing tax skill it names |
| "What tax levers does this open?" / "Is this tax strategy worth it?" / "Is this legit?" / promoter pitch / quarterly tax question review | `tax-strategy-lens` (trigger map, materiality screen, risk ladder; never-list items → `tax-controversy-and-risk`) |
| "Board meeting / board pack" | `close:close` status check → `advisory:flux` → `fpa-analyst` (forecast) → `covenant-compliance-tracker` (if debt) → `kpi-architecture` (if no KPI dictionary) → `board-pack-builder` → `deliverable-tieout-review` |
| "Investor update" | `fpa-analyst` → `investor-update-writer` → `deliverable-tieout-review` |
| "Lender package / covenant / compliance cert" | `covenant-compliance-tracker` → `abl-borrowing-base` (if ABL) → `lender-reporting-package` → `deliverable-tieout-review` |
| "Cash is tight / runway" | `cash-flow-model-builder` (13-week) → `working-capital-diagnostic` → `scenario-stress-test`. Add `turnaround-cfo-playbook` if <8 weeks of runway or a forecast covenant breach. |
| "Build the operating plan / rolling forecast / reforecast / 13-week cash forecast / cash floor / why did we miss plan / forecast accuracy / can we release this hire" | `client-context-setup` → `kpi-architecture` (if no dictionary) → `operating-plan-and-rolling-forecast` → `covenant-compliance-tracker` (if debt) → `scenario-stress-test` → `board-pack-builder`. Add `turnaround-cfo-playbook` if the forecast breaches the cash floor within 4 weeks. |
| "Year-end / tax planning" | `tax-planning-meeting` (which orchestrates the tax skills) → `year-end-tax-close` → `small-business:tax-season-organizer` |
| "Tax return prep / CPA package" | `year-end-tax-close` → `business-return-prep-package` → `owner-1040-integration` → `small-business:tax-prep` |
| "1099s / W-2s / backup withholding / TIN" | `information-returns-1099-w2` |
| "Form 990 / 990-T / UBIT / excess benefit / 4958 / public support / nonprofit net assets / spin-out from a nonprofit (IP, shared services, board independence)" | `nonprofit-finance-and-compliance` → `spin-out-and-carve-out-finance` (if a spin-out) → `tax-strategy-lens` (structure) → `healthcare-pricing-and-reimbursement` (if referral or FMV pricing) → `deliverable-tieout-review` |
| "Carve-out / spin-out / spin-off / TSA / stand-alone costs / shared-cost allocation / IP transfer price / equity for the parent / tax-free spin / §355" | `spin-out-and-carve-out-finance` → `nonprofit-finance-and-compliance` (if a nonprofit parent) → `ma-tax-structuring` (form and step-up) → `healthcare-pricing-and-reimbursement` (if referrals or FMV pricing) → `technical-accounting-memo` (ASC 505-60, 350-40) → `deliverable-tieout-review` |
| "NIH / SBIR / STTR / grant budget / indirect rate / de minimis / single audit / allowable cost / ARPA-H grant" | `grants-and-federal-awards-finance` → `nonprofit-finance-and-compliance` (if a nonprofit parent or partner) → `equity-fundraising-playbook` (non-dilutive vs equity) |
| "Price a government proposal / FAR / wrap rate / fringe overhead G&A / TINA / CAS / DCAA / cost-plus / OTA / ARPA-H contract" | `government-contracts-pricing` → `grants-and-federal-awards-finance` (if grant or cooperative agreement) → `internal-controls-design` (accounting system) → `deliverable-tieout-review` |
| "Property tax / unclaimed property / escheat" | `property-tax-and-unclaimed-property` |
| "Foreign sub / 5472 / FBAR / paying a foreign vendor" | `international-tax-compliance-basics` |
| "Tax credits / WOTC / incentives / clawback" | `tax-credits-and-incentives` → `rd-expensing-and-credit` |
| "Estate tax / what if I die / buy-sell funding / gift shares / GRAT / IDGT / family entity discount / 529 / Trump account / foundation" | `owner-wealth-and-estate-planning` → `qsbs-1202-planning` → `exit-readiness-program` (route drafting to estate counsel) |
| "Sales tax / nexus" | `sales-use-tax-compliance` → `state-income-tax-nexus` |
| "Raise prices / margins down" | `gross-margin-bridge` → `customer-product-profitability` → `pricing-economics` → `price-increase-playbook` |
| "Discounting out of control" | `pocket-price-waterfall` → `discount-governance-deal-desk` |
| "Are we billing what the contracts say / revenue leakage / missed escalators / unbilled usage / audit contracts against invoices" | `client-context-setup` → `contract-revenue-leakage` → `pocket-price-waterfall` (if discounting is the leak) → `revenue-recognition-606` (accounting for recovered revenue) → `ar-credit-collections` → `deliverable-tieout-review` |
| "Price our AI / usage-based / platform product", "platform fee vs per read", "rails and reads", "credits or outcome pricing" | `customer-product-profitability` (cost-to-serve) → `ai-and-usage-based-pricing` → `revenue-recognition-606` (commits, credits, ramps) → `discount-governance-deal-desk` |
| "AI gross margin / cost per read / inference cost / reviewer cost per read / is the AI service profitable / unit economics of an AI product / regulated AI overhead" | `customer-product-profitability` (cost-to-serve) → `ai-unit-economics` → `ai-and-usage-based-pricing` (rate card) → `healthcare-pricing-and-reimbursement` (if regulated or a federal-programme buyer) → `rd-expensing-and-credit` (credit, §174A) → `deliverable-tieout-review` |
| "Price a healthcare service / AI read / device", "what does Medicare pay", "equipment for reads", "free pilot for a clinic", "MSO fee", "nonprofit related-party price" | `ai-and-usage-based-pricing` (cost stack, architecture) → `healthcare-pricing-and-reimbursement` (reimbursement anchor, guardrails, counsel gates) → `commercial-legal:review` |
| "What will buyers pay / pricing survey / Van Westendorp / Gabor-Granger / conjoint or MaxDiff / win-loss price analysis / value interviews with the economic buyer / how many respondents" | `willingness-to-pay-research` → `value-pricing-and-packaging` (tiers, fences) → `ai-and-usage-based-pricing` (cost floor) → `discount-governance-deal-desk` |
| "Hospital or health-system contract / paid pilot to contract / minimum commit and true-up / multi-year escalator / shared savings or outcomes pricing / value-based pricing for a clinical AI / purchasing-organisation net price" | `ai-and-usage-based-pricing` (floors) → `health-system-contracting-and-value-based-pricing` → `healthcare-pricing-and-reimbursement` (anchor, gates G1-G9) → `revenue-recognition-606` → `commercial-legal:review` |
| "MSO / friendly PC / corporate practice of medicine / pay physicians per read / contractor readers / who bills Medicare / reassignment / physician-owned entity" | `healthcare-pricing-and-reimbursement` (price and gates G1-G9) → `healthcare-entity-structuring` (entity, employment, billing, enrollment, risk tier) → `payroll-tax-compliance` (if contractors) → `commercial-legal:review` |
| "Related-party customer or vendor / founder's other company / arm's-length price file / one customer is most of revenue / concentration risk / customer HHI / lender asks about concentration" | `client-context-setup` → `related-party-and-concentration` → `intercompany-transfer-pricing` (if recurring group charges) → `nonprofit-finance-and-compliance` (if an exempt party) → `covenant-compliance-tracker` or `abl-borrowing-base` (if debt) → `lmm-valuation-and-normalization` (valuation view) |
| "Use AI in finance / automate the close / AP automation / AI for reconciliations / can we trust AI-coded entries / finance AI payback" | `finance-stack-selector` (if the core stack is open) → `finance-ai-roadmap` → `internal-controls-design` (review evidence, SoD) → `business-case-evaluator` (payback) → `audit-readiness` (auditor briefing) |
| "Cut costs" | `spend-and-vendor-optimization` → `saas-spend-audit` → `headcount-cost-modeling` → `zero-based-budget-review` |
| "Health insurance renewal / level-funded vs self-funded / ICHRA / stop-loss / do we owe the employer mandate payment / HSA or FSA limits" | `client-context-setup` → `benefits-cost-strategy` → `headcount-cost-modeling` → `payroll-tax-compliance` → `deliverable-tieout-review` |
| "Design the bonus plan / bonus pool / accrue the bonus / pay in March or December / bonus clawback" | `client-context-setup` → `cash-bonus-and-incentive-plans` → `headcount-cost-modeling` → `year-end-tax-close` (deduction timing) → `payroll-tax-compliance` (withholding) → `deliverable-tieout-review` |
| "Idle cash / bank risk / SVB-type worry" | `bank-counterparty-risk` → `treasury-investment-policy` |
| "Need financing / refinance" | `debt-financing-selector` → `cost-of-capital` → `covenant-compliance-tracker` (pro forma) |
| "Lease or buy / equipment financing / sale-leaseback / does a lease hide debt / bonus depreciation on a purchase" | `business-case-evaluator` (project first) → `lease-vs-buy-and-sale-leaseback` → `fixed-asset-tax-depreciation` → `covenant-compliance-tracker` → `technical-accounting-memo` (classification) → `deliverable-tieout-review` |
| "Raise equity" | `equity-fundraising-playbook` → `equity-round-economics` |
| "Payment fraud / vendor changed bank details" | `payment-fraud-controls` (immediately) → `internal-controls-design` |
| "Getting audited / lender wants audit" | `audit-readiness` → `accounting-foundation-setup` (if cash basis) → `revenue-recognition-606` / `technical-accounting-memo` → `internal-controls-design` → `audit-close-out` |
| "Accounting question on <contract/lease/equity/deal>" | `revenue-recognition-606` or `technical-accounting-memo` |
| "Where should capital go across the portfolio" | `holdco-capital-allocation` → `cost-of-capital` → `business-case-evaluator` |
| "Distribution / dividend" | `covenant-compliance-tracker` (distribution test) → `distributions-and-payout-policy` |
| "New client / onboarding" | `client-context-setup` → `finance-health-diagnostic` → `fractional-engagement-os` |
| "Am I personally liable / trust fund penalty / client stopped paying payroll taxes / sign this rep letter / get me on the D&O / limit my liability / signature authority" | `fractional-cfo-liability-shield` → `payroll-tax-compliance` (deposit tie-out) → `tax-controversy-and-risk` (if the IRS has written) → `turnaround-cfo-playbook` (if cash cannot cover payroll taxes) |
| "Reporting calendar / what do we send whom / monthly package for a client" | `client-context-setup` → `kpi-architecture` (if no dictionary) → `reporting-package-system` → builder per audience (`anthropic-skills:cb5-client-report`, `advisory:management-report` / `advisory:dashboard` / `advisory:flux` then `advisory:brand`, `board-pack-builder`, `lender-reporting-package`, `investor-update-writer`) → `deliverable-tieout-review` |
| "How do we compare / are our margins normal / what is the gap worth" | `client-context-setup` → `cfo-benchmarking` → `advisory:benchmark` → lever skill for the top gaps (`working-capital-diagnostic`, `gross-margin-bridge`, `price-increase-playbook`, `spend-and-vendor-optimization`, `headcount-cost-modeling`) → `deliverable-tieout-review` |

## Lens triggers (from `cfo-operating-doctrine`)

At Standard depth, run a lens only where it could change the answer; at Full depth, scan all six and list the ones not firing in one line.

| Signal in the request or the chain's output | Lens | Add to the chain |
|---|---|---|
| Pass-through entity; change to taxable income, distributions, entity, owner pay, deal structure, state footprint; an election or year-end window | Tax | `tax-strategy-lens`, which routes to the matching tax skill (`tax-planning-meeting`, `ma-tax-structuring`, `entity-selection-conversion`, `ptet-salt-planning`, `qsbs-1202-planning`, `s-corp-owner-compensation`, `state-income-tax-nexus`) |
| Price, discount, payment term, bundle, new offer, cost pass-through, contract win, cost-to-serve change | Value / pricing | `pricing-economics`, `value-pricing-and-packaging`, `pocket-price-waterfall`, `customer-product-profitability`, `ai-and-usage-based-pricing` (AI, usage or platform offer), `ai-unit-economics` (AI margin per unit), `healthcare-pricing-and-reimbursement` (buyer bills a federal health programme), `willingness-to-pay-research` (price research), `health-system-contracting-and-value-based-pricing` (hospital or payer contract terms) |
| Growth, capex, M&A, hiring wave, distribution, new debt, term change; anything with a working-capital or covenant effect | Cash and capital | `cash-flow-model-builder`, `working-capital-diagnostic`, `scenario-stress-test`, `cost-of-capital`, `covenant-compliance-tracker` |
| New process, system, payment flow, approval limit, hedge, counterparty, accounting-policy choice | Risk and controls | `internal-controls-design`, `payment-fraud-controls`, `erm-risk-register`, `technical-accounting-memo`, `finance-ai-roadmap` (AI in the finance function) |
| Bonus, commission, KPI target, reorganization, cuts, key-person dependence | People and incentives | `sales-comp-margin-design`, `equity-incentive-design`, `kpi-architecture`, `headcount-cost-modeling` |
| Board, lender, investor, buyer, auditor or employee audience; bad news; a decision someone else must approve | Stakeholder and communication | `board-pack-builder`, `lender-reporting-package`, `investor-update-writer`, `reporting-package-system` |

`tax-strategy-lens` is live (dept 4B). It spots, sizes and tiers levers and names the executing skill; it does not compute a lever in depth. Chain it before the executing tax skill whenever the tax lens fires.

## Event programs

| Program | Chain |
|---|---|
| **Buy a company** | `acquisition-strategy-and-sourcing` → `lmm-valuation-and-normalization` → `loi-term-sheet-builder` → `quality-of-earnings` (buy-side) + `private-equity:dd-checklist` → `ma-tax-structuring` → `debt-financing-selector` → `closing-funds-flow-and-true-up` → `purchase-price-allocation` → `finance-integration-100-day` |
| **Sell a company** (12–24 months out) | `exit-readiness-program` → `quality-of-earnings` (sell-side) → `ma-tax-structuring` (seller) → `investment-banking:cim-builder` / `investment-banking:teaser` / `investment-banking:buyer-list` |
| **First audit** | `audit-readiness` → `accounting-foundation-setup` → `technical-accounting-memo` → `internal-controls-design` → `audit-close-out` |
| **Raise** | `equity-fundraising-playbook` → `equity-round-economics` → `board-pack-builder` (data room financials) |
| **Year-end** (Oct–Jan) | `tax-planning-meeting` → `retirement-plan-tax-design` / `fixed-asset-tax-depreciation` / `ptet-salt-planning` as selected → `year-end-tax-close` → `entity-governance-calendar` |
| **Annual plan** | `strategic-plan-3yr` → `annual-budget` → `operating-plan-and-rolling-forecast` → `headcount-cost-modeling` → `scenario-stress-test` → `board-pack-builder` |

## House style (enforced on every answer)

- Standard and Full depth answers open with the doctrine frame: recommendation, number, driver, confidence, revisit trigger; then decision and decider, door type, cash vs profit, timing vs performance, pre-mortem, lenses that fired.
- Conclusion first: the number and its driver. Support second, then caveats in one line.
- Every figure carries currency, units and period. Derived figures show their calculation.
- Provenance tags: `[Data]`, `[Calc]`, `[Est]` (with the assumption stated).
- Variance thinking: separate volume, price, mix and FX. Flag policy-choice and timing effects separately from performance.
- Use a table for more than 3 comparable figures.
- If an input is missing, say what is missing. Never fill the gap with a plausible number.
- Challenge the framing when the data contradicts it.
- No praise, filler, generic best-practice lists, or advisor disclaimers.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Diagnostic domain score = 0 in close, cash, controls or tax | Strategy outputs labeled provisional; remediation skill runs first |
| `CLIENT.md` `last_verified` > 90 days, or structural event since | Re-verify fields used by the chain before any external deliverable |
| Any request | `cfo-operating-doctrine` step 0 runs first; depth stated in the chain plan |
| Lens fires (see Lens triggers) | Its routed skill joins the chain before the recommendation step |
| Request matches ≥2 routing rows | Use the event program if one fits; else run rows in dependency order: data → analysis → recommendation → deliverable → tie-out |
| Deliverable audience is external (board, lender, investor, auditor, buyer, IRS/CPA) | `deliverable-tieout-review` mandatory; FAIL blocks send |
| Deadline ≤ 48h and chain needs a third-party consent (lender, auditor, CPA) | Surface the dependency in the first line of the answer |
| Step is extraction/pull/format | Haiku subagent or script → file on disk; only the summary enters context |
| Step is a position, recommendation, or external text | Top model |

## Deliverable

Before running: a chain plan (≤8 lines) — depth, decision and decider, client, entity, period, lenses firing, skills in order, model per step, deliverable and audience, deadline. After running: the final answer in house style, the tie-out verdict line, and next actions:

```
Standard · decide: approve FY27 plan (board) · lenses: cash, stakeholder · not firing: tax, value, risk, people
Acme Corp · FY26 Q4 board pack · audience: board · due 2026-12-17
1 close:close status (Haiku pull)   2 advisory:flux   3 fpa-analyst reforecast
4 covenant-compliance-tracker       5 board-pack-builder   6 deliverable-tieout-review (fresh context)
```

## Common mistakes

- Running domain skills before loading `CLIENT.md` — the entity type and FYE drive half the tax and accounting rules.
- Letting a skill re-pull data an earlier step already wrote to disk (wastes credits, creates version drift).
- Treating tie-out as optional on "internal" decks that end up forwarded to a lender or investor.
- Routing a year-end question straight to tax prep, skipping the planning window that closes on Dec 31.
- Choosing skills before framing the decision and the decider (doctrine step 1), so the chain answers a question nobody is deciding.
- Pasting all six lenses into every answer. Lenses that do not change the answer are omitted; boilerplate means the lens was not applied.

## Red flags the router itself catches

- The request names one client while the loaded files belong to another. Stop and confirm.
- An external deliverable was requested and the tie-out step was skipped.
- Strategy work requested for a client whose books are not closed for the period in question.
- A deadline inside 48 hours on a chain that requires a lender's or auditor's consent. Flag the dependency immediately.

## Cadence & ownership

Invoked per request. The fractional CFO owns the chain and the final sign-off.

## Sources

`CATALOG.md` (full skill list and merges); `STANDARDS.md` (house style); `cfo-operating-doctrine` and `DOCTRINE.md` (thinking sequence and lenses); research `00` §1 chaining notes; `06` §2.1 steward-gating rubric.
