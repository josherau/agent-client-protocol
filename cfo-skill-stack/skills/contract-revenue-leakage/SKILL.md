---
name: contract-revenue-leakage
description: >-
  Finds and sizes revenue the company is entitled to under its contracts but does not bill or collect: missed price
  escalators, expired discounts left on, unbilled usage and overage, out-of-scope work, unbilled renewals and
  minimums, rebate and credit errors. Builds the contract-to-invoice reconciliation, a stratified sample with a
  confidence interval and a leakage rate as a percent of revenue, then a recovery plan that weighs back-billing
  against the relationship, with the ASC 606 and tax touchpoints. Use when a user says "revenue leakage", "are we
  billing what the contracts say", "audit our contracts against invoices", "missed escalators", "unbilled usage".
  Not for revenue recognition memos (revenue-recognition-606) or price increases (price-increase-playbook).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, revenue-recognition-606, discount-governance-deal-desk, pocket-price-waterfall, ar-credit-collections, customer-product-profitability, internal-controls-design]
  feeds: [pocket-price-waterfall, price-increase-playbook, ar-credit-collections, revenue-recognition-606, board-pack-builder, scenario-stress-test, quality-of-earnings, income-tax-provision]
---

# Contract Revenue Leakage

Produces the leakage finding: how much revenue the contracts entitle the company to that is not being billed or collected, where it leaks, how confident the estimate is, and the recovery plan that fixes the process going forward and decides which past amounts to chase and which to waive. Audience: CEO, CFO, CRO, controller, billing operations, customer success, auditors. The governing principle: **reconcile the contract to the invoice on a statistically sound sample, state the leakage as a dollar range and a percent of revenue, fix forward before back-billing, and weigh every back-bill against the relationship.**

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to billing and contract compliance. Lenses firing by default: cash and capital, pricing and customer, risk and controls, tax and accounting. People lens only for the compensation of the fix (sales credit for renewals).

- **Targeted recovery beats blanket pricing action.** A blanket price rise or a blanket cost cut hits all customers and all costs; leakage recovery collects what is already contractual from the contracts where it is missing. Size it as a margin and EV number. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#value-leakage-case-against-blanket-cuts))
- **Read the contract the way the contract-win test does.** Escalators, pass-throughs, minimums, usage tiers and renewal terms drive the incremental margin of a deal; a term that is not billed is margin that was priced in and not received. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contract-win-test))
- **Cash timing.** Recovered revenue arrives as cash after the invoice and the customer's payment term; fixes move run-rate, back-bills are one-time. Keep them in separate lines. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker))
- **Controls: leanest effective.** One contract-to-billing field list, one monthly exception report, one owner. Do not build a system for a leak that costs less than the system. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules))
- **Relationship cost is a number.** Expected loss of contribution from a back-bill is compared with the dollars recovered before the invoice goes out.

## When to use / when not

| Use | Route instead |
|---|---|
| "Are we billing what the contracts say?" with a sample and a dollar range | Whether the revenue is recognized correctly (ASC 606) → `revenue-recognition-606` |
| Missed escalators, expired discounts, unbilled usage, unbilled scope | A deliberate price increase → `price-increase-playbook` |
| Discounts approved outside policy | Approval limits and deal desk → `discount-governance-deal-desk` |
| Gap between list and pocket price | `pocket-price-waterfall` |
| Collections on invoices already issued | `ar-credit-collections` |
| Customer profitability after the fix | `customer-product-profitability` |
| Government contract billing and indirect rates | `government-contracts-pricing` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Contract population: customer, contract ID, start and end, annual value, billing type | CRM, contract repository | Yes | STOP; no population, no sample. |
| Invoice and credit-memo detail by contract for the test period (12 months) | ERP, billing system | Yes | STOP. |
| Contract terms for the sampled contracts: price, escalator, discount, minimums, usage tiers, renewal, scope, payment terms | Signed agreements and amendments | Yes | Obtain; a contract not found is itself an exception. |
| Usage and delivery records (metered, hours, deliveries) | Product, timesheets, logistics | If usage-billed | Use the invoice only and flag. |
| Revenue by customer for the period | GL | Yes | STOP. |
| Policy on credits, concessions and approvals | Finance, sales ops | Preferred | Treat all unapproved discounts as exceptions. |
| Lookback and notice terms: contractual dispute and invoice-correction windows | Contracts, counsel | Yes before back-billing | Flag `[unverified at primary source: statute of limitations and UCC time limits not retrieved]`. |

If `clients/<client>/CLIENT.md` is absent, ask: (1) how many contracts and what annual revenue; (2) which are billed from a system versus by hand; (3) who owns amendments and renewals; (4) what is the relationship tolerance for back-billing; (5) which year-end or covenant date drives the timetable.

## Procedure

**Model routing:** Steps 2-5 (population stratification, sample draw, exception coding, interval arithmetic) are mechanical: script or Haiku subagent into a workbook. Steps 1, 6-9 (leakage taxonomy, judgment on contested terms, accounting and tax read, relationship weighting, recommendation) need judgment: top model.

1. **Frame the test.** Population (all active contracts in the period), the leak types in scope, the test period (the last 12 months), the precision wanted (for example, plus or minus 1.25% of revenue at 95% confidence `[Est]`). *Check:* the population ties to GL revenue within 2%.
2. **Stratify.** Take every contract above a certainty threshold (for example, annual revenue of USD 480,000.00 or more) as a 100% test; sample the rest. *Check:* certainty stratum plus remaining stratum equals the population count and revenue.
3. **Size and draw the sample.** For the remaining stratum with N contracts and a standard deviation s of leakage per contract, sample n = n0 / (1 + n0 / N), n0 = (2 x s / E)^2, E the allowable error per contract; use a random draw with a seed written down. *Check:* the seed and the list are saved.
4. **Test each sampled contract: contract to invoice.** For every term, expected billing versus billed: price and escalator, discount (still in term?), minimum commitments, usage tiers and overage, scope added by change order, renewal and auto-renewal, credits and rebates, payment terms and late fees. Code each exception by type and amount (under-billed positive, over-billed negative). *Check:* every exception carries the clause reference and the invoice reference; over-billing is kept in the result, not dropped.
5. **Estimate and bound.** For the sampled stratum: mean leakage per contract x N, with standard error = N x s / sqrt(n) x sqrt(1 - n / N) and a 95% interval using the t value for n - 1 degrees of freedom. Add the certainty stratum's actual. Divide by revenue for the rate. *Check:* the interval and the percent of revenue are both on the page; a sample with fewer than 30 contracts or fewer than 5 exceptions is flagged as low-confidence.
6. **Classify the root cause of each leak type.** Contract set-up (billing system does not hold the term), amendment not loaded, renewal not tracked, usage not metered, concession given outside policy, manual billing error. *Check:* each type has one owner and one control.
7. **Accounting and tax read.** Revenue not yet billed but earned may need a contract asset or an unbilled receivable and a change in estimate of variable consideration; a correction of prior-year amounts may be an error [unverified at primary source: ASC 606-10-32 and ASC 250 not accessible]. For tax, an accrual-basis taxpayer cannot defer inclusion of an item beyond when it is taken into revenue in its applicable financial statement (§451(b)(1)(A)); a bad-debt deduction is for debts that become worthless (§166(a)), so revenue never billed is a revenue loss, not a bad debt. *Check:* the controller and CPA sign the treatment before back-bills are booked.
8. **Decide fix-forward, back-bill or waive.** Fix forward on every confirmed leak (load the term, schedule the escalator, meter the usage). Back-bill only where the expected recovery exceeds the expected relationship loss (Decision rules). *Check:* each back-bill has the clause, the invoice calculation, the owner and the customer plan.
9. **Recommend, install the control, and set the cadence.** One reconciliation in billing close, one exception report, one owner. Run `deliverable-tieout-review` before the board or lender sees the number. *Check:* verdict line, number, range, confidence and trigger are present.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Leakage estimate above 2% of revenue `[Est]` | Treat as a program, not a clean-up; assign an executive owner |
| Interval lower bound above zero | Leakage is real at 95% confidence; proceed to recovery |
| Interval includes zero | Sample more or report no proven leakage; do not extrapolate the point estimate |
| Exceptions concentrated in one type (over 50% of dollars) `[Est]` | Fix the root cause first (system set-up, renewal calendar) |
| Missed escalator, expired discount, unmetered usage | Fix forward immediately; no relationship cost |
| Back-bill expected recovery below 3x expected relationship loss | Waive the back-bill; fix forward only |
| Customer with margin over 30% and churn risk uplift over 5 percentage points `[Est]` | Executive conversation before any back-bill |
| Over-billing found | Credit the customer; report it with the under-billing |
| Contract not found, or unsigned amendment | Escalate to legal; treat the invoice as the operating term and fix the file |
| Leak sits in a government or regulated contract | Counsel before any adjustment (see `government-contracts-pricing`) |
| Confidence interval wider than twice the point estimate | Increase n or stratify further |
| Recovery program cost above year-1 recovery | Reduce scope to the highest-yield types |

## Formulas

- **Mean leakage per contract** = sum of exceptions / n.
- **Estimate for the sampled stratum** = N x mean.
- **Standard error** = N x s / sqrt(n) x sqrt(1 - n / N) (finite-population correction).
- **95% interval** = estimate +/- t(0.975, n - 1) x standard error.
- **Sample size for allowable error E per contract** = n0 / (1 + n0 / N), n0 = (2 x s / E)^2.
- **Leakage rate** = (certainty-stratum leakage + estimate) / revenue.
- **Net first-year recovery** = fix-forward run-rate x months remaining / 12 + one-time back-bill collected - program cost.
- **Back-bill test** = recovery vs contribution margin x years x increase in churn probability.

**Worked example** (USD; B2B services and software company, December FYE; test period 2026-01-01 to 2026-12-31; 400 active contracts; revenue USD 24,000,000.00):

| Stratum | Contracts | Revenue (USD) | Sample | Leakage (USD) |
|---|---|---|---|---|
| Certainty (annual revenue of USD 480,000.00 or more) | 20 | 9,600,000.00 | 20 of 20 | 138,000.00 actual (1.44% of stratum revenue) |
| Remaining | 380 | 14,400,000.00 | 40 | mean 2,150.00, standard deviation 5,200.00 per contract |

Calculation [Calc]:
- Estimate for the remaining stratum = 380 x 2,150.00 = **817,000.00**.
- Standard error = 380 x 5,200.00 / sqrt(40) x sqrt(1 - 40 / 380) = 380 x 822.15 x 0.9459 = **295,532.06**.
- 95% interval with t = 2.023 (39 degrees of freedom): 817,000.00 +/- 2.023 x 295,532.06 = 817,000.00 +/- 597,861.00 = **219,139.00 to 1,414,861.00**.
- Total leakage = 138,000.00 + 817,000.00 = **955,000.00 = 3.98% of 24,000,000.00**; range 357,139.00 to 1,552,861.00 = **1.49% to 6.47%**.

The lower bound is above zero, so leakage is real at 95% confidence; the width says the program size is uncertain, so extend the sample before committing to a savings target in the budget. Sample size to narrow the remaining-stratum interval to about plus or minus USD 300,000.00: E = 300,000.00 / 380 = 789.47 per contract; n0 = (2 x 5,200.00 / 789.47)^2 = 173.5; n = 173.5 / (1 + 173.5 / 380) = **119.1, so 120 contracts** [Calc].

Recovery plan [Calc] (shares are `[Est]` until the exceptions are coded): fix-forward share 70% of 955,000.00 = 668,500.00 a year of run-rate; back-billable share 30% = 286,500.00 for the prior 12 months, collected at 50% = 143,250.00 one time; program cost USD 90,000.00. Net year-1 recovery with the fixes live from July = 668,500.00 x 6 / 12 + 143,250.00 - 90,000.00 = **387,500.00**; full-year run-rate from 2027 = 668,500.00 a year.

Relationship test [Calc]: customer revenue USD 400,000.00 a year, contribution margin 35%, expected life 3 years, a back-bill raises churn probability by 5 percentage points `[Est]`: expected loss = 400,000.00 x 35% x 3 x 5% = 21,000.00. A back-bill of USD 15,000.00 is below it: waive it and fix forward.

## Deliverable

1. **Verdict line first:**
   > `Revenue leakage is USD 955,000.00 a year, 3.98% of USD 24,000,000.00 revenue (95% range 1.49% to 6.47%, USD 357,139.00 to USD 1,552,861.00). Fix forward first: USD 668,500.00 a year of run-rate, USD 387,500.00 net in year 1 after a USD 90,000.00 program cost and USD 143,250.00 of selective back-billing. Confidence 80% that leakage exceeds 1.5%. Reopen if the extended 120-contract sample moves the estimate by more than 20%.`
2. **Leakage table:** by type, dollars, contracts, root cause, owner.
3. **Sample method page:** population, strata, draw seed, n, standard deviation, interval.
4. **Recovery plan:** fix-forward list, back-bill list with the relationship test, waived list, timetable.
5. **Accounting and tax page:** unbilled and contract asset treatment, error versus estimate, §451(b) and §166 notes `proposed`.
6. **Not checked:** e.g., "contracts missing for N accounts", "ASC text not retrievable", "limitations periods not confirmed".
Files: `Leakage-Reconciliation.xlsx` (formulas live), `Leakage-Findings.docx`. Labeled `proposed`. House style applies.

## Red flags (failure modes)

- A sample taken from the contracts the account team volunteers.
- Extrapolating a point estimate whose interval includes zero.
- Dropping over-billing from the result so the leakage looks larger.
- Back-billing every customer for every missed escalator without the relationship test.
- Recovering revenue that the contract made contingent on a milestone not yet met.
- Fixing the invoice but not the billing-system set-up, so the leak returns.
- Counting a leak in the budget as run-rate before the control is live.
- Contracts missing or unsigned for the largest accounts.

## Common mistakes

- Treating revenue rate as leakage rate; the base is revenue of the whole population.
- Using the simple standard error with no finite-population correction on a large share of the population.
- Mixing a one-time back-bill with a recurring fix in the same line.
- Letting sales approve its own concessions and then reporting them as leakage found.
- Forgetting the credit memos issued after the invoice date.
- Skipping the controller and CPA sign-off before booking recovered revenue.
- Ignoring termination, notice and invoice-dispute windows in the contract.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Annually | Full stratified test, interval, recovery plan | Controller; CFO |
| Monthly | Exception report from billing close: renewals, escalators, usage, unbilled | Billing operations |
| At signature of any amendment | Terms loaded in billing before the first invoice | Sales operations; controller |
| Quarterly | Back-bill pipeline, relationship test, waivers | CFO; CRO |
| Board cycle | Leakage rate, recovery to date | CFO |

## Sources

All verified 2026-12-08 at the primary source unless tagged; log in `verification/benefits-lease-bonus-results.jsonl`. Method detail in `references/leakage-sampling-and-taxonomy.md`.
- IRC §451(b)(1)(A) and §166(a), https://uscode.house.gov (release point 119-154).
- Sampling formulas: finite-population correction and t interval are standard statistics, shown with their arithmetic above [Calc].
- Open items tagged `[unverified at primary source]`: ASC 606-10-32 (variable consideration, constraint), ASC 606-10-25-10 to 25-13 (contract modifications), ASC 250 (error corrections), UCC and state limitations periods, state sales-tax effect of back-billing.
