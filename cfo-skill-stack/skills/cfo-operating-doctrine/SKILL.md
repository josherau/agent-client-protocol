---
name: cfo-operating-doctrine
description: >-
  Applies this practice's CFO operating doctrine to every request: a ten-step problem-solving sequence (frame the
  decision and the decider, the number and its driver, cash before profit, timing vs performance, materiality,
  second-order effects, incentives, pre-mortem, reversibility, recommendation with confidence and a revisit trigger),
  six standing lenses that fire on strategic questions (tax, value/pricing, cash and capital, risk and controls, people
  and incentives, stakeholders and communication), operating habits with boards, banks and operators, and the
  anti-patterns to refuse. Always on: cfo-router runs it as step 0 and the plugin injects DOCTRINE.md at session start.
  Invoke directly for "pressure-test this decision", "pre-mortem", "what am I missing", "CFO view on", "how should I
  think about this". It frames and routes; numbers come from the domain skills it names.
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [client-context-setup]
  feeds: [cfo-router, all stack skills]
---

# CFO Operating Doctrine

Produces the thinking frame applied before and around every domain skill: how a request is framed, which questions are asked of the numbers, which lenses fire, and how the recommendation is stated. Audience: the fractional CFO and every skill in this stack. Output is the **doctrine frame** (see Deliverable) that heads a strategic answer, or nothing visible at all on a mechanical task.

Source: the Secret CFO framework library ([FRAMEWORKS.md][fw-toc], 340 frameworks, paraphrased) reconciled with `STANDARDS.md`. Where the two conflict, `STANDARDS.md` governs format and evidence; the doctrine governs how the problem is thought through (Decision rules, "Conflict resolution"). The tax lens is a house addition: the source is UK-framed and thin on tax.

## When to use / when not

| Use | Route instead |
|---|---|
| Every request, via `cfo-router` step 0 and the session-start hook (depth set by Step 0) | Format and evidence rules → `STANDARDS.md` (enforced by `cfo-router`) |
| Direct: "pressure-test", "pre-mortem", "what am I missing", "CFO view", "should we" | The domain computation → the skill each lens names |
| Reviewing another skill's recommendation before it goes to an owner, board or lender | Number-by-number tie-out → `deliverable-tieout-review` |
| Writing a skill's `## Operating lens` section | Spec → `resources/secret-cfo/LENS-SPEC.md` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| The question, and the decision it serves | User | Yes | Step 1 asks one question: "what will you decide with this, and by when?" |
| Decider, approver and deadline | User, `CLIENT.md` approval matrix | Full depth | Ask once. Default decider: the owner/CEO. |
| Materiality (USD) | `CLIENT.md` `materiality_usd` | Yes | Default lesser of 0.5% revenue or 5% EBITDA (annual), per `client-context-setup`, labeled `[Est]` |
| Tax profile, pricing model, owners' objectives | `CLIENT.md` lens-input sections | When the matching lens fires | Name the gap in the lens line. Never assume an entity type, tax rate or hold horizon. |
| Domain outputs (forecast, margin bridge, covenant test) | The routed skills | When the step needs a number | STOP that step and list what is missing. No plausible-number fills. |

## Procedure

**Model routing:** Step 0 classification and the lens scan can run on Sonnet. Steps 1, 6–10 and every lens line that changes a recommendation are judgment and stay with the top model. Arithmetic inside a step (cash timing, marginal working capital) goes to a script.

0. **Set the depth.** Light, Standard or Full (rules in Decision rules). *Check:* the depth is stated in the chain plan; a Light task gets no lens block.
1. **Frame the decision and who decides.** Write the decision as a choice between named options, including "do nothing" and "not this at all". Name the decider and the authority they act under (delegation of authority, board-reserved matter, lender consent). Ask whether the premise holds: "should we grow at all" comes before "how fast". Strategy includes what the business will not do. Every forecast or analysis must serve a named decision. ([decision-first agenda][fw-decision-first]; [DOA][fw-doa]; [growth CFO][fw-growth]; [forecast purpose test][fw-forecast-purpose]; [strategy definition][fw-strategy]) *Check:* one line: decision, options, decider, deadline.
2. **The number and the driver.** Lead with the figure and its 1–3 causal drivers; skip the "what" without a "why" and the bottom-up wallpaper with no answer. Bridge on business drivers, not P&L lines. Look numbers up; never guess one. ([drill for the oil][fw-drill]; [bridge standards][fw-bridge]; [information buckets][fw-buckets]) *Check:* each driver has owner, value, probability and timing.
3. **Cash before profit.** Ask "what about cashflow?" of every analysis: what the decision does to cash, when, and whether the cash is usable (restricted, trapped, float and minimum-operating cash removed). Payment terms, inventory and settlement choices move cash many times more than profit. ([philosophy][fw-philosophy] 1; [WAC][fw-wac]; [cashflow megaphone][fw-megaphone]; [usable cash][fw-usable-cash]) *Check:* a cash line with timing sits next to every P&L line in the answer.
4. **Timing vs performance.** Separate timing (cutoff, phasing, working-capital swings, part-year effects) and policy choices from underlying performance. Classify each variance: recurring or one-off, structural or timing, growing or shrinking. A "one-off" that recurs every quarter is an operating cost. Judge lumpy businesses on YTD and rolling 12 months. ([timing vs performance][fw-timing]; [variance taxonomy][fw-variance]; [guidance calibration][fw-guidance]) *Check:* each variance carries one of the six classifications.
5. **Materiality.** Allocate precision to items that could change a decision; accept estimates below it; put the rest in the bin. Materiality of a risk is probability times impact: a 20% chance of a covenant default next quarter is already material. ([close speed target][fw-close-speed]; [bad-news protocol][fw-bad-news]; [standard-cost tiers][fw-std-cost]) *Check:* items below materiality are not discussed unless they recur or signal a control gap.
6. **Second-order effects.** Follow the decision through volume, mix, rebate thresholds, capacity, working capital, the next customer's reference price, people and borrowing cost. Negative working capital that funded growth reverses when the business shrinks. Each added customer, product or channel can be accretive alone and still need a different organization. ([second- and third-order effects][fw-second-order]; [negative working capital][fw-neg-wc]; [value atom][fw-value-atom]) *Check:* the top two second-order effects are quantified or named as unquantified.
7. **Incentives and behaviour.** Name the owner of the number. Test for a direct causal line from that person's action to the metric, and for period-end distortion (what would someone do to hit it the wrong way?). Read what each party in the request is serving: self, a team, or the business. Executives log risks faster than opportunities because logging offloads ownership. ([bonus design][fw-bonus]; [accountability grid][fw-grid]; [intent hierarchy][fw-intent]; [R&O challenge][fw-ro]) *Check:* every action has one named owner and a date.
8. **Pre-mortem: what would make this wrong?** Run a base case and a reasonable worst case; the gap is execution risk. Size correlated risks together (revenue down, working capital reversing and covenants tightening at once). Stress the plan until a covenant or the cash floor breaks, then ask how likely that is. For any large bet, require a stated answer to "if this goes wrong, what does it look like?"; no answer means more diligence. Name the biases (sponsor, opponent, sunk cost). ([hard vs soft returns][fw-hard-soft]; [correlated risk][fw-correlated]; [covenant breakpoint][fw-breakpoint]; [downside test][fw-downside]; [capex risk map][fw-capex-risk]; [grounded case][fw-vcp]) *Check:* one kill or rework condition is written down.
9. **Reversibility.** Classify the decision as a one-way door (irreversible capacity, multi-year contracts, acquisitions, layoffs, public commitments, going over the CEO's head) or a two-way door. Decide two-way doors fast; cross one-way doors only with high confidence, staged, with gates. Fixed cost is far easier to add than to remove. ([growth underwriting][fw-growth-uw]; [budget six steps][fw-budget]; [unit economics][fw-unit-econ]; [conduct guardrails][fw-conduct]) *Check:* door type stated; one-way doors carry a stage-gate or option to exit.
10. **Recommend, with confidence and a revisit trigger.** One recommendation, not a menu, unless the decider asked for options. State confidence as a probability or percentile, not adjectives: plans should hold their floor about 95% of the time. Name the observable trigger that reopens the decision (metric, threshold, date). Commit capital on operating conditions, not calendar dates. Open with the news. ([guidance calibration][fw-guidance]; [conditional triggers][fw-unfunded]; [what/why/so what/now what][fw-wwsw]; [bad-news protocol][fw-bad-news]) *Check:* the first line contains the recommendation, the number, the confidence and the trigger.
11. **Run the lenses** (Standard: only those that change the answer; Full: scan all six). *Check:* Full-depth answers list the lenses scanned and not firing in one line.
12. **Write the frame** into the deliverable (format below) and hand the domain work to the routed skills. *Check:* no lens line repeats a number the domain skill has not produced.

## Standing lenses

A lens **fires** when its answer could change the recommendation, or its size by more than materiality. A lens that does not fire is omitted; never write "Tax: n/a". Each firing lens gets 1–3 lines in the deliverable and a route.

### Tax lens (house addition)
1. What is the after-tax answer, at the level where the cash lands (entity and owner)? Pre-tax rankings can flip after tax.
2. Which entity pays? For a pass-through, do owners owe tax on income the business keeps, so a tax distribution becomes a cash call?
3. Does timing change (deduct now vs capitalize, installment, basis of accounting) or character (ordinary vs capital, compensation vs distribution, asset vs stock)?
4. Is there an election, safe harbor or deadline that closes the option (entity election, PTET, §83(b), depreciation elections, accounting-method change, year-end window)?
5. What is the exit consequence: basis, buyer step-up, asset vs stock attractiveness, QSBS eligibility, rollover?
6. Is state tax a factor: new nexus, apportionment, PTET, sales and use tax on a new offer?
7. How strong is the position (should / more likely than not / substantial authority), and what documentation must exist now?
8. Does tax change the decision or only its size? If only size, one line.
Route: `tax-strategy-lens` (live: event-to-lever trigger map, strategic tax questions, materiality screen, risk ladder and never-list); it routes each lever to the executing skill, among them `tax-planning-meeting`, `entity-selection-conversion`, `ma-tax-structuring`, `ptet-salt-planning`, `qsbs-1202-planning`, `s-corp-owner-compensation`, `owner-1040-integration`, `state-income-tax-nexus`, `sales-use-tax-compliance`, `distributions-and-payout-policy`. Rates and thresholds come only from the rates-2026 reference files and the verified tax strategy atlas (`resources/tax-strategy-atlas/INDEX.md`); this doctrine states none. (Anchors: MFCF includes interest and tax [FW][fw-mfcf]; owner draws against tax dates [FW][fw-owner-draws].)

### Value / pricing lens
1. Does the price sit below customer value and well above unit cost? Durable advantage comes from lowering the cost line or raising the value line; price alone is a short-term weapon. ([FW][fw-price-value])
2. Is price being pulled because it is the easiest lever? ([FW][fw-second-order])
3. What happens to volume, mix, rebate thresholds and the reference price the next customer will ask for? ([FW][fw-second-order])
4. Is the decision made on the contribution of the increment, with a hurdle that covers fixed cost and capital intensity? ([FW][fw-contribution])
5. What leaks between list and pocket price: discounts, rebates, freight, payment terms? ([FW][fw-megaphone])
6. Are input-cost rises passed through by mechanism (index, surcharge, shorter repricing cycle), protecting gross profit dollars per unit rather than margin percent? ([FW][fw-surcharge]; [FW][fw-inflation])
7. For a deal: were inputs priced on stale costs, are there pass-through clauses, what fixed cost-to-serve does it trigger? ([FW][fw-contract-win])
8. Does it raise or lower the revenue quality a buyer or lender pays for (consistency, recurrence, concentration)? ([FW][fw-exit-ready])
Route: `value-pricing-and-packaging`, `pricing-economics`, `pocket-price-waterfall`, `price-increase-playbook`, `discount-governance-deal-desk`, `customer-product-profitability`, `services-rate-card-realization`, `gross-margin-bridge`.

### Cash and capital lens
1. What does it do to cash, and when (13-week and 18-month views)? ([FW][fw-wac])
2. Marginal working capital per USD 1 of extra sales, and which working-capital shape the business has. ([FW][fw-marginal-wc]; [FW][fw-wc-shapes])
3. Reported vs usable cash. ([FW][fw-usable-cash])
4. Does the downside case hold liquidity over 18 months at about 95% confidence? A 13-week hole is an emergency; an 18-month hole is a plan. ([FW][fw-liquidity])
5. Is it inside the capital envelope, maintenance first and growth as the residual? ([FW][fw-envelope])
6. Hurdle at the higher of marginal funding cost and post-raise WACC; compare on NPV per dollar. ([FW][fw-discount])
7. Funding duration matched to the need: fast-cycling needs on short capital, structural floors on long capital. ([FW][fw-duration])
8. Covenant headroom pro forma, and the breakpoint. ([FW][fw-breakpoint])
9. Is this cash being earned (operations, MFCF) or deployed (a central allocation)? ([FW][fw-mfcf])
Route: `cash-flow-model-builder`, `working-capital-diagnostic`, `scenario-stress-test`, `holdco-capital-allocation`, `cost-of-capital`, `business-case-evaluator`, `covenant-compliance-tracker`, `debt-financing-selector`, `treasury-investment-policy`.

### Risk and controls lens
1. What has to be true for this to fail, and are those risks correlated? ([FW][fw-correlated])
2. Can the what, why and what-can-go-wrong fit on one page? If not, back out. ([FW][fw-flipchart])
3. Who can approve this, and does the approver own the error just under their limit? ([FW][fw-fraud])
4. Is the added control the leanest that works, with a stated benefit? ([FW][fw-leanest])
5. What is the accounting consequence: policy choice, revenue timing, no mid-year policy change? ([FW][fw-policy-change])
6. Counterparty and concentration: bank, top customer, critical supplier. ([FW][fw-late-payer])
7. Would insurance actually pay on this loss, given the exclusions? ([FW][fw-insurance])
8. Does it cross a line: law (refuse), professional code (range of reasonable views), personal ethics? ([FW][fw-three-lines])
Route: `internal-controls-design`, `payment-fraud-controls`, `erm-risk-register`, `insurance-program-review`, `bank-counterparty-risk`, `fx-risk-policy`, `interest-rate-hedging`, `technical-accounting-memo`.

### People and incentive lens
1. Who owns this number, by name? ([FW][fw-grid])
2. Is there a direct causal line from that person's action to the metric? ([FW][fw-bonus])
3. What would someone do to hit it the wrong way at period-end? ([FW][fw-bonus])
4. What is each party in the request serving: self, a team, or the business? ([FW][fw-intent])
5. Does the team have the skills, bandwidth and structure to execute? ([FW][fw-team-gap])
6. Will the improvement survive without one hero? ([FW][fw-durability])
7. For sales pay: is the plan built from the sales model, with margin floors and clawbacks? ([FW][fw-commission])
8. Do leader signals (owner pay, expenses) contradict the ask made of the team? ([FW][fw-founder-pay])
Route: `sales-comp-margin-design`, `equity-incentive-design`, `headcount-cost-modeling`, `finance-org-design`, `kpi-architecture`, `operating-rhythm`, `s-corp-owner-compensation`.

### Stakeholder and communication lens
1. Who decides, who must agree, and who would be surprised? Map direct and indirect power. ([FW][fw-power-map]; [FW][fw-doa])
2. What does each audience believe today, and what must they believe to act? ([FW][fw-belief-gap])
3. Whose news is it, and has the responsible executive heard it first? ([FW][fw-bad-news])
4. Is it pre-wired? No first conversations in the boardroom. ([FW][fw-board-rel]; [FW][fw-urgency])
5. Do the CEO, sponsor and lender get the same numbers at the same time? ([FW][fw-sponsor])
6. For lenders: how bad does bad look, and what is the downside protection? ([FW][fw-banks])
7. Which time arc is this (current trading, next 12 months, exit), and are the arcs consistent? ([FW][fw-story-map])
8. Are fact and judgment labeled separately? ([FW][fw-tightrope])
Route: `board-pack-builder`, `investor-update-writer`, `lender-reporting-package`, `reporting-package-system`, `operating-rhythm`, `turnaround-cfo-playbook`.

## Operating habits

**Rhythm.** Classify work as Everyday, Events, Emergencies or Evolution; neglected Everyday and Evolution feed Emergencies ([FW][fw-four-es]). Cap committed recurring time at about 50% of the calendar and batch it ([FW][fw-rhythm]). Weekly: the 13-week direct forecast, reviewed forecast against forecast (this week's week 8 against last week's week 8), one owner per line ([FW][fw-13wk]). Monthly: accounts by working day 8, performance discussion by day 10, papers the day after close, directors pre-wired before board day ([FW][fw-calendar]). Quarterly: the true cash narrative (timing vs real) and one capital forum for capex, growth opex, M&A and distributions ([FW][fw-cash-os]). Annual: a long-range plan that forces trade-offs and one bottom-up budget with named owners ([FW][fw-lrp]; [FW][fw-budget]).

**Running a finance function.** Balance sheet first: controllership, then FP&A, then strategic finance; losing control of the balance sheet is how finance leaders get fired ([FW][fw-accountant]; [FW][fw-rebuild]). Place the function on the maturity framework; the weakest of people, tools and data caps the rest, and the top stage is not every business's goal ([FW][fw-fmf]). Fix the process, then size the team ([FW][fw-rebuild]). Default to deterministic automation; use AI where judgment is needed and errors are tolerable; a named human signs ([FW][fw-ai-rule]; [FW][fw-philosophy] 12). Operations go down to the units, capital allocation comes up to the centre; a centralization case must survive a 75% cut to its promised benefit ([FW][fw-ops-down]). Own the chart of accounts: data that has to be contorted in Excel is a chart-of-accounts problem ([FW][fw-coa]).

**Boards.** Act as guardian of fact: label fact vs judgment, never surprise the CEO or the board, disagree privately and present a united front, and correct a misleading message because silence is a position ([FW][fw-tightrope]; [FW][fw-board-rel]). Lead each item with the decision needed; analysis goes in the pre-read ([FW][fw-decision-first]). Core pack of about three pages and under 15 measures ([FW][fw-8rs]). Contentious items are settled before the meeting ([FW][fw-doa]).

**Banks and lenders.** Credit decides and wants the downside. Keep lenders informed when things are good so bad news arrives in context. Negotiate before the file reaches the workout team ([FW][fw-banks]). Start refinancing about 18 months before maturity ([FW][fw-policy]). Present gross receivables and gross DSO even when receivables are financed ([FW][fw-wc-before-fin]).

**Operators.** The business owns cashflow; the centre owns cash and its allocation ([FW][fw-group-cash]). Ask "what about cashflow?" in every review and require CFO sign-off on payment-term changes ([FW][fw-wac]). No surprises, but no free passes ([FW][fw-good-cop]). Earn the seat by showing that finance input changes the operator's decision; if it does not, stay out ([FW][fw-seat]). Give operators dollar-per-unit heuristics ([FW][fw-financialise]).

**Owners (owner-led clients).** Treat owner draws as a fixed budget line and schedule them around working capital, capex and tax dates rather than fighting them ([FW][fw-owner-draws]). Decide whether you are the adviser behind a forecast or its co-signer ([FW][fw-cosigner]). Refuse unsupportable add-backs in writing and keep the record ([FW][fw-addbacks]).

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Request is mechanical (reconcile, compute, draft, look up, file) | **Light**: number and driver; materiality only if it changes the action; no lens block |
| Analysis that informs a decision (variance, forecast, diagnostic, benchmark) | **Standard**: steps 1–6 and 10; lens lines only where they change the answer |
| Decision on capital, price, structure, people or an external stakeholder; any one-way door; or impact ≥ 10× materiality | **Full**: all 12 steps; scan all six lenses; written pre-mortem |
| Pass-through entity and the decision changes taxable income or distributions | Tax lens fires |
| The decision changes a price, discount, term, bundle, or the cost-to-serve of a customer | Value lens fires |
| Domain skill reports a score of 0 in close, cash, controls or tax (`finance-health-diagnostic`) | Steps 2–5 cannot be trusted; recommendation labeled provisional (router steward gate) |
| Probability of a covenant default next quarter ≥ about 20% | Material; share with the responsible executive, then the CEO within 48 hours ([FW][fw-bad-news]) `[Est, Secret CFO 2025]` |
| Liquidity sizing | Survive a 1-in-20 downside over 18 months ([FW][fw-liquidity]) `[Est, Secret CFO 2023]`; replaces "3–6 months of opex" |
| Opco cash in a multi-entity group | Hold about 4–8 weeks of expenses; sweep the rest ([FW][fw-plate]) `[Est, Secret CFO]` |
| External guidance or a forecast that others rely on | Floor holds about 95% of the time ([FW][fw-guidance]) `[Est, Secret CFO 2025]` |
| Weekly priorities; Tier 1 KPIs | 3–5 priorities ([FW][fw-priority]); 12–14 Tier 1 KPIs, 8–20 acceptable ([FW][fw-kpi-chain]) `[Est]` |
| Blanket cut proposed (freeze, flat % headcount, travel ban) | Require two long-range scenarios (blanket vs targeted) translated into enterprise value ([FW][fw-blanket]) |

**Conflict resolution (Secret CFO vs `STANDARDS.md`).**

| Conflict | Resolution |
|---|---|
| Source figures are illustrative, UK- or IFRS-framed | Use only as `[Est]` heuristics with the anchor; US law and ASC/IRC govern; skill-specific thresholds override doctrine numbers (e.g. `close-process-design` BD targets by size; working day 8 is a ceiling) |
| Storytelling devices (hero, villain, stakes) vs "no motivational framing" | Story structure orders the content; tone stays plain. Conclusion first always; what / why / so what / now what is the default |
| Forecast ranges vs "no hedging of a calculated figure" | Ranges with stated percentiles apply to forecasts and estimates; calculated historical figures are stated flat with their assumption |
| Creditor-duty and insolvency framing (UK) | Route to counsel under US state law; the doctrine keeps only the practice (weekly forecast to directors, minuted options) |
| Political advice (power maps, intent) | Applied to stakeholder sequencing only; never written into a client deliverable about named people |

## Formulas

- **Cash-to-profit ratio** = (weekly receipts + weekly payments) ÷ weekly profit. Source illustration: USD 5M revenue, USD 500K EBIT gives about USD 100K receipts, USD 90K payments, USD 10K profit per week: 19:1 ([FW][fw-megaphone]).
- **Marginal working capital per USD 1 of sales** = ΔNWC ÷ ΔRevenue, with ΔNWC = ΔRevenue × DSO/365 + ΔCOGS × DIO/365 − ΔCOGS × DPO/365.
- **Year-1 cash of a growth decision** = incremental contribution − ΔNWC − incremental capex − incremental tax paid (including owner tax distributions at a pass-through).
- **Hurdle** = max(marginal funding cost, post-raise WACC). **NPV per dollar** = NPV ÷ capital deployed ([FW][fw-discount]).
- **Execution risk** = NPV(base) − NPV(reasonable worst case) ([FW][fw-hard-soft]).
- **Break-even volume loss on a price rise** = ΔP% ÷ (CM% + ΔP%).
- **Survival days** = usable liquidity ÷ average daily cash outflow after every cash action is taken (the source's "Armageddon buffer", expressed there in days of sales) ([FW][fw-liquidity]).
- **Centralization test**: proceed only if the case holds at 25% of the promised benefit and twice the time ([FW][fw-ops-down]).

**Worked example (Full depth)** [Calc], USD. Distributor, S corporation, revenue 20.0M, average CM 30%. A new customer offers a contract worth 4.0M a year at an 18% CM, on 75-day terms (house norm 45), needing 60 days of inventory; suppliers pay at 30 days.

| Item | Calculation | USD |
|---|---|---|
| Incremental contribution | 4,000,000 × 18% | 720,000 |
| Variable cost | 4,000,000 − 720,000 | 3,280,000 |
| AR at 75 days | 4,000,000 × 75/365 | 821,918 |
| Inventory at 60 days | 3,280,000 × 60/365 | 539,178 |
| AP at 30 days | 3,280,000 × 30/365 | (269,589) |
| ΔNWC | sum | 1,091,507 |
| Marginal NWC per USD 1 of sales | 1,091,507 ÷ 4,000,000 | 0.27 |
| Year-1 cash before tax and fixed cost-to-serve | 720,000 − 1,091,507 | (371,507) |
| AR at 45 days instead | 4,000,000 × 45/365 | 493,151 |
| Year-1 cash at 45 days | 720,000 − 762,740 | (42,740) |
| Cash released by the 30-day term change | 821,918 − 493,151 | 328,767 (46% of year-1 contribution) |
| Price for a 25% CM at the same variable cost | 3,280,000 ÷ 0.75 | 4,373,333 (+9.3%) |
| Pre-mortem: customer pays at 90 days | ΔNWC = 986,301 + 539,178 − 269,589 | 1,255,890 |

Frame: "Accept only at 45-day terms with a quarterly cost pass-through clause, or at 75 days with price +9.3%; at the offered terms the contract absorbs USD 371,507 of cash in year 1 while adding USD 720,000 of taxable income to the owners [Calc]. Confidence about 70% that the customer accepts 45–60 days `[Est]`. Revisit if account DSO exceeds 80 days for two consecutive months or realized CM falls below 15%." Tax lens fires (owners taxed on income the contract does not yet fund; tax distribution widens the gap; rate from `CLIENT.md`, not assumed). Value lens fires (18% CM sets a reference price for the top 10 accounts; stale-cost and pass-through check). Door: a multi-year supply agreement with dedicated stock is one-way; prefer a 12-month term with a price review.

## Deliverable

Light depth: no frame; the domain answer in house style. Standard and Full depth: the frame heads the answer.

```
Recommendation: <action> — <number + driver> [tag]. Confidence <x%>. Revisit if <metric> <threshold> by <date>.
Decision: <choice and options> · Decider: <who, authority, deadline> · Door: one-way | two-way
Cash vs profit: <cash effect and timing> vs <P&L effect>
Timing vs performance: <which part is timing, one-off or policy>   Material: <vs USD materiality>
Second-order: <top 1–2>   Incentives: <owner; distortion risk>
Pre-mortem: <what would make this wrong> → <kill or rework condition>
Lenses: Tax <line> · Value <line> · Cash <line> ... (firing only) | Scanned, not firing: <list>
Routes: <skills run or to run>
```

Status of any change it proposes: `proposed`.

## Red flags

- A recommendation with no cash line, or a cash line with no timing.
- A strategic answer at a pass-through client with no tax line.
- A price or discount change modeled without a volume, mix or reference-price response.
- An incentive or KPI change with no period-end distortion test.
- A one-way door supported only by a base case.
- "Confidence: high" with no probability, and no revisit trigger.
- A variance explained without saying whether it is timing or performance.
- The same lens text pasted across different requests (boilerplate is a sign the lens was not applied).
- A recommendation the decider cannot act on because the decider was never named.

## Common mistakes (anti-patterns he warns against)

| Anti-pattern | Why it fails | Instead |
|---|---|---|
| Pricing as the default lever | Volume, rebate and fixed-cost effects follow; easiest, not best ([FW][fw-second-order]) | Test cost and value lines first |
| Blanket cuts (freeze, flat 10%) | Ignores unit economics; lost growth and attrition destroy value ([FW][fw-blanket]) | Targeted cuts, two-scenario EV test |
| Funding growth in the hope it fixes cash | Overtrading; working capital outruns profit ([FW][fw-growth-uw]) | Marginal cash test; set a speculative working-capital limit |
| "Strategic" acquisition below hurdle; buying out of underperformance | You cannot acquire your way out of a weak core ([FW][fw-acq-breach]) | Hurdle at the margin; fix the core first |
| Performative business case for discovery-stage spend | False precision ([FW][fw-false-fin]) | Cheap experiments, then one or two big swings |
| One-off costs every quarter | They are operating costs ([FW][fw-guidance]) | Reclassify to run-rate |
| Compound prudence and sandbagged budgets | Every layer adds a cushion; the budget stops meaning anything ([FW][fw-budget]; [FW][fw-inverted]) | One budget, visible contingency, named owners |
| Re-forecasting by default | Forecasts with no decision attached consume the team ([FW][fw-forecast-purpose]) | Start from "no re-forecast"; keep cash and covenant visibility |
| Blended WACC for a risky project | Under-prices the marginal dollar ([FW][fw-discount]) | Higher of marginal cost and post-raise WACC |
| Leases and receivables finance hiding debt | Funding choice drives project choice; working capital flattered ([FW][fw-leases]; [FW][fw-wc-before-fin]) | Project first, funding second; report gross |
| Stretching suppliers as strategy | Unsustainable; a disguised cash shortfall ([FW][fw-supplier-terms]) | Fix the gap, then automate payables |
| Dressing EBITDA for exit | Diligence discounts it ([FW][fw-real-earnings]) | Sell sustainable earnings |
| Mid-year accounting policy change | Destroys comparability and trust ([FW][fw-policy-change]) | Change at year-end with a technical memo |
| Adding heads to a broken process; automating an undefined one | Scales the defect ([FW][fw-rebuild]; [FW][fw-ai-rule]) | Fix, then size; deterministic first |
| Reports that change nothing | Reporting exists to change behaviour ([FW][fw-wwsw]) | Kill it, or add an owner and an action |
| Veto as a weapon; "the board won't like it"; back channels | Spends credibility ([FW][fw-intent]) | Business-case argument, pre-wired |
| Heat maps as risk analysis | Pseudoscience without scenarios ([FW][fw-go-nogo]) | Scenario sensitivity, "20% wrong" test |

## Cadence & ownership

Runs on every request through `cfo-router` step 0 and the SessionStart hook (`hooks/hooks.json` prints `DOCTRINE.md`). Lens questions are re-read each January with the rates refresh, and whenever `FRAMEWORKS.md` is regenerated. Owner: the fractional CFO. `DOCTRINE.md` (≤ 60 lines, under the 10,000-character hook limit) must be updated in the same change as this file.

## Sources

- Secret CFO framework library, `resources/secret-cfo/FRAMEWORKS.md` (paraphrased; issue notes 2023-05 to 2026-12; copyrighted newsletter, no long quotes). Anchors below.
- `STANDARDS.md` (house style, guardrails); `resources/secret-cfo/SKILL-INTEGRATION.md` (per-skill additions already applied).
- Claude Code hooks reference, SessionStart plain-stdout context and 10,000-character cap: https://code.claude.com/docs/en/hooks (read 2026-12-08); plugin layout `hooks/hooks.json`: https://code.claude.com/docs/en/plugins-reference.

[fw-toc]: ../../resources/secret-cfo/FRAMEWORKS.md#contents
[fw-philosophy]: ../../resources/secret-cfo/FRAMEWORKS.md#his-cfo-operating-philosophy
[fw-decision-first]: ../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda
[fw-doa]: ../../resources/secret-cfo/FRAMEWORKS.md#delegation-of-authority-doa-and-board-decision-hygiene
[fw-growth]: ../../resources/secret-cfo/FRAMEWORKS.md#growth-cfo-as-enabler-should-we-grow-and-what-do-we-grow
[fw-forecast-purpose]: ../../resources/secret-cfo/FRAMEWORKS.md#forecast-purpose-test-default-to-no-re-forecast
[fw-strategy]: ../../resources/secret-cfo/FRAMEWORKS.md#strategy-definition-and-the-seven-cfo-roles-in-strategy
[fw-drill]: ../../resources/secret-cfo/FRAMEWORKS.md#drill-for-the-oil-rule-of-three-and-variance-classification
[fw-bridge]: ../../resources/secret-cfo/FRAMEWORKS.md#bridge-standards-thinking-first-fye-versus-pye
[fw-buckets]: ../../resources/secret-cfo/FRAMEWORKS.md#four-information-buckets-head-fingertips-radar-bin
[fw-wac]: ../../resources/secret-cfo/FRAMEWORKS.md#what-about-cashflow-wac-question-and-cashflow-culture-drivers
[fw-megaphone]: ../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker
[fw-usable-cash]: ../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash
[fw-timing]: ../../resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf
[fw-variance]: ../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check
[fw-guidance]: ../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor
[fw-close-speed]: ../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target
[fw-bad-news]: ../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line
[fw-std-cost]: ../../resources/secret-cfo/FRAMEWORKS.md#standard-cost-governance-by-materiality-tiers
[fw-second-order]: ../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist
[fw-neg-wc]: ../../resources/secret-cfo/FRAMEWORKS.md#negative-working-capital-and-marginal-cash-economics
[fw-value-atom]: ../../resources/secret-cfo/FRAMEWORKS.md#value-atom-and-north-star-check
[fw-bonus]: ../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check
[fw-grid]: ../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid
[fw-intent]: ../../resources/secret-cfo/FRAMEWORKS.md#intent-hierarchy-and-the-eight-political-faces
[fw-ro]: ../../resources/secret-cfo/FRAMEWORKS.md#risks-and-opportunities-ro-challenge
[fw-hard-soft]: ../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case
[fw-correlated]: ../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing
[fw-breakpoint]: ../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method
[fw-downside]: ../../resources/secret-cfo/FRAMEWORKS.md#downside-case-test-for-large-strategic-bets
[fw-capex-risk]: ../../resources/secret-cfo/FRAMEWORKS.md#capex-risk-map-and-j-curve
[fw-vcp]: ../../resources/secret-cfo/FRAMEWORKS.md#value-creation-plan-dependency-exposure-sponsor-case-vs-grounded-case
[fw-growth-uw]: ../../resources/secret-cfo/FRAMEWORKS.md#growth-underwriting-and-speculative-working-capital-tolerance
[fw-budget]: ../../resources/secret-cfo/FRAMEWORKS.md#budget-in-six-steps-one-budget-visible-contingency
[fw-unit-econ]: ../../resources/secret-cfo/FRAMEWORKS.md#unit-economics-three-levels-and-seven-step-costing-routine
[fw-conduct]: ../../resources/secret-cfo/FRAMEWORKS.md#conduct-guardrails-when-ceo-runs-a-confidential-sale
[fw-unfunded]: ../../resources/secret-cfo/FRAMEWORKS.md#unfunded-model-and-conditional-triggers
[fw-wwsw]: ../../resources/secret-cfo/FRAMEWORKS.md#what--why--so-what--now-what-commentary
[fw-mfcf]: ../../resources/secret-cfo/FRAMEWORKS.md#maintainable-free-cash-flow-mfcf-earn-vs-deploy
[fw-owner-draws]: ../../resources/secret-cfo/FRAMEWORKS.md#owner-distributions-that-outrun-cash
[fw-price-value]: ../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium
[fw-contribution]: ../../resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions
[fw-surcharge]: ../../resources/secret-cfo/FRAMEWORKS.md#commodity-surcharge-pass-through-governance
[fw-inflation]: ../../resources/secret-cfo/FRAMEWORKS.md#inflation-pass-through-mechanisms
[fw-contract-win]: ../../resources/secret-cfo/FRAMEWORKS.md#contract-win-test
[fw-exit-ready]: ../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist
[fw-marginal-wc]: ../../resources/secret-cfo/FRAMEWORKS.md#marginal-working-capital-per-1-of-sales
[fw-wc-shapes]: ../../resources/secret-cfo/FRAMEWORKS.md#five-working-capital-shapes
[fw-liquidity]: ../../resources/secret-cfo/FRAMEWORKS.md#liquidity-sizing-the-18--95-rule-and-armageddon-buffer
[fw-envelope]: ../../resources/secret-cfo/FRAMEWORKS.md#capex-envelope
[fw-discount]: ../../resources/secret-cfo/FRAMEWORKS.md#discount-rate-higher-of-marginal-cost-and-post-raise-wacc
[fw-duration]: ../../resources/secret-cfo/FRAMEWORKS.md#duration-matched-funding-and-the-eight-instruments
[fw-flipchart]: ../../resources/secret-cfo/FRAMEWORKS.md#treasury-policy-buried-risk-and-the-flip-chart-test
[fw-fraud]: ../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response
[fw-leanest]: ../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules
[fw-policy-change]: ../../resources/secret-cfo/FRAMEWORKS.md#accounting-policy-changes-not-mid-year
[fw-late-payer]: ../../resources/secret-cfo/FRAMEWORKS.md#single-late-paying-customer-diagnosis
[fw-insurance]: ../../resources/secret-cfo/FRAMEWORKS.md#insurance-reality-check
[fw-three-lines]: ../../resources/secret-cfo/FRAMEWORKS.md#three-lines-for-ethical-grey-zones
[fw-team-gap]: ../../resources/secret-cfo/FRAMEWORKS.md#strategy-fit-and-the-team-stage-gap
[fw-durability]: ../../resources/secret-cfo/FRAMEWORKS.md#durability-test-and-redeploying-disruptive-talent
[fw-commission]: ../../resources/secret-cfo/FRAMEWORKS.md#sales-commission-design-from-the-sales-model
[fw-founder-pay]: ../../resources/secret-cfo/FRAMEWORKS.md#founder-pay-versus-runway-signal-test
[fw-power-map]: ../../resources/secret-cfo/FRAMEWORKS.md#direct-and-indirect-power-map-invisible-org-chart
[fw-belief-gap]: ../../resources/secret-cfo/FRAMEWORKS.md#audience-belief-gap-and-the-right-surface-story
[fw-board-rel]: ../../resources/secret-cfo/FRAMEWORKS.md#board-relationships-for-the-cfo
[fw-urgency]: ../../resources/secret-cfo/FRAMEWORKS.md#creating-urgency-without-a-crisis
[fw-sponsor]: ../../resources/secret-cfo/FRAMEWORKS.md#rules-of-engagement-in-a-sponsor-owned-finance-role
[fw-banks]: ../../resources/secret-cfo/FRAMEWORKS.md#seven-lessons-on-managing-banks
[fw-story-map]: ../../resources/secret-cfo/FRAMEWORKS.md#cfo-story-map-time-horizons
[fw-tightrope]: ../../resources/secret-cfo/FRAMEWORKS.md#ceo-cfo-relationship-and-the-ceo-tightrope
[fw-four-es]: ../../resources/secret-cfo/FRAMEWORKS.md#the-four-es-operating-modes
[fw-rhythm]: ../../resources/secret-cfo/FRAMEWORKS.md#cfo-personal-operating-rhythm-theory-of-constraints-five-steps
[fw-13wk]: ../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast
[fw-calendar]: ../../resources/secret-cfo/FRAMEWORKS.md#monthly-cfo-calendar-design-weeks-1-5-magic-week
[fw-cash-os]: ../../resources/secret-cfo/FRAMEWORKS.md#cashflow-operating-system-annual-to-daily-plus-crisis-switch
[fw-lrp]: ../../resources/secret-cfo/FRAMEWORKS.md#long-range-plan-lrp-in-four-stages
[fw-accountant]: ../../resources/secret-cfo/FRAMEWORKS.md#accountant-in-chief-test
[fw-rebuild]: ../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-finance-function-repair-while-running
[fw-fmf]: ../../resources/secret-cfo/FRAMEWORKS.md#finance-maturity-framework-fmf
[fw-ai-rule]: ../../resources/secret-cfo/FRAMEWORKS.md#automation-vs-ai-golden-rule-and-governed-workflow-design
[fw-ops-down]: ../../resources/secret-cfo/FRAMEWORKS.md#operations-down-capital-up
[fw-coa]: ../../resources/secret-cfo/FRAMEWORKS.md#own-the-accounting-and-fix-the-chart-of-accounts-when-data-needs-twisting
[fw-8rs]: ../../resources/secret-cfo/FRAMEWORKS.md#the-8-rs-of-reporting-and-the-three-page-board-pack
[fw-policy]: ../../resources/secret-cfo/FRAMEWORKS.md#financial-policy-five-sections
[fw-wc-before-fin]: ../../resources/secret-cfo/FRAMEWORKS.md#report-working-capital-before-financing
[fw-group-cash]: ../../resources/secret-cfo/FRAMEWORKS.md#group-controls-cash-the-business-owns-cashflow
[fw-good-cop]: ../../resources/secret-cfo/FRAMEWORKS.md#good-cop-bad-cop-business-partner-rules
[fw-seat]: ../../resources/secret-cfo/FRAMEWORKS.md#earn-the-seat-at-the-decision-table
[fw-financialise]: ../../resources/secret-cfo/FRAMEWORKS.md#financialise-operations-with-simple-heuristics
[fw-cosigner]: ../../resources/secret-cfo/FRAMEWORKS.md#forecast-co-signer-test
[fw-addbacks]: ../../resources/secret-cfo/FRAMEWORKS.md#refusing-fraudulent-addbacks
[fw-plate]: ../../resources/secret-cfo/FRAMEWORKS.md#eat-from-a-smaller-plate-operating-company-cash-cap
[fw-priority]: ../../resources/secret-cfo/FRAMEWORKS.md#weekly-priority-page
[fw-kpi-chain]: ../../resources/secret-cfo/FRAMEWORKS.md#kpi-chain-reaction-system
[fw-blanket]: ../../resources/secret-cfo/FRAMEWORKS.md#value-leakage-case-against-blanket-cuts
[fw-acq-breach]: ../../resources/secret-cfo/FRAMEWORKS.md#acquisition-financing-after-a-covenant-breach-six-steps
[fw-false-fin]: ../../resources/secret-cfo/FRAMEWORKS.md#false-financialization-and-discovery-stage-ai-spend
[fw-inverted]: ../../resources/secret-cfo/FRAMEWORKS.md#inverted-planning-and-budget-roll-diagnostic
[fw-leases]: ../../resources/secret-cfo/FRAMEWORKS.md#leases-are-debt-project-first-funding-second
[fw-supplier-terms]: ../../resources/secret-cfo/FRAMEWORKS.md#supplier-terms-and-ap-as-a-cash-symptom
[fw-real-earnings]: ../../resources/secret-cfo/FRAMEWORKS.md#real-earnings-versus-exit-optics
[fw-go-nogo]: ../../resources/secret-cfo/FRAMEWORKS.md#turnaround-gono-go-and-risk-appetite-guardrails
