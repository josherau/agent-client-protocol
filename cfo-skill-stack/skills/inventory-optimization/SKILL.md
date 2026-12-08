---
name: inventory-optimization
description: >-
  Sets inventory policy and sizes the cash release: turns and DIO, GMROI, ABC/XYZ classification, EOQ, safety stock
  and reorder points (fixed and variable lead time), excess and obsolete aging, the ASC 330 lower-of-cost-or-NRV [unverified at primary source: ASC codification login-only; fasb.org unreachable]
  reserve test, and a purge plan. Use when a user says "too much inventory", "inventory turns", "DIO", "safety stock",
  "reorder point", "EOQ", "dead stock", "obsolete inventory reserve", "excess and obsolete", or "cut inventory without stockouts".
  Not for the day-to-day reorder list (route to small-business:inventory-planner and small-business:restock),
  the whole cash cycle (working-capital-diagnostic), or inventory costing and tax capitalization (technical-accounting-memo, year-end-tax-close).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, working-capital-diagnostic, small-business:inventory-planner, small-business:restock]
  feeds: [working-capital-diagnostic, abl-borrowing-base, quality-of-earnings, customer-product-profitability, board-pack-builder]
---

# Inventory Optimization

Produces the inventory policy (classes, service levels, order quantities, safety stock, reorder points), the excess-and-obsolete schedule with a reserve proposal, and a purge plan with cash recovery. Audience: CFO, ops head, lender (inventory is a borrowing-base asset with 50-65% typical advance rates, `[Est]`), auditor (ASC 330 valuation), and a buyer who will test inventory quality in the NWC peg. [unverified at primary source: fasb.org not reachable from this environment]

The governing principle: **service level is chosen by SKU class, then inventory is the output.** Cutting inventory by a blanket percentage drives stockouts on A items while excess on C/Z items stays. Cash comes from removing excess and resetting policy on the right SKUs, not from lowering everything.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to inventory policy. Lenses firing by default: cash and capital, value (service level and price), risk, people. No tax bullet: the purge-plan tax treatment is set out in the procedure.

- **Inventory is the cash lever; the policy is a trade-off against service.** Release cash by SKU class, tied to the customer cost of a stockout, not by a blanket cut; show marginal inventory per USD 1 of sales to expose how much growth the stock will consume. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#marginal-working-capital-per-1-of-sales); [FW](../../resources/secret-cfo/FRAMEWORKS.md#inventory-release-vs-reserves-check))
- **Release cash does not mean profit: check the reserve.** Selling excess below cost converts cash into an immediate P&L hit through the reserve and NRV test; show the cash gain beside the write-down so the owner and lender see both. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#inventory-release-vs-reserves-check))
- **A supplier rebate or MOQ is a financing term.** A rebate that forces larger buys is paid for in carrying cost and cash; compare against the carrying rate and the cash floor before accepting, and use the supplier relationship to negotiate MOQ or consignment first. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#five-working-capital-shapes))
- **Margin that rises with DIO is a warning.** Overhead capitalized in a build-up or a pre-buy ahead of a price increase lifts reported margin and absorbs cash; separate the policy and timing effect from the operating margin. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check))
- **Who is paid on inventory behaves accordingly.** Purchasing paid on unit cost buys in bulk, sales paid on revenue pushes slow items, operations paid on service level overstocks A items; set a shared DIO and service-level target with named owners per class. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Borrowing-base eligibility is a second-order effect.** Aged or obsolete stock drops out of the base, cutting availability just when cash is needed; track aged share against the lender definition and reserve ahead of the test. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing); [FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))

## When to use / when not

| Use | Route instead |
|---|---|
| Turns falling, DIO rising, cash trapped in stock | Weekly reorder list, PO drafts, restock quantities → `small-business:inventory-planner`, `small-business:restock` |
| Setting safety stock, reorder points, EOQ | Whole-cycle sizing → `working-capital-diagnostic` |
| Excess and obsolete (E&O) review and reserve | Memo on costing method change, LIFO, capitalization → `technical-accounting-memo`, `accounting-method-changes` |
| Purge plan for aged stock | UNICAP / §263A, §471 tax methods → `year-end-tax-close` |
| Lender wants an inventory eligibility view | Eligible inventory and advance rates → `abl-borrowing-base` |
| SKU rationalization by margin | `customer-product-profitability` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Inventory master: SKU, on-hand units, unit cost, location, last-sale date, last-receipt date | ERP / WMS / Shopify / Cin7 | Yes | STOP. |
| Demand history: units sold by SKU by week or month, 24 months | ERP sales ledger | Yes | STOP. 12 months is a minimum for non-seasonal items, flagged. |
| Lead time by supplier: average and standard deviation (order date to received date) | PO history | Yes for safety stock | STOP for SKUs without receipts. Do not assume. |
| Ordering cost per order (staff time, freight minimum, receiving) | Ops | Yes for EOQ | Derive from AP/receiving cost; label `[Est]`. |
| Carrying rate (capital + storage + insurance + shrink + obsolescence) | Finance, ops | Yes for EOQ | Default 20-30% of unit cost per year `[Est]`; show the sensitivity. |
| Service-level targets by class | Sales/ops | Preferred | Propose A 98%, B 95%, C 90% (`[Est]`) and get approval. |
| Inventory on the balance sheet, reserve account, valuation method (FIFO, average, LIFO, retail) | GL, accounting policy | Yes | STOP the reserve test. |
| Open POs, supplier MOQs, return/restocking terms, rebate programs | Purchasing, contracts | Yes for the purge plan | Flag unknown return rights. |

## Procedure

**Model routing:** Steps 1-4 (cleaning, ABC/XYZ, EOQ, safety stock, aging) are mechanical, SKU-level math: script or Haiku subagent writing to a workbook. Steps 5-9 (policy judgment, reserve, purge decisions, supplier negotiation) need the top model.

1. **Reconcile.** Σ(on-hand × unit cost) = GL inventory within USD 1 (or the tolerance stated). Negative on-hand, zero-cost items and items with no master record are listed, not zeroed. *Check:* tie-out schedule attached.
2. **Classify.**
   - ABC by trailing-12-month USD usage (units × cost): A ≈ top 70-80% of USD (typically 10-20% of SKUs), B next 15-20%, C remaining ~5% `[Est]`.
   - XYZ by demand variability: coefficient of variation CV = σ ÷ mean of monthly demand: X < 0.5, Y 0.5-1.0, Z > 1.0 `[Est]`.
   - Policy matrix: AX tight control, frequent small orders; AZ safety stock plus close monitoring; CX periodic bulk orders; CZ consider drop, make-to-order, or supplier consignment.
   *Check:* every SKU has a class; classes sum to total USD.
3. **Compute EOQ** per A and B SKU (Formulas). Respect supplier MOQ, price breaks and truck/container constraints: where MOQ > EOQ, the MOQ governs and the excess cost is carried into the reserve test. *Check:* orders per year = D ÷ EOQ; ordering cost equals holding cost at EOQ (verifies the arithmetic).
4. **Set safety stock and reorder points** per SKU: fixed lead time = z × σ_d × √L; variable lead time = z × √(L × σ_d² + d̄² × σ_L²). Choose z from the service-level table. σ_d must be in the same unit as L (daily σ with lead time in days). *Check:* reorder point = d̄ × L + safety stock; spot-check 5 SKUs by hand.
5. **Age the stock.** Buckets by last-receipt date (FIFO) or last-sale date: 0-90, 91-180, 181-365, >365 days. Excess = on-hand − forecast demand over the policy horizon (default 12 months for A/B, 6 months for C `[Est]`). *Check:* buckets sum to the GL; excess list ranked by USD.
6. **Value test (ASC 330-10-35).** Inventory at the lower of cost and net realizable value (NRV = estimated selling price − reasonably predictable costs of completion, disposal and transportation) for FIFO and average cost; lower of cost or market for LIFO and retail method (ASU 2015-11). Proposed reserve schedule is a proxy until the NRV test is run on named SKUs. Illustrative reserve ladder `[Est]`: 0% to 180 days, 25% at 181-365 days, 50% at 12-18 months, 100% beyond 18 months, or the NRV shortfall if larger. Document selling-price evidence (recent sales, price lists, offers). *Check:* reserve = Σ max(proxy %, NRV shortfall); roll-forward reconciles opening, provision, write-offs, closing. Route journal entries to `close:je`; never post. [unverified at primary source: fasb.org not reachable from this environment]
7. **Purge plan** for the excess and dead list: discount/bundle, return to vendor (net of restocking fee), liquidator, scrap, donate. Tax: enhanced deduction for inventory donations under IRC §170(e)(3) is available to corporations other than S corporations for non-food property, and only for property used solely for the care of the ill, the needy or infants (food inventory is available to any taxpayer under §170(e)(3)(C)); verify current rules and eligibility with the tax advisor. Subnormal-goods write-downs for tax require compliance with Treas. Reg. §1.471-2(c) (a bona fide selling price means an actual offering of the goods within 30 days after the inventory date): verify with the tax advisor. *Check:* each line has expected recovery %, channel, date, and owner; recovery USD is `[Est]` until sold.
8. **Operating controls.** Cycle counts: A monthly, B quarterly, C annually; target inventory-record accuracy ≥ 95-98% `[Est]`. Monthly S&OP: demand and supply review. Avoid buying to hit vendor volume rebates when it creates excess (net the rebate against carrying cost and obsolescence risk). Consider vendor-managed inventory or consignment for A items with reliable suppliers.
9. **Quantify the release and the risk.** Cash = excess at cost × expected recovery % + ΔDIO × COGS ÷ 365 (do not double-count the excess). Risk: stockout cost on A items = lost margin × expected stockout days; show it beside the cash. Route the weekly execution to `small-business:inventory-planner` and `small-business:restock`.
10. **Stage, never post.** Reserve entries, price changes and PO changes are `proposed`. `deliverable-tieout-review` before it goes to a lender or auditor.

## Decision rules & thresholds

| Condition | Reading | Action |
|---|---|---|
| Inventory growth > sales growth for 2 quarters | Build-up | Run aging and excess test |
| Aged >12 months > 10% of inventory `[Est]` | Quality red flag | Reserve and purge plan; lender disclosure if borrowing-base eligibility |
| Reserve flat while aged stock rises | Under-reserved | Re-run NRV test before the audit |
| Service level A < 98% and stockouts > 2 per quarter | Under-stocked A | Raise safety stock on AX/AY before cutting anywhere |
| CZ items with > 12 months cover | Dead stock candidate | Liquidate, return, or drop |
| MOQ ≫ EOQ | Supplier policy forces excess | Negotiate MOQ or use consignment |
| Vendor rebate forcing buys | Rebate vs carrying cost | Buy only if rebate % > carrying rate × months held ÷ 12 |
| GMROI < 2 for retail/distribution `[Est]` | Weak return on stock | SKU rationalization via `customer-product-profitability` |
| Record accuracy < 95% | Unreliable counts | Cycle count first; fix before policy |
| Margin rises while DIO rises | Overhead capitalized or pre-buy | Cost roll-forward review |

## Formulas

- **Turns** = COGS ÷ average inventory (at cost). **DIO** = 365 ÷ turns = ending or average inventory ÷ COGS × 365 (state which).
- **GMROI** = Gross margin USD ÷ average inventory at cost.
- **EOQ** = √(2 × D × S ÷ H); D = annual demand units, S = cost per order, H = annual holding cost per unit = carrying rate × unit cost.
- **Safety stock (fixed lead time)** = z × σ_d × √L.
- **Safety stock (variable lead time)** = z × √(L × σ_d² + d̄² × σ_L²).
- **Reorder point** = d̄ × L + safety stock.
- **Service-level z:** 90% = 1.28; 95% = 1.645 (1.65 rounded); 98% = 2.05; 99% = 2.33.
- **Excess** = on-hand − forecast demand over horizon. **Cash unlock** = excess at cost × recovery % + ΔDIO × COGS ÷ 365.

**Worked example** (USD / units, FY26) [Calc]:

| Item | Value |
|---|---|
| EOQ: D = 12,000 units; S = USD 50; unit cost USD 20; carrying rate 25% → H = USD 5 | √(2 × 12,000 × 50 ÷ 5) = **490 units**; 24.5 orders/yr; ordering cost 24.5 × 50 = 1,225; holding (490 ÷ 2) × 5 = 1,225; total **USD 2,449** |
| Safety stock: d̄ = 100 units/day, σ_d = 20/day, L = 9 days, 95% (z = 1.645) | 1.645 × 20 × √9 = **98.7 ≈ 99 units** |
| Reorder point | 100 × 9 + 99 = **999 units** |
| Variable lead time: σ_L = 2 days, z = 1.65 | 1.65 × √(9 × 400 + 100² × 4) = 1.65 × √43,600 = **344.5 units** (variable lead time more than triples the buffer: supplier reliability is worth negotiating) |
| Company: COGS 20,000,000; avg inventory (3.4M + 3.0M) ÷ 2 = 3,200,000 | Turns **6.25**; DIO **58.4 days**; GMROI = (30,000,000 − 20,000,000) ÷ 3,200,000 = **3.1** |
| Aging of USD 3,000,000: 0-90 d 1,800,000; 91-180 d 600,000; 181-365 d 400,000; >365 d 200,000 | Aged >12 months = 6.7% (below 10% flag); >180 days = 20.0% |
| Proxy reserve (25% on 181-365 d; 50% on >365 d [Est]) | 100,000 + 100,000 = **USD 200,000** proposed, subject to NRV evidence |
| Release: cut DIO by 5 days | 5 × 20,000,000 ÷ 365 = **USD 273,973** (includes any purged excess; do not add the purge recovery on top) |

## Deliverable

1. **Verdict line first:**
   > `DIO 58.4 days (average balances, TTM FY26, 365-day), turns 6.25, GMROI 3.1. USD 600K (20.0%) is older than 180 days; proposed reserve USD 200K [Est ladder, NRV evidence pending]. A 5-day DIO cut releases USD 273,973 one-time.`
2. **Policy table by class:** class, SKU count, USD, service level, review cycle, count frequency, order rule.
3. **Reorder sheet:** SKU, d̄, σ_d, L, σ_L, z, safety stock, ROP, EOQ, MOQ-adjusted order quantity.
4. **E&O schedule:** bucket, USD, % of total, proxy reserve, NRV evidence, proposed reserve; reserve roll-forward.
5. **Purge plan:** SKU, USD at cost, channel, recovery %, expected cash, owner, date.
6. **Cash and risk bridge:** release USD vs stockout exposure.
7. **Not checked:** e.g., "Supplier return rights not read", "σ_L from 6 receipts only", "No NRV selling-price evidence for >365-day SKUs".
Files: `Inventory-Policy.xlsx` (formulas live), `EO-Reserve-DRAFT.xlsx`. Labeled `proposed`. House style applies.

## Red flags

- Inventory growing faster than sales; aged >12 months over 10%; reserves unchanged while aged stock rises.
- Negative on-hand or zero-cost items; counts not reconciled to the GL.
- Vendor rebates driving purchases; MOQ-driven buys on C/Z items.
- Gross margin up with DIO up: overhead capitalized, or a pre-buy ahead of price changes.
- Consigned or customer-owned goods in the count; goods in transit without title review.
- Safety stock set with σ in weeks and lead time in days.
- Lender borrowing-base inventory includes aged or slow SKUs that the reserve schedule excludes.

## Common mistakes

- Cutting inventory uniformly instead of by ABC/XYZ class.
- Using EOQ on volatile Z items; EOQ assumes stable demand.
- Treating the reserve ladder as the ASC 330 test. The ladder is a proxy; the test is NRV on named SKUs. [unverified at primary source: fasb.org not reachable from this environment]
- Ignoring lead-time variability: supplier unreliability is often the largest driver of safety stock.
- Setting the carrying rate at cost of debt only; storage, insurance, shrink and obsolescence usually double it (20-30% `[Est]`).
- Counting the purge recovery and the DIO release as two separate cash items.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Weekly | Reorder list and stockout log | Ops/purchasing; execution via `small-business:inventory-planner` and `small-business:restock` |
| Monthly | Turns, DIO, aging, S&OP review, cycle-count variances | Controller + ops head |
| Quarterly | E&O reserve and NRV test; policy parameter refresh (σ, L, z) | CFO signs reserve proposal; auditor reviews annually |
| Annual | Full physical or cycle-count reconciliation; ABC/XYZ reclass; carrying-rate reset | CFO and ops head |

## Sources

- FASB ASC 330-10-35 (subsequent measurement; lower of cost and NRV), ASU 2015-11: https://www.fasb.org — verify current codification. [unverified at primary source: fasb.org not reachable from this environment]
- IRC §170(e)(3) (inventory donations), §471 and Treas. Reg. §1.471-2(c) (subnormal goods), §263A (UNICAP): https://www.irs.gov — verify current.
- z-values: standard normal quantiles (95% one-sided = 1.645).
- Research corpus: `research/05-pricing-profit-wc.md` §2.14. Ranges tagged `[Est]` are practitioner conventions in that research and were not independently verified. EOQ, safety-stock and ROP arithmetic recomputed 2026-12-07.
