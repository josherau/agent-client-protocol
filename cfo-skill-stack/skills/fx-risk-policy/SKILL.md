---
name: fx-risk-policy
description: >-
  Builds the foreign-exchange exposure map (transaction, translation, economic), runs the +/-10% EBITDA and covenant
  sensitivity, applies natural-hedge-first rules, designs a layered forward program with hedge ratios by tenor, and
  writes the FX policy (instruments, counterparties, limits, authority, ASC 830 and ASC 815 treatment). Use for "FX
  exposure", "currency risk", "should we hedge", "forward contract", "EUR receivables", "foreign subsidiary",
  "functional currency", "hedge accounting", "cumulative translation adjustment". Not for interest-rate swaps
  (interest-rate-hedging), cash investment tiers (treasury-investment-policy), or transfer pricing (intercompany-transfer-pricing).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, fpa-analyst, covenant-compliance-tracker, technical-accounting-memo]
  feeds: [scenario-stress-test, erm-risk-register, board-pack-builder, pricing-economics, holdco-consolidation-pack]
---

# FX Risk Policy

Produces an FX exposure map by currency and month, a sensitivity of EBITDA and covenant cushion to a 10% currency move, a decision on whether to hedge, a layered hedge program, and a board-approvable policy. Audience: CFO, board, lender (swap and ISDA permissions), auditor (ASC 830 remeasurement, ASC 815 hedge documentation).

Governing principle: **reduce volatility of cash flows and covenant metrics; never speculate.** Natural hedges first, forwards for the residual, options only for uncertain exposures, nothing beyond 12–18 months for a small or mid-size company.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to FX policy. Lenses firing by default: cash and capital, risk, value (contract currency and pass-through). No tax bullet: hedge accounting is handled in the procedure.

- **FX is a business-model question before it is a hedging question.** Ask which currency the customer pays in, the supplier invoices in and the price list is set in; re-denominating a price list or adding an FX clause often removes more exposure than a forward book, at no premium. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#fx-as-a-business-model-issue); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hedging-method-exposure-first-instrument-second))
- **Size the exposure against the covenant, not against EBITDA alone.** The decision is whether a move can breach a covenant or the cash floor in a month the cushion is thinnest; map the monthly net exposure against the covenant test dates and hedge the months that matter. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))
- **A forward settles in cash even when the exposure moves.** If a supplier switch or cancelled order shrinks the hedged flow, the forward still settles and the mismatch becomes a liquidity call; the bank's settlement line and pre-settlement limit are part of usable cash. Treasury needs the operating team's changes before each settlement date. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#treasury-forecast-regimen-insured-cash-and-reasonable-worst-case))
- **Separate translation noise from transaction cash.** Remeasurement gains and losses on intercompany balances are non-cash P&L moves; report them apart from operating performance so a bad quarter is not blamed on, or excused by, currency. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check))
- **Pass-through terms shift the risk to the customer.** Where a contract can carry an index or a repricing trigger, use it before buying cover, and note the second-order effect: the customer may ask for the same clause in the other direction. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#inflation-pass-through-mechanisms))
- **One named owner for the hedge ratio and the pre-trade check.** The person who forecasts the exposure should not be the only one who sizes the hedge; a second signer tests for over-hedge, which is speculation. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#treasury-policy-buried-risk-and-the-flip-chart-test))

## When to use / when not

| Use | Route instead |
|---|---|
| Sales or purchases in non-USD currency; foreign subsidiary | Interest-rate swaps, caps → `interest-rate-hedging` |
| "Should we hedge this EUR/MXN/CAD exposure?" | Memo-level ASC 830/815 positions → `technical-accounting-memo` |
| Covenant exposed to currency moves | Covenant mechanics → `covenant-compliance-tracker` |
| Pricing or contract clauses to shift FX to customers | `pricing-economics` |
| Intercompany loan and pricing structure | `intercompany-transfer-pricing` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| AR, AP, intercompany balances by currency and due date | ERP aging, `close:*` output | Yes | STOP and list. |
| 12-month forecast of foreign-currency inflows and outflows, by month, with confidence | `fpa-analyst` | Yes | STOP; or deliver balance-sheet exposure only, labeled "forecast exposure not assessed". |
| Functional currency of each entity (and the ASC 830-10-55 indicator analysis [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]) | Prior memo, CPA | Yes | STOP for translation vs remeasurement treatment. |
| Contracts: invoicing currency, FX clauses, supplier pricing currency | Contracts | Yes for economic exposure | Mark "contract currency not verified". |
| Credit agreement: permitted hedging, swap cross-default, lender hedging requirements | Data room | If debt | Note not checked. |
| Bank FX line, ISDA/CSA, quote history | Banks | If hedging | Plan to open; no trade without. |
| EBITDA, covenant cushions | `covenant-compliance-tracker` | Yes | STOP for the covenant overlay. |

Intake if no CLIENT.md (≤5 questions): which currencies and roughly how much per year; invoice currency; any foreign entity and its functional currency; debt/covenants; who can execute a trade today.

## Procedure

**Model routing:** Steps 1, 2 and 6 (balance pulls, sensitivity arithmetic, MTM schedules) are mechanical: Haiku or a script. Steps 3, 4, 5, 7 and 8 need judgment: top model.

1. **Classify each exposure** and determine functional currency using ASC 830-10-55-5 to 55-7 indicators (cash flows, sales prices and markets, expenses, financing, intercompany): [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   - **Transaction exposure:** foreign-currency receivables, payables, loans. Remeasured at each balance sheet date through P&L (ASC 830-20-35-1 and 35-2). [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   - **Translation exposure:** subsidiary with non-USD functional currency; assets and liabilities at period-end rate, income at average rate; difference in cumulative translation adjustment in OCI (ASC 830-30-45-12). [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   - **Remeasurement:** if the functional currency is USD, remeasurement gains and losses hit P&L (ASC 830-10-45 [unverified at primary source: ASC login-only; fasb.org 403]).
   - **Intercompany loans of a long-term-investment nature** (settlement not planned or anticipated): FX to OCI (ASC 830-20-35-3(b)). Others hit P&L. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   - **Economic exposure:** competitive effect (supplier priced in CNY, competitor in EUR).
   *Check:* each balance and forecast line tagged with type, currency, functional-currency basis, and the ASC paragraph.
2. **Build the exposure map.** Net by currency and month: forecast inflows − outflows over 12 months, plus balance-sheet items. Show gross and net. *Check:* totals tie to the ERP aging and forecast; net exposure in currency units and USD at spot with the rate date.
3. **Run sensitivity.** Net exposure × ±10% = EBITDA impact; compare with EBITDA, covenant EBITDA cushion (`covenant-compliance-tracker`), and liquidity. **Manage actively** if a 10% move changes EBITDA by >3–5% or >USD 250K [Est trigger]. *Check:* the number, plus the covenant cushion before and after.
4. **Natural hedges first**, in this order: (a) invoice in USD or add FX adjustment clauses (re-price at ±5% moves; collars); (b) match local costs to local revenue; (c) match currency of debt to cash flows; (d) hold multi-currency accounts, net by currency, convert quarterly; (e) supplier netting; (f) surcharges. *Check:* each natural hedge quantified in USD of exposure removed.
5. **Financial hedge for the residual.** Forwards (no premium); forward rate = spot × (1 + r_USD × t) ÷ (1 + r_foreign × t) (simple-interest approximation; forward points = F − S). Layered program on forecast exposure that is >70% likely [Est]:

| Horizon | Hedge ratio of forecast net exposure |
|---|---|
| Months 0–3 | 75–100% |
| Months 4–6 | 50–75% |
| Months 7–12 | 25–50% |
| >12–18 months | None for SMB (case-by-case with board approval) |

   Options or collars only for uncertain or bid-stage exposure (cost typically 1–3% of notional [Est]). Compare carry: selling a high-rate currency forward gives away large forward points (MXN/BRL points can be 4–8% annualized [Est, verify live]). Use a rolling monthly layering process. *Check:* hedge ratio table by month, notional, tenor, forward rate, counterparty, and comparison of at least two bank quotes for trades above USD 100K.
6. **Choose the accounting** (ASC 815; verify current): [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   - **No hedge accounting, natural offset:** a forward on a *recognized* receivable or payable offsets remeasurement in P&L automatically (both through earnings). Simplest and normally sufficient.
   - **Cash flow hedge** of forecasted transactions (ASC 815-20-25): formal designation and documentation at inception (hedging instrument, item, risk, how effectiveness is assessed); gains and losses in OCI until the transaction affects earnings. The forecast must be probable. ASU 2017-12 allows private companies to delay the initial effectiveness assessment to the first quarterly date; the private-company *simplified* hedge accounting alternative covers interest rate swaps, not FX forwards, so do not assume it applies. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   - **Net investment hedge** (ASC 815-35) for a foreign subsidiary: result in CTA. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   *Check:* a designation memo exists before the trade if hedge accounting is chosen; otherwise the memo states the natural-offset approach.
7. **Write the policy** (sections): objectives (reduce volatility, not speculate); exposure measurement and reporting frequency; hedge ratios (table above); permitted instruments (spot, forwards ≤12 months, plain vanilla options); counterparties (relationship banks rated investment grade; max exposure per counterparty; ISDA or bank FX line); limits (max notional USD [x], max tenor 12 months, VaR or stop-loss on unhedged position); authority (CFO executes within policy; CEO/board for trades above USD [x] or exceptions; two-person confirm and settlement approval); documentation (confirmations, designation memo); reporting (monthly MTM, hedge ratio vs policy, effectiveness); prohibited (speculation, hedging beyond exposure, embedded leverage, exotic options). Include the Dodd-Frank end-user position for physically settled FX forwards (exempt from clearing; swap-dealer counterparty handles reporting) [verify current with counsel].
8. **Execution mechanics.** Bank FX settlement line and pre-settlement limit; quote comparison; trade confirmation reconciled to the GL; settlement cutoffs; dual approval for the wire. Spread guide for relationship-bank trades: roughly 0.15–0.50% for majors; fintech platforms (Wise Business, Airwallex, Convera, Corpay) quote around 0.20–0.60% on smaller flows [U, verify with live quotes]. *Check:* every trade ticket ties to a forecast line and a policy limit. All trades `proposed` until the authorized officer executes.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| 10% move changes EBITDA <3% and <USD 250K | Do not hedge; monitor quarterly. |
| 10% move >3–5% of EBITDA, or >USD 250K | Hedge per layered table after natural hedges. |
| Exposure <3 months, or forecast confidence <70% | Do not hedge forward; consider option or contract clause. |
| Covenant cushion <15% and FX is a material driver | Raise hedge ratio to the top of the band for months 0–6. |
| Forward points >3% annualized against the position | Prefer option, clause, or reduced ratio; report the cost. |
| Hedged notional > forecast exposure | Stop: over-hedge is speculation. Trim or document. |
| Intercompany loan with settlement planned | P&L noise: restructure or designate long-term only if truly not settled. |
| Foreign entity, USD functional vs local functional unclear | Resolve through the ASC 830-10-55 analysis [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403] before any hedge. |

### Secret CFO playbook additions
- **Re-forecast before settlement.** Treasury must hear early about supplier switches, cancelled orders and timing changes; re-forecast exposure before each forward settles, because a forward binds even if the order vanishes. Source case: forwards left a manufacturer USD 655k worse off than spot; re-forecasting and re-locking cut it to USD 55k. Check for over-hedging and exposures that have reversed direction, and include hedge collateral calls in the liquidity forecast. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#hedging-method-exposure-first-instrument-second)

## Formulas

- **Forward rate** F = S × (1 + r_quote × t) ÷ (1 + r_base × t), with S in USD per foreign unit; quote currency USD. Forward points = F − S. Annualized points = (F ÷ S − 1) ÷ t.
- **EBITDA sensitivity** = net exposure (foreign units) × S × 10%.
- **Hedge ratio** = Σ hedged notional ÷ Σ forecast net exposure, by tenor bucket.
- **Residual sensitivity** = (exposure − hedged) × S × 10%.
- **Hedge P&L** on a forward sold = notional × (F − S_settlement).
- **MTM** = notional × (F_contract − F_current) × discount factor.

**Worked example** (USD, FY27 forecast) [Calc]. Client sells in EUR; net EUR inflow EUR 200K per month for 12 months = EUR 2.40M; spot 1.0800 USD per EUR [Est, illustrative]; EBITDA FY27 USD 6.0M; covenant cushion 12%.

| Item | Calc | Result |
|---|---|---|
| Exposure in USD | 2.40M × 1.08 | USD 2.592M |
| 10% sensitivity | 2.592M × 10% | **USD 259.2K = 4.3% of EBITDA** (above 3% and USD 250K triggers) |
| Layered hedge | M1–3: 600K × 85% = 510K; M4–6: 600K × 60% = 360K; M7–12: 1,200K × 35% = 420K | **EUR 1.29M = 53.75% of exposure** |
| Residual | (2.40 − 1.29) = 1.11M × 1.08 × 10% | **USD 119.9K = 2.0% of EBITDA** |
| 6-month forward (r_USD 4.3%, r_EUR 2.0%, [Est]) | 1.0800 × (1 + 0.043 × 0.5) ÷ (1 + 0.02 × 0.5) | **1.0923** (forward points +1.14%, +2.28% annualized); selling EUR forward earns the points |
| Points on EUR 600K (M4–6 bucket) | 600K × (1.0923 − 1.0800) | USD 7.4K |

Covenant cushion 12% is below the 15% trigger, so the months 0–6 ratios move to the top of the band (100% and 75%). Output states the recomputed ratio if the CFO accepts.

## Deliverable

1. **Verdict line:** `Net EUR exposure EUR 2.40M (USD 2.592M) FY27; a 10% move changes EBITDA by USD 259.2K (4.3%). Recommend hedging EUR 1.29M (53.75%) via 12 monthly forwards; residual sensitivity USD 119.9K (2.0%).`
2. **Exposure map** (currency × month, gross/net, balance sheet vs forecast).
3. **Sensitivity table** with covenant overlay.
4. **Hedge program table** (month, forecast, ratio, notional, rate, counterparty, status proposed/executed).
5. **FX Policy** document (proposed), designation memo template if hedge accounting is selected.
6. **Monthly MTM and hedge-ratio report spec.**
7. **Not checked** list.

House style applies. Rates and forward points are pulled live and stamped with the date; example rates here are illustrative [Est].

## Red flags

- Sales in a foreign currency with COGS in USD and no policy.
- Intercompany loans not analyzed for long-term-investment status (P&L noise).
- FX gains and losses recorded inside COGS or revenue without a policy.
- Forward program never reconciled to the GL; MTM not recorded.
- Hedges exceeding the forecast, or rolling forward to postpone a loss.
- Hedge accounting claimed without contemporaneous documentation.
- No ISDA or FX line, trades done on a single bank's quote.
- Foreign subsidiary functional currency assumed, not analyzed.

## Common mistakes

- Hedging gross instead of net exposure.
- Hedging forecast sales the company is unlikely to make (forecast confidence <70%).
- Ignoring forward points when hedging a high-rate currency.
- Using hedge accounting when natural offset on recognized balances suffices.
- Forgetting that translation (CTA) is non-cash but can move equity-based covenants or net-worth tests.
- Assuming the private-company simplified method covers FX forwards.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Monthly | Exposure refresh, MTM, hedge ratio vs policy | Controller; CFO reviews |
| Quarterly | Sensitivity and covenant overlay; board report | CFO |
| Annual | Policy approval; counterparty and limit review; functional-currency reassessment on triggering events | Board; auditor consulted |
| Event | New foreign customer, entity or debt | CFO |

## Sources

- FASB ASC 830-10-55, 830-20-35, 830-30-45 (functional currency, remeasurement, translation); ASC 815-20, 815-35; ASU 2017-12. Verify current codification. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
- AFP FX risk management guidance; bank treasury publications (J.P. Morgan, Citi).
- Dodd-Frank Title VII; Treasury FX forward and swap determination (2012): verify with counsel.
- Forward point and rate inputs: pull live from the bank and Treasury/FRED; none carried from this file.
- Research corpus: `research/04-treasury-capital-risk.md` §2.13, §4 item 9.
