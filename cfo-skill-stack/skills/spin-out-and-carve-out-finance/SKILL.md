---
name: spin-out-and-carve-out-finance
description: >-
  Runs the finance workstream when a business or product line is carved out of a parent, including a nonprofit or
  medical-group parent into a for-profit: carve-out financial statements (SEC SAB Topic 1.B cost allocation, ASC 505-60
  spinoffs), shared-services allocation methods and TSA pricing, a fair-market-value file for the IP transfer (IRC §482,
  Reg. §§1.482-1, -4, -9, §1239 if related), equity issued to the parent, tax-free spin tests (§355 active business,
  device, 5-year rule, §355(e)) and nonprofit-parent limits (private benefit, inurement, §4958, UBIT §§511-513). Use when
  a user says "carve-out", "spin-out", "spin-off", "separate the product line", "TSA", "stand-alone costs", "IP
  transfer price", "equity for the parent". Includes the gates for a nonprofit parent that stays the spin-out's main customer. Not for the Form 990 file (nonprofit-finance-and-compliance), the deal
  tax model (ma-tax-structuring) or recurring management fees (intercompany-transfer-pricing).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, nonprofit-finance-and-compliance, intercompany-transfer-pricing, ma-tax-structuring, technical-accounting-memo, holdco-operating-model, lmm-valuation-and-normalization, equity-fundraising-playbook, qsbs-1202-planning, related-party-and-concentration, healthcare-entity-structuring, healthcare-pricing-and-reimbursement]
  feeds: [nonprofit-finance-and-compliance, healthcare-pricing-and-reimbursement, healthcare-entity-structuring, related-party-and-concentration, equity-fundraising-playbook, exit-readiness-program, income-tax-provision, board-pack-builder, tax-controversy-and-risk]
---

# Spin-Out and Carve-Out Finance

Produces the finance file for separating a business or product line from its parent: (1) carve-out financial statements with a documented cost-allocation method and a stand-alone cost estimate; (2) a shared-services map with allocation drivers, a TSA price and an exit date; (3) a fair-market-value (FMV) file for every asset moved, above all the IP; (4) the equity table (what the parent receives, who else holds shares, at what price); (5) a tax-structure screen (taxable transfer, §351 contribution or §355 distribution); and (6) for a nonprofit or medical-group parent, the private-benefit and referral gates. Audience: parent CFO and board, the spin-out's CEO and investors, auditors, tax and exempt-organization counsel. Governing rule: **every dollar that moves between parent and spin-out is priced as if the two were strangers, and the file proves it before the money moves.** This skill sizes and documents; counsel signs the legal conclusions.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to a separation. Lenses firing by default: value (IP price), tax, cash and capital (stand-alone cost, TSA), risk and controls (private benefit, referrals), stakeholders (parent board, investors, regulators).

- **Price the stranger's deal, not the family deal.** Cost-based IP prices and zero-markup service charges look generous to the spin-out and read as private benefit or an arm's length failure to an examiner. Build the FMV and TSA price from the stranger's alternative, and show the range. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging); [FW](../../resources/secret-cfo/FRAMEWORKS.md#three-lines-for-ethical-grey-zones))
- **Stand-alone cost is the real cost.** An allocated P&L flatters the spin-out when the parent's overhead was spread across a large base. Show the dis-synergy in USD per year, and fund it before the first investor sees margins. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#overhead-sized-to-the-sustainable-base))
- **Tax lens: pick the form first, then the price.** A transfer for cash is a sale, a transfer for stock may be a §351 contribution, and a distribution of subsidiary stock is §355 only if the parent has shareholders and the tests hold. A nonprofit has no shareholders, so §355 is usually not the path; the live questions are FMV, §4958 and UBIT. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Cash: the TSA is a bridge with a cliff.** Every TSA service has an end date and a replacement cost. Put the exit-date cash step-up in the 13-week model before signing. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#group-controls-cash-the-business-owns-cashflow))
- **Second-order effects, correlated.** An undervalued IP transfer, an insider-held cap table and a referral stream between parent and spin-out fail together, and each one raises the severity of the others. Size them as one exposure. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **One-way door: the transfer is hard to unwind.** After assignment, the parent has sold its option on the IP. Commit on conditions (valuation delivered, board approval of the price, funding closed), not on a launch date.

## When to use / when not

| Use | Route instead |
|---|---|
| Carve-out P&L, balance sheet and cost allocation for a line inside a parent | Form 990, 990-T, §4958 register, public support → `nonprofit-finance-and-compliance` |
| TSA scope, allocation drivers, stand-alone cost, dis-synergy | Recurring management fee or intercompany charge after the separation → `intercompany-transfer-pricing`, `holdco-operating-model` |
| IP transfer: FMV file, form of consideration, equity for the parent | Purchase accounting for a third-party deal → `purchase-price-allocation` |
| Tax-free spin screen, §351 vs sale vs §355 | Deal tax model, step-up, earn-out → `ma-tax-structuring` |
| Nonprofit or medical-group parent into a for-profit | Medicare price, AKS, Stark, MSO fees → `healthcare-pricing-and-reimbursement` |
| Investor-ready financials for the spin-out | The raise itself → `equity-fundraising-playbook`; ASC memo → `technical-accounting-memo` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Perimeter: what moves (people, IP, contracts, assets, liabilities, licences) and the effective date | Legal, parent CFO | Yes | STOP. No perimeter, no carve-out. |
| Parent type: nonprofit 501(c)(3), taxable C corporation, S corporation or partnership | Parent charter, Form 990 or tax return | Yes | STOP. The tax path depends on it. |
| Parent GL and cost-centre detail for 3 years (or since inception of the line): revenue, direct cost, shared-cost pools | NetSuite, QuickBooks, parent ERP | Yes | STOP the allocation. Do not estimate pools. |
| Allocation drivers per pool: revenue, headcount, square feet, usage logs, time records | HRIS, facilities, IT logs | Yes | Mark driver `[Est]` and list the evidence still needed. |
| Stand-alone cost quotes (controller, audit, IT, HR, insurance, lease) | Vendors, recruiters | Yes for the dis-synergy | Use a range from two quotes; never zero. |
| IP schedule: patents, applications, software, data, trademarks, know-how; development cost and status | Legal, engineering, parent R&D ledger | Yes | STOP the FMV file. |
| Projected revenue, margin and risk for the IP-bearing product (5 years) | Spin-out CEO plan, pilot data | Yes | Deliver the method and the sensitivity, label the value `[Est]`. |
| Cap table: parent, founders, investors, option pool; who is an officer, director or family member of the parent | Legal, Carta | Yes | STOP the equity step. |
| Referral or purchasing flows between parent and spin-out (patients, services, reads) | Parent operations | If healthcare | Assume yes and run `healthcare-pricing-and-reimbursement`. |

## Procedure

**Model routing:** Steps 2-4 and 6 (allocation, TSA price, IP value, equity table) are mechanical: script or Haiku subagent using `references/ip-fmv-and-allocation-model.md`. Steps 1, 5 and 7-10 (perimeter, tax form, nonprofit gates, memo) need the top model.

1. **Fix the perimeter and the decision.** List what moves and what stays, with the effective date. State the options as choices including "do not separate; license instead". Name the decider and approver (parent board, and for a nonprofit its independent members). *Check:* a one-page perimeter schedule exists and legal has agreed it.
2. **Build the carve-out income statement from direct costs first.** Start with revenue and costs specifically identified to the line. Then allocate shared pools. The SEC staff position, for registrants and as the best practice for any investor-grade carve-out, is that the statements should reflect all costs of doing business. *Check:* every parent cost pool is either specifically identified, allocated with a stated driver, or excluded with a written reason. [SEC SAB Topic 1.B, Q1]
3. **Choose the allocation method per pool, then disclose it.** Order of preference: specific identification; then a reasonable proportional driver tied to causation (headcount for HR, square feet for facilities, usage for IT, revenue only where no better driver exists); incremental cost only where the line adds cost the parent would not otherwise bear. SAB 1.B Q2 requires an explanation of the method and management's assertion that it is reasonable, and, where practicable, a stand-alone estimate when it differs materially. *Check:* the allocation table below reproduces to the dollar and each driver has evidence. [SEC SAB Topic 1.B, Q2]
4. **Compute the stand-alone cost and the dis-synergy.** Stand-alone cost = what the line would pay as an unaffiliated entity (quotes, not guesses). Dis-synergy = stand-alone cost − allocated cost. Add it to the plan as recurring cost from the TSA exit date. *Check:* the dis-synergy appears in the spin-out's plan and in the investor model.
5. **Tax: apply the on-ramp test.** Taxable parent with shareholders and a corporate sub: can §355 be met (control, distribution of all stock or control, device, active business both sides, 5-year history, business purpose, continuity), and is §355(e) tripped by a planned 50% financing or sale within the 4-year window? Nonprofit parent: §355 is generally unavailable because it needs a distribution to a shareholder with respect to its stock; route to sale, §351 contribution, or licence plus equity, and screen UBIT and §4958 (Step 9). *Check:* a one-page form memo states which on-ramp applies and who signs.
6. **Price the TSA.** For each shared service in the TSA list: scope, volume, term (default 6-12 months `[Est]`, with extension at a step-up), price and exit plan. Price at fully loaded cost plus a market markup unless the service qualifies for the services cost method at cost with no markup. A nonprofit or medical-group parent charging below cost or below market gives the spin-out a benefit; record the benchmark. *Check:* each TSA line has a price basis, a markup source and an end date. [Reg. §1.482-9(b); §1.482-9(b)(4)]
7. **Build the IP FMV file.** (a) Identify each intangible and its legal status. (b) Choose the method by the Reg. §1.482-4 hierarchy: comparable uncontrolled transaction, comparable profits, profit split, or unspecified (relief-from-royalty, income approach). (c) Use the "realistic alternatives" test: what would each side have done without the deal (licence, build, buy, no deal)? (d) Value with a range; run royalty-rate and discount-rate sensitivity. (e) Test the form: a transfer for nominal consideration where the parent keeps a substantial interest is treated as a royalty arrangement; multi-year arrangements are open to periodic adjustment so the price is commensurate with income. Commission an independent appraisal when the parent is a nonprofit or insiders hold equity. *Check:* an appraisal or a documented model with a range exists, and the recorded price sits inside the range. [IRC §482; Reg. §1.482-4(a), (f)]
8. **Build the equity table at FMV.** The parent's equity = IP FMV ÷ post-money (for example). Every other holder's price per share traces to cash paid or services rendered at value. Flag any insider vehicle. *Check:* the table reconciles share count × price to total capital, and price per share is the same for the parent and the cash investors unless a documented preference explains the difference.
9. **Run the nonprofit and medical-group gates.** (a) Private benefit and inurement: no part of net earnings may inure to a private shareholder or individual, and the organisation must serve a public rather than a private interest. (b) §4958: any economic benefit to a disqualified person (including a 35-percent controlled entity of an insider) above the value of the consideration is an excess benefit transaction. Use the rebuttable-presumption process: approval in advance by conflict-free members, comparability data, concurrent documentation. (c) UBIT: dividends, royalties and gain on sale are excluded from UBTI, but interest, rent, royalties and annuities from a controlled entity (more than 50% by vote or value) can be UBTI to the extent they exceed an arm's length level under §482. Flag any non-FMV licence to a spin-out the parent controls. (d) Referrals: route to `healthcare-pricing-and-reimbursement`. *Check:* the gate list is signed by counsel before closing. [IRC §501(c)(3); §4958; §512(b)(13)]
10. **Assemble, tie out and sign.** Reconcile the carve-out statements to the parent's consolidated statements (the sum of carve-out and remaining business must equal the parent). Run `deliverable-tieout-review`. Status stays `proposed` until the parent board and counsel approve. *Check:* parent minus carve-out ties to the remaining business within the materiality threshold in `CLIENT.md`.

## Nonprofit-parent spin-out: additional gates

Use when a 501(c)(3) parent spins out a service into a for-profit, stays its largest customer and may hold equity, and insiders may hold equity or roles. Run the gates in order; gate 1 decides which law applies. Depth, tables, the T-90 to T+90 checklist, the board memo template and a script are in `references/nonprofit-parent-spinout-playbook.md`. Related: `related-party-and-concentration` (concentration and related-party pricing), `healthcare-entity-structuring` (clinician and MSO structure), `healthcare-pricing-and-reimbursement` (price and AKS), `qsbs-1202-planning`, `nonprofit-finance-and-compliance`. Counsel signs every conclusion; status stays `proposed`.

1. **Public charity or private foundation first.** Get the classification letter. *Private foundation:* §4941 self-dealing bars a sale, exchange or lease with a disqualified person and the furnishing of goods or services between them, with no fair-market-value safe harbor (§4941(d)(1)(A), (C); Reg. §53.4941(d)-2(a)); §4943 caps holdings at 20% of the voting stock less the disqualified persons' combined percentage (35% if a third person controls; 2% de minimis; 5 years to dispose of gifts or bequests, §4943(c)(2), (c)(6)); §4944 taxes jeopardizing investments and §4945 taxable expenditures. *Public charity:* §4958 applies, in both directions: the IP and data transfer out, and the supply contract where the nonprofit pays the spin-out. If disqualified persons (insiders, family, anyone with substantial influence in the last 5 years) hold more than 35% of the spin-out's vote or profits, the spin-out is itself a disqualified person (§4958(f)(1), (f)(3)), so overpayment to it is an excess benefit. *Check:* the branch is written down. *Number:* private foundation permitted holding = 20% − disqualified persons' % (a 58.3% stake is excess by 50.3 points when insiders hold 12%); public charity: insiders' combined % against the 35% line. [IRC §§4941-4945, 4958(e), (f)]
2. **Excess benefit mechanics.** Taxes: 25% of the excess benefit on the disqualified person, 10% on a knowing organization manager (capped at USD 20,000 per transaction), 200% more if not corrected in the taxable period (§4958(a), (b), (d)(2)). Correction means repaying the excess so the organization is no worse off (§4958(f)(6); Reg. §53.4958-7(a)). The rebuttable presumption needs advance approval by conflict-free members, comparability data and concurrent minutes within 60 days (Reg. §53.4958-6(a), (c)(3)). A fixed payment under a binding written initial contract with someone not yet a disqualified person is outside §4958, but a contract the nonprofit may cancel without penalty is treated as new from the earliest cancellation date (Reg. §53.4958-4(a)(3)); do not rely on it without counsel, and private benefit still applies. *Check:* presumption file exists before signing. *Number:* excess = (price − top of FMV range) × volume × years; then 25%, 200%, 10%.
3. **Ongoing supply contract (nonprofit side).** Test per-unit price against FMV evidence, term (3 years `[Est]`, then re-price), termination (note the initial-contract trade-off), most-favoured pricing, recusal of conflicted directors and no price link to referrals. Report on Form 990: Schedule L Part IV for business transactions with an interested person (payments over USD 100,000 in the year, or a single transaction over the greater of USD 10,000 or 1% of total revenue); Schedule R for a controlled related organization (more than 50% of stock by vote or value) and its transactions; Schedule N when a disposition exceeds 25% of the FMV of net assets, counting a series of related dispositions and transfers to establish a corporation. *Check:* a one-page term sheet and the three schedule triggers. *Number:* price ÷ FMV midpoint − 1; IP and data FMV ÷ net assets FMV. [Form 990 Schedules L, R, N instructions; Instructions for Form 990, Glossary]
4. **Encumbered IP and data.** Build a provenance table for every asset: donor-restricted gifts (donor consent or release before moving restricted net assets), foundation grants with IP clauses, and federal awards (2 CFR 200.315: agency approval to encumber; royalty-free federal rights; Bayh-Dole 35 U.S.C. 202(c)(7): no U.S. assignment of a subject invention by a nonprofit without agency approval; 203 march-in; 204 U.S. manufacture). Patient data is not freely transferable: de-identify by expert determination or the listed identifiers (45 CFR 164.514(b)) or obtain authorization; selling PHI needs an authorization stating remuneration (45 CFR 164.502(a)(5)(ii); 164.508(a)(4)); business associate agreements (164.502(e)); state consumer-health-data rules and minors' consent scope are flagged for counsel. Data rights often outweigh code for an AI spin-out: value the data licence separately. *Check:* every asset has a clearance letter or is excluded. *Number:* USD of IP value that needs a third-party consent.
5. **State corporate and charitable law.** Florida chapter 617: the board may dispose of less than substantially all assets alone (§617.1201(1)(b)); a sale of all or substantially all needs a board resolution and, with voting members, member approval, or a majority of directors in office if there are none (§617.1202(1), (4)); the 2026 amendment shown in the section history means counsel confirms current text. Attorney general notice and the charitable-asset doctrine are state-by-state. [unverified at primary source: state attorney general rules and case law not fetched] *Check:* a state matrix with approvals and notice dates. *Number:* transferred assets ÷ total assets and revenue.
6. **People.** Offer letters, accrued PTO transfer in USD, 403(b) balances to the spin-out's 401(k) by rollover (§402(c)(8)(B); plan terms by counsel), a time-allocation memo for each dual-hatted officer, mutual non-solicit, §4960 aggregation of related-organization pay, and contractor clinicians routed to `healthcare-entity-structuring`. *Check:* every moving person has a signed offer and every shared person a memo. *Number:* PTO USD, balances USD, time % by entity.
7. **Contracts and regulatory.** Assignment or novation consents for hospital and customer contracts, payer enrolment lag, FDA clearance holder transfer (21 CFR 807.81 sets when a premarket notification is needed; change-of-owner mechanics [unverified at primary source: part 807 text has no change-of-ownership provision; FDA guidance not fetched]), and re-papered business associate agreements. *Check:* consent tracker by contract. *Number:* revenue needing consent, USD and %; enrolment lag in days × monthly revenue.
8. **Founder and investor tax at formation.** Prefer a C corporation: a nonprofit's share of an LLC's unrelated business income passes through (§512(c)(1)). §351 needs property transferors to hold at least 80% of voting power and of other classes immediately after (§351(a); §368(c); Reg. §1.351-1(a)(1)); cash investors in the same plan count as transferors, but stock issued for services does not, so founder stock above 20% of the outstanding shares fails the test. Founders' restricted stock: §83(b) election within 30 days of transfer. §1202: stock issued for property can qualify and takes basis not below FMV (§1202(c)(1)(B)(i), (i)(1)), but "services in the fields of health" are excluded (§1202(e)(3)(A)); an AI interpretation service may fall inside it, so run `qsbs-1202-planning` before promising anything. *Check:* a tax-form memo with the control-test arithmetic. *Number:* transferors % = 1 − services-stock %.
9. **Closing checklist and board memo.** Use the T-90 to T+90 table (owner and gate per step: appraiser delivered, independent directors vote with recusals, counsel sign-off, minutes within 60 days) and the one-page decision memo template in the playbook. *Check:* no step closes without its gate. *Number:* days from valuation delivery to board vote (target at least 14 `[Est]`).

**Worked example D, nonprofit contributes IP and a data licence, then buys under a 3-year contract** `[Calc]`. Hypothetical `[Est]`, USD. Independent appraisal: IP plus data licence FMV range USD 6.0M to 8.0M (midpoint USD 7.0M: IP 4.5M, data licence 2.5M); development and data-preparation cost USD 2.4M; investors contribute USD 5.0M cash in the same plan; founders take no services stock.
- **(a) Parent ownership.** At FMV: low 6.0 ÷ 11.0 = 54.5%; midpoint 7.0 ÷ 12.0 = **58.3%**; high 8.0 ÷ 13.0 = 61.5%. At cost: 2.4 ÷ 7.4 = **32.4%**, worth 0.324 × 12.0 = USD 3.89M against USD 7.0M given up, so **USD 3.11M** shifts to other holders (range USD 2.43M to USD 3.78M). The nonprofit holds more than 50% at FMV, so the spin-out is a Schedule R controlled entity and royalties or interest it pays are tested under §512(b)(13). The §351 control test passes: transferors hold 100% of the shares.
- **(b) Excess benefit.** Reads are priced at an FMV range of USD 40 to USD 50 per read; the contract price is 20% above the top of the range = 50 × 1.20 = **USD 60 per read**, volume 100,000 reads a year for 3 years. Annual payments = 60 × 100,000 = USD 6.0M (spin-out revenue USD 8.0M, so the nonprofit is 75%). Excess = (60 − 50) × 100,000 × 3 = **USD 3.0M** (USD 1.0M a year); measured against the USD 45 midpoint it is (60 − 45) × 300,000 = USD 4.5M. This assumes insiders hold 40% of the spin-out's voting power, more than 35%, so the spin-out is a disqualified person.
- **(c) Taxes on USD 3.0M.** 25% = **USD 750,000** on the disqualified person; 200% = **USD 6.0M** if uncorrected (total USD 6.75M, plus repayment of the USD 3.0M and interest to correct); manager tax 10% × 3.0M = USD 300,000 before the cap, **USD 20,000** if the contract is one transaction (USD 60,000 if each year is a transaction; counsel decides). Verdict: price inside USD 40 to USD 50 per read with the presumption file, or carry a USD 6.75M uncorrected exposure plus the cost of correction.

## Decision rules & thresholds

**FMV-of-IP-transfer decision table**

| Transfer form | Use when | Price basis | Tax and compliance flags | Fails when |
|---|---|---|---|---|
| Assignment (sale) for cash | Spin-out has cash and the parent wants a clean exit | Appraised FMV (income approach), range, realistic-alternatives test | §482 applies if commonly controlled; §1239 makes gain ordinary if the buyer is related (more than 50% by value) and the property is depreciable or amortizable in the buyer's hands (§197(f)(7), §1239(e) patent applications) | Price set at R&D cost or book value |
| Contribution for stock (§351) | Parent will own the spin-out and take equity | Equity % = IP FMV ÷ post-money; same price per share as cash investors | §351 needs the transferors to hold control (80%) after the exchange; treat cash investors who transfer in the same plan as part of the group only after counsel confirms [unverified at primary source: group-treatment authorities not retrieved]; boot is taxable | Parent ends below 80% with no other transferors, or shares issued below FMV to insiders |
| Exclusive licence + royalty | Parent keeps ownership or wants the option to take IP back | Royalty from comparable uncontrolled transactions or profit split; commensurate with income; periodic adjustment | Royalty to a nonprofit parent from a more-than-50% controlled sub: UBTI to the extent above an arm's length level (§512(b)(13)) | Royalty at nominal rate with parent retaining a substantial interest |
| Non-exclusive or research licence | Parent staff keep using the IP | Royalty or fee at market; field-of-use limits | Shared use must be priced both ways | Sub-licensing rights granted for free |
| Option or milestone structure | Value depends on a regulatory or clinical event | Probability-weighted value or earn-out at FMV; document the realistic alternatives | Milestones must be fixed in advance and not vary with referrals | Milestones tied to parent patient referrals |
| Transfer for nominal or no consideration | Never for a nonprofit with insiders in the cap table | None | Excess benefit exposure of up to the full FMV; 25% tax on the disqualified person and 200% if uncorrected | Always |

| Condition | Action |
|---|---|
| Parent is a nonprofit and any disqualified person or 35-percent controlled entity holds spin-out equity | Independent appraisal; rebuttable-presumption file; counsel gate before signing |
| Allocated cost is below stand-alone cost by more than 10% of allocated operating income `[Est]` | Disclose stand-alone estimate; model the dis-synergy in the plan |
| Revenue-only allocation differs from driver-based by more than 20% of the pool | Use drivers; revenue allocation hides cost causation |
| TSA service is research, development, engineering or other excluded activity | Do not use the services cost method at cost; price at market with a markup |
| Median benchmark markup is 7% or less | The low-margin services cost method may be available; confirm eligibility and keep books and records |
| Planned 50% financing or sale of the spin-out within 2 years after a §355 spin | §355(e) presumption; corporate-level gain; restructure or drop the spin |
| Parent has no shareholders | Do not model §355; model sale, §351 or licence |
| Referral or purchase flow between parent and spin-out | `healthcare-pricing-and-reimbursement` gates run before pricing |

**§355 requirements (taxable parent with shareholders)**

| Test | Rule | Check |
|---|---|---|
| Control and distribution | Parent controls the sub immediately before and distributes all of its stock or at least 80% control | Share register |
| Device | Not used principally to distribute earnings and profits | Post-spin sale plans, E&P, pro rata vs non pro rata |
| Active business | Each corporation actively conducts a trade or business immediately after | Operating evidence on both sides |
| Five-year history | Active for the 5 years before; not acquired in a taxable transaction in that period | Acquisition history of the line |
| Business purpose and continuity | Real non-tax corporate purpose; owners keep continuing interests | Board minutes, financing plan |
| §355(e) | Gain at the corporate level if 50% or more is acquired under a plan; presumed if acquired in the window 2 years before to 2 years after | Financing and exit plans |

## Formulas

- **Allocated cost (pool)** = pool USD × (line driver ÷ total driver). **Specific identification** replaces the ratio where records exist.
- **Dis-synergy** = stand-alone cost − allocated cost (USD per year).
- **Carve-out operating income** = revenue − direct cost − allocated shared cost. **Stand-alone pro forma** = revenue − direct cost − stand-alone cost.
- **TSA fee** = fully loaded service cost × (1 + markup %), payable monthly; **TSA cliff** = replacement cost − TSA fee, from the exit date.
- **Relief-from-royalty value** = Σ [revenue_t × royalty rate × (1 − tax rate)] ÷ (1 + r)^t + terminal value ÷ (1 + r)^N, where terminal value = final-year after-tax royalty × (1 + g) ÷ (r − g).
- **Parent ownership** = IP FMV ÷ (IP FMV + cash invested), before any option pool.
- **Value shifted by undervaluation** = IP FMV − parent % at the transfer price × (IP FMV + cash invested); **insider benefit** = shifted value × insider share of the non-parent shares.
- **Corporate gain on a non-qualified distribution** = FMV − tax basis; tax = gain × 21% (§11(b)), before state tax.

**Worked example A, shared-cost allocation** `[Calc]`. A nonprofit medical-group parent carves a device-software line (Line X) into a for-profit. All inputs are hypothetical `[Est]`, USD, FY2026. Line X revenue USD 9,000,000 of parent revenue USD 120,000,000 = **7.5%**; Line X headcount 40 of 800 = **5.0%**; Line X floor area 6,000 of 150,000 sq ft = **4.0%**.

| Pool | Pool USD | Driver | Allocation calculation | Allocated USD | Stand-alone USD |
|---|---|---|---|---|---|
| Finance and accounting | 1,200,000 | Revenue share 7.5% | 1,200,000 × 7.5% | 90,000 | 260,000 |
| IT and infrastructure | 2,400,000 | Headcount 5.0% | 2,400,000 × 5.0% | 120,000 | 210,000 |
| HR | 900,000 | Headcount 5.0% | 900,000 × 5.0% | 45,000 | 80,000 |
| Facilities | 3,000,000 | Floor area 4.0% | 3,000,000 × 4.0% | 120,000 | 150,000 |
| Legal and regulatory | 600,000 | Specific identification (time records) | direct charges | 90,000 | 120,000 |
| **Total** | **8,100,000** | | | **465,000** | **820,000** |

Revenue-only allocation would give 8,100,000 × 7.5% = USD 607,500, which is USD 142,500 (30.6% of the driver-based figure) higher and has no causal link to cost. Contribution after direct cost USD 6,300,000 = 9,000,000 − 6,300,000 = **USD 2,700,000**. Carve-out operating income = 2,700,000 − 465,000 = **USD 2,235,000 (24.8% of revenue)**. Stand-alone pro forma = 2,700,000 − 820,000 = **USD 1,880,000 (20.9%)**. Dis-synergy = 820,000 − 465,000 = **USD 355,000 per year**, equal to 15.9% of carve-out operating income, which is material and needs the SAB 1.B stand-alone note. TSA at cost = 465,000 ÷ 12 = USD 38,750 per month; at a 5% benchmark markup `[Est]` = USD 40,688 per month (USD 488,250 for 12 months); the cliff at exit is USD 355,000 per year of added cost.

**Worked example B, IP FMV by relief-from-royalty and the cost of getting it wrong** `[Calc]`. Line X software net revenue, USD millions, years 1-5: 9.0, 12.0, 15.0, 18.0, 20.0. Royalty 10% `[Est]`, tax 25% `[Est]`, discount rate 20% `[Est]`, terminal growth 3% `[Est]`. After-tax royalty: 0.675, 0.900, 1.125, 1.350, 1.500. PV of years 1-5 = **USD 3.09M**. Terminal value = 1.500 × 1.03 ÷ (0.20 − 0.03) = USD 9.09M; PV = 9.09 ÷ 1.20^5 = **USD 3.65M**. IP FMV = **USD 6.75M**. Sensitivity: royalty 8% gives USD 5.40M; 12% gives USD 8.09M; discount rate 22% gives USD 5.95M; 18% gives USD 7.76M. Parent R&D cost to date is USD 3.2M (not a measure of value).

Outside investors will pay USD 5.0M cash. At FMV the parent owns 6.75 ÷ (6.75 + 5.0) = **57.4%**. If the IP is assigned at cost, USD 3.2M, the parent owns 3.2 ÷ 8.2 = **39.0%**, a stake worth 0.390 × 11.75 = USD 4.58M against USD 6.75M of IP given up: **USD 2.16M shifts to the other holders**. If an insider-controlled vehicle buys USD 2.0M of the USD 5.0M (40% of the cash shares), the insider benefit is 0.40 × 2.16 = **USD 0.86M**: an excess benefit transaction exposure at 25% = USD 0.22M tax on the insider before the 200% additional tax if uncorrected. The appraisal costs less than one year of that exposure.

**Worked example C, §355(e) exposure** `[Calc]`. A taxable C-corporation parent distributes sub stock worth USD 40.0M with tax basis USD 6.0M, then an acquirer buys 60% of the sub's stock 14 months later under a plan agreed before the distribution. §355(e) denies qualified-property treatment: gain = 40.0 − 6.0 = USD 34.0M; federal tax = 34.0 × 21% = **USD 7.14M** at the parent, before state tax.

## Deliverable

1. **Verdict first:** `Carve-out of Line X: operating income USD 2.235M (24.8%) allocated, USD 1.880M (20.9%) stand-alone; dis-synergy USD 355,000 per year; IP FMV USD 6.75M (range USD 5.40M-8.09M); parent equity 57.4%. Do not close at cost-based IP price: USD 2.16M shifts to other holders. Confidence 65% on the FMV range; revisit when the appraisal lands or the royalty benchmark moves more than 2 points.`
2. **Perimeter schedule** and **carve-out statements** (3 years, reconciled to the parent).
3. **Allocation table:** pool | driver | evidence | allocated USD | stand-alone USD | method note for the footnote.
4. **TSA schedule:** service | scope | price basis | markup source | term | exit date | cliff USD.
5. **IP FMV file:** asset list, method, inputs with tags, range, realistic alternatives, form-of-consideration decision.
6. **Equity table** and the insider flag list.
7. **Tax-form memo** (sale, §351, §355 or licence) with who signs.
8. **Nonprofit and referral gate list** (counsel signed).
9. **Not checked:** state transfer taxes, payroll successor rules, third-party consents, licences and permits, ASC 505-60 accounting (see Sources), exempt-organization counsel's opinion. Status `proposed`.

## Red flags

- IP priced at R&D cost, book value or "what the spin-out can afford".
- Allocation by revenue for every pool, with no driver evidence.
- Spin-out margins shown to investors before the stand-alone cost is added.
- TSA with no end date, or renewals at the same price (the parent subsidises the spin-out).
- Insider, director or family member holds founder shares at a nominal price while the parent's IP is assigned.
- Nonprofit parent holds more than 50% of the sub and charges a royalty or rent below an arm's length level, or the spin-out charges the parent above it.
- Referrals or purchases between parent and spin-out with prices that vary with volume.
- A §355 plan with a financing or sale of 50% or more of either corporation within the window.
- Carve-out statements that do not tie to the parent's consolidated statements.
- No independent member of the parent's board voted on the price.

## Common mistakes

- Treating the carve-out P&L as the plan: it omits dis-synergy and TSA exit costs.
- Using the services cost method at cost for R&D or engineering services; they are excluded activities.
- Assuming a nonprofit can use §355 because it holds stock; there is no distribution to shareholders with respect to stock.
- Assuming gain is capital on a related-party asset sale; §1239 can make it ordinary.
- Valuing IP once at the deal and again, at a different number, for the tax file or the 409A.
- Forgetting that a royalty agreement that runs more than a year can be adjusted to track income in later years.
- Leaving the investor price and the parent's price per share different with no preference documented.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Before term sheet | Perimeter, tax on-ramp, valuation scope | Parent CFO; counsel |
| 4-6 weeks before close | Allocation, stand-alone cost, appraisal, equity table, gates | Spin-out CFO; independent appraiser; board |
| Close | Tie-out, board approval with conflict-free vote recorded | Parent board chair; counsel |
| Monthly during TSA | TSA cost vs fee, exit milestones, cliff in 13-week cash | Spin-out CFO |
| TSA exit and annual | Re-test pricing vs benchmarks; periodic IP review for royalty arrangements | Both CFOs |

## Sources

- SEC, Staff Accounting Bulletin Topic 1.B, "Allocation of expenses and related disclosure in financial statements of subsidiaries, divisions or lesser business components of another entity", https://www.sec.gov/interps/account/sabcodet1.htm (Q1-Q4 and pro forma response).
- IRC §§11(b), 197(f)(7), 351(a), 355(a)(1), (b), (c)(2), (e), 368(c), 482, 501(c)(3), 511-513 (including §512(b)(1), (2), (5), (13)), 1239, 4958 (release point 119-154, 2026-12-02). Treas. Reg. §§1.355-2, 1.355-3, 1.482-1(b), 1.482-4(a), (b), (f), 1.482-9(a), (b), 1.501(c)(3)-1(d)(1)(ii), 53.4958-6(a) (eCFR as of 2026-12-01).
- FASB ASC 505-60 (spinoffs) and ASC 810-10/958-810 (consolidation by a not-for-profit parent): [unverified at primary source: FASB ASC is login-only and fasb.org returned HTTP 403]. Route the accounting memo to `technical-accounting-memo`.
- Nonprofit-parent gates: IRC §§83(b), 351(a), 368(c), 402(c)(8)(B), 512(b)(5), (b)(13), (c)(1), 1202(c)(1)(B), (e)(3)(A), (i)(1), 4941(d), 4943(c), (d)(3), 4944, 4945, 4958(a)-(f); Treas. Reg. §§1.351-1(a)(1), 1.501(c)(3)-1(d)(1)(ii), 53.4941(d)-2(a), 53.4958-4(a)(3), -6, -7; 2 CFR 200.315; 35 U.S.C. 202-204; 45 CFR 164.502, 164.508, 164.514; 21 CFR 807.81; Fla. Stat. §§617.1201, 617.1202; Instructions for Form 990 (Glossary) and Schedules L, N, R. Verification log: `verification/spinout-nonprofit-results.jsonl`.
- Verification log: `verification/spinout-ai-results.jsonl`. Figures in `references/ip-fmv-and-allocation-model.md`. Verify current as of 2026-12-08.
