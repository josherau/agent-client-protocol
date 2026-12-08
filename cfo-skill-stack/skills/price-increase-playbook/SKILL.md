---
name: price-increase-playbook
description: >-
  Designs and sequences a price increase or cost pass-through: segments customers into four cells, sets increase
  by cell, checks contract constraints, chooses surcharge vs base-price mechanics for tariff and input-cost
  pass-through, drafts CPI/escalator clause terms, builds the notice calendar, concession ladder and churn
  stop-loss. Use when a user says "raise prices", "price increase letter", "pass through tariffs", "tariff
  surcharge", "input cost increase", "CPI escalator", "renewal uplift", "price increase churn", or "notice period".
  Not for break-even sizing (use pricing-economics), discount approvals (discount-governance-deal-desk), or legal
  review of a specific clause (commercial-legal:review).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, pricing-economics, pocket-price-waterfall, client-context-setup, commercial-legal:review]
  feeds: [discount-governance-deal-desk, gross-margin-bridge, scenario-stress-test, board-pack-builder, sales-use-tax-compliance]
---

# Price Increase Playbook

Produces an executable increase plan: segment cells with target percentages, a contract-constraint register, the mechanism (base price, surcharge, escalator), the notice calendar, the concession ladder with a floor, and a weekly tracker with a stop-loss. Covers general increases and cost pass-through (tariffs, freight, materials, labor). Audience: CEO, CFO, head of sales, and contract owners.

The governing principle: **plan on realized price, not announced price.** An increase that is announced at 6% and realized at 2% is a 2% increase with a 6% churn risk.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to price increases. Lenses firing by default: value, cash, people (deal desk and reps), tax (taxability of surcharges).

- **Price is one lever of three; test the other two first.** Before sizing an increase, ask whether the margin gap is better closed by lowering cost-to-serve or raising delivered value; an increase that only masks a cost line fails again the next cycle. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium); [FW](../../resources/secret-cfo/FRAMEWORKS.md#inflation-pass-through-mechanisms))
- **Plan on the increment, with a volume breakeven.** Compute the volume loss at which the increase stops adding CM$ and set it as the stop-loss; an increase that loses the customers who carry the cost-to-serve is worse than it looks on average price. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions))
- **Mechanism choice is a second-order decision.** A volatile input in base price gets reversed and creates a reference price; the same cost in an index or surcharge with a true-up date does not, and protects gross profit dollars per unit. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#commodity-surcharge-pass-through-governance); [FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Concessions are cash and price; track both.** Phasing, term extensions and extended payment terms each cost something different; price each concession on the cash position and on the next renewal's reference price, and keep the ladder pre-approved so reps do not invent one. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker))
- **Pay the reps for realized price.** Commission on booked volume at list rewards giving back the increase; tie commission to realized price and floors, and measure realized increase from invoices, not from the CRM. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#sales-commission-design-from-the-sales-model); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Tax lens: a surcharge is a taxable-sale question.** Whether a fuel, tariff or service surcharge is taxable, and how it must appear on the invoice, differs by state; route to `sales-use-tax-compliance` before it goes in the contract. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Contract locks are one-way doors for the cycle.** A price lock or MFN clause constrains the next renewals; log the end date and write the revisit trigger (a cost index crossing a stated level) into the account plan. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#growth-underwriting-and-speculative-working-capital-tolerance))

## When to use / when not

| Use | Route instead |
|---|---|
| Sequencing and communicating an increase | Is the increase worth it, break-even volume → `pricing-economics` |
| Tariff, freight or commodity pass-through (surcharge vs base price) | Clause legal review for a specific agreement → `commercial-legal:review` |
| Escalator / CPI clause design and renewal calendar | Taxability of a surcharge line → `sales-use-tax-compliance` |
| Segment targets from pocket-price gaps | Finding the gaps → `pocket-price-waterfall` |
| Post-increase margin explanation | `gross-margin-bridge` |
| SaaS plan migration math (NRR, cohort churn) | `private-equity:unit-economics` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Break-even volume and elasticity bounds by segment | `pricing-economics` output | Yes | STOP. Run `pricing-economics` first. |
| Customer list: revenue, CM%, pocket price vs peers, tenure, renewal date | ERP/CRM, `pocket-price-waterfall` | Yes | STOP. List missing fields. |
| Contracts: price locks, MFN, notice periods, auto-renew windows, escalators, termination rights, GPO/government pricing | Contract repository | Yes for every customer in the plan | Customers with unread contracts are excluded from the notice wave and listed. Never assume "no lock". |
| Cost increase detail for pass-through (tariff rate, HTS code, customs value, country of origin; freight; commodity index) | Customs entries (CBP 7501), supplier invoices, broker | Yes for pass-through | STOP for the pass-through calculation; do not use a headline tariff rate. |
| Inventory cost layers and turns | ERP | Yes for tariff pass-through | Ask; FIFO lag changes timing. |
| Competitor price points | Sales, public lists | Optional | Mark `[Est]`. |

## Procedure

**Model routing:** Steps 1, 3, 9 (segment table, contract register, tracker refresh) are mechanical: script or Haiku subagent. Steps 2, 4-8, 10 (cell strategy, mechanism choice, concession ladder, stop-loss, post-mortem) need the top model.

1. **Set the objective in realized terms.** Target realized increase % (after concessions), acceptable churn % of customers and of revenue, and the CM$ goal from `pricing-economics`. *Check:* the churn ceiling is no greater than 50% of the break-even volume loss.
2. **Segment into four cells.** (a) Under-priced vs peers and low switching risk: larger increase. (b) Under-priced but strategic or high-risk: moderate with a value story, owner-led. (c) At market: inflationary increase. (d) Above market or at risk: hold, or reprice with service changes. Rank by CM%, switching cost, pocket-price gap, relationship value. *Check:* every customer sits in exactly one cell; cell revenue sums to total.
3. **Build the contract-constraint register.** For each customer: notice days (30/60/90), price lock end date, MFN, auto-renew window, escalator, termination for convenience, government or GPO price. An increase applies only at renewal if no escalator or price-variation clause exists. *Check:* every customer has a "can move on" date and the clause cited.
4. **Choose the mechanism.** Use the table in Decision rules. Permanent cost or value changes go into **base price**. Volatile or policy-driven costs (tariffs, fuel, a commodity index) go into a **surcharge or index-linked adjustment** that is separately itemized and reversible. Fixed-price contracts cannot take a surcharge without an enabling clause: applying one is a breach (Foley, 2025). *Check:* the mechanism per contract is stated with its contractual basis.
5. **Size the increase by cell.** Cell target = max(cost pass-through required, value gap closure). Use the starting ranges in Decision rules; calibrate to the client's own history. *Check:* weighted realized increase × volume = CM$ goal, with the realization assumption shown.
6. **Sequence.** (i) New quotes and new customers immediately (no churn risk). (ii) Renewals as they roll. (iii) Mid-term customers with notice letters at 60-90 days. (iv) Strategic accounts handled personally by CEO or account owner. *Check:* a dated calendar; no letter goes before the contract's notice clock allows.
7. **Communication.** Letter states the increase %, effective date, one to two sentences of reason, what the customer gets, and an option (for example, lock 12 months by signing before a date). No apology and no discount offer in the letter. Provide reps a one-page objection script. *Check:* legal review of the form letter for each contract family; delivery method meets the notice clause (certified mail, email to the notice address).
8. **Concession ladder (pre-approved).** (i) Phase in over two steps. (ii) Trade for term length or prepay. (iii) Align to volume tier. (iv) Reduce scope. Never concede rate alone. Floor = minimum acceptable realized increase (for example 50% of target), approved by deal desk (`discount-governance-deal-desk`). *Check:* every concession has a recorded "get".
9. **Track weekly.** Accounts notified, accepted, negotiated, churned; realized price; volume; CM$. *Check:* realized increase % recomputes from invoices, not from the CRM.
10. **Stop-loss and post-mortem.** If churn or volume loss exceeds the break-even tolerance for 2 consecutive weeks, pause and review. At 90 days: realized vs target, churn by cell, new-quote win rate effect. Lagged churn can appear 2-3 years later in subscription businesses (SaaStr, secondhand), so re-check at 12 months.

## Tariff and input-cost pass-through (specific procedure)

1. **Quantify the cost step.** Duty per unit = ad valorem rate × customs value (transaction value) per CBP entry; add other duties stacked by country or product, plus MPF and HMF where applicable (verify current rates). Per-unit cost step ΔC$ must trace to entries, not to a headline rate. *Check:* ΔC$ × units reconciles to duties paid in the period.
2. **Timing and inventory.** Duties are capitalized into inventory cost (ASC 330) and reach COGS as units sell. Under FIFO, COGS lags the tariff by the inventory turn. Price pass-through on replacement cost, not on reported COGS, or margin collapses when old layers clear. *Check:* months of inventory at pre-tariff cost, and the date COGS fully reflects the tariff. [unverified at primary source: fasb.org not reachable from this environment]
3. **Choose the target.** Hold CM$ per unit: ΔP$ = ΔC$. Hold CM%: ΔP$ = ΔC$ ÷ (1 − CM%). The second is much larger; state both and let the CFO pick. *Check:* pass-through % = ΔP$ ÷ ΔC$ is shown.
4. **Surcharge vs base price.**

| Factor | Surcharge (itemized line or % of invoice) | Base-price increase |
|---|---|---|
| Reversibility | Removable when the tariff falls or is refunded | Hard to reverse; customers expect it to stay |
| Transparency | Explicit; customers see the cause | Blended; hides the cause |
| Contract basis | Needs a pass-through, surcharge or price-variation clause; breach under a firm fixed price | Needs renewal, notice or an escalator right |
| Risk | A long-running surcharge stops looking temporary; margin stays exposed if the surcharge lags the cost | Customers may resist permanence; competitors may not follow |
| Accounting | Revenue (transaction price) under ASC 606; the importer's duty is a cost, not a tax collected for the government | Revenue [unverified at primary source: fasb.org not reachable from this environment] |
| Tax | Often part of taxable sales price; confirm by state → `sales-use-tax-compliance` | Same |
| Best for | Volatile or policy-driven costs; duty expected to move within 12 months | Durable cost shifts; tariff expected to persist beyond 12 months |

   A common hybrid: start with a surcharge, then fold it into base price at the next list update if the tariff persists (Simon-Kucher). *Check:* a written trigger for adding, adjusting and removing the surcharge (index, rate or date), including refund-sharing if duties are later reduced or refunded.
5. **Index design.** Prefer a published trigger (customs duty rate by HTS code, a PPI series, a freight index) with a stated review frequency, a cap and a dead band, over an unsupported "cost increase" notice. A shared-cost band or a capped pass-through is easier to enforce (GEP). *Check:* the formula reproduces from public data.
6. **Contract coverage.** Classify each customer: firm fixed price (no surcharge; wait for renewal), price-variation clause (use it), silent (negotiate; risk of dispute). *Check:* the register in Step 3 carries a pass-through column.

## Decision rules & thresholds

Starting ranges are practitioner heuristics `[Est]`, not published benchmarks. Calibrate on the client's own history.

| Situation | Starting range | Basis |
|---|---|---|
| Inflation pass-through, B2B services and distribution | 3-8% | `[Est]` practitioner |
| Value-gap step-up on under-priced segments | 8-15% | `[Est]` practitioner |
| SaaS renewal uplift, typical | 3-7% (vendor blogs report 7.8-12% averages; none verified from a primary study) [unverified at primary source: vendor blog figures, no primary study] | `[Est]` |
| Legacy-plan migration with new packaging | 10-25% | `[Est]` |
| Escalator in multi-year contracts | 3-5% fixed, or CPI-U capped (for example floor 2%, cap 6%) | `[Est]` |
| Attrition at a well-run 5% increase | 1-3% of customers, concentrated in the bottom profit decile | `[Est]`; calibrate |
| Increases above ~20% in a contract | Churn about 3x that of 5-15% increases (ProfitWell, secondhand) | `[Est]` verify source |

Verified context: Zylo's 2026 SaaS Management Index found 79% of IT leaders saw price increases at renewal in the prior 12 months (frequency, not size) (Zylo, via search 2026-12-07). Reported per-vendor uplifts range from about 2.6% to 7-10% (SaaStr, customer reports). No authoritative 2025 median renewal uplift was found; do not quote one.

| Condition | Action |
|---|---|
| Customer contract has a price lock | Exclude from notice wave; calendar the lock end |
| MFN clause present | Model the knock-on to all MFN customers before any discount or concession |
| Realized increase < 50% of target on a cell after 6 weeks | Review concessions; escalate reps below floor to deal desk |
| Churn exceeds break-even tolerance 2 weeks running | Pause (Step 10) |
| Pass-through % < 60% on a tariff-exposed line | Margin compression; report in `gross-margin-bridge` as a cost bar with the price offset shown separately |

## Formulas

- **Realized increase %** = Σ(new price − old price) × units ÷ Σ(old price × units) on invoices posted after the effective date.
- **Hold-CM$ price change** ΔP$ = ΔC$. **Hold-CM% price change** ΔP$ = ΔC$ ÷ (1 − CM%).
- **Pass-through %** = ΔP$ ÷ ΔC$.
- **Surcharge % of invoice** = ΔC$ × units ÷ invoiced revenue of the covered lines. **Surcharge per unit** = ΔC$.
- **CPI escalator** New price = Base × (1 + clamp(CPI_t ÷ CPI_base − 1, floor, cap)). Specify index (CPI-U All Items, US city average; BLS series CUUR0000SA0 is the not-seasonally-adjusted series [unverified at primary source: bls.gov not reachable from this environment], verify current), measurement months, lag, floor, cap, rounding.
- **Break-even volume tolerance** %ΔV* = −ΔP ÷ (CM% + ΔP) (from `pricing-economics`).

**Worked example A, tariff pass-through** (USD per unit, 50,000 units/yr) [Calc], verified in Python. Foreign cost (customs value) 40.00, duty 25% → ΔC = 10.00. Price 70.00, cost 40.00, CM% = 42.86%.

| Target (cost now 50.00 incl. duty) | New price | Increase | CM$/unit | CM% |
|---|---|---|---|---|
| Pre-tariff base | 70.00 | n/a | 30.00 | 42.9% |
| No pass-through | 70.00 | 0.0% | 20.00 | 28.6% |
| Hold CM$ (ΔP = 10.00) | 80.00 | +14.3% | 30.00 | 37.5% |
| Hold CM% (ΔP = 10.00 ÷ 0.5714 = 17.50) | 87.50 | +25.0% | 37.50 | 42.9% |
| 60% pass-through (ΔP = 6.00) | 76.00 | +8.6% | 26.00 | 34.2% |

Holding CM$ needs a **14.3%** surcharge on invoice (10.00 ÷ 70.00) and leaves CM% at 37.5%; holding CM% needs **25.0%**. Annual CM$ shortfall at 60% pass-through vs the pre-tariff base = 4.00 × 50,000 = **USD 200,000**.

**Worked example B, CPI escalator** [Illustrative index values, not BLS data]: base index 300.0, current 308.4 → +2.80%; floor 2%, cap 6% → applied **2.80%** on USD 100,000 → **USD 102,800**. If the index reads 330.0 (+10.0%), the cap binds: **+6.0%** → USD 106,000.

## Deliverable

1. **Verdict first:** `Plan: +5.1% realized across 412 accounts, CM +USD 0.62M annualized; tariff lines use a 14.3% surcharge (hold-CM$) with a 12-month sunset review; 38 accounts are price-locked until Q2 FY27 [Calc/Est].`
2. **Segment cell table:** cell | accounts | revenue | target % | mechanism | owner.
3. **Contract-constraint register:** customer | notice days | lock end | MFN | escalator | pass-through right | can-move date | clause cite.
4. **Pass-through schedule:** line | ΔC$ | target | surcharge or base | trigger | cap | refund-sharing | review date.
5. **Notification calendar, letter template, objection script, concession ladder with floor.**
6. **Weekly tracker** and stop-loss trigger.
7. **Files:** `Price-Increase-Plan.xlsx`, letters `DRAFT`, all `proposed`. Nothing is sent.
8. **Not checked:** list (for example contracts not located; competitor response; state-level surcharge tax treatment).

## Red flags

- The same percentage applied to every customer.
- Reps pre-discounting before the letter lands.
- No list of grandfathered customers or price-locked accounts.
- Letters sent before verifying the contract's notice clause, or by a method the clause does not allow.
- A tariff surcharge applied to firm-fixed-price contracts with no enabling clause.
- Pass-through priced on FIFO COGS while replacement cost is higher.
- Surcharge never reviewed or removed after the duty falls or is refunded.
- Announced increase tracked in the CRM, with realized price not measured from invoices.
- MFN or GPO price constraints ignored.

## Common mistakes

- Treating the surcharge as pure upside and not tracking customer reaction; sunset reviews are part of the design.
- Using a headline tariff rate rather than entry-level duty for the exact HTS line and origin.
- Leading with discount offers in the letter.
- Forgetting that a surcharge may be taxable and must be shown as its own invoice line to preserve reversibility.
- Skipping the 12-month look-back on churn; subscription churn can lag 2-3 years.
- Assuming CPI clauses are self-executing: most require notice of adjustment.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Annual, 90-120 days before the main renewal wave | Plan, register, letters | CFO and head of sales; CEO approves |
| Weekly during execution | Tracker, stop-loss check | FP&A; CFO |
| Quarterly | Surcharge and index review; escalator adjustments | CFO; contract owner |
| 90 days and 12 months after | Post-mortem | CFO |

## Sources

- Foley and Lardner, "Tariffs and Your Contracts: Why do pricing and tax provisions matter?" (Aug 2025) https://www.foley.com/insights/publications/2025/08/tariffs-and-your-contracts-why-do-pricing-and-tax-provisions-matter/ ; "Tariffs, Force Majeure, Surcharges FAQs" (Mar 2025).
- Simon-Kucher, tariffs and pricing strategy guide (surcharge transparent and reversible; base price for long-term tariffs).
- Modern Distribution Management, "The Tariff Pricing Hangover Distributors Must Fix Before 2027"; GEP, "Protecting supply chain contracts from tariff volatility" (capped pass-through, shared-cost band).
- Zylo, 2026 SaaS Management Index; SaaStr, "The great price surge of 2025."
- FASB ASC 330-10-30 (inventory cost), ASC 606-10-32 (transaction price); BLS CPI https://www.bls.gov/cpi/ . Verify current as of 2026-12-07. Tariff rates, exclusions and any refund status change frequently: pull current HTSUS and CBP guidance before quoting. [unverified at primary source: fasb.org not reachable from this environment]
- Details and clause language: `references/clause-library.md`. Research corpus: `research/05-pricing-profit-wc.md` §2.3 and open item 10.
