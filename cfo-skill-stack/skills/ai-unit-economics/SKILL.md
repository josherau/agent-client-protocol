---
name: ai-unit-economics
description: >-
  Builds gross margin and unit economics for an AI service: inference COGS per unit (model API or token cost, GPU
  hosting, human-in-the-loop reviewer cost per read, QA sampling), cost-to-serve per customer, contribution margin by
  price line, capitalised internal-use software (ASC 350-40, ASU 2025-06), the R&D credit and §174A interaction, and
  regulated-AI overhead (FDA software as a medical device: 21 CFR Part 820 QMSR, 510(k) and establishment fees). Shows
  margin when reviewer cost per read swings from USD 1.50 to USD 9.00. Use when a user says "AI gross margin", "cost
  per read", "inference cost", "reviewer cost", "is this AI service profitable", "unit economics for the AI product".
  Not for setting the rate card (ai-and-usage-based-pricing) or Medicare price and AKS limits
  (healthcare-pricing-and-reimbursement).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, ai-and-usage-based-pricing, healthcare-pricing-and-reimbursement, customer-product-profitability, gross-margin-bridge, technical-accounting-memo, rd-expensing-and-credit, revenue-recognition-606, client-context-setup]
  feeds: [ai-and-usage-based-pricing, healthcare-pricing-and-reimbursement, business-case-evaluator, scenario-stress-test, kpi-architecture, board-pack-builder, income-tax-provision]
---

# AI Unit Economics

Produces the margin file for an AI service that has software, compute and people in each unit it sells: cost per unit by component at low and high reviewer cost, contribution margin by price line, cost-to-serve by customer, the bridge from contribution margin to GAAP-style gross margin to operating contribution (after capitalised software amortisation and regulated overhead), the after-tax effect of the R&D credit, and the break-even reviewer cost per read for each price. Audience: CEO, CFO, board, investors and the pricing team. Governing rule: **in a supervised AI service the human, not the model, sets the margin; measure reviewer cost per read at the low and high ends before trusting any blended number.** `ai-and-usage-based-pricing` turns this into a rate card; this skill proves what each unit earns.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to AI service margins. Lenses firing by default: cash and capital (GPU commitments, capitalised development), risk and controls (regulated overhead, accounting policy), value/pricing, tax (R&D credit and §174A), people and incentives (reviewer productivity).

- **Margin is a range, not a point.** Report the margin at the low and high reviewer cost, plus the break-even. A 79.7% margin at USD 1.50 of reviewer cost and a 17.2% margin at USD 9.00 are the same product; the board needs the swing and the trigger that moves a customer between them. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#unit-economics-three-levels-and-seven-step-costing-routine); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **Inference falls, people do not.** Model and token prices move; reviewer minutes depend on data quality and clinical risk. Protect gross profit USD per read, not percentage margin, and put a repricing mechanism in every multi-year contract. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#saas-margin-pressure-from-ai-and-the-saas-to-inventory-leap); [FW](../../resources/secret-cfo/FRAMEWORKS.md#ai-dark-debt-and-contract-flexibility))
- **Incremental, not absorbed.** Contribution margin uses costs a read triggers. GPU reservations and QMS staff are fixed in the month, so show them below contribution and show utilisation. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions))
- **Tax lens: the credit is below gross margin.** The §41 credit and §174A deduction relate to model development, not to production reads (research after commercial production is excluded). Show them in after-tax unit economics, never as COGS relief. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Regulated overhead is a fixed step, not a rounding error.** QMSR compliance, registration and submission fees are USD per year; at low volume they can exceed the contribution of the whole product line. Spread them over expected reads, and show the volume at which they stop mattering. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#false-financialization-and-discovery-stage-ai-spend))
- **One owner for AI cost.** Token, GPU and reviewer cost are tracked by customer and price line monthly, with a named owner and a hard limit. A margin nobody owns drifts.

## When to use / when not

| Use | Route instead |
|---|---|
| Margin per read, per customer, per price line | Setting the price, rails vs reads, credits → `ai-and-usage-based-pricing` |
| Reviewer cost swings; break-even reviewer cost | Medicare payment, AKS, Stark, FMV of arrangements → `healthcare-pricing-and-reimbursement` |
| Capitalised development, amortisation in gross margin | ASC 350-40 memo → `technical-accounting-memo` |
| R&D credit and §174A in the unit economics | Credit computation and method change → `rd-expensing-and-credit`, `accounting-method-changes` |
| Regulated overhead per read (QMSR, 510(k) fees) | Regulatory strategy and submission → regulatory counsel |
| Revenue timing of credits and commits | `revenue-recognition-606` |
| Generic SaaS cohorts, LTV/CAC | **[existing]** `private-equity:unit-economics` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Billable unit definition (a read, a document, a resolution) and monthly volume by customer | Product, billing | Yes | STOP. |
| Model API usage per unit (input and output tokens) and vendor price per million tokens | Vendor invoice, telemetry | Yes | STOP the inference line. Request 3 months of invoices ÷ units. |
| GPU or hosting cost per month (reserved, on-demand), utilisation | Cloud bill | Yes | Show the line as fixed and flag utilisation as the open item. |
| Reviewer model: review rate, minutes per reviewed unit (p50 and p90), loaded cost per minute, by customer segment | Workflow logs, payroll (Gusto), contractor invoices | Yes if humans touch units | STOP. Never use a single average. |
| QA sampling rate, minutes, reviewer grade | QA log | Yes | `[Est]` with the policy rate. |
| Support and onboarding cost per site-month | GL, ticket system | Yes | `[Est]` with the driver. |
| Capitalised development balance, life, amortisation | Fixed-asset register, policy memo | If capitalising | Treat as expensed; flag. |
| Qualified research spend: wages, contract research, prior 3-year average | Payroll, timesheets, prior credit studies | If claiming | Skip the credit line; list what is needed. |
| Regulatory status (cleared device, exempt, not a device), QMS cost, submission plan | Regulatory counsel | If SaMD | Assume regulated until counsel says otherwise; show the overhead range. |
| Price lines and volume mix | `ai-and-usage-based-pricing` rate card | Yes | Build from the list price and flag it. |

## Procedure

**Model routing:** Steps 2-6 and 9 (cost stack, margins, break-evens, credit arithmetic) are mechanical: script or Haiku subagent, using `references/ai-margin-model.md`. Steps 1, 7, 8 and 10 (unit, capitalisation policy, regulatory scope, recommendation) need the top model.

1. **Define the unit and the cost boundary.** One billable unit, countable from a log. List which costs trigger per unit (API, review, QA, support), which are monthly commitments (GPU, platform, QMS) and which are project spend (model development). *Check:* every cost line in the GL maps to exactly one of the three groups.
2. **Cost the model call.** Model API cost per unit = (input tokens × input price + output tokens × output price) ÷ 1,000,000. For self-hosted models: GPU cost per month ÷ units per month, and show it at the current volume and at half and 1.5 times that volume. *Check:* the sum of unit costs × volume reproduces the cloud and vendor bills for the last 3 months within 5%.
3. **Cost the human.** Reviewer cost per read = review rate × minutes per reviewed read × loaded cost per minute. Compute it for each customer segment at p50 and p90 minutes, and report the lowest and highest observed. *Check:* every high-cost segment has a driver (image quality, case mix, language, clinical risk class).
4. **Cost QA and support.** QA cost per read = sample rate × minutes × reviewer grade cost per minute. Support cost per read = tickets per read × cost per ticket, plus fixed site support per month. *Check:* QA sampling rate matches the written quality procedure.
5. **Compute contribution margin by price line.** CM per read = price − (API + hosting + reviewer + QA + support). CM % = CM ÷ price. Build the table at low and high reviewer cost for every price line (list, volume band, wholesale or channel). *Check:* each price line shows CM at both ends and its break-even reviewer cost.
6. **Break-even reviewer cost and required price.** Maximum reviewer cost to hold a minimum CM % m: R_max = (1 − m) × price − other variable cost. Required price at a given reviewer cost R: (R + other variable cost) ÷ (1 − m). *Check:* the table identifies which price lines fail the floor at the high end. `ai-and-usage-based-pricing` sets m (default 40% `[Est]`).
7. **Capitalised software and the gross margin bridge.** If development meets the capitalisation criteria, amortise straight-line over the expected life from the date ready for use, and place amortisation in cost of revenue for a hosted service. Bridge: contribution margin → less amortisation = GAAP-style gross margin → less regulated and QMS overhead = operating contribution. Under current guidance, application-development-stage costs are capitalised and preliminary-project and post-implementation costs are expensed [unverified at primary source: ASC 350-40 is login-only; fasb.org returned HTTP 403]. ASU 2025-06 replaces development stages with an authorisation-and-probable-to-complete threshold, effective for annual periods beginning after 2027-12-15, early adoption permitted [unverified at primary source: fasb.org ASU 2025-06 PDF returned HTTP 403; secondary summaries only]. Tax differs: software development is treated as research or experimental expenditure, deductible when paid or incurred under §174A(a) and (d)(3), so book capitalisation with tax expensing creates a deferred tax liability (route to `income-tax-provision`). *Check:* the policy memo exists, and the book-tax difference is in the provision.
8. **Regulated-AI overhead.** Establish with counsel whether the software is a regulated device. If it is: (a) the Quality Management System Regulation (21 CFR Part 820) took effect 2026-02-02 and incorporates ISO 13485:2016 by reference; (b) each 510(k) submission carries a user fee, and an establishment registration fee is payable annually; (c) fee rates are set each fiscal year (the FY2027 rates apply from 2026-10-01 to 2027-09-30). Add QMS staffing, internal audits, certification surveillance, post-market surveillance, complaint handling and cybersecurity as annual USD. Spread the sum over expected reads. *Check:* the overhead has a USD per year line and a per-read figure at three volumes.
9. **R&D credit and §174A, after tax.** Qualified research expenses = in-house wages for qualified services + 65% of contract research. Alternative simplified credit = 14% × (QRE − 50% × average QRE of the prior 3 years). Production reviewer labour and post-launch operation are generally not qualified research (research after commercial production is excluded). If the credit is taken in full, the §174A deduction is reduced by the credit (§280C(c)(1)); the reduced-credit election multiplies the credit by (1 − the §11(b) rate) instead. Show the credit per read in the after-tax view only. *Check:* QRE support is project-level; route the study to `rd-expensing-and-credit`.
10. **Recommend.** One recommendation: price lines to keep, reprice or retire; reviewer-cost levers (pre-screening, case-mix fences, tooling); a stated confidence; the trigger (reviewer cost per read above R_max for two months) that reopens it. *Check:* the verdict states the margin range and the kill condition.

## Decision rules & thresholds

| Reviewer cost per read | Condition | Action |
|---|---|---|
| ≤ R_max for every price line | All lines clear the CM floor | Keep prices; monitor drift monthly |
| Between R_max of the lowest and highest price line | Some lines under the floor | Raise or fence the failing lines (quantity band, case-mix fence, minimum commit); do not discount to win volume |
| > R_max of the list price | List price itself fails | Reprice (required price formula), cut review rate with a validated automation step, or stop selling to the segment |
| Rising 15% or more for 2 months | Drift | Root-cause by customer (image quality, case mix); open a data-quality remediation with the customer |
| GPU utilisation < 50% | Fixed cost per read doubles | Resize the commitment or add volume before adding price lines |
| Regulated overhead per read > 10% of price `[Est]` | Volume too low for the regulatory burden | Raise the volume threshold for new sites or pool overhead in the rails fee |
| Capitalised software > 25% of annual R&D spend `[Est]` | Capitalisation policy is carrying earnings | Audit committee review of the policy memo |
| CM below 0 at the high end for a price line | Loss-making line | Stop or reprice at the next renewal; add a repricing clause now |

## Formulas

- **Model API cost per unit** = (input tokens × input price + output tokens × output price) ÷ 1,000,000.
- **Hosting cost per unit** = monthly GPU cost ÷ monthly units (fixed cost; show at 0.5×, 1×, 1.5× volume).
- **Reviewer cost per read** = review rate × minutes per reviewed read × loaded cost per minute.
- **QA cost per read** = sample rate × QA minutes × QA cost per minute.
- **CM per read** = price − (API + hosting + reviewer + QA + support); **CM %** = CM ÷ price.
- **R_max** = (1 − m) × price − other variable cost. **Required price** = (R + other variable cost) ÷ (1 − m).
- **Gross margin (GAAP-style)** = CM − capitalised software amortisation per read. **Operating contribution** = gross margin − annual regulated overhead ÷ annual reads.
- **ASC credit** = 14% × (QRE − 50% × average prior-3-year QRE). **Reduced credit** = credit × (1 − 21%).
- **Rule of three sampling** (for QA): zero errors in n items supports an error rate below 3 ÷ n at 95% confidence (approximate).

**Worked example** `[Calc]`. A per-read AI interpretation service. All inputs hypothetical `[Est]`, USD, FY2027 run rate, 24,000 reads per month (288,000 per year).

| Component per read | Calculation | USD per read |
|---|---|---|
| Model API | (12,000 × 3.00 + 1,500 × 15.00) ÷ 1,000,000 = 0.0360 + 0.0225 | 0.06 (0.0585) |
| GPU hosting | 4,320 per month (USD 6.00 × 720 hours) ÷ 24,000 reads | 0.18 |
| QA sampling | 3% × 5 minutes × 3.00 per minute | 0.45 |
| Support and ops | tickets and fixed site support, `[Est]` | 0.25 |
| **Other variable cost** | 0.0585 + 0.18 + 0.45 + 0.25 | **0.94 (0.9385)** |
| Reviewer, low case | 25% × 3.0 minutes × 2.00 per minute | **1.50** |
| Reviewer, high case | 60% × 7.5 minutes × 2.00 per minute | **9.00** |

| Price line | Price USD | Variable cost low / high | CM USD low / high | CM % low / high | R_max at 40% CM |
|---|---|---|---|---|---|
| Standard read | 12.00 | 2.44 / 9.94 | 9.56 / 2.06 | 79.7 / 17.2 | 6.26 |
| Volume-band read | 9.50 | 2.44 / 9.94 | 7.06 / −0.44 | 74.3 / −4.6 | 4.76 |
| Wholesale or channel read | 7.50 | 2.44 / 9.94 | 5.06 / −2.44 | 67.5 / −32.5 | 3.56 |

At USD 9.00 of reviewer cost, no line meets a 40% CM floor. The price needed is (9.00 + 0.94) ÷ 0.60 = **USD 16.56**. With a mix of 50% standard, 30% volume-band and 20% wholesale reads, the average price is 6.00 + 2.85 + 1.50 = **USD 10.35**; blended CM is USD 7.91 (76.4%) at the low case and **USD 0.41 (4.0%)** at the high case. Reviewer cost sensitivity at USD 12.00: USD 1.50 → 79.7%; 3.00 → 67.2%; 4.50 → 54.7%; 6.00 → 42.2%; 9.00 → 17.2%.

*Cost-to-serve by customer* (1,000 reads per site-month; rails fee USD 1,200; site fixed support USD 600): Customer A (low case) revenue 1,200 + 1,000 × 12.00 = USD 13,200; variable cost 1,000 × 2.44 = USD 2,438.50; CM after site support = 13,200 − 2,438.50 − 600 = **USD 10,161.50 (77.0%)**. Customer B (high case) variable cost 1,000 × 9.94 = USD 9,938.50; CM = 13,200 − 9,938.50 − 600 = **USD 2,661.50 (20.2%)**. At the same price, Customer A earns 3.8 times Customer B's CM.

*Bridge at the USD 12.00 price*: contribution margin USD 9.56 (low) / 2.06 (high). Capitalised development USD 900,000 over 3 years = USD 300,000 per year = USD 1.04 per read; gross margin USD 8.52 (71.0%) / USD 1.02 (8.5%). Regulated overhead: QMS program USD 420,000 per year `[Est]` + FY2027 establishment fee USD 13,785 + one 510(k) fee USD 28,653 spread over 3 years `[Est]` (USD 9,551) = USD 443,336 per year = **USD 1.54 per read**; operating contribution USD 6.98 (58.2%) / **−USD 0.52 (−4.3%)**. At a quarter of the volume (6,000 reads per month) the same overhead is USD 6.16 per read.

*R&D credit, after tax* (federal only, C corporation): QRE = wages USD 1,800,000 + 65% × contract research USD 400,000 (USD 260,000) = USD 2,060,000. Prior 3-year average QRE USD 1,400,000, so base = 50% × 1,400,000 = USD 700,000 and excess = USD 1,360,000. ASC credit = 14% × 1,360,000 = **USD 190,400**, which is USD 0.66 per read. Full credit with the deduction reduced: net cash benefit = 190,400 − 21% × 190,400 (USD 39,984) = **USD 150,416**. Reduced-credit election: 190,400 × (1 − 0.21) = USD 150,416. Same cash; choose by timing and NOLs. Book-tax: capitalised USD 900,000 book vs. USD 900,000 expensed under §174A: year-1 deferred tax liability = (900,000 − 300,000) × 21% = USD 126,000.

## Deliverable

1. **Verdict first:** `Contribution margin on the standard read is USD 9.56 (79.7%) at USD 1.50 of reviewer cost and USD 2.06 (17.2%) at USD 9.00; the volume-band and wholesale lines are negative at USD 9.00 (−4.6%, −32.5%). Break-even reviewer cost for a 40% CM is USD 6.26 / 4.76 / 3.56. Operating contribution after capitalised software and regulated overhead is USD 6.98 (58.2%) / −USD 0.52 (−4.3%). Confidence 60% that reviewer cost stays inside USD 1.50-6.00 for 80% of reads; revisit when reviewer cost exceeds USD 4.76 for two months.`
2. **Cost stack table:** component | formula | low | high | tag | source.
3. **Margin table by price line** at low and high reviewer cost, with R_max and required price.
4. **Customer cost-to-serve table:** customer | reads | revenue | variable cost | site cost | CM USD and %.
5. **Bridge:** CM → gross margin → operating contribution, per read and per year.
6. **After-tax panel:** credit, §174A, deferred tax, shown separately from COGS.
7. **Regulated overhead schedule** with fee rates, effective dates and per-read at three volumes.
8. **Levers and triggers:** reviewer-cost levers ranked by USD per read, owner, date; kill condition.
9. **Not checked:** regulatory classification, state taxes, sales-tax on the service, vendor price changes, revenue-recognition effect of credits. Status `proposed`.

## Red flags

- A single blended reviewer cost; no p90 minutes by segment.
- Inference cost presented as the whole COGS of a supervised service.
- GPU cost spread over forecast volume, with utilisation below 50% on current volume.
- Margin quoted before amortisation of capitalised software or before regulated overhead.
- R&D credit netted against COGS or gross margin.
- A price line that is negative at the high end of the reviewer range.
- QMS or fee costs missing for a service that is, or may be, a regulated device.
- Customer-level margins that differ more than 3× with no contract mechanism to reprice.
- Fee rates quoted for the wrong fiscal year (the FY2026 rates ended 2026-09-30).

## Common mistakes

- Using average handling time instead of p90 for the high case.
- Treating a falling token price as margin expansion while review minutes rise.
- Capitalising development that has not passed the capitalisation criteria, to hold gross margin.
- Assuming the reduced-credit election and the full credit differ in cash when the deduction is immediate (they match at the 21% rate; timing and loss positions differ).
- Counting reviewer labour as qualified research.
- Allocating fixed regulatory cost to the first customers only.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Monthly | Cost per read by component, reviewer cost by customer, GPU utilisation, drift triggers | FP&A; CFO |
| Quarterly | Margin by price line, bridge, regulated overhead vs plan, credit estimate | CFO; product |
| Annually (and each October) | Fee rates and QMS budget; capitalisation review; credit study | CFO; regulatory counsel; auditor |
| On a trigger | Reviewer cost above R_max for two months; vendor price change of 15% or more | CFO; deal desk |

## Sources

- IRC §41(a)(1), (b)(2)(A)(i), (b)(3)(A), (c)(4)(A), (d)(1)(A), (d)(2)(B), (d)(4)(A); §174A(a)-(d) (added by P.L. 119-21 §70302; domestic research expenditures, tax years beginning after 2024); §280C(c); §11(b). Release point 119-154 (2026-12-02).
- 21 CFR 820.1 and 820.7 (eCFR 2026-12-01); 89 FR 7496 (2024-02-02), Quality System Regulation amendments, effective 2026-02-02.
- FDA, "Medical Device User Fee Rates for Fiscal Year 2026", FR Doc. 2025-14412 (2025-07-30): 510(k) USD 26,067, small business USD 6,517, through 2026-09-30. Current notice: "Medical Device User Fee Rates for Fiscal Year 2027", FR Doc. 2026-15335 (2026-07-30): 510(k) USD 28,653, small business USD 7,163, establishment registration USD 13,785, from 2026-10-01.
- FASB ASC 350-40 and ASU 2025-06: [unverified at primary source: FASB ASC is login-only and fasb.org returned HTTP 403]. See the ASC 350-40 reference file inside the technical-accounting-memo skill.
- Verification log: `verification/spinout-ai-results.jsonl`. Model: `references/ai-margin-model.md`. Verify current as of 2026-12-08.

## Related

`ai-and-usage-based-pricing` (rate card, floors, architecture), `healthcare-pricing-and-reimbursement` (reimbursement anchor, AKS, FMV gates), `customer-product-profitability` (cost-to-serve from the GL), `rd-expensing-and-credit`, `technical-accounting-memo`.
