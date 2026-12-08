---
name: intercompany-transfer-pricing
description: >-
  Designs and documents intercompany charges inside a holdco or multi-entity group: management fees, shared-service
  allocations, intercompany loans, rent and IP licenses, supported under IRC section 482 and Reg. 1.482-9 (services
  cost method vs cost-plus), section 7872 and AFR for loans, section 6662(e) penalty protection, and state add-back
  and combined-reporting risk. Use when a user says "management fee", "intercompany charge", "cost allocation
  between entities", "intercompany loan interest", "section 482", "transfer pricing", "constructive dividend".
  Not for consolidation eliminations (holdco-consolidation-pack), purchase accounting (purchase-price-allocation),
  state nexus (state-income-tax-nexus) or distributions policy (distributions-and-payout-policy).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, holdco-operating-model, state-income-tax-nexus, year-end-tax-close]
  feeds: [holdco-consolidation-pack, income-tax-provision, quality-of-earnings, distributions-and-payout-policy, tax-controversy-and-risk]
---

# Intercompany Transfer Pricing

Produces the intercompany agreement set, the annual charge calculation with its allocation key, the arm's-length support file and the state-risk memo for a group of related entities. Audience: CFO and CPA, plus lenders and acquirers who read intercompany charges as EBITDA adjustments (route to `quality-of-earnings`) and the IRS and state auditors who test them.

Governing principle: **a charge between related parties must be supported by a service actually rendered, a documented allocation, and a price within the arm's-length range.** Related-party charges that fail any element are recharacterized: a management fee can become a nondeductible constructive dividend (C-corp) or a disallowed deduction, and interest below the AFR is imputed (§7872). The documentation must exist when the return is filed (Reg. §1.6662-6(d)(2)(iii)(A)).

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to related-party charges. The skill is the tax lens, so the bullets give the cash and value consequence of each charge; no separate tax bullet.

- **A charge moves cash and tax between entities; ask who ends up paying.** For pass-through owners a fee or interest shifts income between returns, and a disallowed charge turns into a constructive distribution with a tax cost on someone; show the after-tax effect at each entity and at the owner, not only the group. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Lenders and buyers re-read your charges.** A lender caps affiliate payments and a buyer adds back fees it will not keep; present EBITDA before and after the charge so the quality of earnings review does not find the gap first. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#refusing-fraudulent-addbacks))
- **Service actually rendered is the test, not the invoice.** Keep time or driver records for the major recipient entities; a fee to an owner-related entity with no services is a stop-payment item, and an overhead key that drifts with revenue mix will push cost onto the healthiest entity. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#group-controls-cash-the-business-owns-cashflow))
- **Settlement is cash discipline.** Unsettled intercompany balances become hidden funding; track age, settle at least quarterly or paper them as notes, and keep the lender's restricted-payments test in view when a charge moves cash upstream. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))
- **Second-order: a change in allocation key changes the opco's reported margin.** A new key shifts reported profit, bonus pools and possibly an earnout base; test who is paid on the entity margin before changing it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Documentation exists at filing, owned by one person.** Name the preparer and approver of the support file and set the date it must exist by; the file written after an inquiry is the weakest position. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#post-acquisition-control-relationship-led-central-standards-local-execution))

## When to use / when not

| Use | Route instead |
|---|---|
| Holdco charges management fee to operating companies | Eliminating the charge in consolidated financials → `holdco-consolidation-pack` |
| Shared HR/finance/IT cost pool allocation | Sub-level operating model design → `holdco-operating-model` |
| Loan from owner or sister company | Third-party debt selection → `debt-financing-selector` |
| Intercompany rent, IP license, royalty | Valuation of IP in an M&A deal → `purchase-price-allocation` |
| State addback or combined reporting question | Nexus and apportionment → `state-income-tax-nexus` |
| Fee flows to the owner's separate LLC | Owner pay / distribution design → `s-corp-owner-compensation`, `distributions-and-payout-policy` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Ownership chart with percentages and tax classification (C, S, partnership, disregarded, QSub), states, controlled group status | Cap table, Carta, returns | Yes | STOP. |
| Description of each service, who performs it, who benefits, time records or headcount | Operations, HR | Yes | STOP. A charge without a service is not supportable. |
| Cost pool by entity (payroll, benefits, software, rent, professional fees), actual FY | GL, `close:close` | Yes | STOP. |
| Allocation key data: revenue, headcount, time, assets, transactions by entity | GL, HRIS | Yes | Ask which key is used today; if none, STOP and propose one. |
| Existing intercompany agreements, notes, rent leases | Legal | Yes | List as missing; draft proposed agreements. |
| AFR table for the loan date and term; third-party borrowing rate evidence | IRS Rev. Rul. (monthly), bank quotes | Yes for loans | STOP for loan section. |
| State returns and combined reporting elections | CPA | Yes | List unknown. |

## Procedure

**Model routing:** Steps 1, 3 and 6 (flow mapping, allocation arithmetic, schedule building) are mechanical: Haiku/script. Steps 2, 4, 5 and 7 need judgment and stay with the top model.

1. **Map every intercompany flow** for the year: fees, shared costs, loans (balance, rate, term), rent, royalties, product transfers, shared payroll (common paymaster §3121(s)), guarantees. Tie each flow to a GL account on each side. *Check:* the payable on one entity equals the receivable on the other to the dollar (unreconciled differences are listed, never netted).
2. **Classify each service** under Reg. §1.482-9: (a) **services cost method (SCM)**, charge at cost with no markup (Reg. §1.482-9(b)), available when the service is a "covered service" (a specified covered service, or a low-margin covered service whose median comparable markup on total services costs is 7% or less, §1.482-9(b)(3)(ii)) and is not an excluded activity (manufacturing, production, extraction, construction, reselling and distribution, R&D, engineering or scientific, financial transactions, insurance; §1.482-9(b)(4)) and the business judgment rule applies (§1.482-9(b)(5)); (b) **cost-plus** (Reg. §1.482-9(e)) with a markup from comparables for non-routine services (typical practitioner range 5% to 10%, [Est]; support with benchmarking); (c) **comparable uncontrolled services price (CUSP)** (Reg. §1.482-9(c)) or other specified methods. Also apply the **benefit test** (Reg. §1.482-9(l)(3)): a charge is allowed only for activities that provide a reasonably identifiable benefit; no charge for shareholder activities or duplicative services. *Check:* each service has a method and a citation.
3. **Compute the allocation.** Allocation keys must reflect benefit and be applied consistently: revenue or headcount for general overhead, time records for specialist services, transactions for AP/AR. Direct-charge what can be directly charged; allocate only the indirect pool. *Check:* allocations sum to 100.0% of the pool and the pool ties to the GL.
4. **Intercompany loans.** Written note, stated rate, maturity, repayment schedule, actual payments. Interest at least the **applicable federal rate (AFR)** for the term and compounding period at origination (§7872; Reg. §1.482-2(a)(2)(iii)(B) safe harbor: a rate from 100% to 130% of the AFR for the loan term is the safe haven; it does not apply if the lender regularly makes loans to unrelated parties or the loan is not in U.S. dollars, §1.482-2(a)(2)(iii)(D), (E)). Book interest income and expense, issue Form 1099-INT where required for related individuals, and track §163(j) and interest-tracing consequences (route to `year-end-tax-close`). *Check:* note on file, payments traced, rate vs AFR table for the origination month.
5. **Documentation and penalty protection.** Contemporaneous documentation (existing when the return is filed, supplied within 30 days of request): business description, organizational structure, method selected and why, alternatives considered, comparables, economic analysis. It protects against §6662(e) penalties: 20% for a substantial valuation misstatement (price 200% or more, or 50% or less, of the arm's-length price, or net §482 adjustment above the lesser of USD 5M or 10% of gross receipts; §6662(e)(1)(B)) and 40% for a gross misstatement (400%/25%, or USD 20M or 20% of gross receipts; §6662(h)(2)(A)). A memo with functional analysis and benchmarking is required for large or contested charges; a one-page agreement plus cost schedule suffices for small SCM charges. *Check:* documentation index with dates; signed agreements dated before the service year.
6. **Tax-classification overlay.** Disregarded entities and S-corp/QSub: charges between them are disregarded for federal income tax (§1361(b)(3)(A); Reg. §301.7701-2(c)(2)(i)) but can matter for state (separate-entity states), payroll (common paymaster) and sales tax. Consolidated C-corp group: intercompany items are deferred and matched (Reg. §1.1502-13); a tax sharing agreement allocates liability. Partnerships: charges to partners can be guaranteed payments or §707(a) transactions (route to CPA). *Check:* each entity pair has a federal and a state treatment.
7. **State and leakage review.** Separate-entity states with related-party interest/royalty add-back statutes (e.g., NJ, MA, GA, others [unverified at primary source: state statutes and DOR sites not reachable]) disallow deductions unless an exception applies (unrelated-party conduit, arm's-length, taxed in another state). Combined-reporting states eliminate the charge. Check for tax leakage: unreimbursed expenses, owner-level transactions, constructive dividends in C-corps, management fees to an owner-controlled entity without services. *Check:* a state memo lists add-back status per charge.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Routine back-office service, median comparable markup <= 7% | SCM at cost, no markup |
| Specialized or value-adding service | Cost-plus with benchmarked markup (document range) |
| Charge without time records or driver data | Use headcount/revenue key; document why |
| Loan rate < AFR for term | Imputed interest under §7872; adjust rate or accept imputation |
| Loan with no written note, no payments for 2+ years | Risk of recharacterization as equity/capital contribution |
| Fee to an entity owned by the owner with no services | Disallow and treat as constructive distribution; stop the payments |
| Transfer price off by 200% (or 50%) of arm's-length | §6662(e) 20% penalty exposure; 400%/25% => 40% |
| Consolidated C-corp group, no tax sharing agreement | Draft one (separate-return or percentage method) |
| Gross receipts of controlled group near USD 32M | Aggregate for §448(c) and §163(j) tests (USD 32M for 2026, Rev. Proc. 2025-32 §4.30) |

## Formulas

- **Allocation to entity i** = cost pool x (key_i / sum of keys).
- **SCM charge** = total cost of the service (direct + indirect, excluding stock-based comp inclusion rules per Reg. §1.482-9(j)) with no markup. **Cost-plus** = cost x (1 + markup).
- **Interest for the year** = principal x rate (per compounding period). **Foregone interest (§7872(e)(2))** = principal x (AFR - stated rate) when stated rate < AFR.
- **Penalty exposure (§6662(e))** = understatement of tax x 20% (or 40%).

**Worked example** [Calc]: Holdco shared-service pool USD 1,200,000 (finance, HR, IT, executive time spent on subsidiaries, after removing USD 150,000 of shareholder/stewardship cost). Revenue: Sub A USD 60M, Sub B USD 30M, Sub C USD 10M.

| Item | Amount |
|---|---|
| Pool before exclusions | 1,200,000 |
| Less shareholder activities | (150,000) |
| Chargeable pool | **1,050,000** |
| Allocation by revenue: A 60% / B 30% / C 10% | 630,000 / 315,000 / 105,000 |
| Check | 630,000 + 315,000 + 105,000 = 1,050,000 |
| SCM (at cost) vs cost-plus 5% | 1,050,000 vs 1,102,500 |
| If cost-plus 5% were applied and benchmarking supported only SCM | Excess 52,500 deduction at risk; at 21% federal = USD 11,025 tax plus state |

Intercompany loan: USD 2,000,000 at 3.00% stated rate when the applicable AFR is 4.20% (illustrative, not a current AFR; use the Rev. Rul. for the origination month). Foregone interest = 2,000,000 x (4.20% - 3.00%) = **USD 24,000** a year of imputed interest under §7872 (treated as paid and, for a gift/compensation/dividend loan, recharacterized per the loan type).

## Related-party sales of depreciable property and family loans (IRC §§1239, 7872)

Added 2026-12-08 from the tax strategy atlas (entries 57, 76); quotes verified and logged in `verification/wealth-results.jsonl`.

- **§1239 ordinary-income trap.** "Any gain recognized to the transferor shall be treated as ordinary income if such property is, in the hands of the transferee, of a character which is subject to the allowance for depreciation" (§1239(a)). It applies automatically between a person and a "controlled entity", for example a corporation "more than 50 percent of the value of the outstanding stock of which is owned (directly or indirectly) by or for such person" (§1239(c)(1)(A)). Loss on the same sale is separately disallowed under §267(a)(1), and §453(g) applies the same logic to installment sales.
- **Worked example [Calc].** Owner sells a building (not the land) with USD 400,000 of gain to a wholly owned LLC taxed as a corporation: ordinary at 37% = USD 148,000 versus 20% capital gain = USD 80,000; extra tax USD 68,000. Land and non-depreciable property are outside the rule.
- **When it bites.** Owners moving real estate or equipment into a new management or operating entity (see the management-fee steps above). Fix before closing: lease instead of sell, or sell to an unrelated party.
- **Family and shareholder loans (§7872).** A below-market gift loan is treated as if the forgone interest were "transferred from the lender to the borrower, and (B) retransferred by the borrower to the lender as interest" (§7872(a)(1)). The same section covers "any below-market loan directly or indirectly between a corporation and any shareholder of such corporation" (§7872(c)(1)(C)). Gift loans between individuals carry a "$10,000 de minimis exception" (§7872(c)(2)(A)), and for loans that do not exceed USD 100,000 the interest treated as received is capped at the borrower's net investment income (§7872(d)(1)).
- **Family example [Calc].** USD 1,000,000 loan to an adult child at an assumed 4% AFR [Est] versus 0%: at 0% the forgone USD 40,000 a year is a gift and income to the lender; at the AFR there is no gift and USD 40,000 is interest income to the lender. Use the AFR for the loan month and term (monthly IRS revenue ruling; the December 2026 rate was not fetched).
- **Substantiation file.** Appraisals and sale documents; related-party analysis; signed note, payment history and AFR table for the loan month.
- **Tier.** CORE (trap avoidance). Loans never repaid or forgiven are gifts; forgiven notes can create income to the borrower. Estate and gift consequences: `owner-wealth-and-estate-planning`.
- *Check:* no depreciable asset sold to a controlled entity without a §1239 computation; every shareholder or family loan has a note at no less than the AFR and interest actually paid.

## Deliverable

1. **Verdict line:** `Intercompany charges TY2026: USD 1.05M chargeable pool allocated across 3 subs (USD 630K / 315K / 105K); SCM supportable; 1 loan below AFR (USD 24K imputed interest); 1 management fee to owner LLC unsupported (USD 180K at risk).`
2. **Flow map** and **charge schedule** with method, key, amount, support reference.
3. **Agreements** (proposed drafts): services agreement, loan note, lease; each dated before the period.
4. **Documentation index** and benchmarking file where required.
5. **State add-back memo** and **journal entries** (proposed) for true-ups and eliminations.
6. **Not checked:** foreign affiliates (Forms 5471/5472, Reg. §1.6038A are out of scope), withholding on foreign payments (Form 1042).

## Red flags

- Management fee from an S-corp to the owner's other LLC with no services.
- Fees that vary year to year with the operating company's profit rather than costs.
- Loans at 0% to a related partnership with no note.
- No tax sharing agreement in a consolidated group.
- Payments to a foreign affiliate with no Form 1042 withholding.
- Allocation key changed year over year to push income into a low-tax state.
- Intercompany balances that never settle (equity in substance).

## Common mistakes

- Marking up shareholder/stewardship activities (benefit test fails).
- Using headcount as the key when revenue drives the benefit, or the reverse, without a note.
- Dating the agreement after the year it covers.
- Forgetting that §448(c) and §163(j) gross-receipts tests aggregate controlled groups.
- Ignoring state add-back statutes because the federal return is clean.

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Before the year starts | Agreements and pool budget | CFO; counsel drafts |
| Quarterly | True-up fee to actual cost; reconcile balances | Controller |
| Year-end | Final allocation, documentation file | CFO signs; CPA reviews |
| New entity or acquisition | Flow map and agreements within 60 days | CFO |

## Sources

- IRC §482, §7872, §6662(e)(1)(B), (h)(2)(A), §1504, §3121(s), §448(c); Reg. §1.482-1, §1.482-2(a)(2)(iii), §1.482-9(b), (j), (k), (l), §1.6662-6(d), §1.1502-13; Rev. Proc. 2025-32 §4.30; IRS Applicable Federal Rate Revenue Rulings (monthly).
- Research `02-tax.md` §2.18. The SCM 7% test and the §6662(e) thresholds were verified 2026-12-08 against eCFR and the Code. See `references/rates-2026.md`.
