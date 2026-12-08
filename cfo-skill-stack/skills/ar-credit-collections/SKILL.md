---
name: ar-credit-collections
description: >-
  Designs and audits the order-to-cash side of working capital: credit policy and limits, invoice-latency fixes,
  dunning cadence, dispute handling, DSO (simple and countback), best-possible DSO, average days delinquent, CEI,
  concentration limits, and the CECL allowance. Use when a user says "DSO is climbing", "collections", "credit policy",
  "past-due AR", "customer won't pay", "CEI", "best possible DSO", "credit limit", "bad debt reserve", or "AR aging".
  Not for writing the collection emails themselves (route to small-business:invoice-chase), the whole cash conversion
  cycle (working-capital-diagnostic), or ABL eligibility (abl-borrowing-base).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, working-capital-diagnostic, close:reconcile, small-business:invoice-chase]
  feeds: [working-capital-diagnostic, abl-borrowing-base, cash-flow-model-builder, quality-of-earnings, board-pack-builder, sales-comp-margin-design]
---

# AR, Credit & Collections

Produces the credit policy, the collections cadence SOP, the AR dashboard (DSO, countback DSO, best-possible DSO, CEI, aging, top delinquent), and the bad-debt reserve memo. Audience: CFO, controller, sales leadership, lender (AR quality drives the borrowing base), and the auditor (allowance under ASC 326). [unverified at primary source: fasb.org not reachable from this environment]

The governing principle: **separate the part of DSO that is terms from the part that is delinquency.** Best-possible DSO is what DSO would be if every customer paid exactly on terms; the gap to actual DSO is Average Days Delinquent, and it is the only part collections work can close. The rest is a terms or invoicing decision.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to credit and collections. Lenses firing by default: cash and capital, value (terms as price), tax (bad-debt timing), people, risk.

- **Value lens: credit terms are a price concession.** Net 60 granted to close a deal costs about the invoice amount times 60/365 times the cost of funds, plus the extra delinquency that long terms attract; put that cost on the deal sheet so sales sees terms as discount, and route the pocket-price view to `pocket-price-waterfall`. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker); [FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Diagnose a late payer before acting on the account.** One slow customer is a diagnosis, not a trend: separate a dispute (fix the process or the invoice), a cash-strapped customer (credit risk, tighten) and a customer who simply pays last (a terms conversation) before any hold or write-off. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#single-late-paying-customer-diagnosis); [FW](../../resources/secret-cfo/FRAMEWORKS.md#dispute-driven-overdue-receivables-diagnosis))
- **Count the volume a tighter limit costs.** A credit hold on a repeat offender saves bad-debt risk but loses the contribution on the orders stopped; compare contribution lost to the expected loss avoided before applying a hold to a top-10 account. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions))
- **Sales owns the receivable until it is cash.** Commission paid on invoice date rewards loose terms and late invoicing disputes; pay or claw back on collected cash, and name the account owner on every top-10 balance in the promise-to-pay tracker. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#sales-commission-design-from-the-sales-model); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid))
- **An allowance change is policy, not performance.** A reserve build or release moves profit with no cash; the flux note must say whether a change in collections or a change in the loss-rate matrix drove it, and a release that lifts a covenant quarter is shown separately to the lender. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf); [FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check))
- **Tax lens: book reserve and tax deduction differ in timing.** The allowance reduces book income when booked, while the tax deduction follows a different test; ask who bears the difference (deferred tax, entity), and whether a write-off or recovery has a state sales-tax consequence. Route to `income-tax-provision` and `sales-use-tax-compliance`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))

## When to use / when not

| Use | Route instead |
|---|---|
| DSO trending up; past-due balances growing | Full CCC and cash-unlock sizing → `working-capital-diagnostic` |
| Writing or revising credit policy, limits, terms by risk tier | Drafting reminder and demand emails, call scripts → `small-business:invoice-chase` |
| Setting dunning cadence and escalation rules | Borrowing base eligibility, concentration and cross-aging → `abl-borrowing-base` |
| Allowance (CECL) review and write-off policy | Sales commission tied to collection → `sales-comp-margin-design` |
| Customer concentration and credit-insurance decision | Customer profitability and cost-to-serve → `customer-product-profitability` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| AR aging by customer and invoice: invoice date, due date, amount, open balance | ERP AR subledger | Yes | STOP. Aging buckets alone cannot compute best-possible DSO or terms-to-actual gap. |
| Monthly credit sales for 13 months | P&L / sales ledger | Yes | STOP. |
| Beginning and ending total AR and ending current (not past due) AR for the period | Subledger | Yes (CEI, BPDSO) | STOP for those metrics only; compute DSO and aging. |
| Customer terms master (contract terms vs system terms) | Contracts, ERP | Yes | Flag: terms-to-actual gap cannot be computed; use system terms and say so. |
| Payment history by customer (invoice date to paid date) | Cash application | Yes for terms-to-actual | Compute from aging snapshots across 3 month-ends and label `[Est]`. |
| Dispute and credit-memo log with reason codes | Billing/AR | Preferred | Note that root cause of disputes could not be assessed. |
| Existing credit policy, approval matrix | Client | Optional | Draft from scratch using the template in `references/credit-policy-template.md`. |
| Allowance methodology and prior-year loss history | Auditor workpapers, GL | Yes for the reserve memo | STOP the reserve memo. |
| Factoring / sold AR | Debt schedule | Yes if any | Ask. Metrics must be computed on gross receivables including those sold. |

## Procedure

**Model routing:** Steps 1-3 and the dashboard refresh are mechanical (aging pulls, bucket math, DSO/CEI formulas): Haiku subagent or script. Steps 4-9 (policy design, limit decisions, escalation, reserve judgment) need the top model. Email drafts go to `small-business:invoice-chase`.

1. **Reconcile the aging to the GL.** Subledger total = GL AR control account, less unapplied cash shown separately. *Check:* difference ≤ USD 1; unapplied cash and credit memos listed with dates. If not reconciled, stop and route the difference to `close:reconcile`; never plug.
2. **Compute the metric set** (Formulas): simple DSO, countback DSO, best-possible DSO, average days delinquent, CEI, past-due %, >60 and >90 % of AR, top-10 customer share of AR. *Check:* DSO − BPDSO = ADD; buckets sum to total AR.
3. **Split delinquency from terms.** For each customer with balance over the materiality threshold (default: 1% of AR or USD 10K, whichever is larger): terms days, average actual days-to-pay, gap, USD weighted. Rank by balance × days beyond terms. *Check:* the ranked list covers ≥80% of past-due USD.
4. **Diagnose invoice latency.** Delivery/milestone date to invoice-sent date, by billing owner. Every day of latency is a day of DSO. Also check first-time-right: wrong PO, wrong bill-to, missing portal upload. Target invoice within 1 business day of delivery/milestone (practitioner standard `[Est]`). *Check:* latency measured on a sample ≥50 invoices or all if fewer.
5. **Set or audit credit policy** (template in `references/credit-policy-template.md`):
   - New-customer application: legal name, EIN, D-U-N-S, trade references, bank reference; personal guaranty for entities under USD 5M revenue or under 3 years old.
   - Bureau score (D&B, Experian Business, Creditsafe) plus financials for exposure above the review threshold.
   - Limits: tiered. Common sizing rules `[Est]`: limit ≤ 10% of customer net worth, or ≤ 2× highest monthly purchases on a known account.
   - Terms by tier: prepay/COD for new high-risk; net 15-30 standard; longer terms only with an approval and a price for the float (carry cost × days).
   - Deposits and progress billing on projects: 20-50% deposit `[Est]`.
   - Stop-ship / service hold at 15-30 days past due or over limit, released only by controller.
   - Concentration cap: single customer ≤ 15-20% of AR or revenue unless insured `[Est]`.
   - Annual limit review; immediate review on a missed promise, a downgrade or a bounced payment.
   *Check:* each policy element has a named approver and a dollar or day trigger.
6. **Set the dunning cadence** (adjust to terms; illustrative defaults, `references/credit-policy-template.md`): T-5 invoice copy and friendly reminder; T+1 email; T+7 call by AR plus email to the customer's AP and the requester; T+15 second call, escalate to account owner; T+30 formal notice, order hold; T+45-60 demand letter, payment plan on a signed promissory note; T+90 agency or attorney, reserve ≥50%, write-off per policy with CFO approval. Weekly review of the top 10 balances; daily 15-minute huddle during a release plan. Escalate any customer with two broken promises. *Check:* every open invoice over 30 days has a logged next action and date.
7. **Run dispute management.** Reason codes (pricing, quantity, delivery, quality, duplicate, PO mismatch); 5-business-day resolution SLA; monthly root-cause review feeding billing fixes. Credit memos issued to close a collections dispute need a root-cause code. *Check:* disputed USD is carved out of collectible past-due so collectors are not chasing disputed items.
8. **Allowance (ASC 326-20, CECL).** Private companies adopted for fiscal years beginning after 15 Dec 2022. For trade receivables use an aging-based loss-rate matrix (or historical loss rate by bucket adjusted for current and forecast conditions). Verify whether the ASU 2025-05 practical expedient for current receivables is available to the client (verify current). Reconcile quarterly. For tax, a business bad-debt deduction requires worthlessness and a charge-off in the year (IRC §166(a); Treas. Reg. §1.166-2); the book allowance is not deductible. Route state sales-tax bad-debt refunds to `sales-use-tax-compliance`. *Check:* allowance = Σ(bucket balance × loss rate) plus specific reserves, tied to the GL. [unverified at primary source: fasb.org not reachable from this environment]
9. **Choose tools and levers**: e-invoice and AP-portal registration; payment links and ACH preferred; autopay enrollment target 30-50% of recurring customers `[Est]`; card acceptance with surcharge only where state law and card-network rules allow; late fees 1.0-1.5%/month where the contract and state usury/late-fee law permit. Early-pay discounts for customers only if their annualized cost (Formulas) is below your cost of capital. *Check:* each lever has a USD value = days × daily revenue.
10. **Staged hand-off.** Deliver the policy, SOP and dashboard as `proposed`. Do not change terms, place holds, send demand letters or write off balances without approval. Run `deliverable-tieout-review` on the dashboard before it goes to a lender or board.

## Decision rules & thresholds

| Condition | Reading | Action |
|---|---|---|
| CEI ≥ 90% | Good (practitioner convention `[Est]`) | Maintain cadence |
| CEI 80-90% | Acceptable | Tighten T+7 to T+30 steps |
| CEI < 80% | Weak | Weekly CFO review of top 10; consider hold on repeat offenders |
| ADD > 10 days | Delinquency drives DSO | Collections plan; sales owns relationship |
| BPDSO > terms + 10 days | Terms or invoicing issue | Fix latency and terms, not collectors |
| >60-day AR > 15% of total AR `[Est]` | Quality red flag | Reserve review; lender notice if covenant-linked |
| One customer > 25% of past-due AR | Concentration | Executive escalation; consider credit insurance or deposit |
| Two broken promises-to-pay | Customer risk | Hold orders; payment plan with signed note or deposit |
| Customer > 90 days past due | Likely impaired | Reserve ≥50% `[Est policy]`; agency/attorney; stop credit |
| Credit memo to settle a collection dispute without a reason code | Control gap | Block; require root cause |
| Collected on cash-flow forecast < 90% of plan for 2 weeks | Forecast risk | Re-base `cash-flow-model-builder` receipts curve |

## Formulas

- **Simple DSO** = Ending AR ÷ Credit sales in period × days in period (state the period: TTM × 365, or trailing 3 months × 91.25).
- **Countback DSO**: start with ending AR; subtract the most recent month's credit sales, counting that month's days; continue to prior months until AR is exhausted; the final partial month contributes (remaining AR ÷ that month's sales) × that month's days. Use for seasonal or growing/declining sales; simple DSO misstates both.
- **Best-possible DSO (BPDSO)** = Ending *current* (not yet due) AR ÷ Credit sales × days in period.
- **Average days delinquent (ADD)** = DSO − BPDSO.
- **CEI** = (Beginning AR + Credit sales − Ending total AR) ÷ (Beginning AR + Credit sales − Ending current AR) × 100.
- **Past-due %** = Past-due AR ÷ Total AR. **Concentration** = Largest customer AR ÷ Total AR.
- **Customer-discount annualized cost** (2/10 net 30 offered to customers) = d ÷ (1 − d) × 365 ÷ (net days − discount days) = 37.2% simple; see `ap-terms-and-early-pay` for compounded.
- **Cash unlock** = ΔDSO days × annual credit sales ÷ 365.
- **Allowance** = Σ(bucket balance × loss rate) + specific reserves.

**Worked example** (USD, Dec FY26) [Calc]:

| Item | Value |
|---|---|
| Credit sales: Nov 420,000 (31 d), Oct 380,000 (31 d), Sep 350,000 (30 d), Aug 300,000 (31 d) | |
| Ending AR | 900,000 |
| Countback | Nov: 900,000 − 420,000 = 480,000 left, 31 d; Oct: 480,000 − 380,000 = 100,000 left, 31 d; Sep: 100,000 ÷ 350,000 × 30 = 8.57 d. **Countback DSO = 70.6 days** |
| Simple 3-month DSO | 900,000 ÷ (420,000 + 380,000 + 350,000) × 92 = **72.0 days** (overstates because sales are rising) |
| CEI inputs (separate monthly period, 30 days) | Beginning AR 1,000,000; credit sales 1,200,000; ending AR 1,100,000; ending current AR 800,000 |
| CEI | (1,000,000 + 1,200,000 − 1,100,000) ÷ (1,000,000 + 1,200,000 − 800,000) = 1,100,000 ÷ 1,400,000 = **78.6%** |
| DSO / BPDSO / ADD | 1,100,000 ÷ 1,200,000 × 30 = 27.5; 800,000 ÷ 1,200,000 × 30 = 20.0; ADD = **7.5 days** |

Reading: CEI 78.6% is below the 80% line and USD 300K of the USD 1.10M balance (27.3%) is past due. Closing ADD by 7.5 days on annualized credit sales of USD 14.4M (1,200,000 × 12) frees 7.5 × 14,400,000 ÷ 365 = **USD 295,890** [Calc, assumes flat sales]. BPDSO of 20.0 days shows terms are not the issue; collections cadence is.

## Deliverable

1. **Verdict line first:**
   > `DSO 27.5 days (BPDSO 20.0; ADD 7.5), CEI 78.6%, December FY26. USD 300K (27.3%) of USD 1.10M AR is past due; closing ADD frees USD 296K. Binding cause: collections, not terms.`
2. **AR dashboard:** DSO, countback DSO, BPDSO, ADD, CEI, past-due %, >60 and >90 buckets, top-10 customers by balance and by days beyond terms, concentration, 13-month trend.
3. **Credit policy** (`proposed`): limits, tiers, approvals, holds, review cadence.
4. **Collections SOP:** cadence, owner per step, scripts index (drafting by `small-business:invoice-chase`), promise-to-pay tracker, dispute SLA.
5. **Allowance memo:** method, loss-rate matrix, specific reserves, tie to GL, ASC 326 disclosure support. [unverified at primary source: fasb.org not reachable from this environment]
6. **Action list:** customer, USD, days beyond terms, next action, owner, date.
7. **Not checked:** e.g., "Contract terms vs ERP terms not compared", "No payment history; pay-days estimated from 3 aging snapshots".
Files: `AR-Dashboard.xlsx` (formulas live) and `Credit-Policy-DRAFT.docx`. Labeled `proposed`. House style applies.

## Red flags

- AR >60 days over 15% of total; one customer over 25% of past-due AR.
- Unapplied cash balances growing: customers have paid, but DSO and aging are overstated and collectors chase paid invoices.
- Credit memos concentrated in the last week of the quarter or issued to close disputes with no reason code.
- Invoices sent to a generic or wrong contact; no PO on the invoice; portal not registered.
- Informal extended terms for big customers that are not in the contract or the terms master.
- Revenue recognized on unbilled work with no contract basis, leaving DSO looking low while WIP builds.
- Reserve unchanged while >90-day AR rises.
- Factored receivables excluded from DSO.

## Common mistakes

- Measuring collectors on DSO when the cause is invoicing latency or terms. Use ADD and CEI for collectors; DSO for the executive.
- Using simple DSO in a seasonal or fast-growing business; countback is the check.
- Letting sales own the relationship and the credit decision. Sales owns the relationship; AR owns process; the controller owns holds and limits.
- Offering a customer discount (2/10 net 30 costs 37.2% annualized) when the revolver costs 9%.
- Writing off for tax without evidence of worthlessness, or treating the book allowance as deductible.
- Applying the FDCPA to commercial debt (it covers consumer debt); state collection and licensing rules still apply to third-party agencies.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Daily during a release plan | Top-10 balance huddle (15 min) | AR lead |
| Weekly | AR meeting with sales; promise-to-pay review; dispute log | Controller |
| Monthly, BD8-10 | Dashboard, allowance roll-forward, concentration | Controller prepares; CFO reviews |
| Quarterly | Allowance reconcile; credit-limit review of top-20 | CFO; auditor reviews annually |
| Annual | Credit policy refresh; insurance quote; limit re-approval | CFO and CEO |

## Sources

- FASB ASU 2016-13 / ASC 326-20 (CECL); ASU 2019-10 (private-company effective date: fiscal years beginning after 15 Dec 2022); ASU 2025-05 practical expedient for current receivables: verify current at https://www.fasb.org. [unverified at primary source: fasb.org not reachable from this environment]
- IRC §166 and Treas. Reg. §1.166-2 (business bad debts): https://www.irs.gov
- CEI and best-possible DSO conventions: Credit Research Foundation / NACM industry definitions (formula as in Formulas; thresholds are practitioner convention `[Est]`).
- Credit insurers for concentration risk: Allianz Trade, Coface, Atradius (vendor information).
- Research corpus: `research/05-pricing-profit-wc.md` §2.12. Thresholds tagged `[Est]` are practitioner conventions in that research and were not independently verified.
