---
name: ai-and-usage-based-pricing
description: >-
  Prices AI, platform and usage-based offers: per-unit cost stack by component (inference and infrastructure,
  human-in-the-loop minutes at p50/p90, support, compliance), value-metric choice, the rails-versus-reads split,
  architecture choice (platform fee plus usage, rails plus service, credits, enterprise licence, outcome-based), the
  automation-cannibalisation test, segment and channel price books, fences, commits, ramps, grandfathering, WTP
  research, pilots with revisit triggers, rate-card governance and a red-team before publishing. Use when a user says
  "price our AI product", "usage-based pricing", "platform fee vs per read", "credits model", "outcome pricing",
  "rate card for the AI service", "rails and reads". Not for reimbursement, AKS or Stark limits on healthcare prices
  (healthcare-pricing-and-reimbursement), revenue recognition (revenue-recognition-606), or changing an existing
  price (pricing-economics, price-increase-playbook).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, value-pricing-and-packaging, pricing-economics, customer-product-profitability, discount-governance-deal-desk, revenue-recognition-606, client-context-setup]
  feeds: [healthcare-pricing-and-reimbursement, price-increase-playbook, discount-governance-deal-desk, sales-comp-margin-design, business-case-evaluator, board-pack-builder]
---

# AI and Usage-Based Pricing

Produces a rate card for an AI, platform or usage-based offer, and the evidence behind it. It contains: the unit cost stack by component at p50 and p90, the floor, the value ceiling, the recommended price for each line (rails and reads), the price architecture and why it wins, margin by line, volume and sensitivity tables, the segment and channel price books, the contract terms (fences, commits, ramps, grandfathering), the research and pilot plan, and the red-team record. Audience: the CEO and the founders who set the price, the board when the rate card moves revenue by more than 5%, and the deal desk that will defend it.

Governing rule: **price the unit the buyer values, not the labour you spend on it.** Rails (the platform present on every unit) and reads (the interpretation or action delivered per unit) are priced on different metrics, and each has its own floor. Neither line is given away to sell the other.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to AI and usage pricing. Lenses firing by default: value/pricing, cash and capital, risk and controls (rate-card governance, accounting policy), people and incentives (deal desk, commissions).

- **Floors on the increment, at p90.** AI cost is a step-and-variable mix: inference falls, human review does not. Set the read floor on the variable cost a read triggers at p90 handling time, and the rails floor on the fixed cost a site triggers. Do not use absorbed gross margin. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions); [FW](../../resources/secret-cfo/FRAMEWORKS.md#unit-economics-three-levels-and-seven-step-costing-routine))
- **Price between unit cost and customer value.** If value minus the floor is thin, raise the value line (turnaround, accuracy, liability carried) or lower cost-to-serve. Do not race to the floor. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium))
- **Do not lock in the input-cost curve.** Inference and model-vendor prices move. Write repricing mechanisms (index, true-up date, cap) into multi-year rate cards, and protect gross profit USD per unit rather than margin %. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#ai-dark-debt-and-contract-flexibility); [FW](../../resources/secret-cfo/FRAMEWORKS.md#commodity-surcharge-pass-through-governance))
- **Track AI cost atomically, with one owner.** Token and compute cost by model, by product and by customer, with hard limits, before the rate card is trusted. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#ai-economics-cost-buckets-moonshot-pot-token-spend))
- **Second-order effects.** Every concession becomes the next customer's reference price. A free platform trains buyers to treat the rails as worthless. Automation that cuts labour on a labour-priced line cuts revenue. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Cash timing is part of price.** Prepaid credits and annual platform fees pull cash forward; usage billed in arrears creates a contract asset. Show cash collected in the first 12 months beside ARR. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#subscriber-cash-lifecycle-versus-cac-payback))
- **Contract-win test on every large deal.** Run three checks: the incremental CM; whether costs are stale (inference quotes older than 6 months); and the fixed cost-to-serve the deal triggers (integration, dedicated reviewers). ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contract-win-test))
- **Pay for margin, not logos.** If commission is paid on bookings at list with no floor, reps are paid to waive the platform fee. → `sales-comp-margin-design`.

## When to use / when not

| Use | Route instead |
|---|---|
| New AI, API, agent or data product: first rate card | Value-based price for a non-usage product → `value-pricing-and-packaging` |
| "Platform fee vs per read", rails and reads, interchange vs issuer | Break-even volume for a price change → `pricing-economics` |
| Moving from seats to usage, credits or outcomes | Rolling an increase through the installed base → `price-increase-playbook` |
| Human-in-the-loop service turning into an AI service | Concession and approval matrix → `discount-governance-deal-desk` |
| Pilot pricing and conversion terms | Cost-to-serve by customer from the GL → `customer-product-profitability` |
| Buyer bills Medicare/Medicaid, or any referral relationship exists | Add `healthcare-pricing-and-reimbursement` (legal gates run before publishing) |
| Revenue timing of usage, credits, minimums, ramps | `revenue-recognition-606` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Definition of the billable unit (what counts as one read, call, document, resolution) | Product, contract draft | Yes | STOP. No unit, no price. |
| Inference and infrastructure cost per unit (tokens, GPU-seconds, storage, egress) and the vendor price-change clause | Cloud and model-vendor invoices, telemetry | Yes | STOP the floor. Request 3 months of invoices divided by units. |
| Human-in-the-loop: share of units reviewed, minutes per reviewed unit at p50 and p90, loaded cost per minute | Workflow logs, payroll (Gusto), contractor invoices | Yes if humans touch units | STOP. Never use the median alone. |
| Support and compliance cost per unit or per site (QA sampling, audits, certifications, BAA/security programme, insurance) | GL, `customer-product-profitability` | Yes | Mark `[Est]` with the allocation driver; do not omit. |
| Fixed rails cost per site or account (integration, onboarding, uptime, monitoring) | GL, engineering time | Yes | STOP the rails floor. |
| Next-best alternative and its cost to the buyer per unit (in-house, outsourced, do nothing) | Buyer interviews, quotes | Yes for the ceiling | Deliver the floor and a research plan only. |
| Volume per site: distribution (p10/p50/p90), not the average | Pipeline, pilot telemetry | Yes | Use 3 scenarios, labelled `[Est]`. |
| Segments and channels (direct, reseller, OEM, distributor) | CRM | Optional | Price one segment; flag the rest as open. |
| Does any buyer bill a federal health programme, or refer to or from us? | Legal, sales | Yes | Assume yes and run `healthcare-pricing-and-reimbursement`. |

## Procedure

**Model routing:** Steps 2, 3 and 11 (cost stack, floors, scenario and sensitivity tables) are mechanical: script or a Haiku subagent, using `references/rate-card-calculator.md`. Steps 1, 4-10 and 12-14 (unit definition, metric, architecture, cannibalisation, fences, red-team) need the top model.

1. **Define the decision and the billable event.** Write the decision as a choice between options, including "publish no rate card; price deal by deal" and "do not offer usage pricing". Define the billable unit so it is (a) countable without dispute from a system log, (b) not under the seller's control (the seller cannot inflate it with retries), and (c) delivered whatever the result. Define failed, repeated and disputed units, and who pays for each. *Check:* one sentence defines the unit, and a sample of 50 logged events classifies cleanly.
2. **Build the unit cost stack, by component, at p50 and p90.** Use four lines per unit. (i) Inference and infrastructure: compute, model API, storage, egress, retries. (ii) Human in the loop: review rate × minutes per reviewed unit × loaded cost per minute, at p50 and at p90 minutes. (iii) Support: tickets per unit × cost per ticket. (iv) Cost of compliance: QA sampling, audit, certification, security programme and insurance, allocated per unit. Separately, fixed rails cost per site-month. For the tail, take p90 from the logs, not mean + 1 SD; handling times are right-skewed. *Check:* the four components sum to the variable cost; the p90 stack is shown; each line is tagged `[Data]` or `[Est]`.
3. **Set the floors.** Read floor = p90 variable cost ÷ (1 − minimum CM%). Rails floor = fixed rails cost per site-month ÷ (1 − minimum rails CM%). For a new AI service, minimum CM% defaults to 40% on reads and 30% on rails `[Est]`; the client sets the real value in `CLIENT.md`. Literature puts AI gross margins at 50-60% versus 60-80%+ for classic SaaS (a16z 2020; Bessemer 2026, SECONDARY). Treat those as context, not targets. *Check:* the floor is computed at p90, and the p50 margin is shown beside it.
4. **Choose the value metric, then the charge metric.** Use the scorecard in `value-pricing-and-packaging` Step 3. The read line uses the delivered unit (the interpreted study, the resolved ticket, the processed document). The rails line uses something that scales with the buyer's capacity and fixed cost to us: sites, connected devices, environments, or committed volume band. **Never charge both lines on the same unit**: that double-counts it and gives the buyer an obvious negotiating target. Seats only price a workspace where the buyer's people use the product. *Check:* the read metric correlates with buyer value in pilot data (report r), and the p90 site is not charged more than 5x the median site unless its value is 5x.
5. **Set the value ceiling.** EVC per unit = reference (the buyer's cost per unit for the next-best alternative) + positive differentiation USD (turnaround, accuracy, fewer repeats, liability carried) − negative differentiation USD (switching, integration effort, trust gap). Convert the rails fee to a per-unit equivalent at the buyer's expected volume. All-in per unit = read price + rails fee ÷ units. Target all-in = reference + (1 − s) × (EVC − reference), where s is the customer's share of the surplus (30-50% `[Est]`, a practitioner heuristic). *Check:* all-in at the p10, p50 and p90 site volume is compared with EVC; any segment whose all-in exceeds EVC gets its own rails tier (Step 8).
6. **Pick the architecture.** Use the table in Decision rules. The detail and examples are in `references/price-architecture-playbook.md`. The default for an AI service with human review is **rails + reads**: a fixed platform fee covers the fixed cost and risk of keeping the rails live, and is payable at zero units; a per-read fee covers variable cost plus margin. The card-network analogy: the network earns interchange on every transaction, the issuer earns on the relationship. Two-sided theory prices the more price-sensitive side lower (Rochet and Tirole 2002). In regulated healthcare, "lower" is not allowed to mean "free" → `healthcare-pricing-and-reimbursement`. *Check:* the memo states why each rejected architecture loses for this buyer.
7. **Run the automation-cannibalisation test.** Model the read line as the review rate falls from today's level to 50%, 25% and 10% of today's. If the read price is built from human minutes (cost-plus on labour, "per reviewer hour", "AI-assisted human read" priced as a human read), revenue falls in line with automation. Fix it before launch: (a) price the read on the delivered unit, the same whoever or whatever produces it; (b) put the AI capability on the rails or platform line, where value capture grows with automation; (c) write no contract clause that passes labour savings through to price. Where human review is a premium the buyer asks for, sell it as a separate, optional tier ("specialist overread") with its own margin. *Check:* the table shows read-line revenue and CM per unit at 4 automation levels, and CM per unit rises or holds as automation rises.
8. **Build segment and channel price books, not discounts.** A price book is a published, rule-based price for a defined segment or channel. Examples: a small-site rails tier; an OEM wholesale read rate with a minimum resale floor; a nonprofit book. A discount is a deal-by-deal deviation from the book. Differences between books must rest on cost-to-serve or value differences you can document (volume band, integration done by the channel, support level), never on who asked loudest. Channel margin: reseller book = end price × (1 − channel margin), and the channel margin must buy something (support, billing, collection). *Check:* every book has an eligibility rule, a floor, and the cost or value reason for the difference.
9. **Set fences, commits, ramps, overage and grandfathering.** Use Nagle's four fence types: buyer identification, purchase location, time of purchase and purchase quantity. Fence with something the segment values (turnaround SLA, specialist overread, integration depth, data retention), not with something cheap to remove. Minimum commit: a monthly or annual unit floor billed at the committed rate whether used or not; required whenever the rails fee is waived or reduced. Overage at or above the committed rate, never below. Ramp: pre-agreed step-ups in writing, for at most the first 12 months, with list price fixed for the term. Grandfather for the contract term only, with a dated sunset. Annual escalator written at signing, as a fixed % or an index (Simon-Kucher reports only 35% of SaaS firms use escalators, SECONDARY). *Check:* the term sheet template has every field filled, and no clause gives the seller discretion to reset price mid-term.
10. **Research willingness to pay.** For small-n B2B (tens of buyers), run 8-12 structured value interviews per segment plus Van Westendorp. Use Gabor-Granger once a price band exists. Use conjoint-lite only with 100+ qualified respondents. Question templates and analysis rules are in `references/wtp-question-templates.md`. Always ask the "too cheap" question: buyers who cannot judge quality read a low price as low quality. If a large buyer says "USD 10 is nothing to us", test whether the price sits below their internal cost of the same task. *Check:* each method has n, the decision it informs, and a 30-50% haircut on stated intent `[Est]`.
11. **Build the calculator and the tables.** Per unit: cost (p50, p90) → floor → value ceiling → recommended price. Margin by line (rails, reads, optional tiers). A volume scenario table at the p10/p50/p90 site volume and at 2x and 4x the median. A sensitivity table on the top two cost drivers (usually review rate and minutes or reviewer cost). Template: `references/rate-card-calculator.md`. *Check:* the model reproduces the pilot's actual cost per unit within 5% before it prices anything.
12. **Design the pilot with revisit triggers.** A pilot has: a written end date (60-90 days `[Est]`); a paid component (at least the read floor or the rails floor); a pre-agreed conversion price and term; success metrics agreed in advance; and the same rate card for every pilot customer in the segment. Revisit triggers, written into the memo: p90 handling time > 1.25x the model; review rate above plan by 10 points; cost per unit drift > 15%; realised price < 90% of list; win rate < 20% or > 80% (both suggest mispricing, `[Est]`). *Check:* each trigger has a metric, a threshold, an owner and a review date.
13. **Hook up revenue recognition.** The usage fee is variable consideration. Allocate it to the period of usage where the variable-consideration allocation criteria are met. Minimum commits and shortfall billing need a constraint analysis. Unused prepaid credits create a contract liability; recognise breakage only in proportion to the customer's exercise pattern, and only if you expect to be entitled to it. Ramps are assessed over the enforceable term. Route every non-standard term to `revenue-recognition-606` before signing (ASC 606-10-32-5 to 32-14 and 606-10-55-46 to 55-49; verify current in that skill). *Check:* a 606 note exists for each new architecture before the first contract.
14. **Govern the rate card, then red-team it.** There is one published rate card and one owner (the CFO). Discounts come only from the books and tiers. Exceptions need deal-desk approval with a written reason and expire at renewal. There are no side letters: every concession sits in the signed agreement. Review quarterly against cost drift and once a year against value. Before publishing, run the red-team checklist in Decision rules; any "no" blocks publication. *Check:* the red-team record is signed and dated; status stays `proposed` until the CFO approves.

## Decision rules & thresholds

**Architecture: when each wins**

| Architecture | Wins when | Loses when | Must include |
|---|---|---|---|
| Platform fee + usage (hybrid) | Volume varies across buyers; fixed cost per account is material; buyer wants a predictable base | Volume is tiny and uniform (flat fee is simpler) | Base payable at zero units; overage ≥ committed rate |
| Rails + reads ("interchange vs issuer") | Two value streams with different cost drivers: always-on infrastructure and per-unit interpretation; AI share of the read will grow | Buyer cannot separate the two in procurement | Separate metrics; each line ≥ its floor; read priced on output, not labour |
| Credits (prepaid drawdown) | Units come in different sizes or complexities; buyer wants one wallet; cash up front matters | Buyer audits per-unit cost line by line; credits obscure FMV (healthcare) | Credit-to-unit table, expiry, breakage policy, 606 note |
| Enterprise licence (flat, volume band) | Large buyer, predictable volume, procurement wants a cap; usage telemetry is weak | Usage is volatile, or cost per unit is volatile with no true-up | Volume band ceiling, true-up at band breach, repricing clause |
| Outcome-based | The outcome is unambiguous, measured by the buyer or a neutral log, and the seller cannot manipulate it; attempts per success are stable | Outcome definition is contestable; retries can sink margin (at USD 0.99 per outcome, two attempts per success can be underwater, CRV, SECONDARY); healthcare findings | Billable-event definition, attempt cap, floor per attempt |

Decision rule in one line: **if a fixed cost is incurred per site regardless of units, charge rails; if the value is per delivered unit, charge reads on output; move AI value onto the line that grows with automation; use credits only to unify unit sizes; use outcomes only where the outcome is uncontestable and not a referral.**

| Condition | Action |
|---|---|
| Read price < p90 floor | Reject, or change the cost-to-serve (scope, SLA, review rate). Do not lower the floor |
| All-in per unit > EVC for a segment | Create a smaller rails tier for that segment. Do not discount reads |
| Rails fee waived or < floor | Minimum commit required, billed at the committed read rate |
| Read line priced per human minute or per reviewer hour | Fails Step 7; reprice on output before launch |
| Review rate expected to fall > 50% in 24 months | Put AI capability on the rails/platform line; read price fixed per output |
| Overage rate < committed rate | Reject; it rewards under-committing |
| p90 site > 5x median and a single per-unit price is used | Add volume bands on reads (quantity fence) |
| Credit expiry > 24 months or none | Set expiry; get a 606 breakage note |
| Exception requested outside the books | Deal desk; written reason; expires at renewal |
| Buyer bills a federal health programme or a referral link exists | Run `healthcare-pricing-and-reimbursement` gates before quoting |

**50-year CFO red-team checklist (every item "yes" before publishing)**

1. Can a stranger count the billable unit from the log, and is the unit outside the seller's control?
2. Does each line clear its floor at **p90**, with the cost stack shown by component?
3. Is the all-in price below EVC for the p10 site, not only the median site?
4. If automation doubles, does CM per unit rise? (Step 7 table attached.)
5. If the inference vendor doubles its price, is there a repricing clause, and what is the margin before it bites?
6. Is the rails fee charged in every book, or covered by a minimum commit wherever it is reduced?
7. Is every difference between price books explained by cost or value, in writing?
8. Would the largest customer's price, if it leaked, become a reference price we could live with?
9. Is there one signed agreement per customer, with no side letters, verbal credits or "pilot extensions"?
10. Is there a 606 note for each architecture, and does cash timing appear beside ARR?
11. Does the commission plan pay on margin, with a floor and clawback?
12. Are the revisit triggers written down, with owners and dates?
13. In healthcare or any regulated buyer: have the counsel gates in `healthcare-pricing-and-reimbursement` been cleared?
14. Would I sign this rate card if I had to defend it to the board, an auditor and the largest customer in the same room?

## Formulas

- **HITL cost per unit** = review rate × minutes per reviewed unit × loaded cost per minute (at p50 and p90).
- **Variable cost per unit** = inference/infra + HITL + support + compliance.
- **Read floor** = p90 variable cost ÷ (1 − min CM% reads). **Rails floor** = fixed rails cost per site-month ÷ (1 − min CM% rails).
- **EVC per unit** = reference + positive differentiation − negative differentiation.
- **Target all-in per unit** = reference + (1 − s) × (EVC − reference).
- **Read price** = target all-in − rails fee ÷ expected units per site-month (round to a price point; never below the read floor).
- **Line CM%** = (line revenue − line variable cost) ÷ line revenue. **Blended CM%** = Σ line CM USD ÷ Σ line revenue.
- **Cannibalisation exposure** = Δ revenue per unit when review rate falls, under labour-based pricing = Δ review rate × minutes × billed rate per minute.
- **Channel price** = end price × (1 − channel margin %).
- **Van Westendorp**: OPP = intersection of "too cheap" and "too expensive"; range = PMC to PME. **Gabor-Granger** revenue index = price × haircut purchase intent.

**Worked example** `[Calc]` (verified in Python). An AI diagnostic-read service; all inputs are hypothetical `[Est]` and are not benchmarks. Inference/infra USD 0.40, support USD 0.30, compliance USD 0.25 per read. Review rate 40%, p50 3 minutes, p90 7 minutes, loaded cost USD 2.00 per minute. HITL = 0.40 × 3 × 2.00 = **USD 2.40** (p50), 0.40 × 7 × 2.00 = **USD 5.60** (p90). Variable cost **USD 3.35** (p50) and **USD 6.55** (p90). Read floor at 40% min CM = 6.55 ÷ 0.60 = **USD 10.92**. Reference USD 14.00 per read; differentiation +4.00 −1.00, EVC **USD 17.00**; s = 40%, so target all-in = 14.00 + 0.60 × 3.00 = **USD 15.80**. Rails cost USD 600 per site-month, rails price USD 1,200 (50% CM) = USD 1.20 per read at 1,000 reads. Read price = 15.80 − 1.20 = 14.60, set at the price point **USD 14.50**.

| Line, per site-month at 1,000 reads | Revenue USD | Variable/fixed cost USD | CM USD | CM % |
|---|---|---|---|---|
| Rails | 1,200 | 600 | 600 | 50.0 |
| Reads, p50 | 14,500 | 3,350 | 11,150 | 76.9 |
| Reads, p90 | 14,500 | 6,550 | 7,950 | 54.8 |
| Blended, p50 | 15,700 | 3,950 | 11,750 | 74.8 |

| Reads per site-month | 250 | 500 | 1,000 | 2,000 | 4,000 |
|---|---|---|---|---|---|
| All-in USD per read | 19.30 | 16.90 | 15.70 | 15.10 | 14.80 |
| Blended CM % (p50 / p90) | 70.2 / 53.6 | 73.1 / 54.1 | 74.8 / 54.5 | 75.8 / 54.6 | 76.4 / 54.7 |

At 250 reads the all-in USD 19.30 exceeds EVC USD 17.00: the small-site segment needs its own rails tier (e.g. USD 400 gives 14.50 + 1.60 = USD 16.10), not a read discount.

Sensitivity of read CM% at p50 (rows: review rate; columns: loaded USD per minute 1.50 / 2.00 / 3.00): 20%: 87.2 / 85.2 / 81.0; 40%: 81.0 / 76.9 / 68.6; 60%: 74.8 / 68.6 / 56.2. At p90 minutes (5 / 7 / 10, at USD 2.00): 20%: 79.7 / 74.1 / 65.9; 40%: 65.9 / 54.8 / 38.3; 60%: 52.1 / 35.5 / **10.7**. A 60% review rate at 10 minutes breaks the 40% floor: that is the kill condition.

Cannibalisation (Step 7): if the same reads were billed as labour at USD 4.00 per review minute, revenue per read is 4.80 at a 40% review rate and 0.60 at 5% (−87.5%). Priced at USD 14.50 per delivered read, CM per read rises from 11.15 to 13.25 over the same path.

## Deliverable

1. **Verdict first:** `Rails + reads: USD 1,200 per site-month plus USD 14.50 per delivered read; read floor USD 10.92 at p90; EVC USD 17.00; blended CM 74.8% at 1,000 reads (p50) [Calc]. Confidence 60% that p90 cost holds within 15%; revisit if review rate > 50% or p90 > 8.75 minutes by <date>.`
2. **Cost stack table:** component | p50 | p90 | tag | source.
3. **Floor → ceiling → price ladder** per line, with the arithmetic.
4. **Architecture memo:** chosen architecture, the rejected ones and why, the cannibalisation table.
5. **Price books:** segment/channel | eligibility | rails | read | floor | reason for difference.
6. **Term sheet:** unit definition, commit, ramp, overage, escalator, grandfathering sunset, repricing clause.
7. **Volume and sensitivity tables** (live formulas, `Rate-Card-Model.xlsx`).
8. **Research and pilot plan** with revisit triggers (metric, threshold, owner, date).
9. **Red-team record** (14 items, signed) and the 606 routing note.
10. **Not checked:** competitor reaction, sales-tax treatment of the bundle (→ `sales-use-tax-compliance`), healthcare legal gates if not run. Status `proposed`.

## Red flags

- A read price built up from reviewer minutes, or an "AI-assisted" read priced as a human read with the AI free.
- A free platform with no minimum commit.
- Floor computed at the median handling time.
- Overage cheaper than the committed rate.
- Credits with no expiry, or breakage booked up front.
- More than one price for the same unit in the same segment without a documented book.
- A rate card fixed for 3+ years with no inference-cost repricing clause.
- Outcome pricing where the seller can influence the outcome count, or where the "outcome" is a clinical finding.
- Pilot with no end date, no paid component, or a conversion price "to be agreed".
- Side letters, verbal credits or rolling pilot extensions.

## Common mistakes

- Pricing from inference cost alone, when human review dominates the cost of a supervised AI service.
- Charging the platform per unit and the read per unit, so the buyer sees one metric charged twice.
- Treating stated WTP as revealed WTP; skipping the "too cheap" question.
- Discounting reads to win small sites instead of building a small-site rails tier.
- Random A/B price tests between visible B2B peers; test packaging and fences on new cohorts instead.
- Publishing the rate card before the 606 treatment of commits, credits and ramps is settled.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Before first rate card | Full procedure, red-team | CFO; CEO approves; board if > 5% of revenue |
| Monthly | Cost per unit (p50/p90), review rate, realised vs list, trigger check | FP&A; CFO |
| Quarterly | Margin by line and by book, exceptions log, inference-cost drift | CFO; deal desk |
| Annually or on a trigger | WTP re-test, architecture review, escalators | CFO; product; CEO |

## Sources

- Research corpus: `resources/pricing-research/ai-usage-pricing-literature.md` and `pricing-benchmarks-register.md` (2026-12-08). Survey shares are SECONDARY: Stripe AI pricing survey (hybrid 56%, pure usage 38%); Poyar, "2025 State of B2B Monetization" (hybrid 27% → 41%; outcome-based 5% today), https://www.growthunhinged.com/p/2025-state-of-b2b-monetization.
- Casado and Bornstein, "The New Business of AI", a16z (2020); Bessemer, "The AI pricing and monetization playbook", https://www.bvp.com/atlas/the-ai-pricing-and-monetization-playbook (SECONDARY excerpts).
- Rochet, J.-C. and Tirole, J., "Cooperation among competitors", RAND J. Econ. 33(4), 2002, 549-570.
- Nagle, Müller, Gruyaert, *The Strategy and Tactics of Pricing*, 7th ed. (Routledge); Ramanujam and Tacke, *Monetizing Innovation* (Wiley, 2016).
- CRV, AI pricing models (outcome margin arithmetic), https://www.crv.com/content/ai-pricing-models (SECONDARY). Simon-Kucher software study (escalator use 35%; SECONDARY).
- ASC 606 cites verify current in `revenue-recognition-606` (fasb.org login-only; verify as of 2026-12-08).

## Related

- `ai-unit-economics`: margin per read by component and price line, reviewer cost swing (low to high), break-even reviewer cost, capitalised software, R&D credit and §174A, and regulated-AI overhead (21 CFR 820 QMSR, 510(k) fees). Run it before this skill sets the floors, and again after the rate card is published to test each price line at the high end of reviewer cost.
- `healthcare-pricing-and-reimbursement`: reimbursement anchor and the AKS, FMV and Stark gates for any buyer that bills a federal health programme.
- `customer-product-profitability`: cost-to-serve from the GL.
- `willingness-to-pay-research`: method depth for Step 10 (value interviews with the economic buyer, Van Westendorp with bootstrap intervals, Gabor-Granger contribution-maximising price, win/loss and quote analysis, competitor price map, haircut calibration) and the translation into a price book.
- `health-system-contracting-and-value-based-pricing`: hospital, health-system and payer contract structure (paid pilot with credit, multi-year escalator, minimum commit and true-up, shared-savings terms, reimbursement-stage repricing) once the rate card exists.
