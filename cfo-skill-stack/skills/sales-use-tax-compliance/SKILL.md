---
name: sales-use-tax-compliance
description: >-
  Runs the sales and use tax program: quarterly economic nexus scan against state thresholds (noting states that
  dropped the 200-transaction test), product-by-state taxability matrix including SaaS and digital goods,
  marketplace facilitator treatment, exemption certificate control, use-tax accrual, GL-to-return reconciliation,
  exposure quantification and a voluntary disclosure (VDA) plan. Use when a user says "sales tax nexus", "do we
  need to collect in", "is SaaS taxable", "Wayfair", "sales tax exposure", "VDA", "exemption certificates",
  "use tax accrual". Not for state income tax (state-income-tax-nexus), payroll (payroll-tax-compliance) or
  transfer pricing (intercompany-transfer-pricing).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, state-income-tax-nexus, revenue-recognition-606, close:reconcile]
  feeds: [tax-compliance-calendar, quality-of-earnings, ma-tax-structuring, tax-controversy-and-risk, income-tax-provision]
---

# Sales and Use Tax Compliance

Produces (1) a threshold scan that says which states the company has crossed and when collection should have started, (2) a taxability matrix that says what is taxable where, (3) a quantified exposure with a VDA or register-and-remit plan, and (4) the reconciliation that proves tax collected on the GL equals tax remitted on returns. Audience: CFO, CPA, and buyers (uncollected sales tax is a standard QoE and purchase-agreement indemnity item; route to `quality-of-earnings`).

Governing principle: **sales tax is a trust-fund tax.** Tax collected and not remitted creates personal liability for responsible persons and usually disqualifies a VDA. Tax not collected but owed is a company liability that cannot be recovered from customers after the fact in most cases. State thresholds and taxability change several times a year; every conclusion cites the state DOR rule and the date checked. Reference tables: `references/rates-2026.md`.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to sales and use tax. The skill is the tax lens, so the bullets give the cash, price and exit consequences. Lenses firing by default: tax, cash, value (tax on price), risk and controls.

- **Rank states by exposure and the date the clock started, not revenue.** Exposure is taxable sales since the crossing date times the combined rate, plus penalty and interest; a state with modest revenue that crossed two years ago can outrank a bigger state crossed last quarter. Spend precision there and register the rest on a simple rule. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case); [FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing))
- **Collected tax is float, not cash.** Tax collected and not yet remitted sits in the bank but belongs to the state; exclude it from usable cash, covenant liquidity and the 13-week opening balance, and fund an uncollected-tax remediation from cash the company really has. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cash-float); [FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash))
- **Value lens: uncollected tax came out of margin.** If prices were quoted tax-exclusive, the company absorbed the tax and cannot easily bill customers for it later; check contract language for "plus applicable tax" before assuming recovery, and write it into new contracts. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#commodity-surcharge-pass-through-governance); [FW](../../resources/secret-cfo/FRAMEWORKS.md#inflation-pass-through-mechanisms))
- **Clear every new SKU, bundle or price model before launch.** Bundling a taxable component with services, or moving to usage billing, can change taxability state by state; put the matrix review into the launch checklist with `value-pricing-and-packaging` and `revenue-recognition-606`. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **The closer should not own the exemption risk, and the control should sit upstream.** The rep wants the sale; a missing certificate is the company's tax. Make a valid certificate on file a condition of issuing a tax-free invoice, enforced in the billing system rather than by review. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules); [FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-control-environment))
- **Clear the exposure before a sale or refinancing.** A buyer prices an unfiled state at full exposure and interest, not at a negotiated disclosure amount; run the threshold scan before any process starts, and re-run it monthly as the trigger to register in a new state. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda))

## When to use / when not

| Use | Route instead |
|---|---|
| Quarterly nexus scan and registration decisions | Income/franchise nexus, 86-272 → `state-income-tax-nexus` |
| New product, new state, new marketplace channel | Payroll or withholding → `payroll-tax-compliance` |
| Exposure for diligence or a VDA | Revenue timing and contract terms → `revenue-recognition-606` |
| Monthly GL tax liability reconciliation | General reconciliation mechanics → `close:reconcile` |
| Exempt customer certificate program | Notice or audit defense → `tax-controversy-and-risk` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Sales by ship-to/sold-to state, by month and product, with exempt and wholesale flagged, marketplace-facilitated sales flagged | Billing, Shopify, Stripe, NetSuite | Yes | STOP. Ask for the extract with ship-to state. |
| Current state registrations and filing frequencies | State portals, tax engine | Yes | List unknown; treat as unregistered. |
| Product/service catalog with description (physical, SaaS, support, implementation, subscriptions) | Product team | Yes | STOP for the taxability matrix. |
| Tax collected by state (GL liability) and tax remitted (returns) | GL, returns, engine reports | Yes | STOP for reconciliation. |
| Exemption certificates on file | Avalara CertCapture, folder | Yes | List customers without certificates. |
| Physical presence: employees, inventory, 3PL/FBA, events | `state-income-tax-nexus` data | Yes | Ask. |
| Purchases without sales tax (use tax base) | AP | If use tax in scope | Mark "Not produced". |

## Procedure

**Model routing:** Steps 1, 2 and 7 (revenue pulls, threshold math, GL tie) are mechanical: Haiku/script. Steps 3, 4, 5, 6 and 8 need judgment and stay with the top model.

1. **Pull the revenue by state data set** for the current and prior calendar year (nexus tests look at either). Separate: taxable retail, exempt/resale, marketplace-facilitated (collected by the marketplace), shipping. *Check:* state totals reconcile to the revenue GL within 0.5%.
2. **Run the threshold scan.** For each state: gross sales and transaction count vs the state's economic nexus test (USD 100,000 sales or 200 transactions in most states; USD 250,000 AL, MS; USD 500,000 CA, TX; NY USD 500,000 AND more than 100 transactions) [unverified at primary source: state DOR sites not reachable]. **Several states have dropped the transaction-count prong**: per Avalara (Apr and Aug 2026) these include AK, CA, CO, IL (Jan 1, 2026), IN, IA, LA, ME, MA, MO, NC, ND, SD, UT, WA, WI, WY, and KY (Aug 1, 2026, USD 100,000 sales only) [unverified at primary source: state DOR sites not reachable; secondary vendor lists conflict]; some states (e.g., NJ) were considering removal. Pull the current state table from the state DOR before applying. Measurement base differs: gross, retail-taxable only, or excluding marketplace sales; measurement period: calendar year, rolling 12 months, or previous 4 quarters. *Check:* each state row cites the test and measurement base with date; flag at 80% of threshold.
3. **Register on crossing.** Effective date of collection varies: from the first sale that crossed (some states), the first day of the following month, or after a short grace (often 30 to 60 days). Register before the effective date. *Check:* registration date vs crossing date recorded; any collection gap is exposure.
4. **Build the taxability matrix (state x product).** For each product line decide taxable / exempt / conditionally taxable with the statute or ruling. SaaS and digital goods illustrate the range: taxable in states such as NY, PA, DC, TX (80% of data processing value), WA (digital automated services, expanded effective Oct 2025), UT, OH (business use); generally not taxable in CA, FL, CO(state), VA, GA and others [unverified at primary source: state DOR sites not reachable]. Bundled transactions (software + services), shipping and handling, installation, and support are taxed per state rule. Do not generalize by region. *Check:* matrix has a citation and a "last verified" date per cell; engine product codes mapped.
5. **Marketplace facilitators.** All states with a sales tax require marketplace facilitators above their thresholds to collect. Marketplace sales are excluded from the seller's collection duty but still count toward the seller's nexus threshold in some states [unverified at primary source: state DOR sites not reachable]. Confirm each marketplace agreement. *Check:* marketplace sales excluded from returns consistently with state rule.
6. **Exemption certificates.** Collect resale, manufacturing, nonprofit and government certificates before the sale; use the state form or the Streamlined/Multistate Uniform Exemption Certificate where accepted; retain at least 4 years after the last sale (many states longer) [unverified at primary source: state DOR sites not reachable]. A sale without a valid certificate is a taxable sale in an audit. *Check:* top 50 exempt customers by revenue each have a valid certificate or the sale is treated as taxable.
7. **Reconcile monthly.** Three-way tie: (a) tax collected per GL liability account by state, (b) tax per tax engine, (c) tax per filed return. Differences > USD 100 or 0.1% of tax get a reason code (rate, timing, bad debt, refunds, vendor discount). *Check:* roll-forward: opening liability + collected - remitted - adjustments = closing, by state.
8. **Quantify exposure and plan remediation.** For each state with uncollected tax: tax = taxable sales since the crossing date x state-plus-local rate; penalty and interest per statute ([Est] if not computed). Decide: register and remit prospectively only; **VDA** (anonymous via counsel/CPA before state contact; typical lookback 3 to 4 years; penalty waived, interest sometimes waived; requires registration and prospective collection; not available if the state has already contacted the company, and not for tax collected but not remitted); or MTC National Nexus Program for multiple states. Use `tax-controversy-and-risk` for notices. *Check:* exposure by state ties to a revenue extract and rate source; VDA eligibility note per state.
9. **Handoff.** Registrations and return frequencies to `tax-compliance-calendar` (monthly returns usually due on the 20th, state-specific); reserve to `income-tax-provision`/ASC 450-20 (probable and estimable: accrue; reasonably possible: disclose) [unverified at primary source: ASC 450-20 login-only; state due dates not fetched].

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Sales >= 80% of a state threshold | Early warning, monthly monitoring |
| Threshold crossed | Register; begin collecting by the state's effective date |
| Tax collected but not remitted | Stop. Remit immediately via counsel; no anonymous VDA; responsible-person liability |
| State contacted the company | VDA window closed; respond with `tax-controversy-and-risk` |
| Customer claims exemption, no certificate | Charge tax; refund after certificate arrives where allowed |
| Exposure for one state < USD 10,000 | Register prospectively; document the decision |
| Exposure in 3+ states > USD 50,000 combined | Multi-state VDA (MTC NNP) through counsel |
| Marketplace sales > 40% of revenue | Confirm marketplace collects in every state; reconcile quarterly |
| Product taxability uncertain | Obtain ruling or opinion; collect while pending if the risk is above materiality |

## Formulas

- **Early-warning ratio** = trailing sales into state / state threshold. **Crossing month** = month the cumulative measurement base first >= threshold.
- **Exposure (state)** = taxable sales since collection obligation x combined rate - tax already collected.
- **Interest (simple, [Est])** = tax x annual rate x average years outstanding; **Penalty** = statutory % x tax (waived under VDA).
- **VDA saving** = (penalty + interest waived + years beyond lookback) x tax.
- **Reconciliation** = GL liability opening + collected - remitted - adjustments - closing = 0.

**Worked example** [Calc]: SaaS company, taxable in State A (taxable state), crossed USD 100,000 in March 2023, never registered. Taxable sales since crossing: USD 1.2M; combined rate 7.0%; 10% penalty; interest [Est] 6% x 1.5 years average; VDA lookback 3 years (all periods within lookback).

| Item | Amount |
|---|---|
| Tax = 1,200,000 x 7.0% | USD 84,000 |
| Penalty 10% | USD 8,400 |
| Interest = 84,000 x 6% x 1.5 | USD 7,560 |
| Exposure without VDA | **USD 99,960** |
| VDA: penalty waived; interest due | USD 84,000 + 7,560 = **USD 91,560** |
| Saving | USD 8,400 |

If customers cannot be billed for the tax, the USD 84,000 is a margin hit; model it in `quality-of-earnings` as a debt-like item. The earlier the filing, the lower the interest; every month of delay adds 84,000 x 6% / 12 = USD 420 [Est].

## Deliverable

1. **Verdict line:** `Sales tax: registered in 9 states, crossed thresholds in 5 more with no registration. Exposure USD 612,000 (tax USD 540,000, penalty and interest USD 72,000) [Est]; VDA path in 4 states, register-only in 1.`
2. **Nexus scan table:** state | test | measurement base | trailing sales | transactions | % of threshold | crossing date | registration status.
3. **Taxability matrix** (product x state) with citations and verification date.
4. **Exposure table** by state with lookback, VDA eligibility, recommended path.
5. **Reconciliation** (GL vs engine vs return) and certificate gaps list.
6. **Actions** with owner and date; all labeled `proposed`.

## Red flags

- SaaS company selling into 15+ states with zero registrations.
- Tax collected on invoices but not on any return (trust-fund exposure).
- Exempt customers with no certificates; resale certificates from expired licenses.
- Marketplace sales included on returns in some states and excluded in others.
- Tax engine mapped to a wrong product code (SaaS treated as exempt "service").
- Different tax collected on the same product across states with no matrix.
- Use tax never accrued on equipment and software purchases.

## Common mistakes

- Applying "USD 100,000 or 200 transactions" everywhere; many states now use sales only, and some use USD 250,000 or USD 500,000.
- Counting only taxable sales when the state counts gross.
- Waiting for a state letter, which closes the VDA.
- Ignoring local taxes (home-rule states: AL, AK, CO, LA).
- Using shipping address for SaaS when the state sources by billing or use location.
- Believing marketplace collection removes all nexus consequences.

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Monthly | GL-to-return reconciliation | Controller |
| Quarterly | Threshold scan, taxability review, new-product check | CFO reviews; tax engine admin prepares |
| Annually | Certificate refresh, matrix re-verification | Controller |
| On a new product, channel or acquisition | Re-run steps 2 to 4 | CFO |

## Sources

- South Dakota v. Wayfair, Inc., 585 U.S. 162 (2018) [unverified at primary source: supremecourt.gov not reachable]; Streamlined Sales Tax Governing Board.
- State economic-nexus thresholds, transaction-test eliminations (including IL and KY), SaaS taxability, certificate retention and VDA terms: [unverified at primary source: state DOR sites not reachable]. Secondary vendor lists (Avalara, Wolters Kluwer, Taxually) conflict and are not evidence; verify each state on its DOR page.
- ASC 450-20 for the reserve [unverified at primary source: ASC codification login-only; fasb.org unreachable]. Research `02-tax.md` §2.8 and §4 item 6. See `references/rates-2026.md`.
