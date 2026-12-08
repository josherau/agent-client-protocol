---
name: gross-margin-bridge
description: >-
  Builds the gross-margin (and EBITDA) bridge that separates price, volume, mix, cost and FX with exact formulas, a
  fixed order of operations and a tie-to-the-dollar check, plus a percentage-point GM% bridge and a convention
  sensitivity because the mix effect depends on the convention chosen. Use when a user says "why did gross margin
  move", "price volume mix", "PVM", "margin bridge", "mix effect", "constant currency margin", "price vs cost
  squeeze", or "gross margin walk". Not for general variance commentary across all P&L lines (use advisory:flux or
  finance:variance-analysis), pricing decisions (pricing-economics), or FX policy (fx-risk-policy).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, close:close, pocket-price-waterfall, fx-risk-policy]
  feeds: [board-pack-builder, investor-update-writer, price-increase-playbook, customer-product-profitability, kpi-architecture, deliverable-tieout-review]
---

# Gross Margin Bridge (Price, Volume, Mix, Cost, FX)

Produces the walk from last period's gross margin to this period's, in dollars and in percentage points, with five named drivers that sum exactly to the change, and a disclosure of the convention used. Audience: CFO, board, lender and investor update; also a buyer's QoE team testing whether margin expansion is price, cost, or mix.

The governing principle: **a bridge that does not tie to the dollar is a story, not an analysis; a mix number without its convention is not comparable.** The price, volume and cost effects are close to convention-invariant; mix is not.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to gross margin analysis. Lenses firing by default: value (price, cost and mix), people (who owns each bar). No tax bullet: this skill explains margin, it sets no tax position.

- **Name the decision each bar feeds.** A price bar feeds the repricing or discount decision, a cost bar a sourcing or pass-through decision, a mix bar a sales-focus decision; a bar that feeds no decision gets one line, not a page. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#drill-for-the-oil-rule-of-three-and-variance-classification))
- **Price, cost and volume are facts; mix is a convention.** Lead the story with the bars that survive the convention test, and say which conclusion changes if the mix bar flips sign. Protect gross profit dollars per unit, not the margin percent a mix shift can fake. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#report-at-the-margins-and-carve-up-variances); [FW](../../resources/secret-cfo/FRAMEWORKS.md#commodity-surcharge-pass-through-governance))
- **A price bar without a realized-price check is a hypothesis.** A positive price bar that the pocket-price waterfall cannot find (discounts, rebates, freight terms) means the gain sits in mix or in a list change that did not reach customers. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium))
- **Timing and policy bars are labelled, not blended.** An inventory cost-roll, a capitalization change or an absorption swing from a volume dip is timing or policy; label it so the repeatable margin is visible, and treat a "one-off" cost bar that recurs three periods running as run-rate. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check))
- **Second-order: margin gains from price can be volume losses next period.** Pair the bridge with a customer-loss and volume-elasticity check before a buyer or lender reads the expansion as permanent. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#revenue-mix-and-lagging-monetisation-bridge))
- **Each large bar has one named owner and an action.** Price to the commercial lead, input cost to procurement, absorption to operations; the "so what" sentence names that person and the date the bar is re-tested. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid))

## When to use / when not

| Use | Route instead |
|---|---|
| Margin moved and the question is price vs mix vs cost vs FX | All-line P&L variance with materiality flags and drill-down → `advisory:flux`, `finance:variance-analysis` |
| Quarterly board or investor margin commentary | Board package assembly → `board-pack-builder`, `investor-update-writer` |
| Testing whether a price increase flowed through | Increase execution and tracking → `price-increase-playbook` |
| Foreign-currency exposure and hedge policy | `fx-risk-policy` |
| Customer or SKU profit after cost-to-serve | `customer-product-profitability` |
| SaaS gross margin by revenue stream | `private-equity:unit-economics` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Revenue, units and COGS by SKU (or product line) and period, both periods, reconciled to GL | ERP, QBO sales by product, `close:*` TB | Yes | STOP. List missing fields. Do not bridge from total revenue and total COGS alone. |
| COGS decomposed: material, labor, freight, overhead absorption, variances (PPV, labor efficiency, volume) | Cost accounting, ERP | Yes for the cost bar split | Report cost as one bar and mark the split "Not produced". |
| Currency of each revenue and cost line, and average rates by period | Billing, treasury | Yes if any non-USD flows | STOP for the FX bar. State the functional currency. |
| New and discontinued products list | Product master | Yes | Identify by Q0 = 0 or Q1 = 0 and flag. |
| Fixed overhead capitalized in inventory and the capitalization policy change log | Cost accounting | Yes for absorption | Flag; absorption cannot be separated. |
| Non-product revenue/cost lines (freight billed, rebates, royalties) | GL | Yes | Show as "Other" bar; never plug. |

## Procedure

**Model routing:** Steps 1-3, 5 (joins, reconciliation, formula computation, tie-out) are mechanical: script or Haiku subagent writing to disk. Steps 4, 6, 7 (convention choice and disclosure, driver commentary, so-what) need the top model.

1. **Choose the grain.** SKU-month where units are stable; otherwise product line. Use the finest grain with stable units and a unique price: coarser grain moves mix into price (see the aggregation test below). *Check:* grain stated; units comparable across periods.
2. **Reconcile.** Σ revenue and Σ COGS by SKU = GL for both periods within 0.5% [H]; non-product items isolated. *Check:* reconciliation table; any difference shown with amount and next step, never forced.
3. **Classify products:** continuing (Q0 > 0 and Q1 > 0), new (Q0 = 0), discontinued (Q1 = 0). New and lost products are separate bars; they are excluded from the volume, mix and share calculations. *Check:* continuing + new + lost units = total units.
4. **Fix the convention and disclose it.** Default **Convention A** (the house convention):
   - restate period 1 to constant currency (period-0 rates) first;
   - price and cost effects at **current** volume (Q1);
   - volume and mix effects at **base** (period-0) unit margins;
   - mix measured against the base average margin over continuing products.
   Print the convention on the page. *Check:* the convention note names all four choices.
5. **Compute the bars** with the formulas below, in this order: constant-currency restatement → new/lost → price → cost → volume → mix → FX. *Check:* Price + Cost + Volume + Mix + New + Lost (negative by definition) + FX + Other = ΔGM$ to the dollar. If it does not tie, find the data error; do not add a plug.
6. **Run the convention sensitivity.** Recompute mix under Convention B (current margins, price/cost at base volume) and at one level of aggregation up. Report the range. Flag if the mix bar changes by more than 10% or flips sign. *Check:* both conventions tie to the same ΔGM$; only the split between bars differs.
7. **Split the cost bar** into material, labor, freight, overhead spending, and absorption (below). Distinguish a true cost change from an absorption change when volume swings. *Check:* split sums to the cost bar.
8. **GM% bridge in percentage points** (below) alongside the dollar bridge. *Check:* the pp bars sum to GM%₁ − GM%₀.
9. **So-what and owners.** One sentence per large bar: cause, whether it is repeatable, owner, action. Example: price +1.5 pts offset by freight and input cost −3.9 pts; mix drag −1.5 pts from growth in the low-margin line.
10. **Tie-out** with `deliverable-tieout-review`; list "Not checked". Extend to an EBITDA bridge by adding opex lines after the gross-margin bars.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Bridge does not tie to ΔGM$ | Stop. Resolve data issue; never plug |
| "Other / unallocated" bar > 5% of |ΔGM$| | Data definition problem (non-product items, returns, rebates); fix before presenting |
| Mix bar changes > 10% or flips sign between conventions A and B | Present both and state which governs the narrative; the mix conclusion is convention-dependent |
| Mix bar shrinks by > 30% when the grain is coarsened one level | Grain too coarse; mix is leaking into price |
| Price bar positive but realized price per unit flat | Check mix and discount leakage (`pocket-price-waterfall`) |
| Inventory capitalization or cost-roll change in the period | Show as a separate "policy/timing" bar; do not label as operating cost |
| FX bar > 25% of |ΔGM$| | Offer constant-currency margin as the headline and the reported figure second |

## Formulas

Notation per continuing product i, periods 0 (base) and 1 (current): P price, Q units, C unit cost, M = P − C. QT = ΣQ. GM = ΣM·Q. s0ᵢ = Q0ᵢ ÷ QT0. M̄0 = GM0 ÷ QT0. All P and C in functional currency at period-0 rates (constant currency).

**Convention A (house):**
- Price = Σ (P1ᵢ − P0ᵢ) × Q1ᵢ
- Cost = −Σ (C1ᵢ − C0ᵢ) × Q1ᵢ
- Volume = (QT1 − QT0) × M̄0
- Mix = Σ (Q1ᵢ − QT1 × s0ᵢ) × M0ᵢ  (equivalently Σ (Q1ᵢ − QT1 s0ᵢ)(M0ᵢ − M̄0), since Σ(Q1ᵢ − QT1 s0ᵢ) = 0)
- New = Σ Q1ⱼ × M1ⱼ (j new); Lost = −Σ Q0ₖ × M0ₖ (k discontinued)
- **Identity:** Price + Cost + Volume + Mix + New + Lost = ΔGM$ (exact).

Proof sketch: M1 = M0 + ΔP − ΔC, so ΣM1Q1 = ΣM0Q1 + Price + Cost; and ΣM0Q1 − ΣM0Q0 = Volume + Mix.

**Convention B (alternative):** Price = Σ ΔP × Q0; Cost = −Σ ΔC × Q0; Volume = (QT1 − QT0) × Σ M1ᵢ s0ᵢ; Mix = Σ (Q1ᵢ − QT1 s0ᵢ) × M1ᵢ. The cross term ΔM × ΔQ moves from price and cost into volume and mix. Also exact.

**FX (revenue in local currency PLᵢ at rate r, USD per local; costs may differ):** with period-1 local figures restated at r0 for all bars above,
FX = Σ Q1ᵢ × [PL1ᵢ × (r1^rev − r0^rev) − CL1ᵢ × (r1^cost − r0^cost)].
Transaction FX (remeasurement of monetary items) and hedge gains or losses recorded in revenue or COGS are separate lines; do not net them into the translation bar without labeling.

**Cost bar split** for product i with variable unit cost v and fixed overhead F absorbed over production Q (f = F ÷ Q): −(C1 − C0) Q1 = −(v1 − v0) Q1 [rate] − (F1 − F0) [overhead spending] − f0 (Q0 − Q1) [absorption]. Absorption is favorable when volume rises. Because M0 at full absorption includes f0, the volume bar is overstated when volume grows and the absorption bar offsets it; present them adjacent.

**GM% bridge (pp):** with revenue weights wᵢ = Rᵢ ÷ R and gᵢ = 1 − Cᵢ ÷ Pᵢ:
- Mix = Σ (w1ᵢ − w0ᵢ) × g0ᵢ
- Price = Σ w1ᵢ × (C0ᵢ ÷ P0ᵢ − C0ᵢ ÷ P1ᵢ)
- Cost = −Σ w1ᵢ × (C1ᵢ − C0ᵢ) ÷ P1ᵢ
- Sum = GM%1 − GM%0. Volume has no direct effect on GM% except through absorption.

**Worked example** (USD, Q3 FY26 vs Q3 FY25, three continuing products, no FX) [Calc], verified in Python:

| Product | P0 | C0 | Q0 | P1 | C1 | Q1 |
|---|---|---|---|---|---|---|
| A | 100 | 60 | 1,000 | 104 | 65 | 900 |
| B | 50 | 40 | 2,000 | 50 | 42 | 2,600 |
| C | 200 | 120 | 500 | 210 | 126 | 450 |

GM0 = USD 100,000 (33.3% of 300,000 revenue); GM1 = USD 93,700 (29.5% of 318,100); ΔGM = **−USD 6,300**. QT0 = 3,500, QT1 = 3,950, M̄0 = USD 28.57.

| Bar | Convention A | Convention B |
|---|---|---|
| Price | +8,100 | +9,000 |
| Cost | −12,400 | −12,000 |
| Volume | +12,857 | +12,471 |
| Mix | **−14,857** | **−15,771** |
| Total | −6,300 | −6,300 |

Both tie exactly; mix differs by USD 914 (6.2%): that difference is the convention, not an error. Aggregation test: bridging at two groups (A+B combined, C) under Convention A gives price **−5,233**, cost −7,067, volume +12,857, mix **−6,857**: the mix inside the A+B group is reclassified into price and cost, and a reader would wrongly conclude price fell. Always bridge at SKU level.

GM% bridge: **−3.88 pp** = mix −1.51 + price +1.53 + cost −3.90.

FX example: product A sold in EUR (PL 90 → 92; rate 1.10 → 1.05 USD per EUR; USD cost 60 → 62; Q 1,000 → 1,100), product B in USD (50 → 51; cost 40 → 41; Q 2,000 → 1,900). Constant-currency bars: price +4,320, cost −4,100, mix +2,900 (volume 0 because total units are unchanged); FX = 92 × 1,100 × (1.05 − 1.10) = **−5,060**; sum **−1,940** = actual ΔGM. New product example: 100 units at M1 = USD 30 is a separate +3,000 bar.

## Deliverable

1. **Verdict first:** `Gross margin fell USD 6.3K (33.3% to 29.5%, -3.9 pp), Q3 FY26 vs Q3 FY25: cost -12.4K and mix -14.9K outweighed price +8.1K and volume +12.9K [Calc]. Mix is -14.9K under the house convention and -15.8K under the alternative.`
2. **Waterfall chart** (`advisory:dashboard` renders it) and table: bar | USD | pp | driver | repeatable? | owner.
3. **Convention box:** the four choices, and the A-vs-B-vs-aggregated sensitivity table.
4. **Cost bar split** and the absorption note.
5. **Reconciliation page:** bridge total vs GL.
6. **Files:** `Gross-Margin-Bridge.xlsx` (live formulas; no hardcoded totals) and 1-page narrative with three bullets; `proposed`.
7. **Not checked:** list (for example, "Rebates not allocated to SKU", "LIFO reserve change not isolated").

House style: currency, units, period on every figure; `[Data]/[Calc]/[Est]`.

## Red flags

- Residual or "other" above 5% of the total change.
- Mix computed at aggregate level, which hides real mix and relabels it as price.
- A mix figure quoted with no convention.
- Cost bar contains inventory capitalization or cost-roll changes labeled as operating inflation.
- Volume bar reported without the absorption effect when overhead is capitalized.
- FX shown inside price for a business that sells in foreign currency.
- The bridge is built from standard cost while actuals are on a different cost basis.
- Prices that include freight or rebates in one period and exclude them in the other.

## Common mistakes

- Calling the cross term "volume" in one period and "price" in the next; the convention must be constant across periods.
- Computing mix against revenue shares instead of unit shares (unit-share mix is for the dollar bridge; revenue-share mix is for the pp bridge: use each in its place).
- Presenting a mix of new products as "mix"; new and lost are their own bars.
- Ignoring the GM% effect of discontinuing a low-margin line (rate improves while dollars fall).
- Using average company-wide margin for volume when products differ widely (uses M̄0 over continuing products only).
- Leaving FX in "price" because it is small this period.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Monthly, BD10-12 (after close) | Bridge to prior month and prior year | FP&A prepares; controller ties out |
| Quarterly | Board and investor version with convention box | CFO reviews |
| On any pricing, mix or sourcing change | Ad hoc bridge for the affected lines | FP&A; CFO |

## Sources

- Standard price-volume-mix decomposition; convention dependence of mix is a known property (the cross term ΔP × ΔQ must be allocated by choice). Formulas derived from first principles and verified in Python 2026-12-07, including the exact-tie identity and the aggregation test.
- FASB ASC 330-10-30 (inventory cost, overhead absorption); ASC 830 (foreign currency); ASC 815 (hedge gains and losses in the line item affected); verify current codification. [unverified at primary source: fasb.org not reachable from this environment]
- Research corpus: `research/05-pricing-profit-wc.md` §2.8; the research listed an unexplained-residual threshold of 5%, retained here as an `[Est]` data-quality gate.
