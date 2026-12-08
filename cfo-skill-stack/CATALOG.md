# CFO Skill Stack — Catalog

115 new skills in 12 departments, built to sit on top of the 60+ finance skills already installed (marked **[existing]**; this stack routes to them, never duplicates them).

Consolidation: 134 skills proposed across 7 research files → 86. Merges are noted in the `Merged from` column so nothing researched is lost.

Research source key: `00` ecosystem · `01` accounting/audit/controls · `02` tax · `03` M&A · `04` treasury/capital/risk · `05` pricing/profit/WC · `06` strategic CFO/holdco.

## 0 · Foundation (build first — every other skill depends on these)

| Skill | Produces | Merged from | Src |
|---|---|---|---|
| `cfo-operating-doctrine` | Always-on thinking frame: ten-step problem-solving sequence, six standing lenses (tax, value/pricing, cash and capital, risk and controls, people and incentives, stakeholders), operating habits, anti-patterns. Condensed in `DOCTRINE.md`, injected at session start by `hooks/hooks.json` | Secret CFO framework library (`resources/secret-cfo/FRAMEWORKS.md`) | secret-cfo |
| `cfo-router` | Front door. Classifies the ask, checks the client context file, sequences skills (new + existing), enforces house style | — | 00, all |
| `deliverable-tieout-review` | Independent re-derivation of every number in a board/lender/investor/auditor deliverable; cross-document tie-out; mandatory "Not checked" list | review-numbers/report-tieout patterns | 00 |
| `client-context-setup` | `clients/<client>/CLIENT.md`: entity/tax type, FYE, basis, systems, materiality, approvers, lenders & covenants, owners | close-setup pattern | 00, 06 |

## 1 · Fractional CFO operating system

| Skill | Produces | Merged from | Src |
|---|---|---|---|
| `finance-health-diagnostic` | 12-domain 0–4 scored assessment, 30/60/90 plan; steward domains gate strategy work | cfo-capability-assessment | 06 |
| `fractional-engagement-os` | Engagement scope/SOW, per-client deliverable calendar across the portfolio, capacity view | fractional-engagement-scoping, fractional-portfolio-calendar | 06, 00 |
| `fractional-cfo-liability-shield` | Personal-exposure screen for a fractional/outsourced CFO: §6672 trust fund penalty and responsible-person test, authority and bank-access hygiene, engagement-letter and D&O/E&O terms, rep-letter and independence guardrails, FBAR signer check, exit protocol when payroll taxes stop | — | new |
| `finance-stack-selector` | System selection by stage (QBO→Intacct/NetSuite thresholds, AP, cards, payroll, FP&A, cap table) with TCO | — | 06 |
| `finance-ai-roadmap` | CFO plan to deploy AI/automation in finance: use-case inventory scored by hours saved × error exposure × control uplift with an AI-output risk gate, controls and review evidence for AI outputs (ICFR-style, COSO 2013 principles by number), data readiness, build vs buy, 90-day and 12-month roadmap, ROI with payback months | — | 06, 01 |
| `finance-org-design` | Finance team structure, hire sequence (bookkeeper→controller→CFO), cost % revenue benchmarks | — | 06 |
| `kpi-architecture` | Driver tree (ROIC/DuPont), KPI dictionary with formulas, owners, targets; leading vs lagging | — | 06 |
| `operating-rhythm` | Weekly flash / WBR / monthly ops review / QBR cadence, scorecard, meeting templates | operating-rhythm-setup | 06 |
| `board-pack-builder` | Board deck, pre-read, minutes, audit-committee agenda; governance calendar | board-deck-builder, board-governance-cadence | 06, 00 |
| `investor-update-writer` | Monthly/quarterly investor update, tied out | — | 06 |
| `strategic-plan-3yr` | 3-year plan: targets, bets, resource plan, financial bridge | — | 06 |
| `operating-plan-and-rolling-forecast` | Annual operating plan, monthly 12-18 month reforecast and weekly 13-week direct cash forecast: driver tree, plan-actual-forecast bridge, lock rules, cash floor and triggers, MAPE/bias, covenant/board/hiring-gate handoffs | — | new |
| `scenario-stress-test` | Base/down/severe scenarios, liquidity runway, covenant & breakeven triggers, pre-agreed levers | — | 06 |
| `business-case-evaluator` | NPV/IRR/payback with risk-class hurdle, sensitivity, kill criteria, post-investment review | — | 06 |
| `turnaround-cfo-playbook` | Triage, cash control, lender negotiation/forbearance, stakeholder comms | — | 06 |
| `entity-governance-calendar` | Annual reports, franchise taxes, registered agents, minutes, BOI status check | compliance-calendar-entities | 06, 02 |

## 2 · Holdco & capital allocation

| Skill | Produces | Merged from | Src |
|---|---|---|---|
| `holdco-capital-allocation` | Reinvest / distribute / acquire / pay down decision; keep-fix-sell portfolio review | capital-allocation-framework, portfolio-review-keep-fix-sell | 06, 04 |
| `cost-of-capital` | Private-company WACC (build-up, size premium), tiered hurdle rates by risk class | cost-of-capital-hurdle-rates | 04, 06 |
| `holdco-operating-model` | Shared services, management fee design, intercompany agreements, cash pooling/sweeps, intercompany loans (AFR) | holdco-operating-model, holdco-cash-management | 06, 04 |
| `holdco-consolidation-pack` | Multi-entity consolidation, intercompany eliminations, NCI, entity-to-owner bridge | — | 00, 01 |
| `distributions-and-payout-policy` | Distribution capacity, S-corp/partnership tax distributions, restricted-payment checks | — | 04 |
| `equity-incentive-design` | Profits interests / phantom / SARs / options by entity type; pool sizing; 409A & ASC 718 hooks | exec-comp-equity-design, equity-comp-finance | 06, 00, 04 |

## 3 · Accounting, audit & controls

| Skill | Produces | Merged from | Src |
|---|---|---|---|
| `revenue-recognition-606` | ASC 606 contract review, 5-step analysis, rev-rec schedules, principal/agent, variable consideration, mods (highest-frequency technical topic) | asc606-revenue-recognition | 01, 00 |
| `technical-accounting-memo` | Auditor-ready position memos for every other topic: ASC 842, 718/409A, 805/350 goodwill, 326 CECL, 810 VIE/common control, 470 debt mods, 350-40 software (one reference file per ASC) | asc842-lease-accounting, stock-comp-409a-asc718, business-combination-ppa-goodwill, cecl-allowance-private, consolidation-vie-intercompany, debt-modification-covenants-asc470, capitalized-software-asc350-40 | 01, 00 |
| `accounting-foundation-setup` | Cash→accrual/GAAP conversion, chart of accounts, accounting policy manual, private-company-alternative election register, ASU adoption tracker | accounting-policy-manual, cash-to-accrual-gaap-conversion, chart-of-accounts-design, asu-adoption-tracker | 01 |
| `close-process-design` | Close calendar, task owners, materiality/review thresholds, recon risk-rating, days-to-close benchmark plan (executes via **[existing]** `close:*`) | close-calendar-and-thresholds | 01 |
| `income-tax-provision` | ASC 740 private co: current/deferred, valuation allowance, uncertain positions, RTP, ASU 2023-09 disclosures | income-tax-provision-smb, income-tax-provision-asc740 | 01, 02 |
| `audit-readiness` | Review vs audit vs compilation decision, auditor selection, first-year audit, SAS 145-ready PBC list & timeline | assurance-level-and-auditor-selection, audit-readiness-pbc | 01 |
| `related-party-and-concentration` | Related-party register (ASC 850, §482, §267, §4958 tests kept separate); price-defence file (comparable price, cost plus, Reg. §1.482-1/-9); disinterested-approval record; disclosure and audit checklist (Reg. S-X 4-08(k), Item 404, AS 2410/AU-C 550 tagged); §482/§267/§4958 exposure in USD; concentration scorecard (top-customer %, HHI, revenue and contribution at risk, runway after loss, valuation and lender view); de-concentration plan with quarterly targets | — | new |
| `audit-close-out` | Fieldwork management, summary of unadjusted differences, AJE/PAJE handling, management rep letter, auditor comms | audit-adjustments-and-reps, audit-fieldwork-and-adjustments | 01, 00 |
| `internal-controls-design` | COSO-lite scorecard, one risk-and-control matrix shared with the PBC, SoD matrix with compensating controls, delegation of authority, fraud-risk assessment, SOC report reliance, SOX-readiness path | smb-controls-design, coso-controls-assessment, segregation-of-duties-and-doa, fraud-risk-and-red-flags, sox-readiness-ipo-path, soc-report-vendor-reliance | 01, 00 |

## 4A · Tax — compliance & prep

Getting returns, filings and payments right and on time: what is owed, filed, withheld or reported.

| Skill | Produces | Merged from | Src |
|---|---|---|---|
| `tax-compliance-calendar` | Per-client federal/state/payroll/1099/estimates calendar | client-tax-calendar | 02 |
| `year-end-tax-close` | Year-end tax checklist, book-to-tax (M-1/M-3), CPA workpaper package, §163(j) calc | year-end-tax-close, tax-workpaper-package, interest-limitation-163j | 02 |
| `state-income-tax-nexus` | Nexus & apportionment study, P.L. 86-272, remote employees | — | 02 |
| `sales-use-tax-compliance` | Economic nexus scan, taxability (incl. SaaS), exposure quantification, VDA plan | multistate-tax-exposure-scan | 02, 00 |
| `payroll-tax-compliance` | Multi-state withholding, worker classification, 941/940 reconciliation | — | 02 |
| `accounting-method-changes` | Form 3115 opportunities (automatic vs non-auto), §481(a) | — | 02 |
| `tax-controversy-and-risk` | Listed-transaction screen, IRS notice response, audit defense, penalty abatement (FTA) | tax-risk-avoid-list, audit-defense-penalty-abatement | 02 |
| `business-return-prep-package` | 1120/1120-S/1065 prep: TB-to-return map, K-1 production & review, 7004 extensions, §6655 estimates, CPA handoff | — | new |
| `information-returns-1099-w2` | 1099/1042-S decision tree (post-OBBBA thresholds), W-9/TIN & backup withholding, W-2/W-3, e-file mandate, §6721/§6722 penalties & corrections | — | new |
| `owner-1040-integration` | Business-to-1040 flow: K-1s, SE tax vs S-corp, NIIT, 8995, §461(l), §6654 owner estimates, basis records | — | new |
| `property-tax-and-unclaimed-property` | Business personal property renditions & appeals; unclaimed-property holder reporting, dormancy, Delaware audit/VDA risk | — | new |
| `international-tax-compliance-basics` | 5471/5472/8865/8858/926 triggers & penalties, FBAR/8938 screen, §1441/1442/1446(f) withholding, NCTI/FDDEI note | — | new |

## 4B · Tax — strategy & planning

Choosing structures, elections and timing so that less tax is owed, legally. Runs on top of 4A data.

| Skill | Produces | Merged from | Src |
|---|---|---|---|
| `tax-planning-meeting` | Q3/Q4 projection → strategy menu → quantified savings → implementation checklist (orchestrates the tax skills below) | entity-tax-planning-review | 02, 00 |
| `entity-selection-conversion` | C vs S vs LLC/partnership modeling, conversion mechanics and traps | — | 02 |
| `s-corp-owner-compensation` | Reasonable comp, basis/AAA tracking, distribution planning, accountable plan | — | 02 |
| `qsbs-1202-planning` | Eligibility test, tiered exclusion (post-OBBBA), stacking, §1045 rollover | — | 02 |
| `ptet-salt-planning` | PTET election by state, SALT cap math, payment timing | — | 02 |
| `qbi-199a-planning` | QBI deduction optimization: wage/UBIA limits, SSTB, aggregation | — | 02 |
| `rd-expensing-and-credit` | §174A domestic expensing elections, §41 credit (ASC), payroll offset | — | 02 |
| `fixed-asset-tax-depreciation` | Bonus vs §179 vs MACRS, cost segregation, de minimis safe harbor | — | 02 |
| `ma-tax-structuring` | Asset vs stock, §338(h)(10)/§336(e)/F-reorg, rollover, earnout tax, §1060, installment & §1031 | ma-tax-structuring, deferral-1031-installment | 02, 03 |
| `retirement-plan-tax-design` | 401(k)/profit sharing/cash balance design for owner tax deferral | — | 02 |
| `intercompany-transfer-pricing` | Management fees, intercompany charges, §482 support, state addback risk | multi-entity-intercompany-tax | 02 |
| `tax-strategy-lens` | Standing tax lens for any decision: event-to-lever trigger map (IRC section, 2026 figure, tier, executing skill), strategic tax questions in value order, materiality screen, CORE/PLANNING/AGGRESSIVE/AVOID ladder with listed-transaction never-list; index in `resources/tax-strategy-atlas/INDEX.md` | — | atlas |
| `tax-credits-and-incentives` | Credit screen (WOTC status, §45S, §45B, §45E, §41, surviving energy credits) and state incentive capture & clawback file | — | new |
| `owner-wealth-and-estate-planning` | Liquidity-at-death calculator, 2026 estate/gift/GST exemption (USD 15M), buy-sell funding, §6166/§2032A, GRAT/IDGT/§2036 trap screen, §2704 discounts, foundations, 529/§530A; QSBS and exit coordination (counsel drafts) | — | new |

## 5 · Pricing & profitability

| Skill | Produces | Merged from | Src |
|---|---|---|---|
| `pricing-economics` | Price-lever impact, break-even volume, elasticity, CVP & operating leverage | price-lever-impact-model, breakeven-operating-leverage | 05 |
| `pocket-price-waterfall` | List→pocket price leakage analysis by customer/SKU | — | 05 |
| `contract-revenue-leakage` | Contract-to-invoice reconciliation on a stratified sample, leakage rate with confidence interval, recovery plan weighing back-billing against the relationship (ASC 606 treatment via `revenue-recognition-606`) | — | 05 |
| `price-increase-playbook` | Increase sizing, segmentation, sequencing, comms, churn guardrails, tariff/cost pass-through | — | 05 |
| `discount-governance-deal-desk` | Approval matrix, margin floors, deal scoring | — | 05 |
| `value-pricing-and-packaging` | Value-based price setting, good-better-best, pricing metric | — | 05 |
| `services-rate-card-realization` | Rate cards, utilization/realization/leverage, WIP | — | 05 |
| `customer-product-profitability` | Cost-to-serve, whale curve, SKU/customer rationalization | — | 05 |
| `ai-and-usage-based-pricing` | AI/platform/usage rate card: per-unit cost stack (inference, human-in-the-loop p50/p90, support, compliance), value metric, rails-vs-reads split, architecture choice (hybrid, rails + service, credits, enterprise licence, outcome), automation-cannibalisation test, price books, fences, WTP research, pilots, red-team | — | pricing-research |
| `healthcare-pricing-and-reimbursement` | Reimbursement-anchored healthcare pricing (CY2026/CY2027 PFS and OPPS AI codes, payer mix, global/professional/technical billing map, MSO-PC) with AKS safe-harbor, FMV, Stark, Florida fee-splitting, beneficiary-inducement and IRC 4958 tests and counsel sign-off gates | — | pricing-research |
| `willingness-to-pay-research` | Price research before a price is set: economic-buyer value interviews (cost avoided, revenue gained, risk reduced), Van Westendorp with bootstrap intervals, Gabor-Granger revenue vs contribution maximum with a stated-intent haircut, MaxDiff/conjoint, win/loss and quote analysis, competitor price map, translation to price book, floor and fences | — | pricing-research |
| `health-system-contracting-and-value-based-pricing` | Hospital, health-system and payer deal structure for clinical AI: buyer map, procurement and purchasing-organisation net price, paid pilot with credit and success criteria, multi-year escalator and reopeners, minimum commit and true-up, shared-savings design, reimbursement-stage repricing (Category III, OPPS New Technology APC), 3-year forecast/committed/cash value, value-based Anti-Kickback guardrails | — | pricing-research |
| `healthcare-entity-structuring` | MSO/friendly-PC structure and management-fee FMV (fixed vs percentage), corporate practice of medicine screen (Florida verified, others tagged), Stark and Anti-Kickback structure tests (42 CFR 411.357(d), (l); 1001.952(d)), contractor-reader classification and licensure where the patient is, Medicare reassignment (42 CFR 424.80) and billing-entity enrollment; risk-tier table (who employs readers × who bills × fee method); per-read FMV test against CPT 93010 | — | new |
| `ai-unit-economics` | Gross margin and unit economics for an AI service: inference COGS per unit (model API, GPU, reviewer cost per read, QA sampling), cost-to-serve per customer, contribution margin by price line and break-even reviewer cost, capitalised internal-use software (ASC 350-40, ASU 2025-06), R&D credit and §174A interaction, regulated-AI overhead (21 CFR 820 QMSR, 510(k) and establishment fees) | — | pricing-research |
| `gross-margin-bridge` | Price/volume/mix/cost/FX margin bridge | gross-margin-bridge-pvm | 05 |
| `sales-comp-margin-design` | Commission plans tied to margin/cash, cost-of-sales benchmarks | — | 05 |
| `cash-bonus-and-incentive-plans` | Annual cash bonus pool design (threshold/target/cap, blend, perverse-metric check), accrual, deduction timing (2½-month rule, §409A, §267, §162(m)), withholding, clawback | — | 05, 02 |

SaaS unit economics → **[existing]** `private-equity:unit-economics`.

## 6 · Working capital & spend

| Skill | Produces | Merged from | Src |
|---|---|---|---|
| `working-capital-diagnostic` | CCC decomposition, benchmark gap, cash-unlock sizing and plan | working-capital-ccc-diagnostic | 05 |
| `ar-credit-collections` | Credit policy, collection cadence, CEI/best-possible DSO (drafting via **[existing]** `invoice-chase`) | ar-collections-playbook | 05 |
| `ap-terms-and-early-pay` | Terms extension program, early-pay discount math, card rebates | — | 05 |
| `inventory-optimization` | ABC/XYZ, EOQ, safety stock, turns, excess & obsolete | — | 05 |
| `spend-and-vendor-optimization` | Spend cube, vendor consolidation, contract renegotiation playbook | spend-cube-procurement, vendor-contract-renegotiation | 05 |
| `saas-spend-audit` | License utilization, shelfware, renewal calendar | — | 05 |
| `zero-based-budget-review` | ZBB on discretionary spend where it pays | — | 05 |
| `headcount-cost-modeling` | Fully loaded cost, hiring plan cost, comp benchmarks | — | 05 |
| `benefits-cost-strategy` | Health-plan renewal comparison (fully insured, level-funded, self-funded, ICHRA, QSEHRA) in PEPM, stop-loss sizing, §4980H, §105(h), HSA/FSA limits, Form 5500 triggers | — | 05, 02 |

## 7 · Treasury, financing & risk

| Skill | Produces | Merged from | Src |
|---|---|---|---|
| `treasury-investment-policy` | Investment policy statement, cash tiering, eligible instruments, yield optimization (TEY) | treasury-investment-policy, idle-cash-yield-optimizer | 04 |
| `bank-counterparty-risk` | FDIC/ICS exposure map, bank health monitoring, multi-bank architecture | — | 04 |
| `payment-fraud-controls` | Vendor master & callback controls, positive pay, BEC defense, crime-policy alignment | vendor-master-and-payment-controls | 04, 01 |
| `debt-financing-selector` | Debt options (bank/SBA/ABL/venture/mezz/RBF/seller), sizing, all-in cost; acquisition financing | debt-financing-selector, deal-financing-structure | 04, 03 |
| `abl-borrowing-base` | Borrowing base certificate, eligibility, availability forecast | — | 04 |
| `covenant-compliance-tracker` | Covenant calcs, EBITDA-cushion headroom, early warning, compliance certificate | covenant-design-and-compliance | 04, 06, 00 |
| `lease-vs-buy-and-sale-leaseback` | After-tax NPV lease/buy/borrow, bonus and §179, ASC 842 classification, covenant effect, sale-leaseback cost and §1245 recapture | — | 04, 02 |
| `lender-reporting-package` | Monthly/quarterly lender package | lender-reporting-covenants | 04, 06 |
| `interest-rate-hedging` | Swap/cap decision, hedge sizing, ASC 815 simplified method | — | 04 |
| `equity-fundraising-playbook` | Raise readiness, data room, process, investor pipeline | — | 04 |
| `equity-round-economics` | SAFE/note conversion, dilution, cap table pro forma, term sheet economics & waterfall | cap-table-safe-dilution-modeling, term-sheet-economics | 04 |
| `fx-risk-policy` | Exposure map, hedge policy, forwards | — | 04 |
| `erm-risk-register` | Risk register, heat map, owners, KRIs | — | 04 |
| `insurance-program-review` | Coverage gap analysis, limits, renewal process | — | 04 |

## 8 · M&A

| Skill | Produces | Merged from | Src |
|---|---|---|---|
| `acquisition-strategy-and-sourcing` | Thesis, criteria scorecard, sourcing funnel with conversion benchmarks | acquisition-thesis-and-criteria, deal-sourcing-funnel | 03 |
| `lmm-valuation-and-normalization` | SDE/EBITDA normalization, add-back defense, multiple by size band | — | 03 |
| `loi-term-sheet-builder` | LOI with NWC peg, debt-like items, escrow, indemnity, earnout, rollover terms | — | 03 |
| `quality-of-earnings` | Buy-side or sell-side QoE: proof of cash, adjusted EBITDA bridge, NWC peg, net debt | quality-of-earnings-review, sell-side-qoe-readiness | 03, 00 |
| `closing-funds-flow-and-true-up` | Funds flow memo, closing checklist, post-close NWC true-up | — | 03 |
| `purchase-price-allocation` | ASC 805 PPA, opening balance sheet, §1060/Form 8594 | purchase-accounting-and-opening-balance-sheet | 03 |
| `spin-out-and-carve-out-finance` | Carve-out/spin-out finance file: carve-out statements (SAB Topic 1.B allocation, ASC 505-60), shared-cost allocation and stand-alone cost, TSA pricing, IP transfer FMV decision table (§482, Reg. §1.482-1/-4/-9, §1239), equity to the parent, tax-free spin screen (§355, §355(e)), nonprofit-parent gates (private benefit, §4958, UBIT §§511-513) | — | 02, 03, 06 |
| `finance-integration-100-day` | Day-1 to Day-100 finance integration, synergy tracking scorecard | finance-integration-100-day, synergy-tracking-and-integration-scorecard | 03, 00 |
| `exit-readiness-program` | 12–24 month exit readiness, value-driver scorecard, data room, banker selection | — | 03 |

## 9 · Reporting & benchmarking

| Skill | Produces | Merged from | Src |
|---|---|---|---|
| `reporting-package-system` | Audience matrix (owner, management, board, lender, investor, holdco) with cadence, due BD, KPI pack and sign-off; commentary standard; brand/builder routing (Closed by Five, Koen Advisors, board/lender/investor skills); tie-out gate; per-client reporting calendar, version and send log | — | 06, 00 |
| `cfo-benchmarking` | Benchmark program: families, source hierarchy with vintage and access route, normalization, quartile position, gap-to-USD sizing, prioritized action plan routed to lever skills (`advisory:benchmark` retrieves and renders) | — | 05, 06 |

## 10 · Nonprofit, grants & government contracts

| Skill | Produces | Merged from | Src |
|---|---|---|---|
| `nonprofit-finance-and-compliance` | Form 990 and schedule calendar with penalties; net-asset and functional-expense schedule; public-support computation; UBIT screen and Form 990-T decision; Section 4958 register with rebuttable-presumption files; §4960 covered-employee check; spin-out arm's-length file (IP at FMV, shared services, parent equity, board independence); state registration matrix | — | 02, 06 |
| `grants-and-federal-awards-finance` | 2 CFR 200 (Oct 2024 revision) allowability screen, budget and justification, de minimis vs negotiated indirect strategy, time-and-effort and drawdown plan, subaward file, closeout and single-audit calendar; SBIR/STTR eligibility memo (ownership, affiliation, STTR split); ARPA-H indirect-reporting map | — | 02, 05 |
| `government-contracts-pricing` | FAR-based cost build and rate sheet (fringe, overhead, G&A, wrap), contract-type memo with fee caps, TINA and CAS screens, DCAA-ready accounting checklist, ARPA-H and OTA pricing view, negotiation range | — | 05, 06 |

## Routing to existing skills (not rebuilt)

| Need | Existing skill |
|---|---|
| Monthly close execution | `close:close`, `close:*`, `finance:close-management`, `small-business:close-month` |
| JEs, recs, flux | `close:je`, `close:reconcile`, `advisory:flux`, `finance:variance-analysis` |
| FP&A, budget, forecast | `fpa-analyst`, `annual-budget` |
| 13-week cash | `cash-flow-model-builder`, `advisory:cashflow`, `cfo-cash-dashboard`, `cash-reconciliation-reporting` |
| Management report / dashboard | `advisory:management-report`, `advisory:dashboard` |
| SOX testing, audit support | `finance:sox-testing`, `finance:audit-support` |
| Tax packet for CPA, estimates, 1099 list | `small-business:tax-season-organizer`, `small-business:tax-prep` |
| Collections emails, bill pay | `small-business:invoice-chase`, `small-business:pay-the-bills` |
| Valuation models | `financial-analysis:dcf-model`, `lbo-model`, `comps-analysis`, `3-statement-model` |
| PE deal work | `private-equity:*` (dd-checklist, ic-memo, returns, unit-economics, value-creation-plan) |
| Sell-side documents | `investment-banking:cim-builder`, `teaser`, `buyer-list`, `process-letter`, `merger-model` |

## Install

The stack ships as a Claude Code plugin (`.claude-plugin/plugin.json`, skills in `skills/`).

- Claude Code: run `/plugin marketplace add <path-or-git-url-to-this-repo>`, then `/plugin install cfo-stack`. Or copy `skills/*` into `~/.claude/skills/`.
- Claude.ai / Cowork: zip a skill folder (for example `skills/covenant-compliance-tracker/`) and upload it under Settings → Capabilities → Skills.
- The operating doctrine is always on: the plugin's SessionStart hook (`hooks/hooks.json`) prints `DOCTRINE.md` into context on startup, resume, clear and compact. Outside Claude Code, paste `DOCTRINE.md` into project instructions or user preferences.
- `tax-strategy-lens` is live: the router and the doctrine tax lens send tax-angle questions to it, and it routes each lever to the executing tax skill. Atlas index and coverage gaps: `resources/tax-strategy-atlas/INDEX.md`.
- Start every engagement with `client-context-setup` (it writes `clients/<client>/CLIENT.md`), then route through `cfo-router`.
- Each January: update `scripts/check_canonical_facts.py` to the new tax year, run it, and fix every flagged skill. Then run `python3 scripts/lint_skills.py`.
