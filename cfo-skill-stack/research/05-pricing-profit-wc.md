# 05 — Profit Levers: Pricing, Unit Economics & Profitability Analytics, Working Capital, Spend/Procurement

Research date: 2026-12-07. Audience: US fractional CFO/COO serving $2M-$100M revenue SMB/LMM clients (B2B services, SaaS, product/distribution, local service). Output feeds SKILL.md files.

Verification legend: [V] = confirmed via a web source this session; [K] = well-established formula/textbook knowledge (math verified by derivation); [U] = recalled from memory or secondary sources, NOT verified; check primary before quoting to a board or investor.

---

## 1. Proposed skills (non-overlapping)

| # | Skill name (kebab-case) | One-line purpose | Trigger phrases |
|---|---|---|---|
| 1 | `price-lever-impact-model` | Quantify profit impact of price/volume/cost moves; break-even volume for price changes; elasticity tolerance; elasticity estimation method selection | "what if we raise prices", "should we discount", "price elasticity", "break-even volume", "1% price" |
| 2 | `pocket-price-waterfall` | Build invoice and pocket price waterfall by customer/SKU; find leakage | "price leakage", "pocket price", "why is realized price below list", "rebates and discounts analysis" |
| 3 | `price-increase-playbook` | Plan, sequence, communicate, and monitor a price increase; escalator/CPI clauses | "raise prices", "price increase letter", "CPI escalator", "renewal uplift" |
| 4 | `discount-governance-deal-desk` | Design discount approval matrix, give-get rules, floors, deal desk operating cadence | "discount approvals", "deal desk", "sales discounting out of control", "pricing floor" |
| 5 | `value-pricing-and-packaging` | Value-based pricing, good-better-best tiers, SaaS pricing metrics (value metric), cost-plus vs value vs competitive | "how should we price", "pricing tiers", "packaging", "good better best", "usage vs seat pricing" |
| 6 | `services-rate-card-realization` | Rate card, utilization, realization, leverage, effective rate for professional/field services | "rate card", "utilization target", "realization", "bill rate", "effective hourly rate" |
| 7 | `customer-product-profitability` | Contribution margin by customer/product/segment, cost-to-serve (ABC/TDABC), whale curve, SKU rationalization | "which customers are unprofitable", "whale curve", "cost to serve", "SKU rationalization", "fire a customer" |
| 8 | `gross-margin-bridge-pvm` | Price/volume/mix/cost bridge for gross margin or EBITDA between periods | "margin bridge", "why did gross margin drop", "price volume mix" |
| 9 | `breakeven-operating-leverage` | Break-even, margin of safety, DOL, contribution-margin planning | "break-even", "operating leverage", "fixed vs variable cost", "how much revenue to cover costs" |
| 10 | `saas-unit-economics` | CAC, LTV, payback, NRR/GRR, magic number, burn multiple, Rule of 40 with benchmarks | "CAC payback", "LTV:CAC", "NRR", "burn multiple", "Rule of 40", "SaaS metrics" |
| 11 | `working-capital-ccc-diagnostic` | DSO/DIO/DPO/CCC computation, benchmark gap, cash unlock sizing, prioritized plan | "cash conversion cycle", "working capital", "where is the cash stuck", "how much cash can we free up" |
| 12 | `ar-collections-playbook` | Credit policy, collections cadence, dunning, DSO vs BPDSO, CEI, aging, disputes | "collections", "DSO too high", "credit policy", "past due", "dunning" |
| 13 | `ap-terms-and-early-pay` | Payment terms strategy, early-pay discount math, virtual card rebates, dynamic discounting, payment runs | "early pay discount", "extend payment terms", "2/10 net 30", "virtual card", "AP strategy" |
| 14 | `inventory-optimization` | Turns, GMROI, EOQ, safety stock, ABC/XYZ, slow/obsolete reserve | "inventory too high", "safety stock", "reorder point", "turns", "ABC analysis", "dead stock" |
| 15 | `spend-cube-procurement` | Spend cube, Pareto, vendor consolidation, tail spend, sourcing events, savings tracking | "spend analysis", "vendor consolidation", "procurement savings", "tail spend" |
| 16 | `saas-spend-audit` | SaaS license/utilization audit, shelfware, renewal calendar, rightsizing | "SaaS audit", "unused licenses", "software spend", "shelfware" |
| 17 | `vendor-contract-renegotiation` | Renegotiation playbook with leverage mapping, BATNA, term checklist, renewal calendar | "renegotiate contract", "vendor renewal", "auto-renewal", "vendor increase" |
| 18 | `zero-based-budget-review` | When/how to run ZBB or priority-based budgeting on discretionary cost pools | "zero-based budget", "cut overhead", "cost takeout", "SG&A reduction" |
| 19 | `headcount-cost-modeling` | Fully loaded cost per FTE, hire-vs-contract, revenue per head, capacity cost rate | "fully loaded cost", "cost of a hire", "hire or contract", "revenue per employee" |
| 20 | `sales-comp-margin-design` | Commission plans keyed to margin/collected cash, accelerators, clawbacks, governance | "commission plan", "sales comp", "pay on margin", "SPIFF", "quota" |

Cross-reference with other domains (do not duplicate): cash forecasting (13-week), FP&A budgeting, tax (commission capitalization ASC 340-40 is accounting, referenced only), valuation/QoE (NWC peg), debt/covenants.

---

## 2. Skill-by-skill playbooks

### 2.1 `price-lever-impact-model`

**Purpose.** Show the CFO/CEO the true profit sensitivity of price versus volume versus cost, and give a go/no-go on any price change using break-even math and elasticity evidence.

**Key fact: price is the most powerful profit lever.**
- Marn & Rosiello, "Managing Price, Gaining Profit," HBR Sept-Oct 1992. Using average economics of ~2,463 Compustat companies, a 1% improvement in price (holding volume) raised operating profit by 11.1%; variable cost 1% = 7.8%; volume 1% = 3.3%; fixed cost 1% = 2.3%. [V via search snippets of the article exhibit; could not open full text; verify exhibit before quoting exact numbers.]
- Later McKinsey work: ~8% operating profit for 1% price rise at S&P 1500 firms; ~8.7% for Global 1200. [V via snippets; McKinsey "The power of pricing" / "Bringing discipline to pricing".]
- Rule for the skill: never quote "11%" as universal. Compute it for the client: %ΔEBIT = (1% × Revenue) / EBIT, assuming no volume loss. Example: revenue $20M, EBIT $1.0M (5% margin): 1% price = $200K = +20% EBIT. At 15% EBIT margin: +6.7%. The thinner the margin, the bigger the leverage. [K]

**Core formulas [K, derived].**
1. Price change, contribution margin ratio CM% = (P - VC)/P, ΔP as a fraction of price:
   - Break-even volume change: %ΔV = -ΔP / (CM% + ΔP).
   - Price cut 5% at CM 40%: need +14.3% volume (0.05/0.35). Price cut 10% at CM 30%: need +50% (0.10/0.20). Price cut 10% at CM 20%: need +100%.
   - Price rise 5% at CM 40%: can lose up to 11.1% of volume (0.05/0.45) before profit falls. At CM 30%: 14.3%. At CM 60%: 7.7%.
2. Elasticity tolerance (small changes): raise price if |ε| < 1/CM%. CM 40% → ε must be weaker than -2.5; CM 25% → -4. Low-CM businesses can tolerate more volume loss on increases; high-CM (software) tolerate less (CM 80% → -1.25) but their costs of a lost unit are higher.
3. Profit-maximizing price (Lerner/inverse elasticity rule): (P - MC)/P = -1/ε. ε = -2 → optimal margin 50%; ε = -4 → 25%. Use as a sanity check, not a mandate; fixed costs and capacity matter.
4. Dollar impact = ΔP × Q_after − (Q_before − Q_after) × (P_before − VC).
5. Mix caution: use variable cost that truly varies (materials, direct labor if flexed, commissions, payment processing, freight, usage-based hosting), not allocated overhead. Semi-variable labor should be treated as variable only if scheduling can actually flex.

**Elasticity estimation methods: selection rule.**

| Method | Use when | How | Pitfalls |
|---|---|---|---|
| Historical log-log regression | You have ≥ 24 months, price varied for reasons other than demand shocks (price tests, FX, cost pass-through) | ln(Q) = a + ε ln(P) + controls (seasonality, promo, competitor price, macro) | Endogeneity: prices rise when demand is hot, biasing ε toward zero. Use instruments (input cost shocks) or controlled tests. |
| Controlled price test (A/B by geography, cohort, new customers only) | SaaS, e-commerce, local service with many small buyers | Hold-out, minimum 2-4 weeks or one sales cycle; measure conversion and revenue/visitor | Contamination; only valid for new customers if existing are grandfathered. |
| Van Westendorp Price Sensitivity Meter | New product or no price history; early range-finding | 4 questions: too cheap (quality doubt), cheap/bargain, getting expensive, too expensive. Plot 4 cumulative curves; intersections: Point of Marginal Cheapness (too cheap × not cheap), Point of Marginal Expensiveness (too expensive × not expensive), Optimal Price Point (too cheap × too expensive), Indifference Price Point (cheap × expensive). Acceptable range = PMC to PME. | Gives range, not volume; stated not revealed; n ≥ 150-300 per segment. |
| Gabor-Granger | Existing product, need demand curve for 1 product | Show sequence of prices, ask purchase intent at each; revenue (or profit) = price × % willing; pick max. | Intent overstates purchase; apply a haircut (commonly 30-50%) [U]. |
| Choice-based conjoint | Multi-feature packaging/tiering; B2B SaaS tiers | Respondents choose among profiles; estimate part-worths and willingness to pay; simulate share | Costly; needs n ≥ 200-300; use specialist tool/vendor. |
| Sales-data win/loss price analysis | B2B quoting | Logit regression of win (0/1) on quoted price vs reference/benchmark, segment | Needs ≥ 300-500 quotes; log lost-deal price consistently. |

Source for methods: standard market research literature; Simon-Kucher "Monetizing Innovation" (Ramanujam & Tacke, 2016) and Hermann Simon "Confessions of the Pricing Man" (2015). [U on details; K on method definitions.]

**Process (numbered).**
1. Pull last 12-24 months revenue, units, variable cost per unit, by product/segment. Compute CM% by product (not blended).
2. Compute 1% price = $ and % of EBIT (the "profit leverage" headline).
3. Choose scenarios (e.g., +3%, +5%, +8%, -5%); compute break-even %ΔV and $ impact grid (price change × volume change).
4. Estimate or bound elasticity using the best available method per table; if none, use sales-team survey plus competitor price gap plus switching cost assessment (high switching cost, low spend share of customer's budget, mission-critical → low elasticity).
5. Compare break-even volume tolerance with plausible churn/volume loss; compute probability-weighted outcome (e.g., base: lose 2% volume at +5%).
6. Segment: apply different increases by segment (profit leverage and elasticity differ). Rank by (CM%, switching cost, price gap to market, relationship value).
7. Output recommendation and monitoring metrics (win rate, churn, volume, realized price, CM$).

**Deliverable.** 1-page memo plus Excel with: (a) price-volume break-even grid, (b) elasticity assumption table with method and confidence, (c) segment recommendation table, (d) tracking template.

**Red flags / mistakes.**
- Using gross margin % as CM% when COGS contains fixed labor/overhead (understates volume tolerance or overstates). 
- Treating the one-time volume loss as permanent or ignoring cross-sell effects.
- Believing sales team "can't raise prices" without evidence (they are measured on volume).
- Cost-plus pricing leaving margin on the table at high-value customers.
- Ignoring cannibalization across tiers.

**Data inputs.** Sales by SKU/customer/month, unit variable costs, quote/win-loss log, competitor price points, price change history, contract terms.

---

### 2.2 `pocket-price-waterfall`

**Concept.** Marn & Rosiello's "price waterfall": list price → on-invoice discounts (volume, customer-type, promo, order size) → invoice price → off-invoice leakage (rebates, early-pay discounts, co-op advertising, freight absorbed, free goods/bundled services, returns/credits, warranty concessions, extended payment cost of terms) → pocket price. Many firms measure only invoice price; leakage after invoice can be a large share of margin. [K; HBR 1992; McKinsey Quarterly "Bringing discipline to pricing" confirms the framing.] Typical total gap between list and pocket price commonly cited as 20-40% in industrial/distribution but varies widely [U]; compute client-specific.

**Process.**
1. Define unit of analysis: transaction line (best), customer-SKU-month.
2. Build waterfall columns from ERP/billing + GL: list price (price book), on-invoice discount, invoice price, rebates accrued (from rebate accrual sub-ledger), early-pay discounts taken (payment application), freight/delivery absorbed, credits/returns/allowances, free services/non-billed hours, cost of terms = invoice × (DSO beyond standard terms / 365) × cost of capital, chargebacks. Tie total to GL net revenue (reconciliation check ±0.5%).
3. Compute pocket price and pocket margin = pocket price − COGS − cost-to-serve per unit.
4. Rank customers/SKUs by pocket price band; plot "pocket price band" scatter: x = volume, y = pocket price/unit. Customers with similar volume and wildly different pocket prices = leakage targets.
5. Quantify leakage: for each customer below the 25th-percentile pocket price for similar-size customers, compute gap × volume = recoverable $; apply realization factor 25-50% (not all recoverable) [U heuristic].
6. Root-cause: rep discretion, outdated contracts, rebates not tied to growth, unbilled extras, terms creep, credit memos for service failures.
7. Fix actions: tighten discount authority (see 2.4), convert rebates to growth-based tiers, charge for freight/expedites, bill for scope creep, enforce minimum order size, remove stale price exceptions on contract renewal.

**Deliverable.** Waterfall chart per top 20 customers + a leakage table (customer, list-to-pocket gap %, $ gap vs peer median, root cause, action, owner, date).

**Red flags.** Rebate accrual true-ups at year-end swinging margins; credit memo rate > 2-3% of revenue [U threshold]; wide pocket price dispersion within same volume tier (coefficient of variation > 15-20%) [U]; unbilled time/materials; early-pay discounts taken after deadline.

**Sources.** Marn & Rosiello HBR 1992 (https://pages.charlotte.edu/wp-content/uploads/sites/868/2014/12/ManagingPrice.pdf [V search hit]); McKinsey "Bringing discipline to pricing" (https://www.mckinsey.com/capabilities/growth-marketing-and-sales/our-insights/bringing-discipline-to-pricing [V search hit]); McKinsey "The power of pricing" (https://www.mckinsey.com/featured-insights/business-functions/the-power-of-pricing).

---

### 2.3 `price-increase-playbook`

**Pre-conditions.** Run 2.1 break-even first. Define goal: % realized (not announced) and acceptable churn.

**Benchmarks (all [U] unless noted; treat as starting ranges).**
- Inflation-pass-through increases in B2B services/distribution: 3-8%; value-based/step-up increases: 8-15% on under-priced segments.
- SaaS renewal uplift: 3-7% typical annual; legacy plan migration uplifts 10-25% with new packaging; new-logo list price changes tested via A/B.
- Annual escalators: 3-5% fixed or CPI-U capped (e.g., CPI + 0, min 2%, cap 6%); multi-year contracts should carry an escalator by default. Verify current CPI index: BLS CPI-U (https://www.bls.gov/cpi/).
- Customer attrition at well-executed 5% increases is commonly 1-3% of customers, concentrated in the bottom decile by profitability [U; calibrate on own history].

**Process (numbered).**
1. Segment customers into 4 cells: (a) under-priced vs peers/value and low switching risk → bigger increase; (b) under-priced but strategic/high-risk → moderate with value story; (c) at-market → inflationary increase; (d) already above-market/at risk → hold or reprice with service changes.
2. Set increase by cell; compute required realization and plan $ (from price-lever model).
3. Check contract constraints: notice periods (30/60/90 days), price-lock clauses, MFN clauses, auto-renew windows, government/GPO contracts. Increase can only apply at renewal if no escalator clause.
4. Sequence: new customers/new quotes first (immediately; zero churn risk) → renewals as they roll → mid-term customers with notice letters → strategic accounts handled personally by CEO/account owner.
5. Communication: letter at 60-90 days notice for B2B; state increase %, effective date, 1-2 sentence reason (cost inflation, investment, service improvement), what they get, and an option (e.g., lock 12-month price if signing multi-year before date). Do not over-apologize; do not offer discounts in the letter. Provide sales a one-page objection script (what to concede: terms, scope, multi-year commitment, never rate on its own).
6. Concession ladder (pre-approved): (i) phase in over 2 steps, (ii) trade for term length/prepay, (iii) volume-tier alignment, (iv) scope reduction; floor = minimum acceptable realized increase (e.g., 50% of target) with deal-desk approval.
7. Track weekly: % of accounts notified, accepted, negotiated, churned; realized price; volume; CM$. Compare to forecast. Stop-loss: if churn exceeds the break-even volume tolerance for 2 consecutive weeks, pause and review.
8. Post-mortem at 90 days: realized vs target, churn by cell, win-rate effect on new quotes.

**Escalator/CPI clause language elements.** Index (CPI-U All Items, US city average, or relevant PPI), measurement period, floor/cap, effective date, notice of adjustment, right to terminate if >X%. [K]

**Deliverable.** Price increase plan workbook (segment cell table, notification schedule, concession ladder, tracking dashboard), customer letter template, rep talking points.

**Red flags.** Increase applied across the board equally; reps pre-discounting; no list of grandfathered customers; letters sent without verifying contract notice terms; ignoring MFN or GPO price constraints; announcing but not enforcing.

**Sources.** Simon-Kucher, Monetizing Innovation; Hermann Simon, Confessions of the Pricing Man; Kyle Poyar Growth Unhinged (https://kylepoyar.substack.com/p/2025-saas-benchmarks-report [V search hit]); BLS CPI.

---

### 2.4 `discount-governance-deal-desk`

**Design principles.** Discount authority should follow deal margin, not revenue; approvals must be fast (SLA ≤ 24 hours; 4 hours for small deals) or reps will bypass.

**Illustrative approval matrix (SaaS/services; calibrate to client margin).** [U; illustrative]
| Discount off list | Approver | SLA |
|---|---|---|
| 0-10% | Rep (within guardrails) | none |
| 10-20% | Sales manager | 4h |
| 20-30% | VP Sales + Finance (deal desk) | 24h |
| >30% or below floor price/CM floor | CFO/CEO | 48h |
Plus non-price terms triggering approval regardless of discount: payment terms > net 45, free months/ramp, uncapped usage, MFN, custom liability/indemnity, termination for convenience, rebates.

**Floor rules.**
- Price floor = max(cost-to-serve-inclusive variable cost ÷ (1 − minimum CM%), segment minimum). A product-line CM floor of e.g. 40% for software, 25-30% for services, or minimum gross margin per product class, approved by CFO.
- Give-get rule: every concession must be paired with a get (longer term, prepay, volume commitment, reference, case study, faster payment, annual vs monthly). Document in deal desk record.
- Discount decay: first-year discounts revert in year 2 unless re-earned (SaaS).
- Time-limited quotes: expire 30 days to prevent anchoring.

**Process.**
1. Build price book with list, floor, and standard terms by product/segment.
2. Instrument CRM: required fields for discount %, reason code, terms, competitor; auto-route per matrix.
3. Weekly deal desk (30 min): review all deals > threshold, pattern of reason codes; monthly report: average discount by rep, by segment, % of deals at max authority, win rate by discount band, realized price vs list.
4. Quarterly: re-baseline floors; compare discount depth vs win rate. If win rate does not rise with discount (flat win rate across discount bands), discounting is not buying wins → tighten.
5. Tie compensation to margin (see 2.20).

**KPIs.** Average discount %, % deals above manager authority, price realization (pocket/list), win rate by discount band, discount leakage $ = Σ(list − net) × units, margin dollars per deal.

**Red flags.** End-of-quarter cluster of deep discounts; "blank check" quoting tools; approvals via Slack with no record; same reps repeatedly at floor; discounts granted on renewals to customers with no churn risk.

---

### 2.5 `value-pricing-and-packaging`

**Method hierarchy.** Cost-plus = floor only (what you need); competitive = reference (what substitutes cost); value-based = ceiling-ish target (customer's economic value × share captured, typically 10-30% of value created is a common heuristic [U]). Price between the competitive reference and economic value, never below the CM floor.

**Economic Value to Customer (EVC) steps [K].**
1. Reference value = price of best alternative (including doing nothing/in-house).
2. Differentiation value = + $ value of positive differentiators (labor saved, revenue gained, risk reduced) − $ value of negatives.
3. EVC = reference + differentiation; set price at EVC less customer share (e.g., customer keeps 30-50% of surplus) while above cost floor.

**Good-better-best packaging.**
- 3 tiers (occasionally 4 with enterprise "contact us"). Target mix: ~15-25% good, 50-60% better, 20-25% best [U]. Anchor "best" at 2-3x "good"; "better" priced so that the step from better to best is smaller per feature than good to better (center-stage effect).
- Tier fences: features, usage limits, SLA/support level, users, compliance features. Choose a "value metric" that scales with customer value (seats, API calls, locations, revenue processed, contracted hours) and is easy to forecast for the customer.
- Test: new tiers to new customers first; run Van Westendorp/Gabor-Granger or conjoint; monitor tier mix and ARPA.

**SaaS pricing metrics to monitor.** ARPA, expansion ARR %, tier mix, discount rate, % of customers on legacy pricing, price per unit of value metric, trial-to-paid conversion, pricing page conversion. OpenView/ProfitWell/Poyar data: usage-based and hybrid models increasingly common; specific shares move yearly; consult Poyar's Growth Unhinged 2025 benchmarks (https://kylepoyar.substack.com/p/2025-saas-benchmarks-report [V that it exists]) for current numbers. [U for specific stats.]

**Monetizing Innovation principle.** Design the price and packaging with customers before building the product; most new product failures are monetization failures not feature failures (their stated stat ~72% fail [U]).

**Deliverable.** Packaging blueprint (tier table with fences, value metric, price points, expected mix), pricing research plan, test plan, financial impact model (ARPA, margin by tier).

**Red flags.** Per-seat pricing where customer value decouples from seats; 4+ tiers with micro-differences; undisclosed enterprise pricing without floor; legacy grandfathering forever; free tier consuming CM.

---

### 2.6 `services-rate-card-realization`

**Definitions [K].**
- Billable utilization = billable hours / available hours (available = 2,080 less holidays/PTO, commonly ~1,800-1,850).
- Realization = billed revenue / (billable hours × standard rate). Split: pricing realization (rate × write-downs), billing realization, collection realization. Overall "yield" = collected / standard value.
- Effective rate = revenue / total billable hours.
- Leverage = junior hours / senior hours (or staff-to-partner ratio).
- Break-even rate for a role = fully loaded cost per year / (available hours × target utilization × (1 − target margin)) [see 2.19 for loaded cost].
- Revenue per FTE, gross margin per project (after direct labor at loaded cost).

**Benchmarks (U unless noted).** Billable utilization targets: partners/principals 30-50%; senior managers 55-65%; consultants/staff 70-80%; admin 0%. SPI Research / Service Performance Insight report overall consulting billable utilization in the high 60s to ~70% range in recent years [U; verify at https://spiresearch.com]. Realization target ≥ 90% (law/accounting commonly 85-92%) [U]. Target gross margin on project work 40-50%+ for consulting [U]. Rate card typically set at 3.0-3.5x direct hourly pay or at 2.5-3x loaded cost [U].

**Process.**
1. Build rate card by role: start from break-even rate; add target margin (e.g., 40-50% of price); compare to market rates (GSA CALC+ labor rates for benchmark: https://buy.gsa.gov/pricing/ if government exposure; BLS OEWS) and win/loss. 
2. Monthly report by person, project, client: utilization, realization, effective rate, WIP age, write-offs.
3. Fixed-fee projects: estimate hours × cost, add 15-25% risk buffer; measure actual vs estimate (project-level margin); track scope-change orders billed.
4. WIP management: bill monthly (or milestone); WIP > 45 days at risk; unbilled > 10% of monthly revenue flags billing discipline.
5. Annual rate increases 3-6% on new engagements; legacy clients stepped up using the price-increase playbook.
6. Pricing models: T&M, fixed fee, retainer, value/outcome-based; shift toward fixed/retainer where estimating accuracy ≥ ±15%.

**Red flags.** Realization < 85%; utilization > 85% for sustained periods (burnout, no capacity for sales); many clients below blended break-even rate; fixed-fee overruns > 20% on >25% of projects; partners at <20% billable.

**Deliverable.** Rate card, utilization/realization dashboard, project margin report, annual rate review memo.

---

### 2.7 `customer-product-profitability`

**Concept.** Cooper & Kaplan, "Profit Priorities from Activity-Based Costing," HBR May-June 1991 introduced the cumulative profitability ("whale") curve: rank customers from most to least profitable; cumulative profit rises to a peak (often 150-300% of total profit from the top 20% of customers) then declines as unprofitable customers erode it. [K for concept; the 150-300% figure commonly attributed; U on exact source wording.]

**Process.**
1. Define scope: revenue by customer (or SKU) for the trailing 12 months; reconcile to GL revenue.
2. Direct costs: COGS, variable fulfillment, commissions, payment processing, freight, returns/credits, warranty.
3. Cost-to-serve allocation via activity drivers (activity-based costing, or the simpler Time-Driven ABC, Kaplan & Anderson 2004): capacity cost rate = cost of resource department / practical capacity (minutes); time equations per activity (e.g., 3 min per order line + 25 min per special handling + 15 min per return). Typical drivers: orders, order lines, deliveries/miles, support tickets/hours, onboarding hours, AR collection touches, returns, custom work, sales/AM hours.
4. Cost of capital on working capital: add carrying cost = (AR + inventory attributable) × cost of funds. Slow payers lose margin.
5. Compute customer contribution margin after cost-to-serve (CM-CTS) = revenue − direct − CTS − capital charge. Rank, build whale curve, ABC (Pareto) classes (A top 20%, B, C, and "negative").
6. Segmentation insight: cluster by channel, size, industry, product mix; find drivers of unprofitability (small orders, custom specs, high-touch, discounting, long terms).
7. Action by quadrant (profit vs strategic value): 
   - Reprice (surcharges, minimum order, freight charge, tiered service levels, shipping min), 
   - Re-engineer cost to serve (self-service, EDI, standard pallets), 
   - Migrate (move to lower-cost channel), 
   - Fire (only when CM-CTS negative after repricing attempt and no strategic value; check fixed-cost absorption—dropping a customer with positive CM but negative fully-loaded margin lowers profit unless cost can be removed). 
8. Rule: decisions use contribution margin (avoidable costs), not fully allocated margin; verify avoidable cost of the activity (can headcount be reduced).

**SKU rationalization.**
1. Score each SKU: revenue, CM$, CM% after cost-to-serve (handling, carrying cost 20-30% of inventory value/yr [U], complexity), sales trend, attach/halo role, substitutability, strategic/contractual necessity.
2. Candidates: bottom ~20-30% of SKUs delivering <5% of revenue (or bottom of ABC tail) and CM-CTS < 0, no halo.
3. Estimate demand transfer rate to substitutes (typically 30-70% [U]); net profit impact = −lost CM on non-transferred volume + inventory release + complexity savings.
4. Staged exit: stop reordering → sell-through → liquidate; clean up reserve.
5. Track: SKU count, inventory $, turns, fill rate, margin.

**Contribution margin by segment.** Report ladder: Revenue → variable cost → CM1 (product contribution) → direct segment costs → CM2 (segment contribution) → allocated shared costs (shown separately) → EBITDA. Keep allocated overhead below the line.

**Benchmarks.** None generic; report distribution (percent of customers unprofitable; typically 15-30% of customers in distribution are net negative after CTS [U]).

**Deliverable.** Customer profitability workbook (waterfall to CM-CTS per customer), whale curve chart, action list with $ impact and owner, SKU rationalization list with transfer assumptions.

**Red flags.** Allocating overhead by revenue (hides cost-to-serve); deleting SKUs/customers without checking avoidable cost; ignoring cross-customer shared production; unprofitable customer being the logo that references others.

**Sources.** Cooper & Kaplan HBR 1991; Kaplan & Anderson "Time-Driven Activity-Based Costing," HBR Nov 2004.

---

### 2.8 `gross-margin-bridge-pvm`

**Formulas [K]** for each product i, periods 0 (base) and 1 (current); P=price, Q=units, C=unit cost, M = P − C:
- Price effect = Σ (P1 − P0) × Q1
- Volume effect = (Q_total1 − Q_total0) × (average base margin per unit across total base mix) — i.e., ΔTotal units × M̄0, where M̄0 = base total margin / base total units
- Mix effect = Σ (Q1_i − Q_total1 × share0_i) × M0_i   (change in mix at base margins)
- Cost effect = Σ −(C1 − C0) × Q1
- Check: Price + Volume + Mix + Cost = Total ΔGM$ (must tie exactly). If FX or new/discontinued products, show as separate "new/lost" bars.
- For GM%, bridge in percentage points: price effect on % = (1 − C0/P1) − (1 − C0/P0) etc.; or compute bridge in $ and translate with a note.

**Process.**
1. Define dimensions (SKU, customer, product line); cut at the most granular level where units are stable (e.g., SKU-month).
2. Reconcile data to GL revenue and COGS (must tie).
3. Decompose cost into material, labor, freight, overhead absorption, and variances (PPV, labor efficiency, volume variance). Distinguish true cost change from absorption change when volume swings.
4. Build bridge chart; commentary by largest bars; assign owners.
5. Output "so what": e.g., price realized +1.2 pts offset by freight +1.8 pts; mix drag from low-margin wholesale.

**Red flags.** Unexplained residual > 5% of the total change; mix computed at aggregate level hides real mix; inventory capitalization changes distorting cost.

**Deliverable.** Waterfall chart + table + 3-bullet narrative; same structure for EBITDA bridge by adding opex lines.

---

### 2.9 `breakeven-operating-leverage`

**Formulas [K].**
- CM ratio = (Revenue − Variable costs)/Revenue.
- Break-even revenue = Fixed costs / CM ratio; break-even units = Fixed / (P − VC per unit). With target profit: (Fixed + Target profit) / CM ratio. Cash break-even excludes non-cash (D&A) and adds debt service/principal.
- Margin of safety = (Revenue − BE revenue) / Revenue.
- Degree of operating leverage DOL = CM$ / EBIT = %ΔEBIT / %ΔRevenue (valid for small changes at current volume). Example: CM $4M, EBIT $1M → DOL 4.0: a 10% revenue drop cuts EBIT 40%.
- Incremental margin on added revenue = CM% (if fixed costs absorbed), but step-fixed costs (capacity, headcount) create stair-step; model capacity thresholds.
- Combined leverage with debt: DFL = EBIT / (EBIT − interest); DTL = DOL × DFL. Use for covenant stress.

**Process.**
1. Classify every P&L line into variable, step-fixed (with trigger volume), fixed, and discretionary. Use regression on monthly data for semi-variable lines.
2. Compute BE and margin of safety by segment and consolidated.
3. Sensitivity: revenue ±10/20%, price ±, mix; show EBIT and cash impact; trigger plan (pre-agreed cost actions at −10% revenue, −20%).
4. Use to set budget guardrails and covenant headroom; present DOL to board.

**Red flags.** Margin of safety < 15% [U]; DOL > 5 with variable revenue; step-fixed costs treated as variable in downside plans.

---

### 2.10 `saas-unit-economics`

**Definitions and formulas [K].**
- CAC (fully loaded) = (Sales + marketing expense incl. salaries, commissions, tools, overhead share) / new customers in period. Blended vs paid; new-logo vs expansion CAC separately.
- CAC payback (months) = CAC / (new ARPA monthly × gross margin %). Use gross margin-adjusted.
- LTV = (ARPA × gross margin %) / customer churn rate; cap lifetime at 5-7 years; discount at 10%+ when quoting to investors. LTV:CAC target ≥ 3.
- GRR = (Beginning ARR − churn − contraction) / Beginning ARR (cap 100%). NRR = (Beginning ARR + expansion − contraction − churn)/Beginning ARR. Measure on cohorts, trailing 12 months.
- SaaS Magic Number = (Current quarter revenue − Prior quarter revenue) × 4 / Prior quarter S&M expense. >0.75 invest; <0.5 fix go-to-market. [K common rule]
- Burn multiple (David Sacks) = Net burn / Net new ARR. <1 amazing, 1-1.5 great, 1.5-2 good, 2-3 suspect, >3 bad. [U attributed to Sacks, 2020; widely cited]
- Rule of 40 = revenue growth % + profit margin % (EBITDA or FCF margin; state which). ≥ 40 good.
- Other: ARR per FTE, gross margin (target 75-80% subscription), S&M % of revenue, R&D %, G&A %, quick ratio = (new + expansion ARR)/(churn + contraction ARR) >4 healthy [U].

**Benchmarks.**
- SaaS Capital 2025 Retention Benchmarks (1,000+ private B2B SaaS, ex <$1M ARR): median NRR ≈ 101%, GRR ≈ 91%; bootstrapped NRR 104%/GRR 92%; equity-backed NRR 101%/GRR 90%; companies with NRR 120-130% had median growth 32%; >130% had 44%. [V via search snippets of https://www.saas-capital.com/wp-content/uploads/2025/09/RB32WS1-2025-B2B-SaaS-Retention-Benchmarks.pdf; I did not open the PDF.]
- Alternative report (Benchmarkit-based): median GRR fell from 88% to 84%; NRR median ~102% (different sample, incl. AI-native) [V via snippet; label separately].
- CAC payback, magic number, Rule of 40, burn multiple: KeyBanc/Sapphire (KBCM) SaaS survey, ICONIQ Growth "Topline Growth & Operational Efficiency," Bessemer "Scaling to $100M" and SaaS Capital Spending Benchmarks are the standard sources. I could not retrieve 2024-2025 edition numbers in this session. [U] Rough rules from Bessemer: CAC payback good by segment: SMB 6-12 mo, mid-market 12-18, enterprise 18-24; "stand-out" = shorter. Median private SaaS growth in 2025 mid-to-high teens to ~25% (SaaS Capital growth benchmark, https://www.saas-capital.com/wp-content/uploads/2025/06/RB33WS5-2025-B2B-Benchmarking-Private-SaaS-Company-Growth-Rates.pdf [V that exists; numbers not extracted]). Skill must instruct: always fetch the current-year benchmark and cite source+vintage; do not use remembered numbers in board materials.

**Process.**
1. Build ARR roll-forward monthly: Beginning + New + Expansion − Contraction − Churn = Ending; reconcile to billing system and revenue (ARR is non-GAAP; ties to MRR, not revenue recognized).
2. Cohort tables (logo and dollar) by acquisition quarter and segment (SMB/MM/Ent) and by channel.
3. Compute fully loaded CAC by channel; payback by segment; flag segments > thresholds.
4. Compute NRR/GRR; decompose by price vs seats vs product expansion.
5. Compute efficiency scorecard: magic number, burn multiple, Rule of 40, S&M %.
6. Diagnose: if payback long → look at conversion rates, ACV, sales productivity (quota attainment, ramp), discounting; if GRR low → onboarding, product usage, customer success; if NRR flat → pricing/packaging, expansion motion.
7. Present with benchmark band, source, and vintage; present trailing and forward.

**Deliverables.** KPI deck page (10-12 metrics with benchmark band), ARR bridge, cohort heatmaps, driver tree.

**Red flags.** CAC excludes CS/SDR/marketing salaries; LTV computed with blended churn that hides early-cohort churn; NRR driven by a few whales; annual prepay inflating ARR vs usage; Rule of 40 using adjusted EBITDA excluding SBC without disclosure; recognized revenue vs ARR mixup.

---

### 2.11 `working-capital-ccc-diagnostic`

**Formulas [K].**
- DSO = AR / Revenue × days (use ending AR / trailing-3-month revenue × 90 for volatile businesses; countback method for precision).
- DIO = Inventory / COGS × days. DPO = AP / COGS (or COGS + opex purchases) × days. State the denominator.
- CCC = DSO + DIO − DPO. Services/SaaS: DIO≈0; include unbilled WIP/contract assets as DSO (billed + unbilled), and deferred revenue as negative working capital (SaaS annual prepay yields negative CCC).
- NWC = AR + inventory + other operating current assets − AP − accruals − deferred revenue (exclude cash/debt). NWC % revenue.
- Cash unlock per day: ΔDSO × Revenue/365; ΔDIO or ΔDPO × COGS/365. Example: revenue $30M, 5-day DSO cut = $410K; COGS $20M, 5-day DIO cut = $274K; 5-day DPO stretch = $274K.
- Cost of working capital = NWC × cost of capital (revolver rate, e.g., SOFR + spread); express as % of EBITDA.

**Benchmarks.**
- Hackett Group 2025 Working Capital Survey (US, large public companies): CCC improved 4% to 37 days, driven by payables; receivables worsened for a second straight year [V via search snippet; https://www.thehackettgroup.com/2025-working-capital-survey-payables-rebound-receivables-inventory-lag/]. Survey covers large companies (revenue >$1B); not directly applicable to SMB. European 2025 edition reported CCC 44.8 days (DSO 48.5, DIO 68.9, DPO 72.6) [V via barchart snippet; conflicting later release noted; verify].
- Industry norms for SMB (rough, [U]): professional services DSO 45-60; construction 55-75 (retainage); manufacturing DSO 40-55, DIO 60-90; distribution DSO 35-50, DIO 45-75; SaaS DSO 30-50 (annual invoicing) with negative net working capital; local services (HVAC/home) DSO <15 for B2C, 40-60 B2B commercial. Use RMA Annual Statement Studies (https://www.rmahq.org) or Dun & Bradstreet/ BizMiner for industry ratios by NAICS (licensed). PwC Annual Working Capital Study and J.P. Morgan Working Capital Index: not retrieved [U]; verify before citing.
- Best-quartile vs median gap in Hackett studies historically large (top quartile CCC < half of median) [U].

**Process.**
1. Pull 13-24 months balance sheet and P&L; compute DSO/DIO/DPO/CCC monthly; seasonality adjusted.
2. Benchmark vs industry (RMA) and vs own best-month; compute $ gap per lever.
3. Drill: AR aging by customer, terms vs actual pay days (terms-to-actual gap), inventory by class, AP by vendor terms vs actual.
4. Identify root causes (billing delay, disputes, terms creep, inventory excess, early paying vendors).
5. Prioritize by $ unlock ÷ effort: usually (a) bill faster/invoice accuracy, (b) collections cadence, (c) terms renegotiation both sides, (d) inventory purge/reorder policy, (e) vendor terms.
6. Set target days, owner, and weekly dashboard; link to 13-week cash forecast.
7. Report cash unlock realized monthly vs plan.

**Deliverable.** WC diagnostic (1-page: current vs target days, $ unlock by lever, 90-day action plan) + dashboard.

**Red flags.** DSO rising while revenue flat (collections/dispute problem); DIO up with margin up (stock-up before price increase vs obsolescence); DPO stretched beyond terms leading to vendor holds; negative CCC due to customer deposits that may be refundable; seasonal peaks requiring revolver headroom; factoring masking DSO.

**Lender/valuation tie-in.** NWC peg in M&A and borrowing base: AR < 90 days, eligible inventory; know your advance rates (80-90% AR, 50-65% inventory typical) [U].

---

### 2.12 `ar-collections-playbook`

**Metrics [K].**
- DSO (above). Best Possible DSO (BPDSO) = Current (not past due) AR / Credit sales × days in period. Average Days Delinquent (ADD) = DSO − BPDSO. 
- Collection Effectiveness Index CEI = (Beginning AR + Credit sales − Ending total AR) / (Beginning AR + Credit sales − Ending current AR) × 100. ≥ 80% acceptable, ≥ 90% good [U thresholds].
- Past-due % of AR, >90 days %, bad debt % of revenue, dispute rate, promise-to-pay hit rate, aging by customer.

**Credit policy elements.** New-customer credit application (legal name, EIN/D-U-N-S, trade references, bank reference, personal guaranty for small entities), credit scoring (D&B, Experian Business, Creditsafe), 5 Cs, tiered limits (e.g., limit ≤ 10% of customer's net worth or ≤ 2x highest historical monthly purchases) [U], terms by risk tier (prepay/COD for new high-risk, net 15/30 standard), deposits (20-50% on projects), credit review annually, stop-ship at 15-30 days past due or over limit, UCC filing/ lien rights (mechanic's lien deadlines for construction), concentration limit (single customer ≤ 15-20% of AR/revenue unless insured) [U]. Trade credit insurance (Allianz Trade, Coface, Atradius) for concentration risk.

**Invoice-to-cash process.**
1. Invoice on delivery/milestone, same day; accuracy first-time-right (PO number, correct contact, portal submission). Each day of invoice delay = a day of DSO.
2. Method: e-invoice, AP portal registration, ACH/wire preference; card for small (cost 2.5-3% pass-through where permitted).
3. Dunning cadence (illustrative; adjust to terms): T-7 or T-5 friendly reminder + invoice copy; T+1 email; T+7 call by AR + email to AP and requester; T+15 second call + escalate to account owner; T+30 formal notice, hold new orders/services, escalate to controller/CFO; T+45-60 demand letter, consider payment plan with signed promissory note; T+90 collection agency/attorney, reserve 50%+; write-off per policy with approval (CFO).
4. Daily 15-minute collections huddle on top 10 balances; weekly AR meeting with sales (sales owns relationship, AR owns process); sales comp clawback or holdback tied to collection (see 2.20).
5. Dispute management: log reason codes, SLA to resolve 5 business days, root cause review monthly (billing errors, pricing mismatch, delivery issues).
6. Allowance: ASC 326 (CECL) for private companies effective for fiscal years beginning after Dec 15, 2022; use aging-based loss rates for trade receivables (practical expedient) [K; FASB ASU 2016-13/ASU 2019-10]; reconcile quarterly.
7. Tools: automated reminders (QuickBooks/Bill.com/Chaser/Gaviti/Tesorio), online payment links, autopay enrollment (target 30-50% of recurring customers on autopay [U]).
8. Terms levers: shorten to net 15-30, offer 1-2% early pay only if cost of capital justifies (see 2.13 math: annualized 18-37%), deposit/progress billing, late fee 1.0-1.5%/month per contract/state law limits.

**Prioritization rule.** Work by (balance × age risk): >$ threshold and >30 days first; promise-to-pay tracking; escalate customers with two broken promises.

**Deliverable.** Credit policy document, collections cadence SOP, AR dashboard (DSO, BPDSO, CEI, aging, top 20 delinquent), weekly AR report, bad debt reserve memo.

**Red flags.** Aging over 60 days > 15% of AR [U]; one customer > 25% of AR past due; unapplied cash; credit memos issued to settle collection disputes without root-cause; invoices sent to wrong contact; "informal" extended terms for big customers; revenue recognized on unbilled work with no contract basis.

---

### 2.13 `ap-terms-and-early-pay`

**Math [K, verified by derivation].**
- Annualized return of early-pay discount: (d / (1 − d)) × (365 / (full term days − discount days)).
  - 2/10 net 30: (0.02/0.98) × (365/20) = 37.2%. 
  - 1/10 net 30: 18.4%. 
  - 2/10 net 45: (0.02/0.98) × (365/35) = 21.3%. 
  - 2/10 net 60: 14.9%. 
  - 1/15 net 30: 24.5% (0.0101×24.33 = 24.6%).
- Take the discount if annualized return > your cost of debt/revolver (and > return on cash). At 8% revolver, any 2/10 net 30 is worth taking, funded by revolver if needed.
- Dynamic discounting: sliding discount scale (e.g., 0.05%/day accelerated); supply chain finance (SCF) lets you extend terms while supplier gets paid early by bank; watch off-balance-sheet disclosure (ASU 2022-04 requires SCF program disclosure for buyers) [K; FASB ASU 2022-04 effective 2023, rollforward 2024].
- Virtual card: rebate 1-1.5% to payer, supplier pays 2.5-3.5% interchange; only worth it if supplier doesn't surcharge and you pay by card monthly with float up to ~45-55 days [U]. Net benefit = rebate + float value − any surcharge. Commercial card programs (Ramp, Brex, bank cards) cash back ~1.0-1.5%.
- Terms extension value = ΔDPO days × COGS/365 (cash) × cost of capital (annual benefit). Example: COGS $20M, +10 days DPO = $548K one-time cash; at 9% = $49K/yr interest saved.

**Process.**
1. AP vendor segmentation: critical single-source, strategic, commodity, tail (<$10K/yr). 
2. For each: contractual terms vs actual days paid (DPO by vendor); identify paying early without discount (leak) or late (relationship/late fees).
3. Pay on due date (not before) unless discount ROI > hurdle; schedule payment runs 1-2x week aligned with cash forecast; hold ACH/wire release to due date.
4. Renegotiate terms with top 20 vendors (80% of spend): ask net 45/60 (or pay-by-card). Give: volume commitment, forecast sharing, earlier payment reliability, longer contract. Do not stretch beyond terms (risk: supply disruption, credit holds, loss of discounts, small vendors' viability; consider Prompt Payment rules for government subcontracts).
5. Controls: 3-way match (PO/receipt/invoice), duplicate payment detection (recover 0.1-0.5% of spend typical [U]), vendor master change callback verification (BEC fraud), segregation of duties, positive pay.
6. Metrics: DPO (by vendor class), % invoices paid on time, % discounts captured, early payment $ without discount, card rebate, duplicate payments recovered.

**Deliverable.** AP terms matrix (vendor, spend, current terms, actual days, target terms, action), early-pay discount ROI table, payment calendar policy.

**Red flags.** Paying net 30 vendors in 10 days with no discount; taking discount after deadline (vendor deducts, relationships fray); stretching DPO to mask liquidity problem; critical vendor on COD; multiple vendor records for same entity.

---

### 2.14 `inventory-optimization`

**Formulas [K].**
- Turns = COGS / average inventory; DIO = 365/turns. 
- GMROI = Gross margin $ / average inventory at cost (>2-3 healthy for retail/distribution [U]).
- EOQ = sqrt(2 × D × S / H), D annual demand units, S order/setup cost, H annual holding cost per unit (= carrying rate × unit cost; carrying rate 20-30% incl. capital, storage, insurance, obsolescence [U]). Order cost at S=$50, D=12,000, unit cost $20, H=25%×20=$5: EOQ = sqrt(2×12,000×50/5)= 490 units.
- Safety stock = z × σ_d × sqrt(L) (demand variability, fixed lead time L); with variable lead time: z × sqrt(L×σ_d² + d̄²×σ_L²). Service level z: 90% 1.28; 95% 1.65; 98% 2.05; 99% 2.33.
- Reorder point = d̄ × L + safety stock.
- ABC by annual $ usage: A ≈ top 70-80% of $ (~10-20% SKUs), B next 15-20%, C remaining ~5%. XYZ by demand variability (coefficient of variation: X <0.5, Y 0.5-1.0, Z >1.0). Policy matrix: AX tight control/JIT, AZ safety stock and close monitoring, CX periodic bulk orders, CZ consider drop/make-to-order.
- Slow/obsolete: aging buckets (0-90, 91-180, 181-365, >365); excess = on-hand − (forecast demand over N months); reserve policy (e.g., 25% at 6-12 months, 50% at 12-18, 100% at >18 or per policy) [U]; ASC 330 lower of cost and NRV (FIFO/average cost) / LCM for LIFO/retail [K].
- Cash unlock = excess inventory at cost × expected recovery%; plus ΔDIO × COGS/365.

**Process.**
1. Inventory master: SKU, on-hand, cost, last sale date, demand history 24 months.
2. ABC/XYZ classification; set service levels by class.
3. Calculate EOQ/min-max/reorder points; reset in ERP; review quarterly; use vendor-managed inventory or consignment where possible.
4. Purge plan: slow/dead stock list → liquidate (discount, bundle, return to vendor with restocking fee, donate for tax benefit under IRC §170(e)(3) for C corporations—verify rules), reserve.
5. Cycle counts by class (A monthly, B quarterly, C annually); target inventory accuracy ≥ 95-98% [U].
6. Metrics: turns, DIO, fill rate, stockouts, aged inventory % >180 days, GMROI.
7. S&OP: monthly demand/supply review; avoid buying to hit vendor volume rebates when it creates excess.

**Red flags.** Inventory growth > sales growth; aged > 12 months > 10% of inventory; reserves unchanged while aged inventory up; negative on-hand; vendor rebates driving buys; margin rise by capitalizing overhead in inventory.

---

### 2.15 `spend-cube-procurement`

**Spend cube.** Three axes: (1) supplier, (2) category (taxonomy, e.g., UNSPSC or custom 2-3 level), (3) business unit/cost center/location; fourth dimension time. [K]

**Process.**
1. Extract 12-24 months AP/card/expense/PO data (all payments, not just POs); consolidate vendor names (normalize, dedupe by TIN).
2. Classify to category taxonomy (ML or manual for top 80% of spend); target ≥ 90-95% of spend classified.
3. Pareto: expect ~80% of spend in ~20% (or fewer) vendors; "tail" = many vendors summing to ~20% of spend; tail spend often 60-80% of vendor count [U].
4. Identify opportunities: fragmentation (same category, many vendors), price variance for same item across BUs, off-contract/maverick buys, duplicate vendors, contract expiries, usage vs need (demand management).
5. Savings levers (typical ranges [U]): demand reduction/specification change 5-15%; vendor consolidation and volume leverage 3-10%; competitive bid (RFP/RFQ with ≥3 vendors) 5-15% first-time; renegotiation of incumbents 3-8%; payment-terms/early pay benefit; GPO/cooperative contracts; insourcing/outsourcing; process improvements. Lower for lean SMBs previously managed by the owner.
6. Sourcing event: RFx with scoring (price 40-60%, quality/risk/service rest); BAFO; award; contract with price protection (CPI cap), SLAs, termination, benchmark/most-favored clause; ramp.
7. Savings accounting: classify as cost reduction (vs prior price × volume), cost avoidance (vs budget/quote), and one-time; finance validates (P&L reduction vs baseline). Track in savings register with owner; realization audited at 6 months. CFO rule: only count savings that hit GL.
8. Governance: purchasing policy (approval thresholds, 3 quotes > $X, preferred vendor list, PO required > $5K [U]), P2P tool (Ramp/Bill/Coupa/Procurify), vendor onboarding (W-9, insurance, security review).

**Typical SMB categories.** Payroll/PEO and benefits broker (renegotiate/benchmark), insurance (broker RFP every 3 years), telecom, software, freight, facilities, professional fees (legal, accounting), merchant processing (interchange-plus vs flat; typical 2.2-2.9% blended; audit), fuel/fleet, uniforms, MRO supplies, marketing agencies.

**Deliverable.** Spend cube workbook, Pareto chart, opportunity pipeline (category, annual spend, lever, savings %, effort, timing), savings tracker, contract calendar.

**Red flags.** > 10% spend "uncategorized"; many vendors < $5K; same vendor paid by card and AP with different prices; contracts auto-renewing with uncapped increases; reported savings not in GL.

---

### 2.16 `saas-spend-audit`

**Benchmarks.**
- Zylo 2025 SaaS Management Index: ~53% of SaaS licenses unused or not used enough to justify cost; avg organization wastes ~$21M/year on unused licenses (large enterprise sample). [V via Zylo pages and CIO Dive/CFO Dive snippets: https://zylo.com/news/2025-saas-management-index]
- Zylo 2026 index (Jan 2026): 46% of licenses unused, ~$19.8M wasted per org per year. [V via snippet: https://zylo.com/news/2026-saas-management-index; do not attribute to 2025.]
- Vertice and other (Productiv, Torii) data also show SaaS inflation 8-12%/yr [U]; large-enterprise samples overstate SMB dollar waste; for SMB use % not $.

**Process.**
1. Discover: pull AP/card/expense lines for 12 months (vendors with software MCCs), SSO/IdP app list (Okta/Google/Entra), OAuth grants, browser/Expensify; build register: app, owner, purpose, annual cost, billing cadence, renewal date, notice period, auto-renew flag, licenses bought, active users (30/60/90 days).
2. Classify: essential, useful, duplicate (≥2 tools same function e.g., 3 project management apps), unused (zero logins 90 days), shadow IT (purchased on cards without IT/finance).
3. Rightsize: license waste = (licenses − active in last 60-90 days) × price per license; remove inactive users; downgrade tiers; convert monthly to annual (typical 10-20% discount) if usage stable [U]; push for pooled/ usage-based plans.
4. Consolidate duplicates; target 10-20% spend reduction in first pass [U].
5. Renewal calendar: alert at 120/90/60 days before notice deadline; negotiation per 2.17; require procurement approval for new SaaS above $2-5K/yr.
6. Offboarding automation: HRIS-triggered license removal (uncollected licenses of departed employees are a common leak).
7. Metrics: SaaS spend % revenue (rule of thumb 1-3% for non-software firms; software firms more) [U]; spend per employee; utilization %; shadow IT count; savings realized.

**Deliverable.** SaaS register, rightsizing recommendations, renewal calendar, savings tracker.

**Red flags.** Auto-renew with 60-90 day notice windows missed; paying for enterprise tier for 5 users; same user in multiple tools; AI tool sprawl on personal cards; contract increases of 7-10% uplift clauses.

---

### 2.17 `vendor-contract-renegotiation`

**Playbook.**
1. Triage contract list by annual value and renewal date; prioritize top vendors and those with a 120+ day horizon.
2. Leverage map: your spend as % of vendor revenue, switching cost, alternatives (BATNA), term of relationship, market price index/benchmarks, growth you can offer, referencability, vendor's quarter-end/fiscal year-end (SaaS vendors discount most at quarter-end/year-end), competitive quotes.
3. Data pack: usage history, SLA misses, support tickets, price per unit vs benchmark (peers, GSA schedule, Vendr/Tropic/ Vertice benchmarks), invoice errors.
4. Targets: price (≥ 10-20% off list typical for SaaS at renewal if you push [U]), uplift cap (≤ CPI or 3-5%), price lock multi-year, term flexibility (co-terming, true-down rights at renewal ±10-20% seats), payment terms (net 45-60 or quarterly vs annual), liability caps, SLAs with credits, termination for convenience / chronic failure, auto-renewal removal (or 90-day opt-out reminder obligation), most-favored customer, data return/exit assistance.
5. Sequence: open with RFP signal (credible alternative) → request revised quote → tradeoff term for price (multi-year for lower rate, but with termination rights) → escalate to executive sponsors → close before notice date, never at deadline. Use silence and deadlines; the one who can walk away wins.
6. Document: signed amendment, update register, savings tracker; legal review (see commercial-legal skills).
7. Cadence: quarterly contract calendar review; annual benchmark of top 20 vendors; insurance, benefits, telecom, merchant processing every 2-3 years.

**Red flags.** Multi-year prepay with a vendor of questionable solvency; uncapped usage-based overages; renewal notices buried in portals; "price protection" excluded for add-ons; non-solicit clauses preventing alternatives.

---

### 2.18 `zero-based-budget-review`

**What it is.** Peter Pyhrr (Texas Instruments, 1970; HBR "Zero-Base Budgeting" 1970) — each cost starts at zero and must be justified by decision packages ranked by priority. [K]

**When it works.**
- Discretionary/overhead cost pools (SG&A, marketing, professional fees, T&E, facilities, IT) after cost creep, post-acquisition, margin crisis, or at inflection (preparing for sale: demonstrating clean EBITDA).
- Not suitable for: directly variable COGS, committed contracts, regulated costs, or as an annual full-company exercise in small orgs (too heavy; gamed). Use annually only for 1/3 of cost pool on a rotating basis, or priority-based budgeting (rank all programs and fund down to the line).
- Reported savings in consulting literature: 10-25% of addressable SG&A [U; McKinsey/Bain/consultancy claims; durability uneven—costs creep back within 2-3 years without governance].

**Process.**
1. Define scope (cost pools, ~$ share of opex), timeline 6-10 weeks, sponsor (CEO/CFO), principle (hold flat vs reduce target, e.g., −10-15%).
2. Baseline: GL by cost center and vendor, headcount, 12-month actuals, contracts.
3. Decision packages per budget owner: purpose, activities, minimum level, current level, incremental levels, benefit, risk of cut, alternatives (outsource, automate, eliminate).
4. Rank packages (cost, benefit, strategic alignment, risk) in cross-functional review; fund from top until budget.
5. CFO challenge session; assign savings, owners, timeline; one-time cost to achieve (severance, contract exit).
6. Implementation: budget locks, hiring approvals, vendor changes; monthly tracking vs baseline.
7. Sustain: variance review; headcount control board; zero-base again in 2-3 years.

**Red flags.** Across-the-board cuts masquerading as ZBB; cuts to revenue-generating capacity (sales, customer success) without analysis; cutting maintenance (deferred cost returns higher); no one owns benefit realization.

---

### 2.19 `headcount-cost-modeling`

**Fully loaded cost.** Annual base + bonus/commission + employer payroll taxes (FICA 7.65% to the wage base: SS 6.2% up to the annual wage base—$184,500 for 2026 per SSA [U; verify at https://www.ssa.gov/oact/cola/cbb.html]; Medicare 1.45% uncapped), FUTA/SUTA (state-specific, ~0.6% FUTA on first $7K wage base + SUTA 1-6% on state base), benefits (health employer share, 401(k) match, HSA, life/disability), workers' comp (class code rates), PTO accrued, equipment/software/seat, recruiting (15-25% of base for agency [U]), training, management overhead.
- Rule of thumb: loaded multiplier 1.25-1.4x on base salary (benefits in total comp ~29-30% for private industry per BLS ECEC, implying ~1.4x wages) [U for current figures; verify BLS ECEC release https://www.bls.gov/news.release/ecec.nr0.htm]. Use client actuals; high-health-cost or low-wage roles reach 1.5x+. Add facilities/software for "fully burdened" (overhead-inclusive) cost used for pricing.
- Contractor (1099) vs employee: contractor hourly rate × 1.3-1.5 vs employee; compare on total cost (payroll taxes, benefits, utilization, misclassification risk—IRS common law/ABC tests; DOL FLSA economic reality test (2024 rule; status under review) [U—verify current status]).
- Cost per productive hour = loaded annual cost / (2,080 − PTO − holidays − non-productive time, ~1,700-1,850 hrs).
- Revenue per FTE, gross profit per FTE, opex per FTE; target by industry (professional services $150K-$250K revenue/FTE [U]).
- Hire decision rule: payback = loaded cost / incremental annual contribution (revenue × CM% − incremental variable cost); require payback ≤ 12 months for revenue roles after ramp; ≥ 3x capacity-return for non-revenue roles in efficiency justification; ramp months (sales 3-9 months) in model.
- Headcount plan model: roles × start dates × loaded cost × attrition backfill lag (vacancy factor 3-5% saving but also lost revenue).

**Process.** Build cost-of-employee calculator per role; monthly headcount cost roll-forward tied to payroll register; variance analysis (rate, volume, mix, overtime); sensitivity to benefit renewal (+8-10% medical trend [U]); scenario of hiring freeze.

**Deliverable.** Loaded cost table by role, hire/contract decision memo, headcount plan with cash impact.

**Red flags.** Budgeting at base salary; ignoring SS wage cap resets in January (payroll tax timing); commissions accrual mismatch; PTO liability growth; unapproved contractors with ongoing hours > 30/week (misclassification).

---

### 2.20 `sales-comp-margin-design`

**Principles.**
1. Pay on what you want: gross margin dollars (or contribution margin) rather than revenue; collected cash for payment; retention for recurring.
2. Plan design: target variable (OTE split 50/50 for AEs, 60/40 or 70/30 for lower-complexity roles [U]); commission rate = variable pay / quota; cost of sales = comp as % revenue should be ≤ 8-12% for field B2B [U]; for SaaS new ARR commission 8-12% of first-year ACV typical [U].
3. Margin-based formula options: (a) % of gross profit $ (e.g., 10-25% of GP) automatically penalizes discounting; (b) revenue-based rate with a discount multiplier (e.g., 100% at ≤10% discount, 75% at 10-20%, 50% at 20-30%, 0 beyond approved); (c) price-realization gate (no payout below floor price without approval).
4. Accelerators: 1.2-1.5x above 100% attainment; decelerators below 50% [U]; cap rarely; sales credit rules documented (splits, overlays).
5. Clawbacks and holdbacks: commission paid on cash collection (net of 60-90 days) or clawed if customer churns within 6-12 months, or invoice > 90 days unpaid.
6. SPIFF use: sparingly for strategic products; not for discounting.
7. Quota setting: top-down capacity model: quota = (target revenue / ramped reps) with 60-70% of reps at/above quota [U]; quota:OTE ratio 4-6x for AE [U].
8. Governance: written plan document signed annually; Compensation Committee/CFO approve; state wage law compliance (e.g., California Labor Code §2751 written commission agreement requirement; verify state law) [K for CA]; ASC 340-40 capitalization of incremental costs of obtaining a contract (commissions) amortized over expected benefit period—coordinate with accounting.
9. Measure: comp cost % revenue, margin per rep, discount by rep, quota attainment distribution, regretted attrition.

**Red flags.** Revenue-only commissions with discretion over price; paying on booked-not-collected; windfall deals; accelerators that reward sandbagging; plan changes mid-year; SPIFFs paying on low-margin products.

---

## 3. Existing skills and repos found

Search was limited (GitHub search via `gh` returned few relevant hits; time-boxed).
- https://github.com/alcoven/skills (0 stars): general "growth, pricing, positioning" skill pack in SKILL.md format; pricing skill is product-strategy oriented, not CFO-quantitative. Worth borrowing: packaging/pricing page prompts. Gap: no break-even math, waterfall, discount governance, working capital.
- https://github.com/sickn33/agentic-awesome-skills (skills/inventory-demand-planning/SKILL.md, data-scientist): inventory/demand planning skill exists; may be useful for EOQ/safety stock structure. Not verified in depth; gap: no ABC/XYZ finance linkage (GMROI, reserves).
- Harness-available skills in this environment (not external): `small-business:invoice-chase`, `small-business:inventory-planner`, `small-business:cash-flow-snapshot`, `small-business:ap-processor`, `private-equity:unit-economics`, `finance:variance-analysis`, `anthropic-skills:fpa-analyst`, `anthropic-skills:cfo-cash-dashboard`, `advisory:dashboard`, `advisory:benchmark`, `advisory:flux`. The new stack should reference them rather than duplicate: e.g., `ar-collections-playbook` can call `small-business:invoice-chase` for execution; `saas-unit-economics` can call `private-equity:unit-economics` for cohort mechanics.
- Gaps across everything found: no skill encodes price waterfall, break-even volume formula, deal desk matrix, whale curve/TDABC, CEI/BPDSO, early-pay annualized math, spend cube, or commission-on-margin design. These twenty skills fill that.

## 4. Open questions / unverified items

1. Marn & Rosiello exhibit values (11.1%, 7.8%, 3.3%, 2.3%; n=2,463) came from search snippets, not the HBR PDF; the later McKinsey 8%/8.7% numbers also from snippets. Verify before quoting.
2. KeyBanc/Sapphire, ICONIQ, Bessemer 2024-2025 benchmarks for CAC payback, magic number, Rule of 40, S&M % of revenue, burn multiple were NOT retrieved. Skill must fetch current-year editions at runtime and cite vintage.
3. SaaS Capital 2025 retention numbers (NRR 101%, GRR 91%) and Zylo numbers (53% 2025; 46% and $19.8M 2026) verified via snippets only, not the full PDFs.
4. Hackett 2025: US CCC 37 days (−4%) verified via snippet; US DSO/DIO/DPO components and the PwC and J.P. Morgan working capital index figures were not retrieved. A conflicting European figure set exists (barchart vs CityAM); primary Hackett report should be checked. Hackett data is large-company only; SMB benchmarks by industry should come from RMA Annual Statement Studies (paid) — not accessed.
5. Whale curve "150-300% of profit from top 20%" attribution wording (Cooper & Kaplan 1991) not re-verified against the article.
6. All price-increase %, discount matrix thresholds, utilization/realization benchmarks, CEI thresholds, carrying-cost 20-30%, SKU transfer rates, commission % norms, ZBB savings range: [U] practitioner heuristics; label as heuristics in skills and let the user calibrate to client history.
7. 2026 Social Security wage base ($184,500) and BLS ECEC benefit share need confirmation; FLSA/DOL independent contractor rule status needs checking (2024 rule under reconsideration).
8. CECL private-company effective date (FY beginning after Dec 15, 2022) and ASU 2022-04 SCF disclosure dates stated from memory [K]; confirm in FASB codification.
9. OBBBA (July 2025) items touching this domain: 100% bonus depreciation restored and §174A domestic R&E expensing affect capex/inventory-equipment financing decisions and cash tax (working capital), but belong to the tax domain file; no OBBBA claims made here, none verified.
10. Not covered: tariff-driven pricing/landed-cost pass-through (2025-2026 tariff changes materially affect distribution clients' pricing and inventory strategy); recommended as a follow-up module with current HTS/tariff verification.
