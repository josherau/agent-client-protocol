# 01 - Accounting, Audit Readiness and Internal Controls (US private cos, $2M-$100M revenue)

Research date: 2026-12-07. Author: research agent for the CFO skill stack.

**How to read the confidence tags.** Every rule below carries a tag.
- `[V]` means I verified it this session against secondary sources (Big 4 / RSM / BDO / KPMG / EY / Deloitte / CFO.com summaries returned by web search). Where the source was a summary rather than the ASU or ACFE text, I say so.
- `[M]` means it comes from my working knowledge of the authoritative text (ASC / AU-C / IRC / COSO). I am confident in the substance, but I did not re-fetch it this session. The skill should instruct Claude to "cite and confirm against ASC before issuing a memo".
- `[H]` means a practitioner heuristic or rule of thumb, not a standard. The skill must present it as a default that the CFO can override.
- `[?]` means I could not verify it. Section 4 lists these.

Environment limits hit: GitHub code/file reads for third-party repos returned 403 (only repo search worked), and `mn.gov` (ACFE 2026 PDF mirror) was not reachable. Both are logged in Section 4.

Scope guard: the user already has close / reconcile / JE / flux skills (plugins `close:*`, `finance:*`, `small-business:close-month`). Nothing below re-specifies those. This file covers what sits above and around the close.

---

## 1. Proposed skills for this domain

Naming is kebab-case. Triggers are the phrases a CFO would actually type. The set is non-overlapping: each skill owns one decision or one deliverable.

| # | Skill name | One-line purpose | Trigger phrases |
|---|---|---|---|
| 1 | `accounting-policy-manual` | Build and maintain the written GAAP policy manual and the register of elections (practical expedients, PCC alternatives, thresholds) per entity | "policy manual", "accounting policies", "what elections have we made", "document our GAAP policies", "capitalization threshold" |
| 2 | `technical-accounting-memo` | Produce a defensible ASC memo (issue / facts / guidance / analysis / conclusion / disclosure / approvals) for any non-routine transaction; decide whether a memo is required | "write a memo on", "position paper", "how do we account for", "auditor wants a memo", "technical accounting" |
| 3 | `asc606-revenue-recognition` | Five-step analysis, contract-level and portfolio schedules, SaaS / services / product / principal-vs-agent / variable consideration / modifications; ASC 340-40 contract costs | "revenue recognition", "ASC 606", "rev rec schedule", "deferred revenue waterfall", "gross vs net", "contract modification", "commissions capitalization" |
| 4 | `asc842-lease-accounting` | Lease inventory, classification, ROU/liability schedules, private-company elections (risk-free rate, short-term, non-lease components), modifications, common-control leases | "lease accounting", "ASC 842", "ROU asset", "discount rate for leases", "lease modification", "sale leaseback" |
| 5 | `stock-comp-409a-asc718` | Grant accounting, valuation inputs, 409A cadence and refresh triggers, profits-interest and LLC unit awards, expense schedules | "stock comp", "ASC 718", "409A", "option expense", "profits interest", "phantom equity", "SAR" |
| 6 | `income-tax-provision-asc740` | Private-company provision: current/deferred, valuation allowance, UTPs, PTET, pass-through status, OBBBA effects, ASU 2023-09 disclosure | "tax provision", "ASC 740", "deferred taxes", "valuation allowance", "PTET", "income tax footnote" |
| 7 | `business-combination-ppa-goodwill` | ASC 805 acquisition accounting (business vs asset acquisition screen, PPA, measurement period), PCC alternatives, goodwill (ASC 350-20) amortization/impairment | "purchase price allocation", "PPA", "ASC 805", "goodwill amortization", "impairment", "acquisition accounting", "earnout accounting" |
| 8 | `cecl-allowance-private` | ASC 326 allowance for AR/contract assets/notes, including ASU 2025-05 expedient and subsequent-collections election | "CECL", "allowance for doubtful accounts", "bad debt reserve methodology", "ASC 326" |
| 9 | `consolidation-vie-intercompany` | Consolidation scope (voting vs VIE), ASU 2018-17 common-control alternative, multi-entity consolidation workbook, intercompany matrix and eliminations, holdco structures | "consolidate", "VIE", "intercompany eliminations", "holdco consolidation", "common control", "consolidating workbook" |
| 10 | `debt-modification-covenants-asc470` | Modification vs extinguishment (10% test), fee treatment, debt issuance costs, covenant compliance, classification (current/non-current), going-concern link | "refinance accounting", "debt modification", "covenant breach", "waiver", "loan fees", "classify debt current" |
| 11 | `capitalized-software-asc350-40` | Internal-use software and cloud-implementation cost capitalization, ASC 985-20 boundary, ASU 2025-06 transition decision, tax link (IRC 174A) | "capitalize software", "internal-use software", "cloud implementation costs", "ASU 2025-06", "capitalized development costs" |
| 12 | `asu-adoption-tracker` | Private-company effective-date matrix, PCC alternatives, disclosure exemptions; annual "what applies to us" scan | "new accounting standards", "ASU effective dates", "private company alternatives", "what's new in GAAP" |
| 13 | `cash-to-accrual-gaap-conversion` | Convert cash/tax-basis books to US GAAP: balance-sheet build, opening equity, tax method-change coordination | "cash basis to accrual", "GAAP conversion", "restate to accrual", "need audited statements but books are cash" |
| 14 | `chart-of-accounts-design` | Design or remediate the COA and dimension structure (entity / department / class / location), GAAP and management mappings, multi-entity harmonization | "chart of accounts", "COA cleanup", "restructure accounts", "segment reporting dimensions", "new entity setup" |
| 15 | `close-calendar-and-thresholds` | Close calendar (BD-based), benchmark targets, review materiality thresholds, reconciliation risk-rating and cadence | "close calendar", "days to close", "close benchmark", "materiality for review", "reconciliation frequency", "risk-rate accounts" |
| 16 | `assurance-level-and-auditor-selection` | Choose compilation / review / audit; identify triggers; run an auditor RFP and score bids; budget | "do we need an audit", "review vs audit", "compilation", "pick an auditor", "audit RFP", "audit fee" |
| 17 | `audit-readiness-pbc` | First-year-audit and annual readiness: opening-balance plan, readiness scorecard, full PBC list, timeline, schedule owners | "audit readiness", "PBC list", "first audit", "opening balances", "get ready for audit", "year-end audit prep" |
| 18 | `audit-fieldwork-and-adjustments` | Run fieldwork: SAS 145 request handling, AJE/PAJE (SUD) evaluation, management representation letter, subsequent events, report timeline, auditor-prepared-FS independence | "auditor adjustments", "AJE", "PAJE", "rep letter", "management representation", "audit findings", "management letter", "SAS 145" |
| 19 | `coso-controls-assessment` | Assess an SMB against COSO 2013 (5 components / 17 principles), produce risk-control matrix and gap list | "internal controls assessment", "COSO", "control gaps", "risk control matrix", "control environment" |
| 20 | `segregation-of-duties-and-doa` | SoD conflict matrix for small teams with compensating controls; delegation-of-authority matrix scaled to revenue | "segregation of duties", "small team controls", "compensating controls", "approval matrix", "delegation of authority", "who can sign" |
| 21 | `fraud-risk-and-red-flags` | Fraud-risk assessment using ACFE data, fraud triangle, red-flag analytics, whistleblower program, response protocol | "fraud risk", "red flags", "embezzlement", "something looks off", "whistleblower hotline", "ACFE" |
| 22 | `vendor-master-and-payment-controls` | Vendor onboarding, bank-change verification, BEC defence, duplicate-payment tests, payment release controls, recall procedure | "vendor fraud", "BEC", "wire fraud", "bank account change request", "duplicate payments", "vendor master cleanup" |
| 23 | `sox-readiness-ipo-path` | Pre-IPO / PE-exit control build-out: scoping, RCM, ITGC, deficiency classification, testing cadence, timeline, cost | "SOX readiness", "IPO readiness", "404", "material weakness", "pre-IPO controls", "public company ready" |
| 24 | `soc-report-vendor-reliance` | Evaluate SOC 1/SOC 2 reports from service providers; map CUECs; bridge letters; subservice orgs | "SOC 2 review", "SOC 1", "vendor risk", "service organization", "can we rely on payroll provider's report" |

Cross-reference to avoid overlap with other domains: tax planning (OBBBA strategy, entity choice, R&D credit) belongs to the tax domain agent; skill 6 only covers the book provision and disclosure, and skill 13 only covers the book-tax method-change coordination.

---

## 2. Skill-by-skill best-in-class process

### 2.0 Shared conventions for all skills in this domain

1. **Entity-type gate first.** Ask: C-corp, S-corp, LLC taxed as partnership/disregarded, or holdco with mixed entities. Pass-throughs have no federal ASC 740 expense at entity level, but may have state PTET, franchise/gross-receipts taxes, and owner-level distributions. `[M]`
2. **GAAP framework gate.** Confirm the client actually reports under US GAAP. Alternatives: tax basis, modified cash, AICPA FRF for SMEs (a special-purpose framework, AU-C 800 / AR-C 80 permit these). Cash-basis clients asking for "audited statements" for a lender may be fine with a tax-basis or modified-cash audit; that decision drives the entire cost of skill 13. `[M]`
3. **Private-company status gate.** "Public business entity" (PBE) in ASC Master Glossary is narrower than "SEC registrant"; a company that files or furnishes financials with a regulator in preparation for sale of securities in a public market is a PBE for that purpose. Many ASUs (segment reporting, EPS, DISE ASU 2024-03, fair-value hierarchy detail) scope out non-PBEs. Always test PBE status before applying a disclosure rule. `[M]`
4. **Every output has four parts**: conclusion, ASC citation, evidence list, sign-off line (preparer / reviewer / approver / date) plus "auditor pre-clearance: yes/no/date".
5. **Dating rule.** Private-company subsequent-events evaluation runs through the date financial statements are *available to be issued* (ASC 855-10-25-1A), not "issued". The rep letter and the audit report are dated the same day. `[M]`

---

### 2.1 `accounting-policy-manual`

**Purpose.** One document per reporting group that lets any new controller or auditor see how GAAP is applied and which optional elections were made, with owner, date, and ASC reference.

**Inputs.** Prior-year audited/reviewed financials and footnotes; trial balance; last 12 months of material contracts; list of entities; debt agreements; any prior auditor memos and management letters.

**Process**
1. Pull the prior-year footnote "Summary of Significant Accounting Policies" (or draft from the TB if none). List each caption on the balance sheet and income statement; each needs a policy paragraph.
2. Build the **election register** (table below). For each row record: election, chosen option, effective date, ASC cite, rationale, who approved, whether auditor concurred.
3. Set quantitative thresholds (capitalization, accrual, review) and tie each to a revenue-scaled default (see 2.15 for scaling). Record them in a "Thresholds" appendix.
4. For each major process (O2C, P2P, payroll, treasury, fixed assets, inventory, leases, equity, close) write a half-page "accounting treatment + system of record + control owner".
5. Version-control it: effective date, change log, approver (CFO) and board/audit-committee acknowledgement annually. Policy changes that are *changes in accounting principle* require a preferability assessment (ASC 250-10-45) and disclosure; flag any proposed edit that changes treatment, not just wording. `[M]`
6. Annual refresh (Q4): re-scan the ASU tracker (skill 12), re-test thresholds against revenue growth, and re-confirm each election is still applied consistently.

**Election register (default rows the skill should always populate for a private company)** `[M]` unless tagged

| Area | Election / decision | Typical private-co choice | ASC |
|---|---|---|---|
| Revenue | Contract-cost practical expedient (expense commissions if amortization period <= 1 yr) | Elect; capitalize if > 1 yr | 340-40-25-4 |
| Revenue | Significant financing component expedient (<= 1 yr between payment and transfer) | Elect | 606-10-32-18 |
| Revenue | Sales/excise tax presentation (net) | Net | 606-10-32-2A |
| Revenue | Shipping & handling after control transfers = fulfillment cost | Elect | 606-10-25-18B |
| Revenue | Disclosure exemptions for non-PBEs (reduced disaggregation; remaining-performance-obligation and interim disclosures not required) | Take exemptions (confirm current text) `[?]` | 606-10-50 |
| Leases | Risk-free rate as discount rate (by asset class) | Elect for all classes unless IBR is readily available and the CFO wants it | 842-20-30-3 |
| Leases | Short-term lease expedient (<= 12 months, no reasonably-certain purchase option), by class | Elect | 842-20-25-2 |
| Leases | Combine lease and non-lease components, by class | Elect where non-lease services are minor (e.g., real-estate CAM) | 842-10-15-37 |
| Leases | Common-control leases (ASU 2023-01): use written terms and conditions to assess; amortize leasehold improvements over useful life to the common-control group | Elect (non-PBE alternative; improvements guidance applies to all) | 842-10-55 / 842-20 |
| Credit losses | ASU 2025-05 expedient: assume current conditions persist for current AR / contract assets; non-PBE may also consider post-balance-sheet collections `[V]` | Elect both if aging-based method already used | 326-20-30 |
| Goodwill | Amortize straight-line over 10 yrs (or shorter); test only on triggering event, at entity or reporting-unit level | Elect if any acquisitive growth expected; it must be applied to *all* existing goodwill and future acquisitions | 350-20 (ASU 2014-02, ASU 2021-03) |
| Business combos | Do not separately recognize customer-related intangibles that cannot be sold/licensed independently, or non-competes (requires goodwill amortization election first) | Elect (shrinks PPA work) | 805-20-25-29 (ASU 2014-18) |
| Consolidation | Common-control legal entity: do not apply VIE guidance | Elect when the reporting entity and the legal entity are under common control and conditions met | 810-10-15-17 (ASU 2018-17) |
| Stock comp | Current share price input per reasonable application of valuation; 409A safe harbor | Elect (ASU 2021-07) | 718-10-30-20A |
| Stock comp | Forfeitures: estimate vs recognize as they occur | As-they-occur is simplest for small grants | 718-10-35-3 |
| Stock comp | Expected volatility not estimable: use calculated value | Use calculated value with industry peer index | 718-10-30-20 |
| Taxes | Interest/penalties on UTPs classification | Policy choice; disclose | 740-10-50-19 |
| Taxes | PTET payments (pass-through entity elected state tax) | Decide: owner-level expense (distribution) vs entity-level expense; consistent | 740 / practice `[H]` |
| Taxes | Federal de minimis safe harbor (tax) and book capitalization threshold | Tax: $2,500/invoice (no AFS) or $5,000 (with AFS); book: scale to revenue | Treas. Reg. 1.263(a)-1(f) `[M]` |
| Inventory | Cost flow (FIFO / weighted avg) and LCNRV | FIFO or WAC; LCNRV (not LIFO) | 330-10 |
| Costs | Advertising, R&D expensed as incurred | Expense | 720-35, 730 |
| Cash | Cash equivalents = original maturity <= 3 months; restricted-cash presentation | Standard | 230 |
| Debt | Debt issuance costs as direct deduction from carrying amount (revolver costs may be an asset) | Standard | 835-30, ASU 2015-15 |
| Subsequent events | Evaluation date | Available-to-be-issued date | 855-10-25-1A |
| Contingencies | Accrual at probable and estimable; disclose reasonably possible | Define dollar threshold for disclosure | 450-20 |

**Deliverable.** Word/Google Doc policy manual (10-30 pages) plus an Excel election register and threshold sheet. Header block: entity list, framework, effective date, owner, version.

**Red flags.** Elections not applied consistently across entities in a group; goodwill amortization election made while customer-relationship intangibles are still being separately valued (ASU 2014-18 requires the ASU 2014-02 election first); no policy on revenue contract modifications; policy says "GAAP" but books are cash.

**Sources.** FASB ASC (asc.fasb.org); FASB Private Company Council alternatives list (fasb.org/pcc); AICPA "Private Company Financial Reporting" resources. `[M]`

---

### 2.2 `technical-accounting-memo`

**Purpose.** Convert a transaction into a memo that an auditor can sign off on without re-deriving the answer.

**When a memo is required (decision rule).** Write a memo when any of the following is true. `[H]`
- Transaction is non-routine (new contract type, acquisition, debt refinancing, equity issuance, lease > 5% of total assets, sale-leaseback, restructuring).
- Dollar effect >= planning materiality x 0.5 (see 2.15 for materiality) or >= 5% of pre-tax income.
- A judgment is involved where reasonable people could differ (principal/agent, variable consideration constraint, VIE, modification vs extinguishment, business vs asset acquisition).
- Management is making or changing a policy election.
- Auditor asks.

**Memo template (fixed headings)**
1. Header: entity, period, author, reviewer, date, memo ID, status (draft / pre-cleared / final).
2. Issue (one sentence question).
3. Executive conclusion (answer first, with dollar impact by line item and period).
4. Background and facts (with document references: contract section numbers, dates, parties, amounts).
5. Relevant guidance (ASC paragraph numbers, plus ASU if recent; note any PCC alternative).
6. Analysis (step by step; each step ends with a one-line "therefore").
7. Alternatives considered and why rejected.
8. Judgments and estimates (inputs, sources, sensitivity: +/- 10% on the key input).
9. Journal entries (draft) and the disclosure language required.
10. Controls: which control(s) will ensure the treatment repeats.
11. Open items / assumptions to be re-tested (with owner and date).
12. Approvals: preparer, reviewer (controller/CFO), CEO acknowledge for conclusions >= material; auditor concurrence date.

**Process.** (1) Gather source documents. (2) State the question and the unit of account. (3) Walk the ASC decision tree in order (do not jump to the answer). (4) Quantify; (5) Pre-clear with auditor before the entry is booked when the item is >= materiality; (6) file in a memo log (ID, topic, ASC, period, conclusion, approver, annual re-read date).

**Quality bar / red flags.** Conclusion without paragraph-level citation; facts not tied to contract language; no alternatives; no dollar impact; memo written after the entry was booked with different logic; unreviewed memo.

**Deliverable.** 2-6 page docx per memo + memo-log row.

---

### 2.3 `asc606-revenue-recognition`

**Inputs.** Signed contracts (MSA, order forms, SOWs, amendments), invoicing and billing schedules, standalone selling price (SSP) evidence (price lists, recent standalone sales), usage data, credit memos / refunds history, commission plan, data from billing system.

**Five steps with decision rules** `[M]`
1. **Identify the contract** (ASC 606-10-25-1): approved, rights identifiable, payment terms identifiable, commercial substance, collection probable. Combine contracts entered at or near the same time with the same customer if negotiated as a package, consideration depends on the other, or goods/services are a single performance obligation (606-10-25-9).
2. **Identify performance obligations (POs).** A good/service is distinct if capable of being distinct AND distinct in the context of the contract (not significantly integrated, not highly interdependent/interrelated, no significant customization). Immaterial promises (e.g., minor training) can be disregarded.
3. **Determine transaction price.** Include fixed + estimated variable consideration (expected value for many similar contracts; most-likely amount for binary outcomes), subject to the **constraint**: include only to the extent it is *probable that a significant reversal will not occur*. Handle significant financing components (expedient: skip if gap <= 1 yr), non-cash consideration, consideration payable to customer (reduces revenue unless for distinct good), sales tax (net election).
4. **Allocate** by relative SSP; use observable price first; otherwise adjusted-market, expected-cost-plus-margin, or residual approach (residual only if price is highly variable or uncertain). Allocate discounts proportionately unless observable evidence shows they relate to specific POs (606-10-32-37). Variable consideration may be allocated entirely to one PO if terms relate specifically to it and the result is consistent with the allocation objective.
5. **Recognize** when/as control transfers: over time if (a) customer simultaneously receives and consumes the benefit, (b) customer controls the asset as created, or (c) no alternative use AND enforceable right to payment for work to date; otherwise point in time (indicators: present right to payment, legal title, physical possession, risks/rewards, acceptance).

**Industry playbooks**
- **SaaS / subscription.** If customer can't take possession of software without significant penalty and can't feasibly run it on its own hardware (ASC 985-20-15-5), it is a service: recognize ratably over the contract term from the date access is provided. If on-prem license of functional IP: license revenue at a point in time (when customer can use and benefit), with PCS (support) separately over time. Implementation/onboarding: distinct only if the customer could use it with other readily available resources or it isn't a significant integration; otherwise combined with subscription and recognized ratably. Usage-based fees: variable consideration allocated to the period (series guidance, 606-10-32-40) - recognize as usage occurs. Free months / ramp deals: straight-line the total over the term unless the pattern reflects delivery of value (usually straight-line for SaaS). Multi-year prepayments: contract liability (deferred revenue), no financing component if purpose is not financing (expedient/argument). Reseller/partner: gross vs net per principal test.
- **Professional services.** T&M: practical expedient "right to invoice" (606-10-55-18) recognizes as invoiced. Fixed fee: over time with an input method (hours/cost-to-cost); estimate-at-completion reviewed monthly; loss-making contracts: ASC 605-35-style provision for onerous contracts is *not* in ASC 606 for services, so assess ASC 450 / ASC 340-40 impairment. Retainers: service-readiness obligations ratable.
- **Product.** Point in time at shipment or delivery depending on shipping terms (FOB shipping point vs destination) and customer acceptance; right of return = refund liability + return asset (606-10-55-22); bill-and-hold only if substantive reason, identified separately, ready for transfer, can't be redirected (606-10-55-83). Rebates/volume discounts = variable consideration, accrue at expected rate, true-up quarterly. Warranty: assurance-type -> ASC 460 accrual; service-type (separately priced) -> separate PO.
- **Principal vs agent** (606-10-55-36 to 55-40): ask whether the entity controls the specified good or service *before* it transfers to the customer. Indicators (not a checklist, but support the control conclusion): (a) primarily responsible for fulfillment, (b) inventory risk before or after transfer, (c) discretion in setting price. Marketplaces, freight forwarders, ad resellers, staffing pass-throughs and software resale are the common SMB battlegrounds. Principal -> gross; agent -> net (fee/commission). Document by contract clause: who the customer's contract counterparty is, who bears credit risk, who can redirect the service.
- **Contract modifications** (606-10-25-10 to 25-13): (1) separate contract if adds distinct goods/services at SSP-reflecting price -> prospective, new contract; (2) else if remaining goods/services are distinct from those already delivered -> terminate old, create new (prospective, reallocate remaining consideration); (3) else (not distinct, e.g., integrated project) -> cumulative catch-up adjustment. Price-change-only modifications are usually (2) or (3). Unpriced change orders: estimate if enforceable; otherwise constrain.
- **Contract costs (ASC 340-40).** Incremental costs of obtaining a contract (sales commissions) capitalize if expected benefit > 1 yr (expedient to expense if <= 1 yr); amortize over the *expected customer life* if renewals are not paid commensurate commission (typical SaaS: 3-5 years; document the analysis, don't default to contract term). Costs to fulfill: capitalize if relate directly to contract, generate resources used to satisfy PO, and are recoverable. Impairment test when carrying amount exceeds remaining consideration less remaining costs. Capitalized commissions on a balance sheet = a deferred-asset roll-forward the auditor will test.
- **Balance-sheet accounts.** Contract asset (right to consideration conditional on something other than time), receivable (unconditional), contract liability (deferred revenue). Presentation per contract, net. Interaction with ASC 326 (contract assets in CECL scope).

**Revenue recognition schedule build (spreadsheet or Kick/NetSuite rev-rec module)**
1. Contract register: customer, contract ID, start/end, TCV, billing frequency, PO list, SSP, allocation, pattern, start date for recognition.
2. Monthly waterfall: opening deferred revenue + billings - revenue recognized = closing deferred revenue; tie to GL each month; check variance < $1 (or $100 for portfolios).
3. Unbilled receivable/contract asset schedule for revenue recognized ahead of billing.
4. Roll-forwards of capitalized commissions.
5. Quarterly: re-test constraint on variable consideration; review modifications log; review top 10 contracts > 10% of revenue for new terms.

**Deliverables.** 606 memo per significant contract type; contract-level checklist (one page); rev-rec waterfall workbook with tie-outs; disclosure draft (disaggregation, contract balances, significant judgments; non-PBE exemptions applied).

**Red flags.** Revenue recognized on invoice date by habit; deferred revenue not reconciled to billing system; side letters, free trials, "termination for convenience" clauses that shorten contract term (enforceable term = period of enforceable rights/obligations); channel stuffing near period end; commissions expensed when they should be capitalized (auditors test this); principal/agent changed without memo.

**Benchmarks.** No credible public benchmark for SMB rev-rec error rates found; skip. Close-date target for revenue cut-off: billing data frozen BD+1, rev-rec waterfall tied BD+3 `[H]`.

**Sources.** ASC 606-10, 340-40, 985-20-15-5; FASB TRG papers; AICPA Revenue Recognition Audit & Accounting Guide (SaaS chapter); KPMG/Deloitte Revenue Roadmap (dart.deloitte.com). `[M]`

---

### 2.4 `asc842-lease-accounting`

**Private-company facts** `[M]` unless tagged
- ASU 2016-02 effective for private companies' fiscal years beginning after Dec 15, 2021 (interims after Dec 15, 2022). Any client still not on 842 has an audit-qualification problem.
- **Discount rate.** Rate implicit in lease if readily determinable (rare for lessees); else incremental borrowing rate (IBR) - secured, same term, similar economic environment - OR, as a non-PBE election **by class of underlying asset**, the risk-free rate (US Treasury constant-maturity matched to lease term at commencement). Risk-free election is the default for small teams because it avoids IBR build-up; trade-off is a larger liability (lower rate). Document the election per class (real estate, vehicles, equipment, IT).
- **Practical expedients package** (adopt as a package at transition, or if already transitioned, disclose as elected): don't reassess whether expired/existing contracts are or contain leases; don't reassess classification; don't reassess initial direct costs.
- **Short-term lease election** by class. Lease term <= 12 months and no purchase option reasonably certain -> expense straight-line; no ROU asset.
- **Lessee non-lease components**: separate or combine by class; combining is allowed by election.
- **Classification (lessee) - finance if ANY**: (1) transfers ownership; (2) purchase option reasonably certain; (3) lease term is the major part (>= 75% as bright-line reference) of remaining economic life; (4) PV of payments + residual guarantees >= substantially all (>= 90% reference) of fair value; (5) specialized asset with no alternative use. Else operating.
- **Common-control leases (ASU 2023-01)**: non-PBE alternative to use written terms and conditions in the arrangement to determine whether a lease exists and its classification; leasehold improvements in common-control leases are amortized over their useful life to the common-control group (not limited by lease term) as long as the lessee controls use of the underlying asset through the lease - applies to all entities. Highly relevant to holdco / real-estate-LLC structures where an operating company leases from an owner-affiliated LLC. Also: if the lessor entity is consolidated under the ASU 2018-17 alternative, leasing is eliminated.
- **Lease term**: noncancelable period + renewal options reasonably certain to be exercised + termination options reasonably certain NOT exercised. Re-assess only upon triggering events (significant leasehold improvements, sublease, contractual trigger).
- **Remeasurement**: modification not accounted as separate contract -> remeasure liability with updated discount rate (the risk-free rate at modification date if elected). Separate contract if grants additional ROU at SSP.
- **Variable payments**: index-based (CPI) measured at commencement rate; subsequent changes expensed as variable; usage-based, CAM true-ups expensed as incurred.
- **Sale-leaseback**: sale only if the transfer meets ASC 606 control transfer and the leaseback is not a finance lease / repurchase option not at FMV. Failed sale -> financing. Common in owner real-estate deals; always requires a memo.
- **Embedded leases**: scan service contracts (data-center colocation, logistics with dedicated trucks/warehouses, manufacturing contracts with dedicated equipment). Test: identified asset (substantive supplier substitution rights?) + right to obtain substantially all benefit + right to direct use.

**Process**
1. Build **lease inventory**: pull contracts from AP vendor list of rent/equipment payees, GL accounts for rent/equipment/vehicle, real-estate list, IT/hosting vendors, vehicle fleet.
2. For each: commencement date, term, renewal/termination options with reasonably-certain assessment, payments (fixed/in-substance fixed/variable), escalation, incentives (TI allowance), initial direct costs, restoration obligations, discount rate, class.
3. Classify. Compute liability = PV(payments) at the selected rate; ROU = liability + prepaid + IDC - incentives.
4. Amortization schedule (operating: straight-line single lease cost, ROU plug; finance: interest + straight-line amortization).
5. Month-end: JE for lease cost, liability accretion, ROU amortization; tie to rent GL.
6. Presentation: ROU assets and lease liabilities (current/non-current) separately; disclosures (private: maturity analysis, weighted-average term and rate for non-PBE where required - confirm current exemptions `[?]`).
7. Annual: reassess term and index payments, impairment under ASC 360, renewals coming within 12 months.

**Thresholds.** Capitalization threshold for equipment leases: aggregate class policy, e.g., leases < $5,000 annual payments or underlying asset < $5,000 new-value (ASC 842 allows a policy; no bright-line in GAAP) `[H]`.

**Deliverables.** Lease register (Excel), ROU/liability roll-forward tie to GL, memo on elections, disclosure draft.

**Red flags.** Month-to-month holdover leases treated as short-term indefinitely when business intends to stay > 12 months (term must reflect economic penalty); related-party leases without written terms; unreconciled lease liability vs rent expense; building lease with a 5-year renewal option and large leasehold improvements (renewal is often "reasonably certain").

**Sources.** ASC 842; FASB ASUs 2016-02, 2021-09 (lessor discount rate for non-PBEs), 2023-01; Deloitte/PwC lease roadmaps. `[M]`

---

### 2.5 `stock-comp-409a-asc718`

**Private-company rules** `[M]`
- **Measurement.** Equity-classified awards: grant-date fair value, recognized over requisite service period (straight-line or graded). Liability-classified (cash-settled SARs, phantom, puts): remeasure each period. Nonpublic entities may use **calculated value** (peer-group volatility) if own volatility is not estimable; may elect **intrinsic value** only for liability awards. Performance conditions: recognize if probable. Liquidity-event vesting (IPO / change in control): no expense until the event occurs.
- **ASU 2021-07 practical expedient** (non-PBE, equity-classified awards): use "reasonable application of a reasonable valuation method" for current share price, with a rebuttable presumption that a valuation is reasonable if it is the same 409A-style process. Requires disclosure of the policy.
- **Forfeitures:** estimate or account as occur (election).
- **Modifications:** incremental fair value (ASC 718-20-35-3); repricing = modification; cancellation + replacement.
- **Profits interests / LLC units (ASU 2024-01)**: clarifies whether profits-interest and similar awards are in 718 scope; effective for non-PBEs annual periods beginning after Dec 15, 2025 `[M]` - verify `[?]`. Practical: an LLC profits-interest with a distribution threshold and service condition is typically a share-based payment to an employee/service provider; if it's an unvested capital interest you must determine employee vs non-employee and value with OPM/waterfall.
- **Non-employee awards**: same model as employees (ASU 2018-07).
- **Tax links:** ISO limits ($100k/year first exercisable), 83(b) within 30 days of grant for restricted stock/early exercise (no extension), 409A.

**409A cadence and refresh triggers** `[M]`
- Safe-harbor presumption of reasonableness (Treas. Reg. 1.409A-1(b)(5)(iv)(B)): independent appraisal as of a date no more than 12 months before the grant AND valuation not stale due to material events.
- Refresh immediately on: new priced equity round or convertible conversion, term sheet / LOI / acquisition inquiry, material customer win/loss, > 20-25% change in revenue run-rate or forecast `[H]`, new debt or large distribution, key employee departure, market multiples shift materially.
- Penalty for failure: employee-level 20% additional federal tax + premium interest on discounted options (+ state, e.g., CA 5%); company has withholding and reporting exposure.
- Method choice: OPM backsolve (recent round), PWERM (near-term exit scenarios), hybrid. DLOM typically 15-35% `[H]`. Valuation firm typical cost $3k-$10k per valuation for early-stage `[H]`. AICPA Practice Aid "Valuation of Privately-Held-Company Equity Securities Issued as Compensation" is the reference.

**Process.** (1) Grant file per award: board approval date (grant date requires mutual understanding of key terms + approval), strike, vesting, valuation date used. (2) Cheap-stock check: compare grant FMV vs latest preferred price. (3) Expense schedule (Excel): fair value x shares / service period; sensitivity for forfeitures. (4) Booking: Dr stock comp (by function - COGS/R&D/S&M/G&A), Cr APIC. (5) Quarterly: true-up on vesting changes and terminations; confirm cap-table (Carta) ties to expense schedule. (6) Disclosures: plan description, grants/forfeitures/exercises roll-forward, valuation method and assumptions (non-PBE exempt from some).

**Red flags.** Options granted before board approval; valuation date > 12 months; grants after term-sheet signed using old 409A; profits interests granted to non-employee consultants without ASC 718 analysis; Carta/cap table not reconciled to board minutes.

**Sources.** ASC 718; IRS Reg. 1.409A-1; AICPA Equity Compensation Practice Aid. `[M]` Tax item OBBBA does not change 409A.

---

### 2.6 `income-tax-provision-asc740`

**Scope.** Book provision; tax-return planning belongs to the tax domain.

**Rules** `[M]` unless tagged
1. **Entity gate.** C-corp: full federal + state current and deferred. S-corp/LLC pass-through: no federal entity-level expense; record state entity taxes (franchise, gross receipts, composite/withholding, PTET), disclose tax status. Built-in-gains tax for recent S-corp conversions.
2. **Deferred taxes.** Temporary differences x enacted rate (federal 21% + blended state net of federal benefit). Typical SMB items: bonus depreciation/§179 (now larger post-OBBBA), accrued liabilities, deferred revenue (Section 451(b)/§ 451(c) advance-payment deferral), capitalized R&E (now largely resolved - see below), 163(j) carryforwards, NOLs (80% limitation post-2017), Section 481(a) method-change adjustments, inventory 263A, bad debt reserve (book vs specific write-off), stock comp.
3. **Valuation allowance.** Assess more-likely-than-not realizability using four sources of income (reversing taxable temporary differences, future taxable income, tax-planning strategies, carryback). Cumulative loss in recent three years = strong negative evidence. Document the weight.
4. **Uncertain tax positions (ASC 740-10).** Two-step recognition (more-likely-than-not, then largest amount >50% likely). Private companies may elect to disclose less (tabular reconciliation still required for non-PBE? - non-PBEs are exempt from the tabular reconciliation of UTBs `[M]` confirm `[?]`). Common SMB UTPs: worker classification, sales-tax nexus (Wayfair - economic nexus thresholds typically $100k / 200 transactions), state income nexus, R&D credit, S-corp reasonable compensation.
5. **PTET.** Elective pass-through entity tax paid by the entity to work around the federal SALT cap. Post-OBBBA (signed July 4, 2025): SALT cap raised to $40,000 for 2025 (indexed +1%/yr through 2029, phase-down above $500k MAGI) and PTET election remains valuable for high earners above the phase-down; sunset reverts to $10,000 in 2030. `[M]` for OBBBA numbers - tax agent should verify. Accounting: policy election - treat entity-level payment as (a) income-tax expense of the entity (gross-up deferred taxes) or (b) owner distribution - pick one and apply consistently; state refund timing matters.
6. **OBBBA effects on deferred taxes** (enacted July 4, 2025; effect recorded in the period of enactment, i.e., Q3 2025 for calendar-year filers): 100% bonus depreciation permanent for property acquired after Jan 19, 2025 (reduces deferred tax asset on prior 40/60/80% property only prospectively; new additions generate larger DTLs); new IRC §174A allows immediate expensing of domestic R&E for tax years beginning after Dec 31, 2024, with eligible small businesses (avg gross receipts <= $31M) allowed to apply retroactively to 2022-2024 and all taxpayers allowed to deduct remaining unamortized domestic amounts over 1 or 2 years - this unwinds capitalized-R&E deferred tax assets built since 2022; foreign R&E still 15-year amortization; §163(j) uses EBITDA (add back depreciation/amortization) for tax years beginning after Dec 31, 2024; 199A made permanent. `[M]`, tax agent should confirm and add details.
7. **ASU 2023-09 (income tax disclosures).** Non-PBEs: effective for annual periods beginning after Dec 15, 2025 (calendar 2026 first) `[V]`; prospective or retrospective. Non-PBEs are not required to give the full numerical rate reconciliation with categories and 5% threshold; they give a *qualitative* description of the specific reconciling-item categories (state/local taxes, foreign, tax credits, nontaxable/nondeductible items, changes in valuation allowance, etc.) `[V]`. All entities: income taxes paid (net of refunds) disaggregated by federal, state, foreign, and individual jurisdictions >= 5% of total; pretax income split domestic vs foreign; income tax expense split federal/state/foreign. `[M]` - verify details `[?]`. Practical task: capture cash taxes paid by jurisdiction from the AP/cash ledger starting 1/1/2026.
8. **Process (quarterly/annual).** (a) Pull TB and tax-basis adjustments; (b) permanent vs temporary differences; (c) compute current; (d) deferred rollforward by item; (e) valuation allowance; (f) UTP review; (g) rate reconciliation; (h) tie to return provision (true-up when return filed, typically Q3/Q4 of next year); (i) footnote draft; (j) deferred-tax-by-jurisdiction check for multi-state.

**Deliverables.** Provision workbook (current/deferred, ETR rec), footnote draft, memo on valuation allowance / PTET / UTP.

**Red flags.** No deferred taxes on C-corp "because cash basis" tax; no state provision when operating in 10 states; ETR far from statutory with no reconciliation; not recording the Q3-2025 OBBBA catch-up (catch-up lives in the year-end 2025 statements if first reported then); S-corp with built-in-gains exposure and no analysis.

**Sources.** ASC 740; Pub. L. 119-21 (OBBBA); IRS notices on §174A (Notice 2025-23 transition guidance `[?]`); RSM/CBH/BDO ASU 2023-09 summaries (web search above); The Tax Adviser Oct 2026 article on private company adoption (search result; not read in full). `[V]`/`[M]`.

---

### 2.7 `business-combination-ppa-goodwill`

**Step 0 - Is it a business?** Screen test (ASC 805-10-55-5A): if substantially all of the fair value of gross assets acquired is concentrated in a single identifiable asset (or group of similar assets) -> asset acquisition (no goodwill; cost allocated by relative FV; transaction costs capitalized; no contingent-consideration FV at close). Else assess whether inputs + substantive process exist. `[M]`

**Process for business combinations** `[M]`
1. Identify acquirer (control), acquisition date (control transfers), consideration.
2. Measure consideration at FV: cash, equity, assumed debt payoffs, **contingent consideration** (earnouts at FV at acquisition; liability-classified remeasured through earnings each period; equity-classified not remeasured; if payment tied to continued employment of seller -> compensation expense, not consideration - 805-10-55-25). Holdbacks/escrows.
3. Identify and measure assets and liabilities at FV: tangible assets, customer relationships, trade names, developed technology, backlog, non-competes, favorable/unfavorable leases (now through ROU), deferred revenue (ASU 2021-08: acquirer applies ASC 606 to acquired contract liabilities, not FV haircut; applies to all entities), working capital, debt, deferred taxes (DTL on book-tax step-up in stock deals; none in asset deals with 338(h)(10) or asset purchase where tax basis steps up -> goodwill tax-deductible over 15 years).
4. Goodwill = consideration - net FV identifiable. Bargain purchase -> reassess, then gain.
5. **PCC alternatives** (elect for all, up front):
   - ASU 2014-18: don't separately recognize customer-related intangibles that cannot be separately sold/licensed (most customer relationships, e.g., contractual-only) or non-competes; these fold into goodwill. Must also elect ASU 2014-02. Can save 30-50% of the valuation cost `[H]`.
   - ASU 2014-02: amortize goodwill straight-line, <= 10 years (shorter if more appropriate for the useful life of primary asset), test impairment only when triggering event (ASU 2021-03: evaluate triggering event only at reporting date), at entity level or reporting-unit level (choose and apply consistently); impairment = carrying amount over fair value, capped at goodwill (one step). Interim/qualitative screen first.
6. **Measurement period**: up to 1 year from acquisition date; adjustments recorded as discovered with retrospective effect on the opening balance sheet (ASU 2015-16: record in the period identified).
7. **Acquisition costs** (legal, banker, diligence) -> expense as incurred (business combination); capitalized in asset acquisitions.
8. **Valuation support**: for acquisitions > $1-2M intangible-heavy, engage a valuation specialist (common methods: multi-period excess earnings for customer relationships, relief-from-royalty for tradename/tech, with-and-without for non-competes) `[H]`.
9. **Disclosures** (non-PBE): nature, consideration, major classes, goodwill, pro-forma revenue/earnings only for PBEs (non-PBEs exempt from pro forma) `[M]`.

**Goodwill - existing balance.** If no election made and goodwill exists, you can adopt amortization prospectively at the start of the fiscal year with a policy change (preferability); existing and future. If no election: annual impairment test (qualitative Step 0 option, then quantitative at reporting-unit level). Trigger events: loss of major customer, sustained losses, covenant breach, market decline, sale negotiations at < carrying value.

**Red flags.** PPA done after audit starts; earnout classified as compensation or consideration without documentation; no deferred taxes recorded; goodwill not amortized and not tested; separate customer-list valuations while claiming ASU 2014-18 alternative; closing balance sheet != purchase accounting opening balance sheet (working-capital true-up unrecorded).

**Deliverables.** Business-vs-asset memo; PPA memo and schedule; goodwill roll-forward; earnout fair value schedule; opening balance sheet; integration journal entries.

**Sources.** ASC 805, 350-20; ASUs 2014-02, 2014-18, 2015-16, 2021-03, 2021-08; AICPA/ASA/RICS "Valuation of Assets Acquired in a Business Combination" practice aid. `[M]`

---

### 2.8 `cecl-allowance-private`

**Facts.** ASC 326-20 effective for non-PBE, non-SEC-smaller-reporting companies: fiscal years beginning after Dec 15, 2022 (ASU 2019-10 deferral) `[M]`. In scope for most SMBs: trade receivables, contract assets (606), notes receivable, net investments in leases, held-to-maturity securities. Out of scope: receivables between entities under common control (ASC 326-20-15-3 carve-out - confirm) `[?]`, receivables from operating-lease lessors' operating leases (842), AFS securities (separate 326-30).

**ASU 2025-05** `[V]` (via Deloitte/KPMG/BDO/RSM/Crowe summaries): issued July 30, 2025; effective for all entities for annual periods beginning after Dec 15, 2025 (including interim periods within) - prospective. Practical expedient (all entities): when estimating expected credit losses on *current* accounts receivable and *current* contract assets (606), assume current conditions as of balance-sheet date persist for the remaining life (no reasonable-and-supportable forecast adjustment). Accounting policy election (non-PBEs only, requires the expedient): consider cash collections after balance-sheet date up to the date financial statements are available to be issued when estimating the allowance. Disclosure: whether expedient and election are elected. Eligibility details differ between exposure draft and final in some summaries; confirm against ASU text `[?]`.

**Method selection (SMB default)** `[H]`
1. Pool by shared risk characteristics: customer class (enterprise / SMB / government), region, channel, product, payment terms.
2. Loss-rate (provision matrix) by aging bucket: current, 1-30, 31-60, 61-90, 91-120, >120 days past due; rate = historical write-offs / balance in that bucket, 3-year lookback minimum, weighted to recent; use cohorts if write-off timing lags.
3. Specific reserve for individually evaluated accounts: customer in bankruptcy, dispute > 90 days, concentration > 10% AR.
4. Forward-looking adjustment (qualitative): unemployment/GDP/industry delinquency; under ASU 2025-05 expedient this step is dropped for current AR.
5. Subsequent collections (if elected) reduce the reserve for balances collected before the issuance date.
6. Write-off policy: written off after 180 days past due or bankruptcy / uncollectable proof (define). Recoveries credit allowance.
7. Roll-forward: beginning allowance + provision - write-offs + recoveries = ending; test provision / revenue trend; audit expects the rate table, pool definitions and write-off history schedule.

**Deliverables.** Allowance workbook (aging + rates + qualitative factors), policy memo, disclosure (roll-forward required by ASC 326-20-50-13).

**Red flags.** Allowance as a % plug unchanged for years; write-offs > allowance two quarters running; related-party receivables lumped in; no review of credit memos vs bad debt expense (reclassification games).

**Benchmark.** Typical B2B allowance 1-3% of gross AR; > 5% signals credit-quality or collection-process issue `[H]`.

---

### 2.9 `consolidation-vie-intercompany`

**Consolidation decision tree** `[M]`
1. Is the investee a VIE? (ASC 810-10-15-14: equity at risk insufficient; equity holders lack power, obligation to absorb losses, or right to receive residuals; or voting rights disproportionate to economics with substantially all activities on behalf of the investor with disproportionately few voting rights.)
2. If VIE: consolidate if primary beneficiary (power to direct most significant activities AND obligation to absorb losses / right to receive benefits that could be significant). Related-party/de facto agent tie-breaker applies.
3. If not VIE: voting model - majority voting interest / general partner control; kick-out rights.
4. **Private-company alternative (ASU 2018-17, effective FY beginning after Dec 15, 2020):** a private company (not PBE) need not apply VIE guidance to a legal entity under common control with the reporting entity if the reporting entity and the legal entity are under common control (not necessarily leasing), and the reporting entity doesn't directly or indirectly have a controlling financial interest in the entity under the VIE model. Must be elected for all qualifying entities, disclose. Under the broadened version (since 2018-17), indirect interest via common control group is considered on a "proportionate" basis when evaluating decision-making fees. Highly useful for owner-controlled real-estate LLC that leases to operating company: previously leasing arrangement alternative (ASU 2014-07). Under ASU 2023-01 the leasing can use written terms. Disclosures: carrying amounts, nature of the arrangement, terms. Caveat: for non-consolidated common-control lessors the operating company's lease still must apply 842 using ASU 2023-01 alternative.
5. **ASU 2025-03 (acquirer in a VIE acquisition)** - FY beginning after Dec 15, 2026 per secondary summary `[V-weak]`: identify the accounting acquirer (using ASC 805-10-55-12 to 55-15) when a VIE that meets the definition of a business is acquired primarily through exchange of equity interests. Relevant for holdco reverse-merger-like structures.

**Multi-entity consolidation workbook (monthly)**
1. Entity list with ownership %, functional currency, fiscal year-end, consolidation method (full / equity / cost), NCI %.
2. Trial balance per entity mapped to a *common* consolidation COA (see 2.14 - use "consolidation account" mapping column).
3. Intercompany matrix: rows = seller/lender, columns = buyer/borrower, cells = IC AR/AP, IC revenue/expense, IC loans, interest, management fee, dividends, equity contributions. Both sides must agree within tolerance.
4. Tolerance and escalation: matrix differences > $1,000 or 0.1% of the IC balance (whichever greater) must be resolved before consolidation close; FX differences posted to CTA / FX gain-loss per ASC 830. `[H]`
5. Elimination entries in order: (a) investment in sub vs sub equity (at acquisition, then NCI share of earnings); (b) IC receivables/payables; (c) IC revenue/COGS or expense/income; (d) IC loans and accrued interest; (e) unrealized IC profit in inventory or fixed assets (eliminate profit not yet realized to third parties; defer & reverse via depreciation); (f) dividends from subs; (g) NCI rollforward (share of net income, contributions, distributions).
6. Out-of-balance check: consolidated TB debits = credits; Elimination column nets to zero; IC accounts net to zero.
7. Roll-forwards: consolidated equity (parent + NCI), cash by entity ties to bank, debt by entity.
8. Intercompany settlement policy: settle monthly via a single "due to/due from" clearing; no netting of IC with third-party; document transfer pricing for management fees (reasonable allocation base - revenue, headcount, time) and match tax (sales tax / state apportionment effects).
9. Presentation: consolidated statements + consolidating schedules (supplementary info) for lender/audit.

**Holdco-specific.** (a) Equity-method for < 50% non-controlled; (b) common-control mergers: accounted at carryover basis, retrospectively combined as if on the same date (ASC 805-50); (c) push-down accounting optional for acquired sub; (d) tax - consolidated returns vs separate; (e) guarantees and cross-collateralization -> debt covenants measured on consolidated basis.

**Red flags.** IC balances not eliminated for 3+ months (suspense accumulates); sub with different year-end; intercompany loans with no note and no interest (tax imputed interest, §7872); mgmt fees not matching deduction; VIE conclusion never documented.

**Deliverables.** Consolidation workbook, IC matrix, memo on consolidation scope and ASU 2018-17 election.

---

### 2.10 `debt-modification-covenants-asc470`

**Rules** `[M]`
1. **Modification vs extinguishment (ASC 470-50-40-10).** Compare PV of cash flows under new terms (including fees paid to the lender, net of fees received) discounted at the *original effective rate* to PV of remaining cash flows under old terms. If difference >= 10% -> extinguishment (new debt at FV; gain/loss = reacquisition price - net carrying amount, including unamortized issuance costs). < 10% -> modification (no gain/loss; adjust effective rate prospectively).
2. **Fee treatment.** Extinguishment: fees paid to creditor are part of the gain/loss; third-party costs capitalized and amortized with new debt. Modification: fees paid to creditor capitalized (as discount/debt issuance cost), amortized over remaining term; third-party costs expensed as incurred. `[M]` (ASC 470-50-40-17 and 40-18).
3. **Revolvers (ASC 470-50-40-21).** Compare borrowing capacity before vs after: if new capacity >= old capacity, unamortized fees and new fees are deferred and amortized over the new term; if less, write off pro rata the fees related to the decreased capacity. Revolver costs may be presented as an asset (ASU 2015-15).
4. **Term-loan debt issuance costs** presented as direct deduction from the liability; amortize using effective-interest method (straight-line permitted if not materially different).
5. **Covenant violations and classification (ASC 470-10-45-11, 45-1).** If debt is callable at balance-sheet date due to violation, classify as current unless lender waived for > 12 months (or until covenant measured again, if violation cured within grace period and probable cure) AND the entity is not likely to violate again within 12 months. Subjective acceleration clause (MAC) with no history of use: no reclass but disclose; with probable acceleration -> current. Cross-default provisions across entities. Lock-box arrangements with subjective acceleration -> current (ASC 470-10-45-5). `[M]`
6. **Going concern (ASC 205-40).** Management assesses at each annual and interim period: whether conditions raise substantial doubt about ability to continue as going concern within 1 year after the date FS are *issued/available to be issued*. Debt covenant breaches, maturities within 12 months, cash runway < 12 months all feed this. Management plans can alleviate only if probable of being effectively implemented AND mitigating.
7. **Hybrid instruments.** ASU 2020-06 simplified convertible debt (no BCF/cash-conversion models for most); SAFEs/convertible notes: classify as liability (FV through earnings if embedded features need bifurcation); warrants issued with debt: allocate proceeds to debt and warrants (equity-classified if ASC 815-40 criteria met).
8. **PPP/EIDL residue.** PPP forgiveness (ASC 470-50 extinguishment vs grant analogies) - mostly historical; check 2021 auditor positions.
9. **Compute covenant tests** (monthly): Debt/EBITDA, DSCR, current ratio, minimum liquidity, fixed-charge coverage; EBITDA definition from credit agreement (add-backs caps), test frequency, cure rights, equity cures. Build covenant dashboard and forecast headroom 4 quarters out; flag headroom < 15% `[H]`.

**Process for refinancing.** (1) Model old vs new cash flows (Excel), (2) 10% test, (3) memo, (4) JE, (5) update amortization schedule, (6) disclose (maturities for 5 years, terms, covenants, collateral, defaults), (7) covenants compliance certificate prepared and signed by CFO, (8) lender reporting calendar.

**Red flags.** Covenant breach discovered at audit time; waiver letter dated after year-end that only covers the one quarter; debt classified long-term with lender right to call; unamortized fees not written off in extinguishment; related-party loans without interest or note.

**Deliverables.** Debt memo (10% test), covenant compliance workbook, debt schedule, classification analysis.

---

### 2.11 `capitalized-software-asc350-40`

**Current rules (pre-ASU 2025-06)** `[M]`
- **Internal-use software (ASC 350-40)**: three stages: preliminary project (expense), application development (capitalize: external direct costs, payroll and payroll-related costs of employees directly associated, interest per ASC 835-20), post-implementation/operation (expense). Upgrades/enhancements capitalized only if they add functionality. Amortize straight-line over expected useful life (commonly 3-5 years), beginning when ready for intended use; impairment per ASC 360-10 (or 350-40-35-1 for software not expected to provide substantive service potential).
- **Software to be sold, leased, or marketed (ASC 985-20)**: expense until **technological feasibility** (detail program design or working model) then capitalize until general release; amortize greater of ratio method or straight-line over estimated economic life. SaaS companies developing the platform used to serve customers (hosted, customer cannot take possession) typically fall under 350-40, not 985-20. Hybrid/dual-purpose requires judgment; memo it.
- **Cloud computing arrangements (hosting service contracts; ASU 2018-15)**: implementation costs follow 350-40 stages; capitalized as prepaid/other asset (not PP&E/intangible); amortize over the term of the hosting arrangement (including reasonably certain renewals) in the same income-statement line as the hosting fee (opex, not D&A); cash flow classification with operating cash flows. Typical ERP implementations (NetSuite, Workday) trigger this; configuration vs customization nuance.
- **Website development (ASC 350-50)** planning/operating expensed; application/infrastructure/graphics development capitalized.

**ASU 2025-06 (internal-use software)** `[V]` secondary summaries only (BDO, RSM, KPMG, EY, Deloitte, CLA, Crowe; not the ASU text):
- Removes the project-stage framework from ASC 350-40; capitalization begins when (1) management has authorized and committed to funding the project and (2) it is probable the project will be completed and the software used to perform the intended function ("probable-to-complete" threshold, considering significant development uncertainty, e.g., novel functionality or unresolved performance requirements). This better fits agile / continuous development.
- Folds website development (ASC 350-50) into 350-40; ASC 350-50 superseded.
- Effective for all entities (no private-company delay; FASB considered and rejected) for annual periods beginning after **Dec 15, 2027** and interims within; early adoption permitted at beginning of an annual period; three transition options (prospective, modified prospective, retrospective). Confirm the transition details `[?]`.
- Decision rule for the skill: calendar-year private company -> mandatory 1/1/2028; run a parallel calculation in 2027 to show effect (likely: earlier capitalization start vs more rigorous probable-to-complete assessment; for waterfall projects less capitalization may result). Candidate for early adoption when company already uses agile and capitalizes minimally.
- Does ASU 2025-06 change ASC 985-20? No, per summaries (only internal-use) `[V]`.

**Tax interface.** For tax years beginning after 2024, OBBBA §174A permits immediate expensing of domestic software development costs (software development is treated as specified research or experimental expenditures under §174); small-business retroactive election (receipts <= $31M) available; consider book capitalization vs tax expensing -> DTL. Alternatively taxpayer can elect to capitalize and amortize over 60 months under §174A(c) `[M]`. Coordinate with tax agent. `[?]` on mechanics.

**Process.**
1. Project inventory: name, authorization date, funding approval, status, nature (internal-use vs for-sale), team members.
2. Time tracking: engineers log hours to project/epic (Jira/Harvest/Clockify); minimum viable: monthly allocation % by employee approved by engineering lead; payroll cost loaded with benefits/taxes (not overhead).
3. Capitalization decision memo per project (stage per current rule or probable-to-complete test post-ASU).
4. Capitalized-cost roll-forward: opening + additions - amortization - impairments = closing; separate by project; amortization starts when ready for use.
5. Quarterly impairment indicators: project abandoned, usage < plan; write off abandoned.
6. Auditor request pattern: timesheet support, payroll register tie, approval for the capitalizable portion; capitalization rate typically 15-40% of engineering cost for product-mature SaaS `[H]` - > 60% is an audit flag.

**Red flags.** Capitalizing maintenance/bug fixes; capitalizing before management commitment; no time records; amortizing from date of spending; bonuses to engineers tied to capitalization.

---

### 2.12 `asu-adoption-tracker`

**Purpose.** A maintained matrix of recent ASUs and whether/when they hit a non-PBE. Run at every fiscal-year-end and annually in Q4 planning.

**Matrix (dates for a calendar-year non-PBE)**

| ASU | Topic | Applies to non-PBE? | Effective (non-PBE) | Calendar-year 1st period | Tag |
|---|---|---|---|---|---|
| 2016-02 | Leases (842) | Yes | FY beginning after 12/15/2021 | 2022 | `[M]` |
| 2016-13 / 2019-10 | CECL (326) | Yes | FY beginning after 12/15/2022 | 2023 | `[M]` |
| 2021-07 | Stock comp current-price expedient | Non-PBE only | Effective on issuance | already | `[M]` |
| 2021-08 | Contract liabilities in business combos | Yes | FY beginning after 12/15/2022 | 2023 | `[M]` |
| 2023-01 | Common-control leases | Yes (alternative non-PBE) | FY beginning after 12/15/2023 | 2024 | `[M]` |
| 2023-05 | JV formation at FV | Yes (JV entities) | JV formed on/after 1/1/2025 | 2025 | `[M]` |
| 2023-08 | Crypto assets at fair value | Yes | FY beginning after 12/15/2024 | 2025 | `[M]` |
| 2023-09 | Income tax disclosures | Yes (reduced for non-PBE) | annual periods beginning after 12/15/2025 | **2026** | `[V]` |
| 2024-01 | Profits-interest awards (718) | Yes | annual periods beginning after 12/15/2025 | **2026** | `[M]`, verify |
| 2024-03 (+2025-01) | Expense disaggregation (DISE) | **No - PBEs only** | n/a | n/a | `[M]` (scope = PBEs; confirm dates: annual periods beginning after 12/15/2026, interims after 12/15/2027) |
| 2025-03 | Acquirer in VIE acquisition | Yes | FY beginning after 12/15/2026 | 2027 | `[V-weak]` |
| 2025-04 | Share-based consideration payable to a customer | Yes | FY beginning after 12/15/2026 | 2027 | `[V-weak]` |
| 2025-05 | CECL practical expedient (current AR/contract assets) | Yes (+ non-PBE election) | annual periods beginning after 12/15/2025 | **2026** | `[V]` |
| 2025-06 | Internal-use software (350-40) | Yes | annual periods beginning after 12/15/2027; early adoption permitted | 2028 | `[V]` |
| 2025-10 | Government grants (business entities) | Yes | PBE: FY beginning after 12/15/2028; other entities: after 12/15/2029 | 2030 | `[V-weak]` one source garbled; confirm |

Notes: ASU 2024-03 is the verification asked in the brief. It requires tabular disaggregation of specified expenses (purchases of inventory, employee compensation, depreciation, intangible amortization, DD&A) in the income-statement footnote for **public business entities only**; not applicable to private cos, but a non-PBE preparing statements for an SEC filing (IPO S-1) becomes a PBE. `[M]`

**Private Company Council (PCC) alternatives list** (all elect-able by non-PBEs; check the policy manual): ASU 2014-02 (goodwill), 2014-18 (intangibles in business combinations), 2014-03 (simplified hedge accounting for receive-variable/pay-fixed swaps with matching terms - confirm still relevant `[?]`), 2018-17 (VIE common control), 2021-03 (goodwill triggering event), 2021-07 (stock comp), 2023-01 (common control leases), 2025-05 (CECL election). Disclosure/scoping exemptions for non-PBEs: ASC 280 segment reporting, ASC 260 EPS, many ASC 820 level-3 detail, ASC 606 reduced disclosures, ASC 842 reduced, pro forma in ASC 805. `[M]`

**Process.** (1) Download FASB "Accounting Standards Updates Issued" list and KPMG/Deloitte effective-date tables; (2) filter to non-PBE; (3) classify as applies / n.a. / elect; (4) for each applicable ASU assign owner, effort, effective period, and disclosure of recently issued (private may omit immaterial) ; (5) write adoption plan 12 months ahead; (6) update policy manual.

**Verification gap.** I could not verify any ASU issued between Jan 2026 and Dec 2026 (FASB's 2026 releases). The skill must run a live check at FASB.org/KPMG "ASU effective dates" PDF (2026 edition appeared in search results: `kpmg.com/.../frv/pdf/2026/asu-effective-dates.pdf`).

---

### 2.13 `cash-to-accrual-gaap-conversion`

**Triggers.** Lender/investor/acquirer needs reviewed or audited GAAP; company outgrew cash; tax method change (§448 gross-receipts test: C-corps and partnerships with C-corp partners must use accrual above the average annual gross-receipts threshold, $31M for 2025 `[M]`; $32M for 2026 per Rev. Proc. 2025-32 `[?]`; also inventory §471/263A relief below the same threshold).

**Decision before work (30 min).** Is GAAP necessary? Alternatives: modified cash-basis / tax-basis audited statements (AU-C 800 special-purpose framework) cost less and need less conversion. Document the decision and the user of FS. `[M]`

**Conversion process (cutoff = last month-end)**
1. **Define opening date(s).** For audit of year N: need balance sheet at 12/31/N-1 (opening) and 12/31/N; presenting comparative year N-1 requires GAAP at 12/31/N-2. Start with the latest year and decide comparative vs single-year presentation.
2. **Accounts to build**, using the sequence below, each with a supporting schedule and source documents:
   1. Bank/cash: reconcile; add outstanding checks/deposits in transit; presented as book balance.
   2. **AR**: open invoices at cutoff (billing system aging), unbilled revenue per rev-rec analysis (ASC 606), allowance (2.8), returns reserve. Entry: Dr AR / Cr revenue (opening retained earnings for prior periods).
   3. **Inventory**: physical count and cost roll-back; LCNRV; capitalized overhead; consignment/in-transit.
   4. **Prepaids**: insurance, software, rent, deposits - from invoices paid but covering future periods; amortize.
   5. **Fixed assets**: fixed-asset register (cost, accumulated depreciation by class); if expensed historically on cash/tax basis, rebuild from invoices for items > capitalization threshold; depreciation per book lives (straight-line); cap policy threshold e.g., $2,500-$5,000.
   6. **Intangibles / capitalized software / goodwill**: from acquisition docs.
   7. **Leases (842)**: lease inventory, ROU, liabilities (2.4).
   8. **AP**: open bills at cutoff + **search for unrecorded liabilities**: review all disbursements and vendor invoices received for 60-90 days after cutoff, determine period of service; accrue.
   9. **Accrued expenses**: payroll accrual (days from last pay date to period-end), PTO (ASC 710-10-25: accrue for vested/accumulating rights), bonuses and commissions earned, payroll taxes, accrued interest, utilities, professional fees, sales/use tax payable, credit-card balances, customer deposits/gift cards/gift certificates.
   10. **Deferred revenue/contract liabilities**: customer prepayments and unearned subscriptions/maintenance.
   11. **Debt**: lender statements, accrued interest, unamortized costs.
   12. **Income taxes**: C-corp deferred taxes (2.6); pass-through state taxes.
   13. **Equity**: roll-forward from inception: stock issuance, distributions, accumulated earnings; opening retained earnings = plug that must be explainable as cumulative effect; no plug beyond a "tie-out difference" documented < 0.5% of total assets `[H]`.
3. **Prior-year P&L effect.** Year N P&L = cash-basis P&L + change in accrual balances (Δ AR + Δ prepaid + Δ inventory - Δ AP - Δ accrued - Δ deferred revenue) - depreciation +/- other adjustments. Build as a bridge ("cash to GAAP net income bridge") for each year presented; this bridge is the key auditor schedule.
4. **Retroactive application.** Conversion from non-GAAP to GAAP is not a change in accounting principle under ASC 250; it is a correction of the basis of presentation: restate the opening balance sheet with a "cumulative adjustment" to retained earnings (disclose in notes as "conversion from [cash/tax] basis to US GAAP"). Auditors may require a reconciliation of net income and equity (cash to GAAP). `[M]` confirm presentation with auditor.
5. **Tax basis stays cash?** If tax remains cash (allowed under §448 small business), book GAAP vs tax cash -> temporary differences -> deferred taxes for C-corps; for pass-throughs track as M-1/M-3 differences only.
6. **Tax method change.** If tax must move to accrual: Form 3115 (automatic change under Rev. Proc. 2015-13 / 2025 consolidated list; DCN for cash to accrual (DCN 233? `[?]`), §481(a) adjustment: positive spread over 4 years, negative in 1 year; file with return, copy to national office; due by return due date including extensions). `[M]`
7. **Process-forward.** After conversion, build monthly close routines (accrual JE checklist: payroll, PTO, revenue, commission, prepaid amortization, depreciation, interest, bonus, tax) and a "recurring accrual register".

**Timeline benchmark** `[H]`: for a $10-30M revenue company with decent records, 6-10 weeks for first conversion with a one-year-only presentation; 12-16 weeks if comparative and inventory and leases involved.

**Deliverables.** Opening balance sheet with tie-out; cash-to-GAAP bridge by year; supporting schedules (AR aging, AP search, accruals, fixed asset register, deferred revenue, leases, equity roll-forward); restated COA mapping; policy manual draft; memo on basis conversion.

**Red flags.** Revenue recognized on cash receipt (unbilled / deferred missing); AP only from open bills (no unrecorded liabilities search); no equity roll-forward; credit-card liabilities treated as expense when paid; sales-tax payable ignored; employees paid in arrears without payroll accrual.

---

### 2.14 `chart-of-accounts-design`

**Design principles** `[H]` (practitioner consensus; not authoritative)
1. **Accounts = nature (what), dimensions = who/where/why.** Resist "account explosion": use departments/classes/locations/projects/entities as dimensions (QBO classes + locations; NetSuite segments; Sage Intacct dimensions) instead of creating accounts like "Marketing - Salaries - NYC". Target 120-250 accounts for a $10-50M company; > 400 signals bloat.
2. **Numbering** (5-digit with room to grow, 4-digit minimum): 1xxxx Assets; 2xxxx Liabilities; 3xxxx Equity; 4xxxx Revenue; 5xxxx COGS; 6xxxx Opex (controllable); 7xxxx Other income/expense; 8xxxx Taxes; 9xxxx Statistical/intercompany. Leave 10-step gaps between groups.
3. **Gross margin integrity.** Separate cost of revenue accounts (hosting, support, implementation staff for SaaS; direct labor, materials, freight for product) from opex so gross margin is credible to investors/lenders; map payroll by department to COGS vs opex via dimension rules.
4. **Revenue accounts** by stream (subscription, usage, services, hardware, other) matching ASC 606 disaggregation; sub-accounts for contract asset/liability; discounts and returns as contra-revenue.
5. **Balance-sheet specifics**: cash by bank account; separate restricted cash; AR trade vs related-party vs unbilled; allowance; capitalized commissions; capitalized software; ROU assets and lease liabilities (current/non-current); deferred revenue current/non-current; accrued liabilities detail (payroll, PTO, bonuses, interest, taxes); due to/from affiliates (IC) one per counterparty; distributions and contributions by owner for pass-through; clear APIC, preferred, common, treasury.
6. **Intercompany accounts** standardized across entities (e.g., 19xxx IC receivable, 29xxx IC payable) with counterparty dimension; no manual "suspense" account > 0 at close.
7. **Tax mapping field** for each account (tax return line) and **consolidation mapping field** (parent account) so entities with different local COAs roll up.
8. **Rules to prevent clutter**: no "Miscellaneous" or "Ask accountant" in the final COA; "Uncategorized" and "Ask my accountant" must be zero at close; any account with < 3 transactions in 12 months is a merge candidate; a new account requires a controller's approval and a mapping.
9. **Account attributes**: type, normal balance, statement line (GAAP FS line), management reporting line, KPI link (e.g., deferred revenue for ARR bridge), recon frequency (risk rating), owner.
10. **Multi-entity harmonization**: base COA shared; entity-specific accounts in reserved ranges; same account number = same meaning across entities; location/department dimensions standard.

**Process (new or remediation).** (1) Export current COA and 24 months activity by account. (2) Classify: keep / merge / retire / rename. (3) Draft target COA + mapping table (old -> new). (4) Review with auditor/lender needs (covenant definitions e.g., EBITDA add-backs need accounts for non-recurring items). (5) Test: trial balance and P&L mapping reproduce prior-year numbers (<$1 difference). (6) Migration: recode history (preferred) or cut-over with bridge. (7) Lock changes behind approval; train AP/AR.

**Deliverables.** Target COA (xlsx) with mapping and attributes; migration plan; governance rule (one-page).

**Red flags.** Revenue and COGS accounts contain owner personal expenses; personal expenses to "Owner draws" vs "Meals"; intercompany in "Other assets"; payroll all in G&A; same vendor to multiple accounts without rule.

---

### 2.15 `close-calendar-and-thresholds`

(Existing user skills execute the close; this skill designs the calendar, targets, thresholds and risk-ratings that those skills run against.)

**Benchmarks**
- APQC "cycle time in days to complete the monthly consolidated financial statements" (calendar days): median about 6.4 days, top quartile about 4.8 days or less, bottom quartile 10+ days. Source: CFO.com "Metric of the Month" citing APQC (c.2018; ~2,300 organizations) `[V]` (vintage is old). A RAND Group article claims > 10,000 organizations: top performers <= 5 days, median 6 days, vintage unconfirmed `[V-weak]`. APQC's current benchmarking pages are members-only; the monthly-close measure has multiple definitions (calendar vs business days, consolidated vs entity) so quote the exact measure. Many SMB practitioners observe 8-15 business days; targets below `[H]`.
- Targets by company size `[H]`: < $10M revenue: BD8; $10-30M: BD6-7; $30-100M multi-entity: BD5-6 for flash, BD8 for final package; hard close (final) by BD10.

**Close calendar template (business days; BD0 = last day of month)**
- BD-5: confirm accrual estimates, bonus/commission files, billing cutoff plan, schedule for entity/IC confirmations, cutoff notice to AP/AR and sales.
- BD-1: send IC balance confirmations; freeze new vendor additions? (no - keep controls) ; physical count (if inventory) done at month-end.
- BD0 (night): billing system period lock for revenue; bank feeds finalized.
- BD1: cash and card transactions categorized (categorization sweep) ; payroll posted; subledgers (AR, AP) closed.
- BD2: bank/credit-card reconciliations (high-risk accounts) done; IC matrix agreed; revenue/rev-rec waterfall tied.
- BD3: accruals, prepaids, depreciation, leases, stock comp, tax accrual (recurring JEs) posted; consolidation draft.
- BD4: balance-sheet reconciliations complete (all high-risk) with reviewer sign-off; flux first-pass (variance drafts).
- BD5: financial statements drafted; flux commentary; flash KPI pack to CEO.
- BD6-7: CFO review; final adjustments; sub-ledger lock; management package.
- BD8-10: board pack / lender package; covenant calc; post-close lessons (error log).
- Quarterly add: BD+3 additional (tax provision update, audit adjustments, disclosures), year-end: BD15-30 per audit plan.

**Metrics tracked each close** (target): days to close, # post-close adjustments after BD5 (< 3), # reconciling items > 60 days (0), % recs on time (>= 95%), manual JE count and % > threshold (< 15% manual) `[H]`, error rate/restatements (0), unreconciled differences ($0 for high-risk).

**Review materiality thresholds** (for flux and reconciliation sign-off) `[H]` with GAAS anchors `[M]`
- Planning materiality (AU-C 320) used by auditors: 0.5-1% of revenue, 1-2% of total assets, or 5% of pre-tax income (use average of 3 yrs for volatile earners); performance materiality 50-75% of materiality; "clearly trivial" (SUD threshold) 3-5% of materiality. Use these to size client thresholds so the client's review is not looser than the auditor's.
- Flux thresholds (month vs prior month / budget / prior year): flag if variance >= greater of $X and Y% on P&L lines; default X = performance materiality / 12 (rounded) and Y = 10% for revenue/COGS, 15-20% for opex lines. Balance sheet: flag change >= greater of 10% and X. Example $20M revenue company: planning materiality ~$100-200k; performance materiality ~$75k; monthly flux threshold ~$7.5k and 10%.
- Manual JE review: all manual JEs > $X (= performance materiality / 4, e.g., $20k) to be approved by a second person; all non-routine, top-side, post-close, round-dollar, to revenue/cash/equity, and by-executive JEs reviewed regardless of amount.
- Reconciliation tolerances: cash $0 unreconciled; AR/AP subledger to GL $0 control account difference; other balance-sheet accounts tolerance <= clearly trivial; reconciling items > 30 days aging escalated, > 60 days require write-off or action.

**Account risk-rating (drives recon frequency, reviewer, evidence)** `[H]` aligned with PCAOB/COSO risk logic
| Risk | Criteria | Accounts (examples) | Frequency | Preparer / reviewer |
|---|---|---|---|---|
| High | cash/cash-like, fraud-susceptible, large estimates, high volume, intercompany, equity, debt, revenue/deferred revenue, payroll liabilities, tax liabilities, suspense | Bank, merchant clearing, AR, deferred revenue, AP, accrued payroll, sales tax, debt, IC, equity | monthly by BD4 | different person; reviewer sign-off with evidence |
| Medium | balances > 2x clearly trivial but stable; estimates formulaic | prepaids, fixed assets, accruals, inventory (perpetual), ROU/lease liability | monthly or quarterly | preparer + reviewer sampled |
| Low | immaterial/static | deposits, small prepaid, contributed capital history | quarterly or annually | self-review OK with annual spot-check |
Scoring: 0-3 each for balance size vs materiality, transaction volume, complexity/estimates, fraud susceptibility, history of errors; total >= 10 high, 6-9 medium, < 6 low.

**Deliverables.** Close calendar (Gantt/xlsx), thresholds sheet, risk-rating register, monthly close KPI tracker.

**Red flags.** > 20% of recon items older than 90 days; reconciliations signed by the same person who posts; thresholds never updated after revenue doubled; close finishing by "heroics" (weekend work) every month.

---

### 2.16 `assurance-level-and-auditor-selection`

**Service levels (AICPA)** `[M]`
| Level | Standard | Assurance | What CPA does | Typical use |
|---|---|---|---|---|
| Preparation | SSARS 21 AR-C 70 | None; no report | Prepares FS, no assurance | Internal only; no third-party reliance |
| Compilation | AR-C 80 | None | Presents mgmt info as FS; may omit disclosures if disclosed; independence not required but disclosed | Small lenders, internal |
| Review | AR-C 90 (SSARS 21+; ET/independence required) | Limited ("not aware of material modifications") | Inquiry + analytical procedures; rep letter | Mid-sized loans, bonding, mid-tier investors |
| Audit | AU-C (GAAS) | Reasonable (opinion) | Risk assessment (SAS 145 / AU-C 315), tests of controls (where relied) and substantive procedures, confirmations, inventory observation | Institutional lenders, VC/PE, M&A, franchisors, regulated |

**Triggers that usually require an audit (check contracts)** `[M]` unless tagged
- Bank loan agreement / credit facility (typically >$5-10M or ABL) `[H]`; SBA 7(a) loans (varies; often reviewed/audited at higher sizes) `[?]`.
- Equity investors: preferred stock investor rights agreement (annual audited FS within 90-120 days).
- Franchisors: FTC Franchise Rule - audited opening/most recent FS in the FDD (phased in for new franchisors).
- Surety bonding: CPA-reviewed or audited for larger bond programs (~> $1-5M) `[H]`.
- ERISA 401(k) plan with >= 100 participants at start of plan year (80-120 rule, plan audit; separate from company audit). `[M]`/verify counting rules.
- Government grants/contracts (Single Audit for non-profits; FAR cost-type contracts DCAA).
- Sale/IPO: Buyers prefer audited or QoE; S-1 needs PCAOB-standard audit (EGC 2 years, otherwise 3).
- Insurance/regulated industries.

**Costs (rough ranges - all `[H]`, from web results of audit-firm marketing pages and practitioner experience; not authoritative).** Search results gave vendor blog figures: < $5M revenue audits $7k-$15k; $12k-$15k for just past $5M `[V-weak]`; these appear low vs typical regional-firm pricing. Planning ranges for US private companies, regional CPA firm: compilation $3-10k; review $12-35k; audit $25-60k at $5-15M revenue, $50-120k at $15-50M, $100-250k at $50-100M and for multi-entity, PE-backed, or complex revenue; first-year audit +20-40% (opening balances, new-client learning). Rule of thumb: audit fee 0.2-0.5% of revenue at $50M, 0.5-1% at $10M `[H]`. Review fee about 40-60% of audit `[H]`. Fee drivers: entity count, inventory, revenue complexity, debt, stock comp, prior adjustments, PBC quality (poor readiness = overruns and change orders).

**Decision rule.** Order of operations: (1) read every financing/equity/regulatory document for FS requirement and deadline; (2) pick the cheapest level that satisfies all; (3) consider building toward the level the next 24 months will need (a first-year audit during a sale process is expensive); (4) plan 2-year audit when opening inventory/equity can't be proven (audit year-end balances + prior year).

**Auditor selection process (RFP, 10-12 weeks before planned planning meeting)**
1. Define scope: FS level, years, entities, special reports (consolidating schedules, covenant compliance), related audits (401k, tax), deadline (lender wants 90-120 days).
2. Long list: 4-6 firms: 2 local/regional, 1 mid-tier national; screen by industry experience (10+ clients in your NAICS), peer-review results (AICPA Peer Review public file: "pass" vs "pass with deficiencies" vs "fail"), independence (ET 1.200; note: audit firm cannot prepare FS without safeguards - see 2.18), staff continuity and busy season capacity (ask for team bios and partner hours), tech (secure portal, data analytics).
3. RFP package: 2 years FS, org chart, entity list, ERP/stack, debt agreements, key judgments (revenue, inventory, estimates), PBC readiness, timeline.
4. Evaluate on weighted scorecard: fee 25%, industry fit 20%, team/partner time 20%, responsiveness/timeline 15%, tech and communication 10%, references 10% `[H]`. Fee structure: fixed fee with cap on overruns, hourly rate card for out-of-scope work, multi-year fee lock (annual increase <= 3-5%).
5. Reference calls: ask about change orders, partner presence, adjustments quality (surprises), management letter tone.
6. Engagement letter (AU-C 210): scope, responsibilities, fees, reporting dates, access, no consulting that impairs independence; board/audit-committee approval.
7. Review predecessor-auditor communications (AU-C 510): auditor contacts predecessor with management consent; you must authorize.

**Deliverables.** Assurance-level memo, RFP package, scorecard, comparison table, engagement-letter checklist.

**Red flags.** Auditor offering to "do your books" and audit (independence); fee quote that excludes first-year opening balance work; no peer-review report; no partner on client site; auditor with no industry experience.

---

### 2.17 `audit-readiness-pbc`

**Timeline (calendar-year-end audit)** `[H]` consistent with common firm practice
- T-120 days (Sept): auditor selected, engagement letter signed; SAS 145 planning questions answered; PBC list received.
- T-90 to T-60 (Oct-Nov): interim planning meeting; walkthroughs of significant processes (revenue, P2P, payroll, close, JEs, IT); readiness assessment; confirm inventory count date and observation plan.
- T-45 (mid-Nov): complete mock close of October; fix known issues; draft contract/lease/debt memo.
- Year-end (Dec 31): inventory count observed; cutoff documentation.
- T+0 to T+30 (Jan): final close of year-end (BD10-15 for audit-ready TB); PBC portion A (TB, bank recs, AR/AP aging, fixed asset register, debt schedules, cutoff docs).
- T+30 to T+60 (Feb): fieldwork 1-3 weeks on site/remote depending on size; confirmations out; testing; AJE list.
- T+60 to T+75 (Mar): draft FS, footnote review, AJE booking; rep letter; partner review.
- T+75 to T+90 (late Mar-Apr 15): report issuance (lender deadlines often 90-120 days post year-end); tax return extended.
- Total typical: fieldwork-to-report 3-6 weeks for $10-50M company `[H]`; first year 6-10 weeks.

**First-year audit specifics (opening balances; AU-C 510)** `[M]`
- If prior year unaudited, auditor must obtain sufficient evidence that opening balances do not contain material misstatements that affect current period: review predecessor workpapers, test the opening balance of cash, AR, inventory (may require observing current counts and rolling back), fixed assets, liabilities, equity, deferred revenue; account roll-forwards. If cannot be evidenced -> scope limitation (qualified/disclaimed opinion on results of operations and cash flows; balance sheet opinion may remain) - common first-year outcome where inventory opening cannot be supported. Mitigation: do an interim inventory count at prior year-end retrospectively (not feasible), or request audit of both years (two-year audit) or expect an opinion limitation on the P&L.
- Equity roll-forward from inception; board minutes complete since inception; stock ledger vs cap table (Carta).
- Prior tax filings; prior year workpapers; prior review report/compilation.
- Adoption of standards: confirm ASC 842, 326, 606 adopted correctly (auditors will test the transition).
- Expect adjustments: 5-15 audit adjustments in year 1 is typical; more than 2% of pre-tax income net or any > performance materiality indicates control problems `[H]`.

**Readiness scorecard (30-point) `[H]`.** Score 0/1/2 on: (1) TB ties to subledgers; (2) bank recs current all accounts; (3) AR aging ties and allowance method documented; (4) AP unrecorded-liabilities search; (5) fixed-asset register ties; (6) inventory perpetual/count support; (7) deferred revenue schedule ties; (8) debt schedule ties to lender statements; (9) lease register and 842 entries; (10) equity roll-forward; (11) stock comp schedule; (12) tax provision workpapers; (13) payroll tie-out (941/W-3/GL); (14) sales tax; (15) related-party list; (16) revenue contracts memo; (17) significant estimates memo; (18) accounting policy manual; (19) JE listing with preparer/approver; (20) user access list and change-management evidence (SAS 145); (21) entity-level controls evidence (code of conduct, board minutes); (22) fraud inquiry readiness; (23) legal letter list (attorneys); (24) subsequent-events process; (25) going-concern assessment; (26) FS draft with footnotes (disclosure checklist); (27) PBC owners named; (28) shared portal; (29) schedule dates; (30) management rep letter draft. >= 24 ready; 18-23 remediate before fieldwork; < 18 postpone/stage.

**Full PBC list (typical for $5-100M private; grouped; each item: owner, due, tie-out)**
A. Foundations
1. Final TB (closing and prior year), GL detail (full-year, Excel), COA, with adjusting entry log; consolidated and consolidating workbooks.
2. Org chart, legal-entity chart with ownership percentages, formation docs, operating agreements, bylaws, board and committee minutes (incl. written consents), shareholder/partner agreements, cap table with grants.
3. Policy manual, prior-year audited/reviewed FS, prior-year management letter and status of recommendations, prior-year audit adjustments (SUD).
4. System list (ERP, billing, payroll, CRM, expense), data flow diagrams, IT environment (SAS 145): application owners, hosting, user access list, admin list, change management evidence, SOC reports for key vendors, backup/DR.
B. Cash
5. Bank statements for all accounts for the year + last month of next year; reconciliations (12 months), outstanding checks list, cut-off statement (first 10 days after year-end), list of authorized signers, credit card statements, lockbox, merchant processor statements.
6. Bank confirmation authorizations, debt confirmation authorizations, insurance and custody confirmations.
C. Revenue / AR
7. Revenue by customer, product, month; top 20 customer contracts; rev-rec schedule and memo; contract-modification log; deferred revenue roll-forward; unbilled revenue; credit memo listing; sales returns; price lists / SSP support; commissions schedule and capitalized contract-cost roll-forward.
8. AR aging at year-end, tie to GL; subsequent receipts (60-90 days); allowance methodology; write-offs list; customer confirmation list (top 20-30 customers; 50-70% coverage); related-party AR.
9. Sales-tax nexus analysis and filings.
D. Inventory
10. Count sheets, count instructions, observation schedule; perpetual to GL tie; costing support (BOMs, standard vs actual variance, capitalized overhead), obsolescence/reserve analysis (excess and obsolete > 12 months), in-transit, consigned, cutoff documents (last 10 receivings and shipments), LCNRV test.
E. Fixed assets / Intangibles / Leases
11. Fixed-asset register roll-forward; additions > threshold invoices (all > performance materiality + sample), disposals support, depreciation methods/lives; capitalized software/time sheets; impairment indicators.
12. Lease register, contracts, ROU/lease-liability schedules, discount-rate election memo; sale-leaseback docs.
13. Goodwill/intangibles: acquisition docs, PPA, amortization/impairment.
F. Liabilities
14. AP aging; tie; unrecorded-liabilities search (subsequent disbursements for 60 days; invoices received post year-end); vendor statements for top 10; accrued liabilities detail with support; PTO accrual; bonus accrual; related-party AP.
15. Debt: agreements and amendments, lender statements, amortization schedules, covenant calculations and compliance certificates, waivers, fee schedules; interest tie.
16. Lawyers' list and letters (law firms engaged in year); contingencies; legal-spend analysis; settlements; insurance claims.
17. Taxes: federal/state returns, tax provision/deferred schedules, IRS notices, nexus filings, payroll tax filings (941, 940, state), sales-tax returns, PTET election filings.
G. Payroll / Equity
18. Payroll registers (all 12 months), payroll-to-GL reconciliation, W-3, 941 reconciliation, benefit plan statements, 401(k) plan (Form 5500, audit report), PTO policy, executive compensation, commissions.
19. Stock comp: plan, grant agreements, board approvals, valuation reports, expense schedule, exercise records.
20. Equity roll-forward, distributions/dividends, capital contribution docs, redemption agreements.
H. Estimates / Other
21. Memos: revenue, leases, business combos, impairment, income taxes, stock comp, contingencies, going concern; subsequent-events evidence through report date.
22. Related-party transactions list (owners, family, affiliates, loans, leases, management fees) + documentation.
23. Journal-entry listing (year; indicate manual vs automated, preparer, approver), top-side entries, post-closing entries; list of JE-posting users (SAS 145 / fraud procedures AU-C 240).
24. Fraud inquiries: management, board/audit committee, legal; whistleblower reports; known/suspected fraud; related controls.
25. Insurance schedule, key contracts (customers/vendors > 5%), customer/vendor concentration analysis.
26. Representation letter draft; management's draft financial statements and disclosure checklist.
27. For multi-entity: IC reconciliations and eliminations.

**PBC mechanics.** Single tracker (xlsx or Notion/Asana): item #, description, owner, due date, date delivered, auditor status (open / provided / follow-up), tie-out check (Y/N), comments. Daily 15-minute standup in fieldwork. Weekly status email. Deliver in 3 tranches: A (30 days pre YE, TB and structure), B (BD10-15), C (rest by T+30). Quality rules: each schedule has a tie-out cell to GL = $0 difference; PDF + Excel; consistent naming (Section-Item-Description-Date); one point of contact; never send raw system dumps without a total and tie.

**Deliverables.** Readiness scorecard, PBC tracker prepopulated by entity type, timeline, 90-day plan.

**Red flags.** PBC "dump" in the final week; no owner per item; schedules not tied to GL; draft FS not ready when fieldwork starts; key accounting person leaving mid-audit; no JE listing with user IDs; unreconciled accounts; large post-year-end entries.

---

### 2.18 `audit-fieldwork-and-adjustments`

**SAS 145 (AU-C 315 revised) implications** `[M]` - effective for audits of financial statements for periods ending on or after December 15, 2023. Requirements and practical consequences for the client:
- Auditor must separately assess **inherent risk** (on a spectrum from low to high, considering likelihood and magnitude) and **control risk**, identify *significant classes of transactions, account balances and disclosures*, and "relevant assertions".
- Understand the entity and environment, applicable framework, accounting policies; auditors ask for **documented walkthroughs** (revenue, procurement/payables, payroll, treasury, inventory, close/reporting, estimates).
- **Controls that must be identified, evaluated for design and implemented (D&I)**: those addressing significant risks, journal-entry controls, and controls where substantive procedures alone cannot provide sufficient evidence (e.g., highly automated high-volume revenue). 
- **IT environment**: auditors identify IT applications and other aspects (databases, operating systems, networks, infrastructure), risks arising from IT, and **general IT controls** (access, program change, IT operations) for those relevant; they ask for user lists, access reviews, change logs, SOC reports, who can post JEs/reports. Small cos using SaaS (QuickBooks, Bill.com) should expect questions on admin access, user-role segregation, and MFA.
- **Stand-back evaluation** and a more robust "significant risk" concept; for private companies, the auditor still must obtain an understanding of the control environment (tone at top, governance).
- Implication for client: be ready with (a) process narratives/flowcharts, (b) risk-control matrix (see 2.19), (c) IT system inventory and access reports, (d) JE listing, (e) answers on management override and fraud (AU-C 240). Auditors will increase inquiry and documentation, not necessarily testing of controls; "reliance" on controls is a choice.
- Related standards: SAS 142 (audit evidence), SAS 143 (estimates; effective periods ending on/after Dec 15, 2023), and firm-level SQMS 1 (quality management; effective Dec 15, 2025) which raises client-acceptance scrutiny and documentation. `[M]` verify years `[?]`.

**Fieldwork management (1-3 weeks).**
1. Kickoff: scope, materiality (auditor won't disclose exactly; ask for planning materiality range), risk list, significant risks (revenue recognition presumed; management override presumed), timeline, status meetings (daily 15 minutes), single point of contact, secure portal, access model (read-only ERP login where audit asks).
2. Request handling: SLA 24 hours for simple, 72 hours for complex; track in PBC tracker; push back on duplicate or unfocused requests with one-page answer or walkthrough call.
3. Confirmations: bank, AR (positive), AP/vendor, legal, debt; ensure authorizations signed; resolve exceptions within 5 days.
4. Inventory observation: mgmt count instructions; auditor test counts; reconcile differences > 1% of tested value to count sheets `[H]`.
5. Estimates: provide management's assumptions, data, method, sensitivity, and prior-year back-test (AU-C 540 requires auditor understand how management made estimates).
6. Fraud inquiries (AU-C 240): management, TCWG; JE testing criteria: unusual accounts, period-end, round amounts, top-side, specific users, weekends; have a prepared response.
7. Daily issue log; escalate any "potential adjustment" within 24 hours with materiality perspective.

**Audit adjustments (AJE/PAJE; AU-C 450)** `[M]`
- Auditor accumulates misstatements above a "clearly trivial" threshold. **Corrected** misstatements become audit adjusting entries (AJEs). **Uncorrected** are listed on the Summary of Unadjusted Differences (SUD / "passed adjustments", PAJEs) with factual, judgmental and projected misstatements.
- Management evaluates uncorrected misstatements individually and in aggregate, qualitatively (SAB 99 style factors: trend change, covenant effects, management comp, illegal acts, related parties) and quantitatively (rollover and iron-curtain methods). Management should *correct* all known misstatements above clearly-trivial unless immaterial and costly; auditor requests correction. Representation letter requires management to state that effects of uncorrected misstatements are immaterial.
- Decision rule: Book all factual misstatements >= clearly trivial (~3-5% of materiality); pass only if (a) aggregate uncorrected < 50% of performance materiality, (b) no qualitative trigger, (c) not covenant-sensitive; pass judgmental items sparingly. Track repeated PAJEs across years (they accumulate in the "SAB 108" sense).
- Process: (1) AJE entry list with support, account, debit/credit, FS effect, root cause, control gap; (2) book in a post-close "audit adjustments" period/tag; (3) update TB; (4) update tax provision, covenants, rev-rec waterfall; (5) revise financial statements; (6) note in management letter response.
- Root-cause tagging (cutoff, accrual, estimate, classification, recording error, policy) to drive remediation; an AJE count and dollar trend KPI (target: zero material AJEs; <= 5 total).

**Auditor-prepared financial statements & independence** (AICPA ET 1.295.030-.040 nonattest services) `[M]`: auditor may draft FS only if management has designated a person with skill, knowledge and experience (SKE) to oversee, accepts responsibility, and approves; engagement letter documents. For small cos with no controller, outsourcing the drafting to another CPA (not the audit firm) avoids "significant deficiency" language; auditors cite lack of SKE as a control deficiency (material weakness) in the management letter. Note: Under SAS 115 / AU-C 265, auditors communicate significant deficiencies and material weaknesses in writing to TCWG; reliance on the auditor to propose material adjustments is an *indicator of a material weakness*. `[M]`

**Management representation letter (AU-C 580)** - required items `[M]`: management's responsibility for FS preparation per GAAP and for internal control; availability of all information and access; all transactions recorded; completeness of minutes; fraud knowledge, suspicions and allegations; related parties and transactions identified and disclosed; compliance with laws and regulations; uncorrected misstatements immaterial; litigation, claims, assessments disclosed; subsequent events evaluated and disclosed; accounting estimates and significant assumptions reasonable; going-concern disclosures; title to assets, liens, commitments; debt covenant compliance; plans/intentions (e.g., restructure, dispose); guarantees; side agreements. Signed by CEO and CFO (those with responsibility for FS), dated the audit report date, covering all periods in the report. Process: auditor provides draft ~2 weeks before report; management prepares each assertion from evidence (do not sign boilerplate blindly); resolve exceptions before signing; sign only when the financial statements are final.

**Report timeline.** Fieldwork complete -> draft FS review -> partner review -> management review -> rep letter -> report release: typically 2-4 weeks after fieldwork. Subsequent-events through report date; if report delayed beyond lender deadline, request extension before deadline (not after).

**Management letter.** Auditors issue written communications (AU-C 265): significant deficiencies/material weaknesses (required) and other recommendations (optional). Management response within 30 days with owner, action, date; track to closure; present to board.

**Deliverables.** Fieldwork tracker, AJE/SUD register with root-cause, rep letter draft, management-letter response plan, board/audit-committee report.

**Red flags.** Auditor proposing > 5 material AJEs (control environment issue); same PAJE every year; auditors drafting FS and disclosures with no management review; delays because only one person knows the GL; management representation signed without validation; sudden change in auditors mid-year (opinion shopping); lender covenants measured on pre-audit numbers.

---

### 2.19 `coso-controls-assessment`

**Framework** `[M]`: COSO Internal Control - Integrated Framework (2013): 5 components, 17 principles. An internal control system is *effective* only if all five components and all relevant principles are present and functioning, and components operate together. Three objectives: operations, reporting, compliance; and entity/division/unit dimensions. The 2006 COSO smaller-company guidance was superseded by the 2013 framework (principles apply to SMB; scaling is by judgment). For ICFR the SMB deliverable is a Risk and Control Matrix (RCM) plus a gap list.

**17 principles applied to SMB ($2-100M revenue) - what "present and functioning" looks like and the test**

| # | Principle | SMB implementation | Evidence / test |
|---|---|---|---|
| **Control environment** | | | |
| 1 | Commitment to integrity and ethical values | Written code of conduct signed annually; conflict-of-interest disclosures; owner/CEO sets tone (no personal expenses through the company) | Signed acknowledgements; exceptions log; owner personal-expense review |
| 2 | Board independence and oversight | Board or advisory board with at least one independent member (investor director or outside advisor) reviewing financials quarterly; audit committee (or board agenda item) meets with auditor 2x/year | Minutes; auditor meeting |
| 3 | Structures, authority, responsibility | Org chart, job descriptions, DOA matrix (2.20) | Documents, board-approved |
| 4 | Commitment to competence | Hiring standards for finance roles; CPA/controller; training hours; backup for key roles | Resumes; training log; cross-training matrix |
| 5 | Accountability | Performance metrics tied to controls; consequences for override; finance not under sales pressure | Reviews; incident log |
| **Risk assessment** | | | |
| 6 | Suitable objectives | Define financial reporting objectives (GAAP, covenants, lender reporting), materiality thresholds | Risk register |
| 7 | Identify and analyze risks | Annual risk assessment workshop (finance + ops + IT); rank by likelihood x impact (1-5 each); score >= 15 gets control | Register, owner, date |
| 8 | Fraud risk | Annual fraud-risk assessment (2.21); consider incentives, opportunity, rationalization; management override | Memo |
| 9 | Significant change | Process for new entity, new system, new product, M&A, rapid growth: controls review checklist | Change log |
| **Control activities** | | | |
| 10 | Select and develop controls | Mix of preventive and detective, manual and automated; map each key risk to a control (RCM) | RCM |
| 11 | General controls over technology | Access provisioning/termination within 24 hours; MFA; quarterly user access review; change management for ERP configurations; backups tested; vendor SOC reports | Access report; tickets |
| 12 | Policies and procedures | Written procedures for close, AP, payroll, expenses; DOA; accounting policy manual | Documents, annual review date |
| **Information & communication** | | | |
| 13 | Quality information | Reliable reports (parameters documented), reconcile systems; data lineage for KPIs | Report validation notes |
| 14 | Internal communication | Policy distribution, training, whistleblower channel, finance-ops weekly meeting | Communications; hotline log |
| 15 | External communication | Customer/vendor/auditor/lender channels; protocols for bank/payment changes (2.22) | Protocols |
| **Monitoring** | | | |
| 16 | Ongoing and separate evaluations | Monthly review controls; annual controls self-assessment; periodic internal audit or outsourced review (2-3 processes per year) | Self-assessment, review sign-offs |
| 17 | Evaluate and communicate deficiencies | Deficiency log with severity, owner, due date, board reporting; classification (deficiency / significant deficiency / material weakness) | Log, minutes |

**Assessment process (4-6 weeks for a $20-50M company)**
1. Scope: entities, material accounts (significant accounts: > performance materiality or high-risk), key processes (O2C, P2P, payroll, treasury, inventory, fixed assets, close, tax, IT).
2. Document processes (narrative + flowchart, 1 page each) with system of record, owner.
3. Identify risks per process (what could go wrong) -> RCM row: risk, assertion (existence, completeness, accuracy, valuation, rights/obligations, presentation, cutoff), control description (who, what, when, evidence), type (preventive/detective; manual/automated), frequency, key vs non-key, owner.
4. Walkthrough for design; evaluate design (does control address risk?).
5. Test operating effectiveness for key controls with small samples (annual 1; quarterly 2; monthly 2-3; weekly 5; daily 15-20; multiple/day 25 `[H]` - see 2.23 for the SOX table).
6. Score maturity per principle (0 absent, 1 ad hoc, 2 documented, 3 operating, 4 monitored); top 5 gaps prioritized by risk x effort.
7. Roadmap 30/60/90/180 days with owners and costs.

**Deliverables.** COSO scorecard (17 rows), RCM (xlsx), gap/roadmap, board summary one-pager.

**Red flags.** Owner approves own expenses; no board financial review; same person opens mail, deposits, records, reconciles; bank logins shared; "we trust Janet" rationalizations; no whistleblower channel; recent growth with no process updates.

**Sources.** COSO.org (Internal Control - Integrated Framework, 2013 and Illustrative Tools); COSO/ACFE Fraud Risk Management Guide (2016). `[M]`

---

### 2.20 `segregation-of-duties-and-doa`

**Principle.** Four duty families that should not be performed by one person: **Authorization** (approve), **Custody** (handle cash/assets, release payments), **Recording** (post in system), **Reconciliation/Review** (verify). `[M]`

**SoD conflict matrix (high-risk pairs).** `[H]`
| Conflict | Risk | Minimum compensating control if it can't be separated |
|---|---|---|
| Create/change vendors + release payments | Fictitious vendor payments | Monthly vendor-master change report (adds/edits/bank changes) reviewed by CEO/non-AP person; callback on bank changes (2.22) |
| Enter AP invoices + approve payments | Fake invoices | Dual approval for payments over threshold; owner reviews payment register weekly |
| Receive cash/checks + record AR + reconcile bank | Lapping, skimming | Lockbox/ACH only; owner reviews bank statements directly from bank; monthly independent reconciliation |
| Bank reconciliation preparer = check signer / cash disbursement | Concealed theft | Reviewer not in cash handling; bank statements delivered to owner/outsourced CFO |
| Payroll setup/rate change + payroll approval + distribution | Ghost employees, raises | HR (not payroll) changes pay data; payroll register approved by CEO/CFO; headcount to payroll reconcile quarterly; direct-deposit change callback |
| JE preparation + approval + posting | Manipulation | JE approval workflow by someone different; review top-side/post-close JEs monthly; JE listing to CEO |
| Revenue billing + credit memos + cash application | Fictitious revenue, write-offs | Credit memos above $1k / 2% invoice require manager approval; monthly review of credit memos |
| System administrator + end user in ERP | Override controls | Separate admin account; logging; quarterly privileged-access review |
| Inventory custody + inventory records | Theft/shrink | Perpetual counts (cycle counts weekly) by non-custodian; shrink analysis |
| Expense approver = expense submitter (executives) | Personal-expense abuse | CEO expenses approved by board chair/CFO; card statements to board member |

**Small-team compensating controls (top 12, ranked by ACFE-style effect)** `[H]`
1. Owner or independent party receives **bank statements unopened/online-view** monthly and reviews checks, wires, unusual transfers (> $X).
2. Positive pay + payee match (ACH/check) and **bank-side dual authorization** on wires/ACH above threshold.
3. Vendor master changes reviewed independently; callback to known number.
4. Monthly JE listing reviewed by CFO/owner; manual JE approval over threshold.
5. Payroll register reviewed and signed by CEO each run; headcount reconcile to HR roster; audit of bank-detail changes.
6. **Mandatory vacation / job rotation** (ACFE: mandatory vacation and job rotation lower fraud loss/duration) - 5 consecutive days off for anyone handling cash; someone else processes.
7. Credit-card statements reviewed by someone other than cardholder; receipts required; policy for personal use zero.
8. **Surprise reviews**: quarterly cash/inventory counts by outsider; sampled invoice-to-contract vouching.
9. Outsourced controller/fractional CFO review layer: monthly independent review of bank recs and flux (this is the user's own service line).
10. Whistleblower hotline (third party), including for vendors and customers.
11. Use of workflow tools (Bill.com / Ramp / Mercury approvals) enforcing dual approval and logging; restrict ERP admin; MFA.
12. Annual outside fraud-focused review or targeted agreed-upon procedures (AUP) on cash/AP/payroll ($5-15k) `[H]`.

**Delegation of Authority (DOA) matrix**
- Structure: rows = decision types; columns = authority level (Manager / Director-VP / CFO / CEO / Board or Investor consent) with dollar limits, plus "dual approval" and "must not approve own". Include: PO / non-PO spend (annual vs one-off), contract signing (value, term, auto-renewal, uncapped liability or indemnity, exclusivity, IP assignment), customer discounts (> x% off price list), credit terms (> Net 60), credit-memo/refund/write-off, hiring and compensation, expense reports (including executive), capex, payments (ACH/wire), new bank accounts and signer changes, debt/guarantees/liens, equity grants/issuances, related-party transactions, litigation settlements, tax elections and filings, policy exceptions, insurance, charitable donations, JEs.
- Scaling rule `[H]`: set first approval tier ~0.02-0.05% of revenue, second ~0.1-0.25%, CEO ~0.5-1% (one-off), above that board/investor. Example $20M revenue: manager $5k; VP $25k; CFO $50k; CEO $150k; board > $150k or any related-party/debt/equity. Adjust for industry (construction/commodity businesses have higher thresholds).
- Rules: no self-approval; approvals above CEO's limit by board (or board chair); related-party and executive comp require independent director/investor consent; sub-delegation documented; limits apply to cumulative related spends (split purchase rule: aggregated across 30 days); annual review/board approval; out-of-office delegates; banks' signer lists match DOA; system workflow reflects matrix (AP tool).
- Test: quarterly sample of 25 transactions against DOA; any breach logged and reported.

**Deliverables.** SoD matrix (conflicts + compensating control + owner), DOA matrix (Excel + 1-page PDF for board), signature-authority bank resolution checklist.

**Red flags.** Founder has override on every approval; unlimited ERP admin rights for the bookkeeper; authority thresholds unchanged for 3+ years; "temporary" access still active.

---

### 2.21 `fraud-risk-and-red-flags`

**ACFE Report to the Nations (Occupational Fraud 2024)**: (lead source: ACFE; the search used secondary summaries) `[V]` for the following three figures: median loss $145,000; median duration 12 months; tips detected 43% of cases. `[M]` from my knowledge of the 2024 report, to be confirmed: 1,921 cases from 138 countries, total losses > $3.1B; mean loss ~$1.7M; schemes: asset misappropriation in ~89% of cases (median ~$120k), corruption ~48% (median ~$200k), financial statement fraud ~5% (median ~$766k); detection: tips 43%, internal audit 14%, management review 13%, document examination 6%, by accident 5%, account reconciliation 5%, automated transaction monitoring 4%, external audit 3%; small organizations (< 100 employees) suffer higher per-capita losses and are less likely to have anti-fraud controls; primary internal control weaknesses: lack of internal controls ~32%, override of existing controls ~19%; behavioral red flags present in about 84% of cases: living beyond means (~39%), financial difficulties (~27%), unusually close vendor/customer relationship (~20%), control issues/unwillingness to share duties (~15%), "wheeler-dealer" attitude (~15%); owners/executives' frauds are rarer but costlier (median loss several times that of employees); perpetrators with > 5 years tenure cause larger losses. **ACFE released Occupational Fraud 2026: Report to the Nations (cases Jan 2024-Sep 2025)**; search snippets indicate tips 43% and median duration 12 months again, but I could not open the PDF (mn.gov host blocked). Skill must pull both reports and prefer 2026 figures `[?]`.

**Fraud triangle** (Cressey): pressure/incentive, opportunity, rationalization. Fraud diamond adds capability. Controls attack opportunity; culture attacks rationalization.

**Process (annual fraud-risk assessment, COSO/ACFE Fraud Risk Management Guide)**
1. Inventory fraud schemes by process: *Cash* (skimming, larceny, check tampering, lapping, register disbursements), *Billing* (shell company, personal purchases, pass-through), *Payroll* (ghost employees, falsified hours, commission schemes), *Expense reimbursement* (mischaracterized, fictitious, multiple reimbursements), *Inventory/assets* (theft, misuse), *Revenue* (fictitious sales, channel stuffing, side letters, bill-and-hold, premature recognition), *Corruption* (kickbacks, bribery, conflicts of interest), *Financial statements* (aggressive estimates, reserves, capitalization), *Cyber-enabled* (BEC, payroll diversion, account takeover).
2. Rate each (likelihood 1-5, impact 1-5; incentive/opportunity/rationalization factors). Document existing controls; residual risk; add controls where residual >= 12.
3. **Management override**: always assess (AU-C 240): JE review; estimates bias review; significant unusual transactions.
4. **Anti-fraud program elements** (ACFE: associated with lower losses/shorter duration): code of conduct + training, hotline (third-party, anonymous, covers employees, vendors, customers), management review, surprise audits, proactive data monitoring/analytics, job rotation/mandatory vacation, rewards for whistleblowers, fraud policy, background checks, external audit of ICFR/FS.
5. **Analytics tests (run quarterly via SQL/Excel/ERP/QuickBooks exports)**:
   - Duplicate payments (same vendor, amount, invoice number/date +/- fuzzy).
   - Benford's law on invoice amounts and expense items (flag first-digit deviation).
   - Vendors with PO-box addresses, bank accounts matching employees, vendor addresses = employee addresses, no tax ID, sequential invoice numbers, round-dollar invoices, invoices just below approval thresholds (e.g., > 80% of limit clustering).
   - Employees: terminated employees paid, duplicated bank accounts, unusual overtime, no tax withholding, ghost employees (no PTO, no benefits).
   - JEs: weekends/holidays, post-close, round amounts, same user create/approve, entries to revenue/cash/equity by executives.
   - Revenue: spikes in last 5 days of the quarter; credit memos after period start; customers with unusual terms.
   - Cash: voids, deposits delayed > 3 days; bank transfers outside normal pattern; deposit-to-cash receipts timing (lapping test: payment application dates vs invoice dates).
   - Expense: weekend, round, repeat merchants, split charges below limit.
6. **Response protocol**: preserve evidence (images, logs); restrict access; counsel (privilege); don't confront alone; notify insurer (crime policy / fidelity bond claim windows 30-60 days); forensic accountant; HR; law enforcement decision; board notification; recovery; remediation. Don't "terminate quietly".
7. **Insurance**: crime/fidelity policy limit >= max plausible loss; employee dishonesty, funds transfer fraud and social engineering endorsements (limits often sub-limited to $100-250k) `[H]`.

**Deliverables.** Fraud risk register; analytics scripts and results; whistleblower policy; response plan; board report.

**Red flags (behavioral & transactional)**: See ACFE list above plus: unwilling to take vacation, refuses audit access, overrides approval, complaint from vendors about late payment (pocketed), sudden lifestyle change, vendors without contracts, bank rec not done, cash shortages, changes in vendor details the week before payments, journal entries by owner.

---

### 2.22 `vendor-master-and-payment-controls`

**Threat data** `[M]`: FBI IC3 2024 Internet Crime Report: BEC complaints about 21,000+ with adjusted losses about $2.77B (2024); total reported cybercrime losses ~$16.6B (2024) - confirm figures `[?]`. ACFE: billing and check/payment tampering schemes are common (billing ~ 20%+ of asset misappropriation cases). Typical BEC: spoofed/compromised vendor email requests new bank details; CEO impersonation; payroll diversion; invoice tampering; account takeover.

**Controls (design as a one-page standard + system settings)**
1. **Vendor onboarding**: request form with legal name, W-9 (TIN), remittance bank details on letterhead + voided check or bank letter; verify TIN with IRS TIN Matching (e-Services) or a service; check OFAC/SDN; confirm business existence (state SOS, website, phone) and that address is not a PO box or residence for large vendors; conflicts-of-interest check (compare vendor address/bank to employees); approver = department head + AP; creator ≠ approver ≠ payer; 1099 flag.
2. **Bank-detail change protocol (the primary BEC defense)**: any request (new vendor or change) must be verified by **callback to the phone number already on file** (never the number in the email); two people document the callback (name, time); require signed change form; if remote verification is only by email -> reject; **new bank details trigger a 24-72 hour payment hold** and "pennies test" micro-deposit if the payment system supports; notify the *old* contact by email that change was processed; first payment above $10k to changed account requires CFO approval `[H]`.
3. **Payment release**: dual approval above threshold (e.g., > $10k for $10-30M company; > $25k for $30-100M `[H]`); ACH/wire release by someone who cannot add/edit vendors; wire templates restricted and locked; dollar caps for outbound wire by day; positive pay (check + ACH) with payee match; out-of-hours wire blocked; bank-side callbacks for new wire beneficiaries; hardware tokens/MFA for bank access.
4. **Payment-run review**: pre-run report to CFO/owner: new vendors, changed bank details in last 30 days, payments > threshold, payments to the same vendor twice, one-time vendors, payments just under approval limits, round-dollar amounts.
5. **Duplicate payment test**: weekly fuzzy match (vendor ID, invoice number, amount, date) and recovery process; payment of invoices only against approved PO or contract with 3-way match for goods >$X.
6. **Vendor master hygiene**: annually deactivate vendors with no activity for 18-24 months; unique TIN per vendor (duplicates by TIN flagged); standard naming; restrict write access to 2 named people; log of all changes (field-level audit trail) reviewed monthly by someone outside AP.
7. **Email/IT hygiene**: MFA on email; SPF/DKIM/DMARC (p=quarantine/reject) on company domain; external email banner; rule detection for auto-forwarding; training and phishing tests quarterly; no wire instructions by email; secure vendor portal for banking details (e.g., via AP automation).
8. **Employees/payroll**: direct-deposit changes confirmed through HR portal with identity verification and callback; hold first deposit 1 pay cycle after change.
9. **Incident response (BEC wire sent in error)**: within hours: call bank to initiate recall (Fedwire recall / ACH return, request SWIFT recall; UCC 4A-based claim), file IC3 complaint (within 72 hours improves chance of FBI Recovery Asset Team freeze under "Financial Fraud Kill Chain"), notify insurer (crime policy) and law enforcement, preserve email headers, rotate credentials, review mailbox rules. Recovery probability declines steeply after 72 hours. `[M]`
10. **Metrics**: % payments with dual approval (100% above threshold); number of bank-detail changes verified by callback (100%); duplicate payment recoveries; vendor master changes per month; time to resolve exceptions.

**Deliverables.** Vendor onboarding checklist, bank-change verification SOP and form, payment-run exception report spec, 90-day control rollout plan, BEC incident playbook.

**Red flags.** Urgent request from "CEO/vendor" to change bank details/pay outside normal channel; email domain lookalike; vendor requests payment to personal account or different country; AP clerk adds vendor and pays; vendor with no phone or website; many invoices just under the threshold; first-time vendor with large payment; payee name mismatch with bank account name.

---

### 2.23 `sox-readiness-ipo-path`

**When this applies.** Company expects an IPO (or reverse merger/SPAC) in 12-36 months, or a PE exit to a public buyer requiring SOX-style controls. For private companies SOX is not mandatory; lender/PE-owner "SOX-lite" is common.

**What applies after IPO (rules)** `[M]`
- **SOX 302/906**: CEO/CFO certify each periodic report; disclosure controls and procedures (DC&P) effective from the first periodic report.
- **SOX 404(a)** (management ICFR assessment): newly public companies are exempt from management's report in the first annual report (transition period); required from the second annual report. **404(b)** (auditor attestation on ICFR): required only for accelerated and large accelerated filers; **EGCs** (emerging growth companies, revenue < $1.235B) exempt up to 5 years; non-accelerated filers exempt; since 2020 SEC amendments, SRCs with annual revenue < $100M are non-accelerated (even with float of $75M-$700M). Verify thresholds `[?]` (SEC adjusts EGC threshold).
- Audit by **PCAOB-registered** firm under PCAOB standards for S-1: 2 years audited (EGC) / 3 years (non-EGC); AS 2201 integrated audit later. PCAOB audit-trail documentation (AS 1215) and independence (SEC rules) are stricter than AICPA.
- **Board/committees**: audit committee of independent directors with financial expert; whistleblower procedures (Rule 10A-3); internal audit function required on NYSE (Nasdaq effectively expected).
- Insider-trading, related-party and Reg S-K disclosures; XBRL; segment reporting, EPS, DISE for public (non-PBE exemptions disappear: ASC 280, 260, 820, 2024-03 DISE, etc.).

**18-24 month readiness roadmap** `[H]` composed from Big 4 IPO-readiness playbooks:
| Phase | Months before IPO | Actions |
|---|---|---|
| 1 Diagnose | -24 to -18 | GAAP gap assessment (PBE standards, segments, EPS, ASC 718 cheap stock, revenue cut-off, ASC 842, 326); PCAOB audit engagement of prior years (typically re-audit); hire controller / VP Finance / technical accounting / SEC reporting; select auditor with PCAOB experience; ICFR scoping |
| 2 Build | -18 to -12 | RCM for key processes; ITGC design (access, change, operations, backup); entity-level controls (code of conduct, hotline, audit committee prep); close process hardening (BD5-8, manual JE controls, reconciliations, flux); SOC reports from key vendors; revenue memos; stock comp valuations; segment & EPS drafts; board committee charters |
| 3 Test | -12 to -6 | Dry-run SOX testing (design and operating); remediate; deficiencies classification (control deficiency / significant deficiency / material weakness); SOX PMO; mock quarter close with disclosure committee; build disclosure controls (sub-certifications) |
| 4 Pre-file | -6 to 0 | Complete PCAOB audits; MD&A drafting; S-1 financials; comfort-letter ready numbers; remediate MWs; auditor communications on MWs (S-1 risk factors) |
| 5 Public | 0 to +12 | Quarterly 302 cycles; 404(a) in second annual report; maintain controls; internal audit plan |

**Deficiency classification** (SEC/PCAOB AS 2201 terms) `[M]`: *Control deficiency* (control design/operation does not allow timely prevention/detection); *Significant deficiency* (less severe than MW but merits attention of those overseeing); *Material weakness* (reasonable possibility that a material misstatement of annual or interim FS will not be prevented/detected timely). Evaluate likelihood and magnitude, compensating controls, aggregation; indicators of MW: fraud by senior management, restatement, auditor-identified material misstatement not caught by controls, ineffective audit committee oversight.

**Control-testing sample sizes (common methodology; also in the user's `finance:sox-testing` skill)** `[H]`: annual 1; quarterly 2; monthly 2-5; weekly 5-15; daily 20-40; multiple times per day 25-60; automated controls: test one instance + ITGCs.

**Frequent first-time MWs at IPO companies** `[H]`: insufficient accounting personnel with US GAAP/SEC expertise; inadequate JE controls and segregation; ineffective ITGCs (user access, change management); lack of formal close and review controls; revenue recognition errors; equity/stock comp accounting.

**Cost anchors** `[H]`: first-year SOX 404 compliance for small IPO: $0.5-2M+ incremental (internal hires, external consultant, auditor fees, software); ongoing $0.5-1.5M/year `[?]`. Software GRC options: AuditBoard, Workiva, Diligent, Hyperproof, Vanta/Drata for SOC 2. 

**Process for the skill (for a client considering IPO / PE exit)**: (1) Readiness score: 8 areas x 0-3 (finance org, GAAP/SEC reporting, close, ICFR, ITGC, governance, audit readiness, systems); (2) gap list with owner/cost/timeline; (3) hire plan (CFO, Controller, SEC reporting manager, Technical accounting, Internal audit/SOX director); (4) tool plan; (5) budget; (6) timeline; (7) board reporting monthly.

**Deliverables.** IPO/SOX readiness assessment, 24-month Gantt, hiring plan, budget, RCM seed.

**Red flags.** Founders unwilling to separate personal and company expenses; related-party transactions undocumented; revenue recognition policy unsophisticated; multiple ERPs; spreadsheets for core processes without version control; past restatements.

**Sources.** SOX Act (15 U.S.C. 7262); SEC Reg S-K Item 308; PCAOB AS 2201 and AS 2305 (not used for non-issuers); SEC accelerated-filer definitions (2020); Big 4 IPO readiness guides (EY "IPO readiness", PwC "Going public", KPMG "IPO readiness"). `[M]`

---

### 2.24 `soc-report-vendor-reliance`

**Report types** `[M]`
- **SOC 1 (SSAE 18, AT-C 320)**: controls at a service organization relevant to *user entities' ICFR* (payroll processors, payment processors, billing, 3PL, fund admin, ERP hosting). Type 1 = design at a point in time; Type 2 = design + operating effectiveness over a period (usually 6-12 months; first year can be 3-6).
- **SOC 2**: Trust Services Criteria: security (mandatory), availability, processing integrity, confidentiality, privacy; Type 1 / Type 2. Used for SaaS/cloud vendor risk.
- **SOC 3**: public summary. **SOC for Cybersecurity** also exists.
- Subservice organizations: *carve-out* (excluded) vs *inclusive*.

**Review procedure (per vendor, annually)**
1. Inventory vendors that touch financial reporting (payroll, payments, billing, ERP, banks' treasury portals, inventory/WMS, expense/card) and data (CRM, HRIS); rank criticality.
2. Obtain the latest Type 2 report (NDA often required) and bridge letter.
3. Check: (a) period covered vs your fiscal year (gap > 3 months needs bridge letter or alternate evidence); (b) opinion type (unqualified/qualified/adverse; qualified opinion = controls didn't operate); (c) scope includes the system/service and locations you use; (d) tests of controls and exceptions listed with management responses; (e) subservice org handling; (f) **complementary user entity controls (CUECs)** - map each to your control (e.g., review of payroll register, user-access reviews, input approvals); a CUEC not implemented by you is your gap; (g) auditor credibility (licensed CPA firm).
4. Conclude: rely (reduce own testing), partially rely (add controls), or do not rely (alternative procedures: self-test). Document in vendor file with date and next review.
5. Provide the auditor (SAS 145) with SOC reports for key systems to reduce ITGC testing.

**Cost/time anchors** `[H]`: SOC 2 Type 1 readiness + audit $15-40k; Type 2 $25-80k/year for a small SaaS; compliance automation tools $10-30k/year; 3-6 months to first Type 2 observation window. Relevant for client SaaS/tech companies selling to enterprise (customer demand trigger) as well as for vendors the client uses.

**Deliverables.** Vendor SOC register (vendor, report type, period, opinion, exceptions, CUEC mapping status, reliance conclusion, next review date); CUEC control additions; vendor-risk memo.

**Red flags.** Report period ended > 12 months ago; carve-out of critical subservice; qualified opinion; CUECs ignored; Type 1 only for a critical vendor; "SOC 2" claimed on a website but report unavailable.

---

## 3. Existing skills / repos found

Searched via GitHub API (`search/repositories`, `search/code`), plus a scan of the user's installed plugin skills on disk. Reading third-party repo contents returned 403 ("GitHub access to this repository is not enabled for this session"); I did not call `add_repo` because those repos are third-party reference material, not part of the task. Findings are from repo names/descriptions only. Not verified: quality, license, content depth.

| Repo / skill | URL | Note | Gap vs this domain |
|---|---|---|---|
| GenAICPA/SkillsforAudit (21 stars) | github.com/GenAICPA/SkillsforAudit | "AI-assisted financial audit workflows using Claude Skills" - auditor-side audit workflows (could inform PBC and testing) | Auditor perspective; no client-side readiness, controls design or small-company tailoring (not read) |
| GAJETOso/financeskills (52 stars) | github.com/GAJETOso/financeskills | Collection of finance/accounting/audit/compliance skills for agents; "IFRS/GAAP compliant" | Broad; not verified for private-company PCC alternatives |
| openaccountants/openaccountants (path `agent-skills/us-gaap-asc606-revenue/SKILL.md`) | github.com/openaccountants/openaccountants | ASC 606 skill | Not read; check whether it covers SaaS, principal/agent, and schedule outputs |
| LeoYeAI/agent-master-skills (`skills/revenue-recognition-agent`) | github.com/LeoYeAI/agent-master-skills | Revenue recognition agent | Not read |
| cbrock84/headcount (`plugins/finance/skills/revenue-recognition`) | github.com/cbrock84/headcount | Finance plugin with revenue-recognition skill | Not read |
| AccountGo/accountgo (`.agents/skills/gaap-accounting-standards-advisor`, `journal-entry-prep`) | github.com/AccountGo/accountgo | GAAP advisor skill | Not read |
| **Installed:** `finance:sox-testing`, `finance:audit-support` (user's plugin, on disk under `~/.claude/plugins/synced/.../finance/skills/`) | local | Read heads: SOX 404 testing workflow, sample-size table (annual 1 / quarterly 2 / monthly 2-4 / weekly 5-15 / daily 20-40 / per-transaction 25-60), scoping, design vs operating effectiveness, CEAVOP assertions, deficiency classification. Good and reusable for 2.23. | Public-company (SOX 404) framing; no small-company SoD/compensating controls, no COSO 17-principle scoring, no private-company audit readiness (PBC), no fraud analytics, no BEC |
| **Installed:** `close:*`, `finance:close-management`, `finance:reconciliation`, `finance:journal-entry*`, `finance:variance-analysis`, `small-business:close-month` | local | Already covers close execution | Do not duplicate; the new `close-calendar-and-thresholds` skill supplies design/threshold inputs |
| **Installed:** `finance:audit-support`, `financial-analysis:audit-xls` | local | Audit-support methodology; spreadsheet audit | Not GAAP policy / PBC |

**Missing from every skill I could see (recommend building):** private-company PCC alternatives register; ASC 842 private elections; ASC 606 SaaS playbooks with contract-modification decision trees; cash-to-accrual conversion; COSO-for-SMB scoring; SoD-with-compensating-controls; DOA matrix; ACFE-based fraud analytics; BEC/vendor-bank-change SOP; PBC list with tie-outs; SOC report reliance; first-year audit opening-balance plan; ASU-adoption tracker with non-PBE dates.

Not searched this session (brief asked): skills.sh / tessl / skillsdirectory (no network path tried); recommend a follow-up pass with `add_repo` for the three top repos if the user wants the content compared.

---

## 4. Open questions / things I could not verify

1. **ASU texts not opened.** All ASU 2023-09, 2025-05, 2025-06 effective dates above came from Big-4/RSM/BDO/Crowe/CLA/CBH summaries returned by web search (not the FASB documents). Dates tagged `[V]` were consistent across several summaries; `[V-weak]` were single/garbled. Confirm at fasb.org before putting dates in client memos.
2. **ASU 2025-10 (government grants)** non-PBE date (12/15/2029 per KPMG snippet; Deloitte table snippet garbled). Verify.
3. **ASU 2025-03 and 2025-04** (FY beginning after 12/15/2026) - from one summary. Verify.
4. **ASU 2024-01 (profits interests)** non-PBE effective date, and **ASU 2024-03/2025-01 (DISE)** dates: from memory; scope (PBE only) is solid, dates not verified.
5. **ASU 2023-09 non-PBE disclosure details** (which reconciliation items need qualitative disclosure; whether tabular UTB roll-forward is exempt for non-PBEs): from memory plus summary; verify against ASC 740-10-50.
6. **No ASUs issued January-December 2026 verified.** FASB may have issued new standards in 2026 (the KPMG 2026 effective-dates PDF exists but was not opened). Run a live check.
7. **ACFE 2024 detail stats** other than median loss $145k, median duration 12 months, tips 43% are from memory (case count, scheme shares, detection percentages other than tips, red-flag shares, size-based medians). **ACFE 2026 Report to the Nations exists** (cases Jan 2024-Sep 2025); I could not fetch the PDF. Pull the 2026 numbers (and any small-organization median loss) before the skill hard-codes them.
8. **APQC close benchmark**: the 6.4 / 4.8 / 10+ day figures are c.2018 (CFO.com); newer figures are paywalled. No SMB-specific benchmark found. BD targets in 2.15 are practitioner heuristics.
9. **Audit-fee ranges**: web results were vendor marketing pages ($7-15k for < $5M revenue). My planning ranges are heuristics from practice; ask the user for actual quotes from their client base and replace.
10. **SAS 145 / SQMS 1 / SAS 143 effective dates** and AU-C paragraph references: from memory; confirm with AICPA.
11. **IRS items**: §448/§471 gross-receipts threshold for 2026 ($32M claimed from memory; 2025 $31M); OBBBA §174A mechanics and SALT numbers; Form 3115 DCN for cash-to-accrual; de minimis safe harbor thresholds. Defer to tax domain agent; flagged.
12. **FBI IC3 2024 numbers** (BEC $2.77B; total $16.6B): from memory.
13. **ASC 326 common-control receivable exclusion** and **ASC 842 / 606 non-PBE disclosure exemptions** (exact scope): confirm in ASC.
14. **ERISA 100-participant audit counting rule** after SECURE 2.0: confirm with DOL.
15. **SOC 2/SOX cost anchors** are heuristics.
16. **Interplay between ASU 2025-06 and IRC §174A** (tax capitalization vs book): not researched; tax agent to confirm.
17. **Whether PCC has any pending 2026 alternatives** (e.g., FASB agenda for a goodwill or intangible simplification for private companies): not found in search; verify via FASB PCC webpage.
