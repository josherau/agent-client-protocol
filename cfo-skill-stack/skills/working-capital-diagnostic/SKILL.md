---
name: working-capital-diagnostic
description: >-
  Decomposes the cash conversion cycle (DSO, DIO, DPO, CCC) with the day-count and balance convention stated, sizes
  cash unlock by lever in USD, benchmarks against own history and published studies, and produces a 90-day action
  plan with owners. Use when a user says "working capital", "cash conversion cycle", "CCC", "DSO", "DIO", "DPO",
  "cash trapped in AR or inventory", "how much cash can we release", "NWC peg", or "free up cash without borrowing".
  Not for the weekly cash forecast (cash-flow-model-builder), collections execution (ar-credit-collections), supplier
  terms (ap-terms-and-early-pay), stock policy (inventory-optimization), or borrowing base mechanics (abl-borrowing-base).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, close:close, cash-flow-model-builder, kpi-architecture]
  feeds: [ar-credit-collections, ap-terms-and-early-pay, inventory-optimization, scenario-stress-test, quality-of-earnings, abl-borrowing-base, board-pack-builder]
---

# Working Capital Diagnostic

Produces a one-page diagnostic: current vs target days for each component, the USD cash released by each lever, the cost of carrying today's working capital, and a 90-day plan with owners. Audience: CEO/CFO, lender (cash release substitutes for revolver draw), board, and a buyer who will set an NWC peg off the same balances.

The governing principle: **a day-count is meaningless until the numerator, denominator, balance convention and day basis are stated.** Two analysts on the same ledger get DSO 38.9 and 36.5 depending on convention. The diagnostic fixes one convention, labels it, and never mixes it across periods or against a benchmark built on another.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to working capital. Lenses firing by default: cash, value (terms as price), people (component owners), risk. No tax bullet: the skill does not set a tax position.

- **Payment terms are a price concession; cost them.** Fifteen extra days on a customer is daily flow times fifteen times the funding rate, an unquoted discount; show the carrying cost per customer to the deal desk and the sales lead, and weigh a longer term against a price or volume gain in the same deal. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium); [FW](../../resources/secret-cfo/FRAMEWORKS.md#single-late-paying-customer-diagnosis))
- **Give each component to the person who controls it.** Sales controls terms and billing delay, operations controls inventory, procurement controls payables; the finance team reports the days, but the targets and the bonus sit with those owners, not with the controller. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#group-controls-cash-the-business-owns-cashflow); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid))
- **Check the borrowing base before counting a release.** For an asset-based borrower, collecting a receivable or selling inventory also shrinks eligible collateral, so net liquidity gained is the cash collected less the availability lost; state both in the lever table. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#duration-matched-funding-and-the-eight-instruments); [FW](../../resources/secret-cfo/FRAMEWORKS.md#receivables-finance-fit-guardrails-and-exit))
- **Fund each layer with matching money.** The peg is permanent and belongs on term funding or equity, the seasonal tide on a revolver, and the waves and spray on cash; a peg funded on the revolver is a maturity mismatch that shows up in a bad quarter. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#working-capital-waterline-peg-tide-waves-spray-surge); [FW](../../resources/secret-cfo/FRAMEWORKS.md#duration-matched-funding-and-the-eight-instruments))
- **Spend root-cause effort on the few accounts that hold the gap.** A handful of customers, SKUs and vendors usually carry most of the excess days; work them one by one and settle the long tail with a policy. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#drill-for-the-oil-rule-of-three-and-variance-classification); [FW](../../resources/secret-cfo/FRAMEWORKS.md#fifteen-drivers-of-working-capital))
- **Reopen the levers on a drift trigger.** Rerun the diagnostic when any component exceeds the client's own best-quartile level by more than the seasonal band for two consecutive months, or when marginal working capital per USD 1 of sales rises. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#marginal-working-capital-per-1-of-sales); [FW](../../resources/secret-cfo/FRAMEWORKS.md#mfcf-conversion-ratios))

## When to use / when not

| Use | Route instead |
|---|---|
| "Where is our cash stuck?" / sizing a cash release before drawing the revolver | 13-week or weekly cash forecast → `cash-flow-model-builder` |
| Monthly CCC trend and gap to target | Collections cadence, credit policy, CEI → `ar-credit-collections` |
| Pre-sale NWC clean-up, or reading a buyer's peg | Peg negotiation → `loi-term-sheet-builder`; QoE NWC schedule → `quality-of-earnings` |
| Lender asks "why is DSO rising?" | Eligible AR/inventory and advance rates → `abl-borrowing-base` |
| Choosing which of the four levers to pull first | Terms extension and discounts → `ap-terms-and-early-pay`; stock policy → `inventory-optimization` |
| Liquidity is the emergency | `turnaround-cfo-playbook` (this skill feeds its cash levers) |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Balance sheet, monthly, 13+ months (24 for seasonal businesses) | QBO / NetSuite / Xero / Intacct via `close:close` output | Yes | STOP. List missing months. A single year-end snapshot cannot be seasonally adjusted. |
| P&L monthly, same months: revenue, COGS | Same | Yes | STOP. |
| AR aging by customer with invoice dates and due dates | ERP AR subledger | Yes | STOP for the AR lever. Run AP/inventory levers only and mark AR "Not produced". |
| AP aging by vendor with terms and actual pay days | ERP AP subledger, bank/Mercury/Ramp payments | Yes | STOP for the AP lever. |
| Inventory by SKU class, on-hand, cost, last-sale date | ERP / WMS | If inventory > 0 | STOP for the inventory lever. |
| Unbilled WIP / contract assets, deferred revenue, customer deposits | Balance sheet notes, billing system | Services/SaaS/construction: Yes | Treat DSO as billed-only and flag the understatement. |
| Cost of capital (revolver rate: SOFR + spread, or `cost-of-capital` WACC) | Credit agreement, `cost-of-capital` | Yes for carry cost | Use the revolver all-in rate and label `[Est]`. |
| Factoring, supply-chain-finance, or sold-receivable arrangements | Debt schedule, AR subledger | Yes if any exist | Ask. Factored AR off the balance sheet makes DSO look better than collections are. |
| Industry/NAICS code | `CLIENT.md` | Yes | Ask (intake question 1 of 5). |

Intake questions if `CLIENT.md` is absent (≤5): industry/NAICS; revenue and COGS basis (cash/accrual); any factoring or SCF; seasonal peak months; revolver rate and borrowing base.

## Procedure

**Model routing:** Steps 1-3 (pulls, monthly day-counts, aging cuts) are mechanical: delegate to a Haiku subagent or a Python script that writes a CSV. Steps 4-8 (root cause, prioritization, targets, plan) need judgment and stay with the top model.

1. **Fix the convention and write it on the first line of every output.** Default: ending balances ÷ trailing-3-month flows × 91.25 days (smooths month-end timing; volatile businesses), or ending balance ÷ trailing-12-month flows × 365 for stable businesses. State: (a) numerator = ending vs average balance, (b) denominator = revenue or COGS, trailing period, (c) 365 vs 360. Never compare a 365-day figure to a 360-day benchmark without converting (×365/360).
   *Check:* the convention line appears on the output, and the same convention reproduces every month in the trend.
2. **Compute the three components monthly for 13-24 months** (see Formulas). DPO denominator: COGS for product companies; COGS plus purchased opex (rent excluded, payroll excluded) for service companies with large vendor spend. State which.
   - Services/SaaS/construction: DSO = (billed AR + unbilled WIP/contract assets) ÷ revenue × days. Deferred revenue and customer deposits are negative working capital: show them on a separate line, never netted silently into DPO.
   *Check:* AR + inventory − AP at each month-end ties to the balance sheet within USD 1.
3. **Seasonality adjust.** Compare each month to the same month prior year and to the company's own best trailing-12 month. Best-month is the achievable internal target; a benchmark is the external one.
4. **Benchmark** in this order: (1) own best-quartile months, (2) industry ratios from RMA Annual Statement Studies by NAICS (licensed) or D&B BizMiner, (3) published surveys in `references/benchmarks.md`. Published surveys are large-company samples (Hackett: 1,000 largest US non-financials). Never present them as SMB targets. Every benchmark row carries source and year.
5. **Size the gap per lever** = (current days − target days) × daily flow (Formulas). Net each lever for what is not realistic: AR disputes under 90 days, inventory with no demand history, vendors that are contractually fixed.
6. **Drill for root cause**, one cut per component:
   - AR: terms-to-actual gap per customer (days beyond terms weighted by balance); invoice-delay days (delivery date to invoice date); disputes by reason code; unapplied cash.
   - Inventory: ABC/XYZ class, months of cover by SKU, aged >180 days (route detail to `inventory-optimization`).
   - AP: vendors paid earlier than terms with no discount (pure leak); vendors paid later than terms (relationship and credit-hold risk).
7. **Prioritize by USD unlocked ÷ effort**, typical order (practitioner sequence [Est]): (a) bill faster and correctly, (b) collections cadence on past-due balances, (c) stop paying early without a discount, (d) negotiate terms on the top 20 vendors, (e) inventory purge and reorder-point reset. Items (a)-(c) need no counterparty consent.
8. **Set targets, owners, and the weekly dashboard.** One owner per lever (AR: controller or AR lead; AP: AP lead; inventory: ops head). Link the realized release to the 13-week forecast so the cash is not double-counted (`cash-flow-model-builder`).
   *Check:* the sum of lever targets, converted to USD, reconciles to the plan total; no lever is counted in two places.
9. **Test for sustainability.** A DPO extension that breaches vendor terms, an AR pull-forward from heavy discounting, or inventory cut that causes stockouts is a timing gain, not a structural one. Label each gain `structural` or `timing`.
10. **Report realized vs plan monthly** (cash unlock realized = change in days × daily flow, adjusted for volume growth). Route the deliverable through `deliverable-tieout-review` before it goes to a lender or board.

## Decision rules & thresholds

| Condition | Reading | Action |
|---|---|---|
| DSO rising 3+ consecutive months with flat revenue | Collections or dispute problem | Pull terms-to-actual gap and dispute log first; route to `ar-credit-collections` |
| DSO up while best-possible DSO flat | Past-due problem, not terms | Collections cadence |
| DSO up and best-possible DSO also up | Terms creep or slower invoicing | Fix invoicing latency and terms |
| DIO up while gross margin up | Pre-buy ahead of a price increase, or capitalized overhead | Confirm cost build-up before celebrating margin |
| DIO up, margin flat/down | Excess or obsolete build | `inventory-optimization` aging and reserve test |
| DPO > vendor terms on average | Stretching beyond terms | Quantify late-fee, credit-hold and supply risk; restore to terms |
| DPO < vendor terms by 10+ days, no discount taken | Leak | Move payment date to due date; value = days × COGS/365 |
| Negative CCC from customer deposits or annual prepay | Funded by customers | Test refundability and revenue-recognition timing (ASC 606) before treating as permanent funding [unverified at primary source: fasb.org not reachable from this environment] |
| NWC % revenue above industry median by 5+ points | Structural gap | Full lever plan; consider the revolver cost of carry |
| Cost of carry > 15% of EBITDA | Working capital is a profit issue | Elevate to CEO as a margin lever |
| Any factored or sold receivables | DSO understated | Compute DSO on gross (including factored) receivables as well |

Benchmarks: see `references/benchmarks.md`. SMB industry ranges there are practitioner estimates `[Est]`; replace with RMA/BizMiner for the client's NAICS before quoting.

### Secret CFO playbook additions
- **Step 0, is it really working capital?** Before computing days, strip balances that do not behave like working capital: long-contract incentives, restructuring provisions, insurance and lease-incentive receivables, derivatives, dividends receivable, deferred consideration. Operating cash buffer counts; cash held for capex or M&A does not. Losses and presentation-engineered receivables (PO finance, re-labelled factoring) are not working-capital wins. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#is-it-really-working-capital-definitions-and-cleanups)
- **Classify the shape before choosing levers.** Positive (B2B, distribution: profit outruns cash, overtrading risk); negative (retail, e-commerce: suppliers fund growth, a sales drop is a cash hit); deferred (SaaS: churn and renewal concentration); project (construction, services: WIP, retention, milestone billing); float (insurers, payment platforms). Pick KPIs and the first component to squeeze from the shape. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#five-working-capital-shapes)
- **Size the requirement in layers, not as one number.** Peg (trailing 12-month mean, one-offs removed) + seasonal tide + monthly waves (payroll, payables, sales-tax dates) + a volatility allowance measured from the intra-month worst day in history + a separately funded surge reserve. Red flag: a model built only on month-end balances. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#working-capital-waterline-peg-tide-waves-spray-surge)
- **15-driver grid.** Score each driver 1-5 for effectiveness (business model, supply-chain model, term policy, negotiation, incentives, rebates, working-capital finance, invoice accuracy, dispute resolution, speed to ledger, collections and credit, range complexity, forecasting, sales-cycle speed, inventory controls), plot against influence, and attack high-influence / low-effectiveness drivers first. Example: a wrong price file put about 10% of AR over 90 days. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#fifteen-drivers-of-working-capital)
- **Marginal cash, not marginal profit.** Compute working capital per extra USD 1 of sales before approving growth or pricing an acquisition. Negative working capital reverses on shrinkage: in the source example, cutting USD 200 of sales released USD 40 of cash against a USD 30 profit loss, so a shrinking business can look cash-positive while destroying value (shrink trap). Test: is cash falling faster than profit as volume drops? (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#negative-working-capital-and-marginal-cash-economics)
- **Timing vs performance.** Do not read a working-capital swing as performance. Judge seasonal businesses on YTD and rolling 12-month MFCF as well as single months (six single months carry 12 entrance/exit timing distortions; the same months viewed YTD carry 2), bridge timing explicitly, and track MFCF conversion ratios (over revenue, headcount and EBITDA). (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf)

## Formulas

Default convention: **ending balances, 365 days.** Every formula below shows the alternative.

- **DSO** = Ending AR ÷ Revenue × days (trailing-12M: × 365; trailing-3M: × 91.25 or × 90 if stated). Average-balance variant: ((Opening AR + Ending AR) ÷ 2) ÷ Revenue × 365.
- **DIO** = Ending inventory ÷ COGS × 365. Turns = COGS ÷ average inventory; DIO = 365 ÷ turns.
- **DPO** = Ending AP ÷ COGS × 365 (COGS plus purchased opex for service businesses; state it).
- **CCC** = DSO + DIO − DPO. Services/SaaS: DIO ≈ 0.
- **NWC (operating)** = AR + inventory + other operating current assets − AP − accrued liabilities − deferred revenue. Exclude cash, debt, current portion of debt, income taxes payable. **NWC % revenue** = NWC ÷ trailing-12M revenue.
- **Cash unlock** = days improvement × (annual revenue ÷ 365) for DSO; days improvement × (annual COGS ÷ 365) for DIO and DPO.
- **Annual carry benefit** = cash unlock × cost of capital.
- **Countback DSO, Best-possible DSO, CEI:** see `ar-credit-collections`.

**Worked example** (USD, FY26 trailing-12M, ending balances, 365-day) [Calc]:

| Item | Value |
|---|---|
| Revenue / COGS | 30,000,000 / 20,000,000 |
| Ending AR / inventory / AP | 3,200,000 / 3,000,000 / 2,000,000 |
| DSO | 3.2M ÷ 30M × 365 = **38.9 days** |
| DIO | 3.0M ÷ 20M × 365 = **54.75 days** |
| DPO | 2.0M ÷ 20M × 365 = **36.5 days** |
| **CCC** | 38.9 + 54.75 − 36.5 = **57.2 days** |
| Same books, average-balance variant (opening AR 2.8M, inv 3.4M, AP 1.8M) | DSO 36.5, DIO 58.4, DPO 34.7, CCC **60.2 days**: a 3.0-day swing from convention alone |
| Target: DSO −5, DIO −5, DPO +5 | 5 × 30M/365 = 410,959; 5 × 20M/365 = 273,973; 273,973 |
| **Total cash unlock** | **USD 958,904** one-time |
| Carry benefit at 9% revolver | 958,904 × 9% = **USD 86,301/yr** |

Statement: CCC falls 57.2 to 42.2 days and releases USD 0.96M one-time, worth USD 86K/yr in interest avoided at a 9% revolver (assumption: the release repays revolver principal).

## Deliverable

1. **Verdict line first:**
   > `CCC 57.2 days (ending balances, TTM FY26, 365-day) vs 42.2-day target. USD 0.96M one-time cash release; USD 86K/yr interest saved at 9% [Est: revolver rate]. Largest lever: DIO (USD 274K) and DSO (USD 411K); DSO is the fastest.`
2. **Convention line:** numerator, denominator, balance basis, day basis.
3. **Component table:** current | own best-quartile | industry (source, year) | target | gap days | USD unlock | structural/timing | owner | due date.
4. **13-24 month trend chart/table** of DSO, DIO, DPO, CCC with seasonality markers.
5. **Root-cause evidence** per lever (top 10 customers by terms-to-actual gap, top 20 vendors by paid-early USD, SKUs by months of cover).
6. **90-day plan:** week-by-week actions, owner, weekly KPI, USD at stake.
7. **Realized-vs-plan tracker** (monthly).
8. **Not checked:** e.g., "Unbilled WIP not provided; DSO understated", "Industry ratios not licensed; benchmarks are large-company only".
Files: `Working-Capital-Diagnostic.xlsx` (formulas live, convention cell, one input per driver) and a one-page PDF. All labeled `proposed`. House style: currency/units/period on every figure; `[Data]` / `[Calc]` / `[Est]`; conclusion first.

## Red flags

- DSO rising while revenue is flat (collections or dispute issue masked by growth in a growth quarter).
- DIO rising with margin rising: stock-up ahead of price increases, or overhead capitalized into inventory.
- DPO stretched beyond terms to cover a liquidity gap; vendors on credit hold; late fees showing in other expense.
- Negative CCC driven by customer deposits that are refundable, or deferred revenue on contracts with termination-for-convenience.
- Year-end CCC far better than every other month (window dressing: accelerated billing, delayed vendor payments reversed in January).
- Factoring or supply-chain finance masking DSO or DPO. Buyer-side SCF requires disclosure under ASU 2022-04. [unverified at primary source: fasb.org not reachable from this environment]
- Seasonal peak needing revolver headroom that the diagnostic ignored by using year-end balances only.
- Benchmarks quoted from a large-company survey against a USD 30M business.

## Common mistakes

- Comparing DSO computed on ending AR ÷ annual revenue to a benchmark computed on average AR ÷ quarterly revenue.
- Using revenue as the DPO denominator. AP relates to purchases and COGS.
- Counting the same cash twice: a DSO release and the same receipts already in the 13-week forecast.
- Treating a one-time release as run-rate cash flow. It is a balance-sheet change that reverses if days drift back.
- Ignoring that growth consumes working capital: at 20% growth and 20% NWC/revenue, NWC absorbs 4% of revenue in cash per year even if days are flat.
- Targeting "industry average" instead of own best quartile, which is already achieved at the same customers and vendors.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Monthly, BD10-12 | Refresh days, trend, realized release | Controller prepares; CFO reviews |
| Weekly during an active release plan | AR/AP/inventory lever dashboard | Lever owners |
| Quarterly | Benchmark refresh, target reset, board slide in `board-pack-builder` | CFO |
| Pre-LOI / pre-ABL close | Normalized NWC schedule | CFO; `quality-of-earnings` consumes it |
| Annual | Re-run full diagnostic with new industry ratios; each January refresh `references/benchmarks.md` | CFO |

## Sources

- Hackett Group, 2025 Working Capital Survey (Aug 2025) and 2026 North American Working Capital Survey: https://www.thehackettgroup.com/2025-working-capital-survey-payables-rebound-receivables-inventory-lag/ (see `references/benchmarks.md` for figures and the verification note). [unverified at primary source: thehackettgroup.com and pwc.co.uk not reachable from this environment]
- PwC, Working Capital Study 2025/26: https://www.pwc.co.uk/services/value-creation/insights/working-capital-study.html (headline days not retrieved; verify current). [unverified at primary source: thehackettgroup.com and pwc.co.uk not reachable from this environment]
- J.P. Morgan Working Capital Index (2024 edition, 2023 data): https://www.jpmorgan.com/solutions/treasury-payments/insights/benchmarking-working-capital (2025 edition not retrieved; verify current).
- RMA Annual Statement Studies (licensed): https://www.rmahq.org
- FASB ASU 2022-04, Supplier Finance Programs (ASC 405-50): https://www.fasb.org — verify current codification. [unverified at primary source: fasb.org not reachable from this environment]
- FASB ASC 606 (contract assets/liabilities, 606-10-45). [unverified at primary source: fasb.org not reachable from this environment]
- Research corpus: `research/05-pricing-profit-wc.md` §2.11. Verified via web on 2026-12-07.
