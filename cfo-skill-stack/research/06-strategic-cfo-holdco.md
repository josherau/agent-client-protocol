# 06 - Strategic CFO / COO Layer, Fractional CFO Operating Model, and Holdco Management

Research date: 2026-12-07. Scope: everything above/around the existing FP&A, annual budget, variance (flux), management report, and dashboard skills.

**Verification status of this document (read first).** In this session (a) GitHub contents reads of third-party skill repos returned HTTP 403 (repo access not enabled), so existing-skill review is limited to search-result metadata, and (b) no live fetches of primary sources were completed. Every rule, number, and citation below is from established practitioner/primary-source knowledge and is tagged: **[P]** = primary-source rule I am confident of (statute, IRS guidance, book); **[B]** = benchmark/practitioner range, directionally reliable but must be re-verified before quoting externally; **[V]** = verify before use (recent change, or I am not certain of the exact figure). Skills should carry these tags forward so Claude never presents a [B]/[V] number as settled fact.

---

## 1. Proposed skills for this domain

Existing skills the user already has (do NOT duplicate): FP&A, annual budget, variance/flux, management report, dashboard, 13-week cash. The skills below are the layer above/around them.

| # | Skill name (kebab-case) | One-line purpose | Trigger phrases |
|---|---|---|---|
| 1 | `cfo-capability-assessment` | Score a finance leader/function against the four CFO faces (steward, operator, strategist, catalyst) with maturity levels and a 12-month gap plan | "CFO maturity", "four faces of the CFO", "what should a CFO own", "assess our finance leadership", "CFO scorecard" |
| 2 | `finance-health-diagnostic` | First 30/60/90-day diagnostic of a client's finance function with a 12-domain 0-4 scoring rubric and prioritized remediation roadmap | "new client onboarding", "finance health check", "assess the books", "first 90 days", "diagnostic" |
| 3 | `fractional-engagement-scoping` | Scope, tier, price, and paper a fractional CFO/COO engagement (SOW, cadence, exclusions, change control, exit) | "scope a fractional CFO engagement", "SOW", "retainer pricing", "what's in/out of scope", "engagement letter" |
| 4 | `fractional-portfolio-calendar` | Master deliverable/cadence calendar and capacity plan across 4-8 concurrent clients | "client calendar", "deliverable calendar", "capacity across clients", "weekly plan for all clients", "what's due this week" |
| 5 | `finance-stack-selector` | Choose/migrate finance tech (GL, spend, AP, payroll, FP&A, cap table) by stage with switch triggers and TCO | "which ERP", "QBO vs NetSuite", "Intacct", "Ramp vs Brex", "FP&A tool selection", "outgrown QuickBooks" |
| 6 | `board-deck-builder` | Build a board package (deck + pre-read memo + decisions list) using a fixed section order and a pre-read discipline | "board deck", "board package", "board meeting prep", "quarterly board", "board pre-read" |
| 7 | `board-governance-cadence` | Board/committee calendar, agendas, minutes, resolutions, audit committee for private companies | "board minutes", "board calendar", "audit committee", "committee charter", "board resolution", "governance" |
| 8 | `investor-update-writer` | Monthly/quarterly investor update (email format) with metrics, asks, and bad-news protocol | "investor update", "monthly update to investors", "LP letter", "shareholder update" |
| 9 | `lender-reporting-covenants` | Compliance certificate, covenant calc, borrowing base, and lender package; early-warning headroom monitor | "covenant compliance", "compliance certificate", "borrowing base", "bank reporting", "DSCR", "lender package" |
| 10 | `kpi-architecture` | Design the KPI system: north star, input/output metrics, leading vs lagging, driver trees (DuPont/ROIC), definitions dictionary | "which KPIs", "north star metric", "driver tree", "ROIC tree", "KPI definitions", "scorecard design" |
| 11 | `operating-rhythm-setup` | Install the meeting/measurement cadence: EOS Scorecard + L10, OKRs, 4DX, Amazon-style WBR, flash report | "EOS", "scorecard", "OKRs", "WBR", "weekly business review", "flash report", "operating cadence", "Level 10" |
| 12 | `capital-allocation-framework` | Rank uses of cash (reinvest, M&A, debt paydown, buyback/distribution) using ROIC/IRR vs hurdle, per Thorndike/Constellation | "capital allocation", "where should the cash go", "hurdle rate", "reinvest vs distribute", "buyback vs acquisition" |
| 13 | `holdco-operating-model` | Holdco design: shared services, management fees, intercompany agreements, cash pooling, covenants/upstreaming limits | "holdco", "management fee", "intercompany agreement", "cash pooling", "shared services", "upstream dividends" |
| 14 | `portfolio-review-keep-fix-sell` | Quarterly portfolio review: score each opco, classify keep/fix/sell, hold-vs-sell IRR test, portfolio dashboard spec | "portfolio review", "keep fix or sell", "which company to sell", "portfolio dashboard", "hold vs sell" |
| 15 | `scenario-stress-test` | Downside/severe/reverse stress tests, liquidity runway, trigger-action plans, what-if levers | "stress test", "downside case", "runway", "what if revenue drops", "scenario planning", "reverse stress" |
| 16 | `strategic-plan-3yr` | Build a 3-year strategic plan tied to a financial plan, initiatives, and capital needs | "3-year plan", "strategic plan", "long range plan", "vision/traction organizer", "strategy offsite" |
| 17 | `business-case-evaluator` | NPV/IRR/MIRR/payback business case with risk-tiered hurdle, sensitivity, and go/no-go memo | "business case", "ROI on this", "should we buy this equipment", "payback", "NPV", "capex request", "hire ROI" |
| 18 | `exec-comp-equity-design` | Design private-company incentives: profits interests, phantom equity, SARs, options, pool sizing, vesting, 409A/83(b) mechanics | "profits interest", "phantom equity", "SAR", "option pool", "management incentive plan", "equity for key employee" |
| 19 | `finance-org-design` | Finance org sizing, hire-vs-fractional decisions (bookkeeper -> controller -> CFO), cost-of-finance benchmarks, role scorecards | "when do I hire a controller", "do we need a CFO", "finance headcount", "cost of finance", "org chart finance" |
| 20 | `compliance-calendar-entities` | Annual entity-governance and filing calendar by entity/state (annual reports, franchise tax, registered agent, minutes, federal filings) | "compliance calendar", "annual report due", "franchise tax", "registered agent", "good standing", "entity cleanup" |
| 21 | `turnaround-cfo-playbook` | Distressed playbook: triage, creditor hierarchy, lender negotiation/forbearance, options tree, stakeholder comms | "turnaround", "covenant breach", "forbearance", "out of cash", "restructuring", "lender is calling the loan" |

Non-overlap notes: `kpi-architecture` designs metrics; the existing dashboard skill renders them. `operating-rhythm-setup` installs meetings; the existing variance skill explains misses. `scenario-stress-test` consumes the 13-week cash model; it does not rebuild it. `turnaround-cfo-playbook` calls the 13-week cash skill for the cash engine.

---

## 2. Skill-by-skill best-in-class process

### 2.1 `cfo-capability-assessment`

**Framework: Deloitte "Four Faces of the CFO"** (Deloitte CFO Program, 2013; reaffirmed in later Deloitte CFO Signals work) [P]. Source: Deloitte, "The Four Faces of the CFO" (deloitte.com, search title). The faces:

- **Steward**: protect and preserve assets - accounting, financial reporting, compliance, controls, treasury/liquidity, risk, tax.
- **Operator**: run the finance function efficiently - process quality, close speed, cost of finance, systems, shared services, talent.
- **Strategist**: shape strategy and allocate capital - planning, M&A, capital structure, portfolio decisions, pricing/unit economics, investor narrative.
- **Catalyst**: drive performance across the business - business partnering, KPI ownership, incentives, culture of accountability, cross-functional decisions.

Deloitte's observation (CFO surveys, directional [B]): most CFOs spend the largest share of time on steward/operator and want to shift toward strategist/catalyst. For SMB/LMM clients the practical rule: **the fractional CFO's value is in getting steward/operator to "good enough, stable" within 90-180 days so 60%+ of the retained hours go to strategist/catalyst work.**

**Capability checklist with maturity levels (0-4 per row; level definitions are the same everywhere):**
Level 0 = absent; 1 = ad hoc/person-dependent; 2 = defined and repeatable but manual; 3 = measured, reviewed on a calendar, owner named; 4 = optimized, automated, used in decisions.

| Face | Capability | Level-3 evidence test (all must be true) |
|---|---|---|
| Steward | Close & reporting | Books closed by BD10 (BD15 if multi-entity); close checklist with owner/sign-off; balance sheet reconciliations done for all accounts >$10k or all cash/AR/AP/debt/equity; no unreviewed suspense balance older than 30 days |
| Steward | Controls | Segregation of duties documented (initiate / approve / record / reconcile are different people or compensated by review); bank-change verification call-back; dual approval above set threshold; access review twice a year |
| Steward | Treasury/liquidity | 13-week cash forecast refreshed weekly; minimum cash policy stated in $ and weeks of opex; covenant headroom tracked monthly |
| Steward | Tax & compliance | Entity/filing calendar owned; estimated taxes planned quarterly; sales tax nexus reviewed annually; payroll tax deposits verified monthly |
| Steward | Audit readiness | PBC (provided-by-client) list can be produced in <5 BD; fixed-asset, debt, equity, revenue schedules exist |
| Operator | Cost of finance | Finance cost % of revenue known and benchmarked (see 2.19); automation of AP/expense/bank feeds in place |
| Operator | Systems | System-of-record per data domain; no business-critical process lives only in one spreadsheet; integrations monitored |
| Operator | Talent | Role scorecards; backup for every critical finance task; documented SOPs |
| Strategist | Planning | Annual budget + rolling forecast + 3-year plan reconciled to each other; driver-based |
| Strategist | Capital allocation | Written hurdle rates by risk class; every >$X investment has a business case; post-investment review at 12 months |
| Strategist | Capital structure | Debt maturity ladder, covenant map, cost-of-capital estimate refreshed annually |
| Strategist | Pricing/unit economics | Contribution margin by product/customer/location known; pricing reviewed at least annually |
| Catalyst | Business partnering | Each department head has 3-7 owned metrics and a monthly 30-minute finance review |
| Catalyst | Incentives | Bonus/commission plans tied to the same KPIs as the scorecard; no plan pays on a metric finance cannot measure |
| Catalyst | Decision support | Decisions memo format (options, NPV/payback, risk, recommendation) used for anything >$X |

**Process:**
1. Collect inputs: org chart, last 3 months close calendar, last board/lender package, budget file, systems list, controls documentation (if any).
2. Score each row 0-4 using the Level-3 evidence test; record the evidence found (file name/date) - no score without evidence.
3. Average by face; plot a 4-axis radar. Rule: a face scoring <2.0 blocks investment in the next face (fix steward before strategist).
4. Pick the 5 lowest-scoring rows that have the highest consequence (liquidity, lender, audit, tax first) and make a 12-month roadmap with quarter targets.
5. Re-score each quarter; track the delta.

**Other role maps to fold in:**
- **McKinsey** CFO work (e.g., "The CFO as business partner/value creator"; McKinsey CFO survey series) [V - specific survey stats not verified; do not cite numbers]. Use only the qualitative frame: finance leaders add value through capital allocation, performance management, and partnering with the CEO.
- **Gartner** CFO priorities 2025-2026 [V]: Gartner's annual CFO surveys have consistently emphasized AI/GenAI adoption in finance, cost management, data quality/analytics, and growth investment. I could not verify specific percentages; do not quote numbers. Use as a "current agenda" prompt list only.
- **AFP** (afponline.org) publishes the AFP Corporate Treasury benchmarking and Competency Model (Certified Treasury Professional) - use its treasury competency list for the Steward/treasury rows [P as a source, details unverified].

**Deliverable:** 2-page scorecard (radar + table with evidence column + 12-month roadmap). **Red flags:** CFO job is 80% close/AP; no one owns forecast accuracy; the "CFO" is the bookkeeper's reviewer only. **Sign-off:** CEO/owner reviews; board sees the summary annually.

---

### 2.2 `finance-health-diagnostic` (first 30/60/90 days)

**Pre-engagement (before day 1; 1-3 hours):** sign NDA and engagement letter; get read-only access: bank feeds/statements (12 months), accounting system (admin or accountant-level read), payroll register, merchant/processing reports, debt agreements, last 2 years' tax returns, last financial statements (compiled/reviewed/audited), cap table/operating agreement, insurance schedule, top-20 customer and vendor lists, contracts >$50k, org chart, last 3 board/lender packages.

**Days 1-30: STABILIZE & SEE (the "truth" phase)**
1. Week 1 - Cash first: reconcile today's cash to bank; build the opening 13-week cash view (use the 13-week skill); list every payment due in the next 30 days and every debt maturity/covenant test in the next 12 months. Identify the 3 numbers the owner checks daily.
2. Week 1 - Access and risk: inventory bank signers, payroll/admin users, merchant accounts, credit cards, ACH limits; enable dual approval on payments; remove stale users. Confirm payroll taxes are current (IRS EFTPS/state) - unpaid trust fund taxes are personal-liability exposure (IRC 6672) [P].
3. Week 2 - Books quality test: run the close-quality checks (see 2.2.A rubric domain 1): bank recs current? last 3 months' recs; AR/AP aging tie to GL; payroll liabilities tie to returns; loan balances tie to lender statements; equity roll-forward; uncategorized/suspense balance; negative balances; unusual round-dollar journal entries; owner personal expenses.
4. Week 2-3 - P&L truth test: re-cut the last 12 months to a standard chart (revenue by line, COGS/direct costs, gross margin, opex by function, owner comp normalized); compute normalized EBITDA with every add-back listed and evidenced.
5. Week 3-4 - Unit economics and working capital: gross margin by product/customer/location; DSO, DPO, DIO; customer concentration (top 1/top 5/top 10 %); recurring vs project revenue; backlog.
6. Week 4 - Deliver the **Day-30 Diagnostic Memo** (see deliverable) with the scored rubric and the "first 5 fixes".

**Days 31-60: STRUCTURE (install cadence and controls)**
7. Fix the close: written close calendar (BD1-BD10), checklist, owner per task; target first on-time close by day 45.
8. Chart of accounts/dimension cleanup (department/class/location); lock prior periods; document revenue recognition policy.
9. Install weekly flash (see 2.11) and monthly management package (existing management-report skill).
10. Install the 13-week cash cadence (Monday refresh), covenant tracker, and approval matrix (e.g., <$1k manager; $1-10k owner/GM; >$10k owner + CFO; payroll/bank changes: call-back verified).
11. Draft budget/forecast timeline; set KPI dictionary (2.10).
12. Tax/compliance calendar built (2.20); open any delinquent items.

**Days 61-90: STRATEGIZE (decision support)**
13. Build driver-based forecast (existing FP&A skill) and first scenario set (2.15).
14. Present the 90-day readout: scorecard re-score vs day 30, KPI baseline, cash runway, three strategic questions (pricing, capital, cost structure), and 12-month finance roadmap.
15. Agree standing cadence and next-quarter priorities; decide tech-stack changes (2.5).

### 2.2.A Finance Function Health Scoring Rubric (12 domains, 0-4 each)

Score each domain; weight by consequence. Total = weighted average x 25 = 0-100 index.

| # | Domain (weight) | 0 | 2 | 4 |
|---|---|---|---|---|
| 1 | Accounting integrity & close (x3) | Books >60 days behind; unreconciled cash | Close by BD20; major accounts reconciled monthly | Close by BD7-10; all BS accounts reconciled and reviewed; <3 post-close adjustments |
| 2 | Cash & treasury (x3) | No forecast; owner learns of shortfalls from bank | Monthly cash forecast; min cash informal | Weekly 13-wk, variance tracked, min-cash policy, sweep/ladder in place |
| 3 | Reporting & KPIs (x2) | Statements only at tax time | Monthly P&L/BS, 10+ days after month end, no KPIs | Monthly package by BD10, KPI scorecard weekly, budget vs actual with owners |
| 4 | Planning (budget/forecast) (x2) | None | Annual budget, static | Driver-based rolling forecast, scenarios, 3-yr plan |
| 5 | Controls & fraud risk (x3) | Single person does everything, no approvals | Approval matrix exists, partially followed | SoD enforced, bank call-back, dual approval, reviewed access, annual control self-assessment (COSO-based) |
| 6 | Working capital: AR/AP/inventory (x2) | No aging review | Monthly aging review | Weekly collections cadence, DSO/DPO targets, credit policy, inventory counts reconciled |
| 7 | Payroll, HR & worker classification (x2) | Late deposits, misclassification risk | Deposits timely; contractor/1099 process informal | Payroll reconciled each cycle to GL and 941; I-9/classification reviewed annually |
| 8 | Tax & compliance (x3) | Missed filings, no calendar | Filed on extension, reactive | Calendar owned, quarterly tax planning, nexus reviewed, entity good standing verified |
| 9 | Systems & data (x1) | Spreadsheets only/shared logins | QBO + bank feeds + a few apps, manual transfers | Integrated stack, SSO/MFA, documented data flows, backups/exports |
| 10 | People & org (x1) | Key-person single point of failure | Bookkeeper + outside CPA, unclear roles | Role scorecards, backups, hiring plan tied to growth |
| 11 | Debt, capital & investor/lender relations (x2) | Covenants unknown, docs unfiled | Covenants known, tested at year-end | Quarterly compliance with headroom, lender calls scheduled, debt ladder |
| 12 | Governance & legal entity (x1) | Entity not in good standing; no minutes | Minutes sometimes; agreements dated | Calendar, minutes, intercompany agreements, cap table clean |

**Interpretation:** Index <40 = "Foundation" (fix domains 1, 2, 5, 8 first; no strategy work yet). 40-60 = "Compliance" (install reporting and planning). 60-80 = "Management" (decision support, capital allocation). >80 = "Strategic". Any single domain at 0 in domains 1, 2, 5, or 8 triggers an immediate 14-day remediation sprint regardless of index. [Rubric is my synthesis; thresholds are judgment, not a published standard.]

**Day-30 Diagnostic Memo format (4-6 pages):** (1) Executive finding (one paragraph: runway, quality of numbers, top 3 risks); (2) Scorecard table with evidence; (3) Normalized EBITDA bridge with each add-back; (4) Cash and covenant view; (5) "First 5 fixes" with owner/date/cost; (6) Decisions needed from owner; (7) 60/90-day plan.

**Red flags during diagnostic:** unfiled payroll tax returns; bank balance differs from GL by an unexplained amount; owner loans without notes; revenue recorded on invoice date while cash collected much later with rising AR >90 days; commingled personal/business accounts; sales tax collected but not remitted; multiple bank accounts nobody reconciles; round-dollar manual journal entries at period end; vendor bank-detail changes without verification; payroll >1 ghost employee tests. Mistakes: promising forecasts before books are reliable; changing systems before fixing process; scope creep into bookkeeping.

---

### 2.3 `fractional-engagement-scoping`

**Engagement tiers (typical market structure; pricing figures are [B] practitioner ranges, vary by region and seniority - verify against the user's own rate card):**

| Tier | Typical client | Scope | Hours/month | Typical monthly fee [B] |
|---|---|---|---|---|
| Advisory | $2-5M rev, owner-operated | Monthly review call, KPI pack review, annual budget, ad hoc advice | 6-12 | $2.5k-5k |
| Core fractional CFO | $5-20M | Tier 1 + weekly cash, monthly close review and management report, covenant/lender reporting, board prep, forecast | 20-40 | $6k-15k |
| Embedded CFO/COO | $20-100M | Core + team leadership, ERP/stack projects, M&A/financing support, board/investor relations, comp design | 60-100+ | $15k-35k+ |
| Project | any | Diligence, financing, systems migration, valuation, turnaround | fixed-fee or T&M | $10k-100k+ |

Rules of thumb [B]: effective hourly rate target $250-$450 (blended); hourly retainers beat T&M for predictability; project fees quoted as fixed fee = estimated hours x rate x 1.25 contingency. Avoid pure hourly "unlimited advice" - cap with included hours and an overage rate (usually 1.2-1.5x).

**Scoping procedure:**
1. Discovery (60-90 min) questions: revenue/margin; entity map; ERP/stack; current accountant/bookkeeper; lenders/investors/board; last audit/review; what keeps the owner up at night; planned events in next 24 months (raise, sale, acquisition, covenant test, audit).
2. Run a light version of the 12-domain rubric (2.2.A) from a 2-hour data review to size the first-90-day effort.
3. Choose tier by (a) transaction volume/entity count, (b) stakeholder count (board, lenders, investors = more hours), (c) distress level (add 25-50% for turnaround).
4. Write the SOW with these mandatory sections: scope (deliverables, cadence, due dates), explicit **exclusions** (bookkeeping, tax preparation, audit, legal, payroll processing unless added), client responsibilities (access within 5 BD, document turnaround 3 BD, one decision-maker), service levels (response within 1 BD; monthly package by BD12 if books closed by BD8), fees, expenses, term (6 months initial then month-to-month, 30-day notice), confidentiality, IP/work product, independence statement (not an auditor; no assurance), limitation of liability, signature authority limits (CFO does not sign checks or personally guarantee anything), data security.
5. Change control: any new deliverable >4 hours/month goes through a written change order; track hours in a time log by deliverable.
6. Success metrics at 90 days (e.g., close by BD10, 13-week cash live, first forecast delivered, covenant tracker live, rubric index +15).
7. Offboarding terms: handoff package (documented SOPs, calendars, login inventory, open items), 30-day transition support at standard rate.

**Conflicts/independence flags:** fractional CFO who also serves as board member or holds equity - disclose; if the same person owns the holdco (the user's case), intercompany services to portfolio companies require a written service agreement and arm's-length fees (see 2.13) - do not mix personal client retainers with holdco shared services without disclosure to lenders/investors.

**Red flags (clients to decline or reprice):** owner unwilling to share bank access; books >6 months behind with no budget for cleanup (insist on a cleanup SOW first); "need a CFO to get a loan next week"; expectation of signing authority; related-party revenue concentration.

**Deliverable:** SOW template + scoping worksheet + pricing calculator (hours by deliverable x rate, with overage rate).

---

### 2.4 `fractional-portfolio-calendar`

**Standard cadence per client (fractional CFO model):**

| Cadence | Activity | Time per client (Core tier) |
|---|---|---|
| Daily (async) | Cash/bank alert triage, approvals queue | 10-15 min |
| Weekly | Monday: refresh 13-week cash and flash; 30-min owner call (Tuesday); AR/collections review | 2-3 hours |
| Monthly | BD1-BD8 close support; BD8-10 review of close, flux, management package; BD10-12 deliver package; BD12-15 monthly performance meeting | 8-14 hours |
| Quarterly | Board/lender package, forecast reforecast, tax estimate planning, KPI/priority reset, portfolio/holdco review | 10-20 hours |
| Annual | Budget (Oct-Dec), audit/tax coordination, insurance/benefits review, comp review, 3-year plan, entity compliance | 40-80 hours |

**Master calendar rules:**
1. Stagger client close dates so no more than 2 clients' BD8-BD12 windows overlap (assign clients to "close lane A / lane B / lane C": BD7-10, BD9-12, BD11-14).
2. Block fixed weekly slots: Monday = cash/flash for all clients (90 min each max); Tuesday-Wednesday = client calls; Thursday = deep work/modeling; Friday = admin, invoicing, next week prep.
3. Quarter-end collisions: Mar/Jun/Sep/Dec - freeze new project intake 3 weeks before quarter end; board meetings staggered to 2nd-4th week after close.
4. Capacity ceiling: ~160 productive hours/month; plan at 75% utilization = 120 billable hours; Core clients at 30 hrs -> max 4 core clients (or 2 core + 2 advisory + holdco). Plan holdco/CEO time (the user's own portfolio) as a client with its own hours budget so it doesn't cannibalize paid work.
5. Annual heatmap: January (W-2/1099 filings, year-end close, audit PBC), Feb-Mar (tax return deadlines 1120-S/1065 March 15, Delaware franchise tax March 1), Apr (1120, Q1 estimates), Jun (Q2 estimates, Delaware LLC tax June 1), Sep-Oct (extension deadlines, budget kickoff), Nov-Dec (budget approval, tax planning, comp/equity grants before year-end, 409A refresh).
6. Maintain a single tracker table: client | tier | close lane | next board date | next lender test | next tax/filing date | deliverable status | hours used vs budget | risk flag (red/amber/green). Review every Friday.

**Deliverable:** one calendar (ICS/Sheet) plus a weekly "what's due" brief generated Monday. **Red flags:** any client >120% hours budget two months running (reprice/change order); two board meetings in the same week; client whose books slip past BD10 twice (escalate).

---

### 2.5 `finance-stack-selector`

**Stage-based reference architecture** (vendor facts are [B]/[V]; vendor pricing, acquisitions, and thresholds change - re-verify before recommending):

| Stage (annual revenue) | GL/accounting | Spend/cards/AP | Payroll/HR | FP&A | Equity | Other |
|---|---|---|---|---|---|---|
| Seed-$3M | QuickBooks Online (QBO) Plus | Corporate card with bill pay (Ramp/Brex/Mercury) | Gusto | Spreadsheet (templated) | Carta (if venture) or spreadsheet | Expensify/receipt capture, Stripe |
| $3-10M | QBO Advanced or Xero; consider Sage Intacct if multi-entity/inventory/project accounting | Ramp or Brex + Bill (bill.com) or Ramp Bill Pay | Gusto/Rippling/Paycom | Spreadsheet driver model, or Jirav/Fathom/Runway/Mosaic for light needs | Carta | Dext/Hubdoc for AP |
| $10-30M | Sage Intacct, NetSuite (entry), or Microsoft Dynamics BC | Ramp/Brex + AP automation (Bill, Tipalti, Coupa for larger) | Rippling/ADP/Paylocity | Mosaic, Cube, Planful, Pigment, Drivetrain, Abacum, Datarails | Carta | Revenue recognition module, expense tools |
| $30-100M+ | NetSuite, Sage Intacct, Dynamics 365 | Full P2P (Coupa/Ramp procurement) | ADP/Workday/Rippling | Anaplan/Pigment/Planful/Cube/Adaptive | Carta | BI (Power BI/Looker/Tableau), consolidation tools |

Notes: Causal was acquired by LucaNet (2024) [V]; Brex announced agreement to be acquired by Capital One in early 2026 [V - confirm closing status]; Mosaic, Runway, Cube, Pigment, Drivetrain, Abacum, Datarails are active FP&A vendors as of my knowledge [V]. AI-native GL/ERP entrants (Rillet, Campfire, Digits) emerged 2024-2025 and compete with Intacct/NetSuite for $5-50M companies [V - assess maturity before recommending for audited entities].

**"Outgrown QBO" switch triggers (move to Intacct/NetSuite when 2+ are true):**
- Multi-entity consolidation with intercompany eliminations needed monthly (QBO has no native consolidation/intercompany automation; workaround spreadsheets are the signal).
- >5-10 entities, multiple currencies, or intercompany loans needing automated elimination.
- Revenue >~$10-20M [B] plus audited financial statements or lender-required GAAP.
- ASC 606 complexity: multi-element contracts, usage-based, subscription deferrals, percentage-of-completion (project accounting).
- Inventory costing beyond simple FIFO (landed cost, lot/serial, multi-warehouse).
- Close takes >10 BD primarily because of spreadsheet work.
- Need for approval workflows/audit trail/role-based permissions to satisfy SOX-like controls or investors.
- Transaction volume >~5,000 JE lines/month or performance issues.

**Selection process (6 steps):**
1. Document current process and pain points; list 15-30 requirements ranked must/should/nice.
2. Shortlist 2-3 vendors by stage table; request partner (implementer) references - **implementer quality matters more than software** (budget 1-2x annual license for implementation: NetSuite typical implementation $25k-$150k+ for mid-market [B]).
3. Run a scripted demo using the client's own data scenarios: intercompany transaction, deferred revenue schedule, consolidated P&L with eliminations, approval workflow, month-end close checklist, audit trail extract.
4. Total cost of ownership over 3 years: license + implementation + integrations + admin headcount + training; compare to cost of workarounds (hours x rate).
5. Migration plan: parallel run of one closed month; migrate balances not full history (open items + 24 months history); freeze date at a month-end; reconciliation of opening trial balance signed off by controller/CFO.
6. Post-go-live 30/60/90 review: close days, error rate, adoption.

**Decision rules:** do not buy FP&A software before the GL closes by BD10 and chart of accounts is stable; do not buy an ERP to fix a process problem; always require SSO/MFA; prefer systems with open API; avoid stacking more than one tool per job.

**Card/spend:** compare Ramp vs Brex vs others on: credit limit methodology (cash-balance vs underwriting), integrations with GL, bill pay fees, rewards/fees, reimbursements, procurement features, international. **Payroll:** Gusto (small), Rippling (HRIS+IT+payroll), ADP/Paycor/Paylocity (multi-state complexity, benefits administration). **Equity:** Carta for cap table and 409A valuations - note Carta valuation product and its independence (409A safe harbor requires independent appraisal) [P for safe harbor rule; see 2.18].

**Deliverable:** 2-page recommendation memo with scoring matrix (weights x scores), TCO table, implementation timeline, risk list.

---

### 2.6 `board-deck-builder`

**Principles synthesized from Brad Feld/Mahendra Ramsinghani "Startup Boards" (Wiley, 2013), Brad Feld/Jason Mendelson "Venture Deals," Bessemer, Sequoia, and a16z board guidance** [P as sources; section order below is my synthesis - verify any attribution to a specific firm template before citing]:

1. **Pre-read discipline:** send the package 3-5 business days before the meeting (minimum 48 hours); the meeting is for discussion and decisions, not for reading slides; target 20 slides main + appendix; no surprises - bad news goes to the chair by phone before the package.
2. **Time allocation (typical 2-3 hour quarterly meeting):** ~15% CEO overview/state of the business, ~15% financial/KPI review, ~50% strategic discussion (1-3 topics), ~10% governance/votes, ~10% executive session (board only, then CEO-only with chair). Feld's guidance (paraphrased [B]): spend <25% on reporting, most time on discussion.
3. **Decisions list up front:** the first page lists "decisions requested" and "discussion topics" with time allocations.

**Recommended deck order:**
1. Agenda + decisions requested (resolutions needing vote)
2. CEO summary: 3 wins, 3 misses, top 3 priorities for next quarter, 1 "I need help with" ask
3. Scorecard: 8-15 KPIs, actual vs plan vs prior-year, RAG status, trend arrow (north star at top)
4. Financial summary: P&L (actual vs budget vs forecast), cash, burn/runway, balance sheet highlights, covenant compliance table; explain variances >10% and >$X (use variance skill)
5. Forecast update: full-year forecast vs budget, bridge of changes, scenario range (base/downside)
6. Go-to-market/Operations by function (1 slide each, KPI + 2 bullets + risk)
7. Customers: top accounts, churn/retention, concentration, pipeline coverage (pipeline/quota ≥3x [B])
8. People: headcount vs plan, key hires, attrition, comp/equity actions pending approval
9. Strategic topics (1-3 deep dives with options and recommendation)
10. Risks and mitigations (top 5 with owner and date)
11. Governance: approvals (budget, option grants/409A, audit firm, debt, related-party transactions), prior minutes, action item status from last meeting
12. Appendix: detailed financials, KPI definitions, cohort tables, org chart, cap table summary

**Process (calendar):**
- T-21 days: confirm date, agenda topics, which decisions (draft resolutions).
- T-14: outline and strategic topic memo drafts; request exec inputs.
- T-10: books closed (BD10 of prior month); financials locked.
- T-7: draft deck to CEO; run "board objections" pre-mortem (top 10 questions a director will ask).
- T-5: send to board.
- T-1: chair call.
- T+2: circulate draft minutes; T+5: action item tracker with owners/dates.

**Quality tests:** Every chart has a "so what" headline sentence; every variance >10% explained in one line with an action; every KPI has an owner; numbers tie to the financial statements and last package (tie-out table: revenue, EBITDA, cash on slide 3/4/5 identical); forecast changes bridged; no new metric definitions without a footnote.

**Deliverable:** deck (pptx/pdf), 2-page pre-read memo, resolutions draft, action tracker. **Red flags:** CEO presenting numbers finance has not reviewed; metrics that change definition quarter to quarter; no discussion topics; board package <48 hours before meeting; sandbagged bad news.

**Sources:** Feld & Ramsinghani, *Startup Boards* (2013); Feld & Mendelson, *Venture Deals*; Bessemer "Board Deck Template" (bvp.com/atlas) [V - exact page]; Sequoia "Board Deck/Update" templates [V]; a16z "Board Meetings" posts [V]; Fred Wilson avc.com (investor/board communication) [V].

---

### 2.7 `board-governance-cadence`

**Board calendar (private company with outside directors/investors):**
- Quarterly full board meeting (4/yr) + monthly written update; additional "special" meeting for M&A, financing, CEO transition.
- Annual: (Q4) approve next-year budget and option pool/409A; (Q1) approve audited financials, review auditor letter; (Q2) strategic plan offsite; (Q3) CEO performance review/comp.
- Committees: **Audit** (3 members, majority independent when feasible; chair not CEO), **Compensation** (approves exec comp and equity grants), optional **Nominating/Governance**. For companies <$50M with 3-5 directors, run audit and comp as agenda segments of the full board with documented executive sessions.

**Audit committee for a private company (practical charter):**
1. Responsibilities: appoint/oversee external auditor (or reviewer/compiler) and approve fees; review annual financial statements and auditor's communication (required communications under AU-C 260 [P]); review management letter on internal control deficiencies (AU-C 265 [P]); oversee whistleblower/complaint channel; review related-party transactions (ASC 850 disclosures [P]); review significant estimates/judgments (revenue recognition, reserves, impairment, inventory); review tax positions (ASC 740 uncertain tax positions [P]); review insurance and cybersecurity risk summary.
2. Cadence: 3-4 meetings/year: (a) pre-audit planning (Q3/Q4), (b) year-end results and findings (Feb-Apr), (c) mid-year controls/risk review, (d) executive session with auditor without management at least annually.
3. Financial statement assurance levels (AICPA) [P]: **Audit** (reasonable assurance; AU-C), **Review** (limited assurance; SSARS AR-C 90), **Compilation** (no assurance; AR-C 80). Decision rule: lenders >$5M facilities, investors (PE/VC), or acquisition readiness typically demand audit; otherwise a review at $5-25M revenue; compilation only for small, low-risk entities. Choose based on lender covenant language first.
4. Annual agenda checklist: auditor independence confirmation, engagement letter, planned scope/materiality, significant risks identified, audit adjustments, uncorrected misstatements, management representation letter, fraud inquiry, related-party schedule, tax provision review.

**Minutes (best practice):**
- Record: date/time/location/attendees, quorum, call to order, approval of prior minutes, each decision/resolution with vote count and abstentions/recusals, documents reviewed (by name/version), action items with owners and due dates, executive session held (not contents), adjournment.
- Do NOT record: verbatim discussion, speculation, legal advice details (privilege), or personal criticisms; record substance of deliberation on major decisions to support business judgment rule protection.
- Timing: draft within 5 business days; approve at next meeting; keep in minute book (physical or in a corporate records tool; Carta/Diligent/Notion OK if controlled).
- Written consents in lieu of meetings (unanimous written consent) are valid under most state laws (Delaware DGCL 141(f) for corporations; DLLCA 18-302(d) for LLCs [P]) - document for routine approvals (option grants, officer elections, bank resolutions, annual ratifications).
- Conflicts: interested director transactions require disclosure and approval by disinterested directors (DGCL 144 [P]); record recusal.

**Annual governance checklist:** director/officer slate reaffirmed; D&O insurance renewed; indemnification agreements current; stock ledger/cap table reconciled to Carta; related-party transactions schedule; bank authority resolutions updated; conflict-of-interest questionnaires; minutes for annual shareholder meeting (or written consent); registered agent confirmed (see 2.20).

The user also has `corporate-legal:board-minutes` and `corporate-legal:written-consent` skills in their environment; `board-governance-cadence` should orchestrate the calendar/agenda and defer to those for drafting.

**Deliverable:** board calendar, agenda template, audit committee charter + annual agenda, minutes template, resolution tracker.

---

### 2.8 `investor-update-writer`

**Monthly investor update template (email, ~400-600 words; synthesized from widely used templates: Visible.vc, Hunter Walk, Fred Wilson, YC, Mostly Metrics [P as sources; format is synthesis]):**

Subject: `[Company] - [Month Year] Investor Update: [one-line headline with the key number]`

1. **TL;DR (3 lines):** how we did vs plan, runway, one ask.
2. **Key metrics table (same 6-10 every month; actual, plan, prior month, change):** revenue/ARR, gross margin, EBITDA or burn, cash balance, runway months, headcount, plus 2-4 operating KPIs (pipeline, churn, NPS, backlog, utilization). Footnote definitions on first use and keep them fixed.
3. **Wins (3 bullets):** each with a number.
4. **Challenges/misses (2-3 bullets):** each with cause and the action underway - include bad news with the same prominence as good.
5. **Cash and financing:** cash, 13-week low point, debt covenant status, next financing event/timing.
6. **Hiring and org changes.**
7. **Asks (specific):** intros (name the target), advice, hires, customers. Rule: every ask names a person or company and a deliverable.
8. **Next 30-day priorities.**
9. Attach: one-page financial summary (P&L, cash, balance sheet).

**Rules:** send by BD10-15 of the following month, same date each month (consistency builds trust); never skip a bad month; forecast vs actual accuracy tracked; mark confidential; do not include material nonpublic info beyond the investor group; if you have 10+ investors use BCC or a platform; for LP/holdco-investor letters add portfolio-level NAV/valuation commentary and quarterly financials.

**Bad-news protocol:** call lead investor/chair before sending; state fact, cause, financial impact, response plan, what you need; avoid euphemisms; quantify (e.g., "runway shortened from 14 to 11 months").

**Red flags:** metric definitions changing; vanity metrics only; no cash number; updates stop when things go badly (the strongest negative signal investors report).

**Deliverable:** email draft + tie-out table linking each number to the close package.

---

### 2.9 `lender-reporting-covenants`

**Typical bank/lender reporting package [B - always defer to the credit agreement; extract actual terms]:**
- Annual: audited/reviewed financial statements within 90-120 days of year-end; budget within 30 days of fiscal-year start; tax returns within 30 days of filing; insurance certificate.
- Quarterly: unaudited financials with compliance certificate within 30-45 days of quarter end; officer certification of no default.
- Monthly: financial statements within 20-30 days (common for revolvers/ABL); AR/AP agings; borrowing base certificate (ABL: weekly or monthly); inventory report.
- Event-driven: notice of default, litigation >$X, material contracts, change in management, acquisitions, liens.

**Covenant types and calculation conventions:**
- **Fixed charge coverage ratio (FCCR)** = (EBITDA − unfinanced capex − cash taxes − distributions) / (scheduled principal + cash interest). Typical minimum 1.10x-1.25x [B].
- **Debt service coverage ratio (DSCR)** = (net operating income or EBITDA − taxes − distributions) / total debt service. Typical minimum 1.20x-1.25x (SBA/commercial real estate and term loans) [B].
- **Leverage** = Total funded debt / trailing-twelve-month (TTM) EBITDA; typical maximum 3.0x-4.0x for senior bank debt in LMM [B]; PE-style unitranche 4-6x.
- **Minimum liquidity** (cash + undrawn availability), **minimum tangible net worth**, **current ratio** (≥1.2-1.5x), **max capex**.
- **Definitions matter:** "EBITDA" in credit agreements is defined with specific add-backs and caps (e.g., non-recurring ≤10-15% of EBITDA [B]); compute exactly per the document, not per management's definition.

**Process:**
1. Build a **covenant map** from the credit agreement: covenant, definition (quoted), test date, test frequency, threshold (including step-downs), cure rights (equity cure: number allowed, max amount), reporting due date, consequence (event of default/ cross-default/ default interest +2%).
2. Each month-end: compute each covenant on TTM basis; show **headroom** = (actual − threshold)/threshold, and **EBITDA cushion** = how much EBITDA could fall before breach. Flag amber at <15% headroom, red at <5% [B rule].
3. Forecast covenant headroom for each of next 4 test dates using base and downside forecasts (2.15); if downside breaches, start the lender conversation **at least 60-90 days before the test date** with a proposed amendment (reset, holiday, definition change).
4. Prepare compliance certificate: calculations, supporting schedule (TTM P&L by quarter, debt schedule), officer signature (CEO/CFO) - the signer certifies; the fractional CFO prepares but the client officer signs.
5. Quarterly lender call: 30-45 min agenda - results vs forecast, covenant status, outlook, capital needs, asks.
6. Borrowing base: eligible AR = AR ≤90 days from invoice (or ≤60 from due date) less concentrations >20-25%, cross-aged (>50% of customer past due), affiliates, contra, foreign (unless insured); advance rate ~80-85%; eligible inventory advance ~50-65% of lower of cost/market [B]. Reconcile aging to GL before certifying.

**Red flags:** negative headroom trend three consecutive months; add-back accumulation; reliance on cure; late reporting (a missed reporting deadline can itself be a default); distributions to owners without checking the restricted payments covenant.

**Deliverable:** covenant map (Sheet), monthly covenant tracker, compliance certificate, lender package, forward headroom chart.

---

### 2.10 `kpi-architecture`

**Step sequence:**
1. **Start from the model, not the menu.** State the company's value equation: for services: revenue = billable capacity × utilization × rate; for product: units × price − variable cost; for SaaS: customers × ARPA × retention; for distribution: inventory turns × margin %. Metrics come from that equation.
2. **North star metric (one):** a single measure that captures customer value delivered and predicts revenue (e.g., weekly active accounts, billable hours delivered, on-time-in-full shipments, gross profit per labor hour). Test: moves before revenue; cannot be gamed without helping customers; team can influence it.
3. **Three-layer pyramid:** Layer 1 outcomes (lagging; revenue, gross profit, EBITDA, cash conversion, ROIC) → Layer 2 drivers (leading; pipeline coverage, conversion, utilization, backlog, on-time delivery, DSO) → Layer 3 inputs/activities (controllable weekly behaviors: calls, quotes, hires, tickets closed). Amazon's term: **controllable input metrics** versus output metrics (*Working Backwards*, Bryar & Carr, 2021 [P]).
4. **Leading vs lagging rule:** each lagging KPI needs ≥1 leading indicator with an identified lag (e.g., quote volume leads revenue by ~30-60 days). Validate lag by correlation on the last 12-24 months of data; drop leading metrics with no predictive power.
5. **Count limit:** executive scorecard 8-15 measures [EOS says 5-15 weekly measurables per leadership team]; board scorecard 8-15; department 3-7. One owner per KPI; one definition per KPI in the **KPI dictionary** (name, formula, numerator/denominator, source system/table, refresh cadence, owner, target, threshold for red/amber/green, known caveats, first date of this definition).
6. **Targets and thresholds:** target = budget/plan; green ≥100% of plan (or ≤ plan for cost metrics), amber 90-99%, red <90% [B convention]; for ratios use absolute bands. Include trailing 13-week/12-month trend and rolling average to avoid reacting to noise (react to ≥3 consecutive weeks off trend, or a point beyond ±2 standard deviations - Western Electric style SPC rule [P]).
7. **Driver trees:**
   - **DuPont (3-step):** ROE = Net margin × Asset turnover × Equity multiplier (= NI/Sales × Sales/Assets × Assets/Equity) [P].
   - **ROIC tree:** ROIC = NOPAT / Invested Capital; NOPAT = EBIT × (1 − tax rate); Invested capital = Net working capital + Net PP&E + Other operating assets (operating approach) = Debt + Equity − Excess cash (financing approach) [P, McKinsey *Valuation*]. Decompose: ROIC = NOPAT margin × Capital turnover; margin → gross margin, opex %, tax; turnover → NWC/sales (DSO, DIO, DPO), PP&E/sales. **Economic profit** = (ROIC − WACC) × Invested capital.
   - **Cash conversion cycle** = DSO + DIO − DPO.
   - **Services/labor tree:** Gross profit = Billable FTE × hours × utilization × (bill rate − cost rate).
8. **Select the "dashboard five":** one each for growth, margin/profitability, cash/liquidity, customer, people. Hand the finished list to the existing dashboard skill.
9. **Review annually:** retire metrics that nobody acted on in 2 quarters.

**Common mistakes:** vanity metrics (traffic, gross bookings); metrics with no owner; changing definitions mid-year without restating history; too many leading metrics; mixing GAAP and non-GAAP without labeling; lagging-only boards.

**Deliverable:** KPI dictionary (Sheet), driver tree diagram, scorecard template.

---

### 2.11 `operating-rhythm-setup`

Four proven systems; choose by company size and culture. The skill should produce the cadence calendar, templates, and meeting scripts.

**A. EOS (Gino Wickman, *Traction*, 2007) - best fit for $2-50M owner-led companies** [P]:
- **Scorecard:** weekly, 5-15 numbers, each with owner, goal, actual, on/off track (red = off track). Reviewed in L10.
- **Rocks:** 3-7 priorities per person per quarter, 90-day, binary done/not done; company rocks set in quarterly sessions.
- **Level 10 Meeting (90 min, weekly, same time):** Segue (5 min: personal/professional good news) → Scorecard (5) → Rock review (5; on/off track) → Customer/employee headlines (5) → To-do list (5; 7-day items; 90% completion target) → **IDS** (Identify, Discuss, Solve; 60 min; issues ranked top 3) → Conclude (5: recap to-dos, cascading messages, rate meeting 1-10; target avg ≥8).
- **V/TO (Vision/Traction Organizer):** core values, core focus, 10-year target, marketing strategy, 3-year picture, 1-year plan, rocks, issues list.
- **Annual and quarterly sessions:** quarterly 1 day; annual 2 days.
- **Accountability chart** instead of org chart; "GWC" (Get it, Want it, Capacity) test for seats.

**B. OKRs (Andy Grove, *High Output Management*, 1983; John Doerr, *Measure What Matters*, 2018)** [P]: 3-5 Objectives per level/quarter; 3-5 Key Results each; KRs are measurable outcomes; stretch KRs scored 0.0-1.0 with ~0.6-0.7 as healthy for stretch goals; separate committed vs aspirational; quarterly cycle with weekly check-ins (confidence score 1-10) and a grading/retro at quarter end; do not tie OKR score directly to compensation. Use OKRs when strategy is outcome-based, company >50 people, or multiple teams need alignment.

**C. 4DX - The 4 Disciplines of Execution (McChesney, Covey, Huling, 2012)** [P]: (1) Focus on the **Wildly Important Goal** (1-2 per team; "from X to Y by when"); (2) Act on **lead measures** (predictive and influenceable) rather than lag measures; (3) Keep a **compelling scoreboard** (players can see if they are winning in 5 seconds); (4) Create a **cadence of accountability** - weekly 20-30 min WIG session: report on last week's commitments, review scoreboard, make new commitments for next week (each person commits to 1-2 specific actions that move lead measures). Best for fixing one or two stuck priorities in operations.

**D. Amazon WBR (Weekly Business Review)** [P: Bryar & Carr, *Working Backwards*, 2021 ch. on metrics]:
- Weekly 60-90 min; one metrics deck (same format every week); starts with **a "ground truth" metrics pass**; owner of each metric explains anomalies - not the presenter reading numbers.
- Standard charts: trailing 6-week weekly values plus trailing 12-month monthly, with prior year overlay; show current vs plan; label out-of-bounds points; each metric has a named owner who annotates anomalies *before* the meeting ("The metric moved because...").
- Distinguish **input metrics (controllable)** and **output metrics (results)**; the review spends most time on inputs and anomalies.
- Rules: no new metrics added without removing a definition owner conflict; anything missed has an action item with owner and date tracked in a log; deep dives are scheduled separately, not in the WBR; attendees come prepared (pre-read the deck).
- Metric set count can reach hundreds in large Amazon orgs; for SMB use 20-40 across the company with a 1-page-per-function layout.

**E. Flash report (the finance deliverable that feeds all of the above)** - weekly one-page (Monday AM), fits in a text message:
- Cash: opening, receipts, disbursements, closing, 13-week low point date/amount; vs minimum cash.
- Sales: bookings/orders/billings WTD, MTD vs plan; pipeline coverage; new/lost customers.
- Production/delivery: backlog, on-time %, utilization.
- Collections: AR >60 days, DSO, top 5 past-due.
- Payables/Payroll: next payroll funded? (Y/N and date), critical vendor holds, upcoming large payments.
- People: headcount, open reqs.
- Exceptions: 3 items needing a decision this week.
- Source from bank balances, AR/AP subledger, CRM, payroll calendar; target preparation time ≤30 min once automated.

**Choosing:** <15 employees: EOS-lite (scorecard + weekly L10 + quarterly rocks) or flash + 4DX; 15-100: EOS; >100 or multi-function: OKRs + WBR; holdco: monthly portfolio WBR across opcos (see 2.14).

**Deliverable:** cadence calendar, scorecard template, meeting agendas, first 90-day rollout plan: Week 1-2 define scorecard; Week 3 first L10; Week 4 rocks; Week 8 review; Week 12 retire/add measures.

---

### 2.12 `capital-allocation-framework`

**Source canon:**
- William Thorndike, *The Outsiders* (2012) [P]: eight CEOs (Tom Murphy/Capital Cities, Henry Singleton/Teledyne, Bill Anders/General Dynamics, John Malone/TCI, Katharine Graham/Washington Post, Bill Stiritz/Ralston Purina, Dick Smith/General Cinema, Warren Buffett/Berkshire) who beat the S&P by large multiples. Common principles: (1) capital allocation is the CEO's most important job; (2) focus on **free cash flow per share**, not EPS or revenue growth; (3) decentralized operations with tight financial control and few corporate staff; (4) compare **all** uses of capital on a risk-adjusted return basis (internal projects, acquisitions, debt paydown, buybacks); (5) buy back stock aggressively when it trades below intrinsic value (Singleton bought back ~90% of Teledyne shares over ~12 years [B]); (6) use leverage opportunistically, not structurally; (7) tax efficiency; (8) independence - contrarian, patient, long horizon.
- **Constellation Software (Mark Leonard)** [P for method; V for current hurdle figures]: acquires small vertical-market software businesses and holds forever; publicly describes managing "ROIC" and organic growth; managers' bonuses tied to **ROIC and organic net revenue growth**, with a large required portion of bonus invested in company shares purchased on the open market; hurdle rate for acquisitions historically stated around 20-25% IRR (Leonard has noted lowering hurdles at times as competition rose) [V - confirm in latest letters]. Key lessons: decentralize to business-unit "portfolio" managers, standardize reporting (monthly KPIs), spend most effort on capital deployment, and cull/invest by unit using ROIC and growth. Note: Mark Leonard stepped back from CEO role in 2025 [V]. Sources: Constellation Software annual reports and Mark Leonard's shareholder letters (csisoftware.com; Mark Leonard "Chairman's letters").
- **Berkshire (Buffett)** [P]: "owner earnings" (net income + D&A − maintenance capex ± working capital changes), insurance float as low-cost capital, rule of retaining earnings only if each retained dollar creates ≥1 dollar of market value (the "one-dollar premise," 1984 letter), and allocation priority: reinvest in existing high-return businesses → acquire businesses at sensible prices → repurchase stock below intrinsic value → dividends.
- **Danaher Business System (DBS)** [P]: Lean/Kaizen-based operating system applied to acquired companies; core tools: Kaizen events, value-stream mapping, Voice of Customer, policy deployment (hoshin) to cascade goals; "PDCA"; emphasis: integrate acquisitions into DBS in 12-24 months to expand margins. Lesson: acquisitions + operating system = margin expansion thesis.
- **TransDigm** [P for public description]: three value drivers - proprietary content (sole-source aftermarket parts), value-based pricing, and a lean decentralized cost structure; sets acquisition targets requiring ~high-teens/20% IRR returns (public statements, 10-K) [V]; maintains high leverage (6-7x) and returns cash through special dividends. Lesson: price/value discipline and sole-source niche positions.
- **Teledyne (Henry Singleton)** [P]: extreme decentralization, tiny HQ, buybacks over dividends/acquisitions when stock cheap, and switching between stock-funded M&A and buybacks depending on relative valuation.

**Allocation waterfall for an LMM holdco/operating company (decision order):**
1. **Maintain**: required maintenance capex, working capital, covenant liquidity.
2. **De-risk**: repay high-cost debt (any debt with after-tax cost >hurdle, or covenant at risk), keep minimum cash (e.g., 2-3 months fixed costs or 8-13 weeks of disbursements [B]).
3. **Reinvest organically** where marginal ROIC > hurdle (price, capacity, sales hires, tooling) - require business case (2.17).
4. **Acquire** where IRR ≥ hurdle for risk class (see 2.17) and strategic fit; compare to internal reinvestment on the same basis (IRR/ROIC).
5. **Return capital**: owner distributions (tax distributions for pass-throughs first), special distributions, buybacks of minority interests at < intrinsic value.
6. **Opportunistic** reserve for downturn/distressed purchases (maintain dry powder 5-10% of enterprise value [B]).

**Formulas:**
- ROIC = NOPAT / average invested capital (see 2.10).
- Incremental ROIC = ΔNOPAT / Δinvested capital (use for evaluating growth; Mauboussin & Callahan, "Calculating Return on Invested Capital," Credit Suisse/Morgan Stanley CMC Research) [V].
- Reinvestment rate = (Net capex + ΔNWC) / NOPAT; growth ≈ reinvestment rate × ROIC [P: Damodaran/McKinsey].
- Value created = invested capital × (ROIC − WACC) per year; growth only creates value if ROIC > WACC.
- Buyback test: repurchase if price < intrinsic value × (1 − margin of safety 20-25%) [B] and it exceeds the best alternative IRR.
- Hurdle ladder: see 2.17.

**Governance for capital allocation:** written policy, annual capital budget by bucket, an investment committee (CEO + CFO + 1-2 others) approving anything >X% of free cash flow, "kill criteria" defined at approval, and a 12-month and 36-month post-audit comparing actual to approved case (publish lessons).

**Deliverable:** capital allocation policy (2-3 pages), annual capital plan, ranked project/acquisition table (IRR, ROIC, payback, risk class, hurdle gap), post-audit log. **Red flags:** acquisition justified by "strategic" with IRR below hurdle; reinvestment approved without owner; EPS-accretion-only logic; paying distributions while covenant headroom <10%; growth in invested capital with falling incremental ROIC.

---

### 2.13 `holdco-operating-model`

**Purpose:** design and run the parent-company layer for a portfolio of 2-15 operating companies (opcos).

**Structure decisions (document in a one-page "holdco charter"):**
1. **Legal structure:** holdco as LLC taxed as partnership (flow-through, step-up flexibility), S-corp (limits: one class of stock, ≤100 eligible shareholders, no entity owners), or C-corp (consolidated return under IRC 1501-1504 with 80% ownership [P]; QSBS potential on original-issue stock [see 2.18]). Choose on: owner tax profile, exit plan (asset vs stock sale; Section 338(h)(10)/336(e) availability for S-corps/consolidated subs [P]), lender requirements, state tax. Tax counsel signs off.
2. **Opco ownership:** 100% subs vs partial ownership; use separate legal entities per business for liability ring-fencing; avoid guaranteeing opco debt from holdco unless priced.
3. **Decision rights matrix (who decides what):** opco GM/CEO: operations, hiring below VP, pricing within bands, capex <$X; holdco CEO/CFO: budget approval, capex >$X, debt, M&A, exec comp, auditor, banking, legal entity actions, dividends. Written, reviewed annually.

**Shared services:** candidate functions and sizing rule - centralize when the same process occurs in ≥3 opcos and total opco cost > holdco cost: accounting/close & AP/AR, payroll, treasury, tax/compliance, insurance & benefits procurement, legal/contract templates, HR/recruiting, IT/security, FP&A/reporting, M&A/integration. Keep local: sales, operations, customer relationships. Maintain service catalog with SLA (e.g., close by BD8; AP payment runs weekly; response 1 BD). Benchmark cost-of-service against market (2.19).

**Management fee / cost allocation:**
- Methods: (a) **cost-plus** (allocated holdco costs + 5-10% markup [B]; IRS safe-harbor "services cost method" under Treas. Reg. 1.482-9(b) allows charging cost with no markup for qualifying low-margin back-office services among controlled parties [P]); (b) **% of revenue** (commonly 1-5% [B]) or % of EBITDA; (c) **fixed fee** by service catalog; (d) per-unit charges (per employee payroll, per transaction).
- Arm's-length principle: IRC 482 for related-party pricing [P]; for pass-through opcos owned by the same owners this matters less federally but matters for: state tax apportionment, noncontrolling interests, lenders (restricted payments/affiliate covenants), partial-ownership opcos (minority holders must be fairly charged), S-corp reasonable compensation, and sale diligence (buyers will "normalize" fees out of EBITDA - add back real management fees, deduct real replacement cost).
- Documentation: written **Management Services Agreement (MSA)** per opco - parties, service schedule, fee formula, payment terms (monthly, within 15 days), term and termination (30-90 days), standard of care, confidentiality, subordination to senior debt if lender requires, annual true-up, governing law.
- Accounting: opco expense / holdco revenue; eliminate on consolidation (ASC 810 [P]). Consider sales tax and state treatment of management fees (some states tax services); IRS Form 1099 not required for intercompany but track for state.
- Lender approval: many credit agreements limit management fees to a cap (e.g., 2-5% of revenue, or subordinated/blocked if default) [B] - check covenants before setting fees.

**Intercompany agreements checklist:** MSA; **intercompany loan notes** (interest at ≥ applicable federal rate (AFR) to avoid below-market-loan imputed interest under IRC 7872 [P]; AFR published monthly by IRS in Revenue Rulings); lease agreements for shared real estate (market rent); shared employee/PEO agreements; IP license (name/brand); cost-sharing agreements; tax-sharing agreement (consolidated groups: who pays/receives what; stand-alone method); guarantee agreements; distribution policy; indemnification.

**Cash pooling/treasury:**
- Structures: (1) **Zero-balance accounts (ZBA)** sweeping opco balances to a master holdco account daily, with intercompany receivable/payable recorded; (2) **notional pooling** (offsetting balances, available in some banks/jurisdictions; rarely US-domestic); (3) simple **target-balance sweeps** (e.g., opco keeps 5 days of disbursements, excess swept weekly); (4) holdco revolver funding opcos.
- Rules: each opco has a **minimum operating cash** (e.g., 1 payroll + 1 week of AP [B]) and **maximum**; sweeps booked as intercompany loans/distributions with documented classification (loan vs equity; Section 385 factors for corporate debt vs equity [P]); consider lender cash dominion/blocked-account requirements which can conflict with sweeps; ring-fence legally restricted cash (trust, customer deposits, tax); state corporate laws: distributions must satisfy solvency tests (DGCL 170/173; DLLCA 18-607 [P]); fraudulent transfer risk when an opco upstreams cash while insolvent.
- Controls: dual approval on sweep configuration; daily consolidated cash position report; intercompany balances reconciled monthly and eliminated; settle or capitalize intercompany balances at least annually (documented board consent).

**Upstreaming limits:** dividends/distributions subject to (a) opco lender restricted-payments covenants (often: no default, pro forma FCCR ≥ threshold, liquidity ≥ $X), (b) state law solvency, (c) minority holders, (d) tax distributions for pass-through owners (pay estimated taxes quarterly on allocated income: dates April 15, June 15, September 15, January 15 [P]).

**Reporting from opcos (the "standard monthly pack"):** 12-line P&L, balance sheet, cash and debt, KPI scorecard, backlog/pipeline, headcount, covenants, 1-paragraph GM commentary; due BD10; holdco consolidates by BD15. Standard chart of accounts mapping (opco COA → holdco reporting COA) maintained in a mapping table.

**Consolidation mechanics:** consolidated financials (ASC 810), eliminations (intercompany revenue/expense, receivables/payables, investment vs equity), noncontrolling interest, foreign currency if any (ASC 830), goodwill/purchase accounting on acquisitions (ASC 805), consolidated EBITDA bridging standalone sum minus holdco costs. Provide **both** "opco-sum" and "consolidated incl. holdco" EBITDA and show holdco cost drag as % of opco EBITDA (target ≤10-15% [B] for a small holdco; falling with scale).

**Holdco metrics:** portfolio EBITDA, holdco cost % of EBITDA, net debt/EBITDA (consolidated and at holdco), cash at holdco vs opcos, distributions yield on invested capital, portfolio-weighted ROIC, management-fee collection rate, number of opcos below hurdle.

**Deliverable:** holdco charter, decision rights matrix, MSA template, intercompany agreement set, cash-pool policy, monthly pack template, consolidation map. **Red flags:** fees set to extract cash during opco distress; undocumented intercompany balances; holdco guaranteeing debt without fee/priority; opco lender default triggered by sweeping; commingled bank accounts; comp paid at holdco for opco work without allocation.

---

### 2.14 `portfolio-review-keep-fix-sell`

**Cadence:** monthly opco scorecards (BD15); **quarterly portfolio review** (half-day, 2-3 weeks after quarter close); annual strategic review (Q4) feeding capital allocation and budget.

**Per-opco scorecard (12 inputs, scored 1-5; compute composite):**
1. Growth: TTM revenue growth, organic (weight 10%)
2. Profitability: EBITDA margin vs peers (10%)
3. Returns: ROIC vs hurdle and WACC (20%)
4. Cash conversion: (EBITDA − capex − ΔNWC)/EBITDA (10%)
5. Leverage/liquidity headroom and covenant status (10%)
6. Market position/moat: share, pricing power, switching costs, recurring revenue % (10%)
7. Customer concentration (top customer %, top 5 %) (5%)
8. Management quality and bench depth (10%)
9. Strategic fit/synergy (shared services, cross-sell) (5%)
10. Risk: regulatory, key-person, cyclicality (5%)
11. Capital needs (capex intensity, working capital) (3%)
12. Exit attractiveness (current multiple vs expected next-3-year multiple) (2%)

**Classification rules (decision tree):**
- **KEEP / INVEST**: ROIC ≥ hurdle AND growth ≥ GDP+ (or ≥ budget) AND composite ≥ 3.8. Action: allocate incremental capital, retain management with equity.
- **KEEP / HARVEST**: ROIC ≥ hurdle, growth <3%, good cash conversion (>80%). Action: maximize distributions, minimal reinvestment.
- **FIX**: ROIC below hurdle but fixable cause identified (pricing, cost, leadership) AND forward ROIC with plan ≥ hurdle within 12-18 months. Action: 90-day turnaround plan with milestones, KPI triggers, owner, funding cap; re-review at each quarter; if milestones missed twice → SELL.
- **SELL**: forward IRR of holding < hurdle (or < best alternative use of capital) AND no credible fix; or business is worth more to a buyer (strategic multiple arbitrage ≥ 1.5-2.0 turns above your internal value [B]); or concentration/risk exceeds tolerance; or holdco management time consumed. Action: engage banker/broker, prep sell-side QoE, clean financials, normalize EBITDA.

**Hold-versus-sell test (explicit math):**
1. Estimate **sale value today (net of taxes, fees, debt payoff)** = EV × (1 − fees 2-5%) − debt − tax on gain.
2. Project **hold case**: FCF to equity for 5 years + exit value in year 5 at a conservative multiple; discount at your hurdle (or compute IRR of: −sale value today, +yearly FCF, +year-5 net proceeds).
3. **Sell if hold IRR < hurdle rate** or < reinvestment IRR available elsewhere (e.g., 20% hurdle for acquisition of a comparable business at 4-5x EBITDA yields ≈ 20-25% unlevered pre-tax cash yield [B]).
4. Sensitivity: exit multiple ±1.0x; EBITDA ±15%; account for tax basis and deferral (installment sale, 1031 N/A for business; QSBS exclusion if qualified [2.18]).

**Portfolio dashboard (one page, hand to the dashboard skill):** table per opco with columns: revenue TTM, EBITDA TTM, EBITDA %, growth, ROIC, FCF conversion, net debt/EBITDA, covenant headroom, cash, key KPI, RAG vs plan, classification (keep/fix/sell), next milestone; portfolio totals with weighted averages; heat map; capital allocation chart (sources/uses YTD); top 5 risks; bridging of portfolio EBITDA vs prior year (by opco).

**Quarterly review agenda (3 hours):** (1) portfolio dashboard 20 min; (2) opco deep dives - rotate 2-3 per quarter with GM presenting 15 min; (3) fix-list status 30 min; (4) capital allocation decisions 30 min; (5) M&A pipeline 20 min; (6) shared services performance 15 min; (7) talent/succession 15 min; (8) decisions and owners 15 min.

**Deliverable:** scorecard model, classification memo per opco, hold-vs-sell workbook, dashboard spec, action tracker. **Red flags:** keeping a "fix" in fix status for >4 quarters; selling the best asset to fund weak ones; no one outside the opco challenges the opco forecast; management bonus tied only to revenue.

---

### 2.15 `scenario-stress-test`

**Scenario architecture (build on the driver-based forecast; do not rebuild it):**

| Scenario | Definition | Probability weighting [B] |
|---|---|---|
| Base | Board-approved plan/forecast | 50-60% |
| Upside | +10-20% volume/price with proportional cost variability | 10-15% |
| Downside | Plausible adverse: revenue −15 to −25% vs base, gross margin −200 to −400 bps, DSO +10 days | 20-30% |
| Severe/stress | Revenue −30 to −40%, loss of top customer (concentration), margin −500+ bps, credit tightening | 5-10% |
| Reverse stress | Solve for the breaking point: how far must revenue fall (or margin) for cash to hit zero or covenants to breach within 12 months | n/a |

**Steps:**
1. Identify the top 5-8 drivers (revenue volume, price, gross margin, DSO, DPO/inventory, headcount cost, interest rate, FX). Use KPI driver tree (2.10).
2. For each driver define the shock (absolute or %), timing (immediate vs ramp), and correlation (e.g., revenue down → DSO up).
3. Run each scenario monthly for 24 months (and weekly for first 13 weeks through the 13-week cash skill).
4. Output for every scenario: revenue, EBITDA, FCF, **minimum cash and the month it occurs**, **liquidity runway** = (cash + undrawn committed availability) / average monthly net cash burn (if burn > 0), covenant headroom at each test date, borrowing base availability.
5. **Reverse stress:** goal-seek the revenue decline (holding cost structure and lever plan constant) that breaches (a) the minimum cash policy, (b) the first covenant, (c) zero cash; report the "break-even revenue %" and months of lead time.
6. **Lever library (rank by speed, size, reversibility, execution risk):**
   - Immediate (0-2 weeks): freeze hiring/discretionary spend; pause capex; extend DPO on non-critical vendors (within terms/with vendor agreements); accelerate collections (early-pay discounts 1-2%/10 days, factoring); stop distributions; draw revolver (before a covenant/MAC event).
   - Near (2-8 weeks): headcount actions (furlough/hours cuts/layoffs - note WARN Act 60-day notice for ≥100 employees with plant closings/mass layoffs [P]); pricing actions; renegotiate rent/vendor contracts; sell excess inventory/assets.
   - Structural (2-6 months): footprint, product line exits, sale-leaseback, equity/subordinated financing, covenant amendment.
7. **Trigger-Action Plan (TAP):** for each scenario define observable triggers (e.g., 3 consecutive weeks of orders <85% of plan; DSO >55; cash <8 weeks of fixed costs) and the pre-approved actions with owner and lead time; require **action cost and run-rate savings** for each lever (e.g., "freeze hiring: $0 cost, $42k/month by month 3").
8. Present a **scenario summary page**: table of key outputs by scenario, minimum cash chart, covenant headroom, and "levers required to stay above minimum cash" quantified.
9. Refresh quarterly and on trigger events.

**Probability-weighted expected value** only for valuation/decision analyses; for liquidity decisions manage to the downside/severe case, not the expected case.

**Deliverable:** scenario workbook (assumption sheet with named scenario selector, outputs, lever table), 2-page memo. **Red flags:** downside that is only a revenue haircut with no cost stickiness or working-capital drag; no lender-covenant outputs; unrealistic lever assumptions (cuts with zero severance, immediate); presenting one scenario only.

---

### 2.16 `strategic-plan-3yr`

**Process (12-14 weeks, can be compressed to a 2-day offsite plus 4 weeks of modeling):**
1. **Diagnostic (weeks 1-3):** customer/segment profitability, market position, competitive moat, capability gaps, financial baseline (3-year history), health scores (2.2.A).
2. **Aspiration (week 4):** 3-year targets (revenue, EBITDA margin, cash flow, ROIC), expressed as ranges and tied to value (EBITDA × multiple); decide posture (grow, harvest, reposition, prepare for sale).
3. **Strategic choices (weeks 5-6):** "where to play / how to win" - 3-5 strategic pillars; kill list (what we will stop); use Playing-to-Win cascade (Lafley & Martin) or the EOS V/TO.
4. **Initiatives (weeks 6-8):** list 8-15 candidates; score on value (NPV/ROIC), feasibility, time-to-impact, strategic fit, risk; fund top ones; each initiative needs an owner, milestones, KPIs, cost (opex/capex/people), and risks.
5. **Financial plan (weeks 8-10):** 3-year driver-based P&L, balance sheet, cash flow integrated with the annual budget (year 1 = budget), capital plan (capex, M&A, debt capacity at target leverage), headcount plan, scenario range (2.15). Reconcile: sum of initiative impacts + base momentum = plan; show a **bridge from current EBITDA to year-3 EBITDA by initiative** with probability-adjusted values.
6. **Capital & funding (week 10):** sources and uses by year; leverage path; distribution policy; covenant headroom; need for equity.
7. **Governance (weeks 11-12):** quarterly strategy review, scorecard with initiative KPIs, rock/OKR cascade, annual refresh; board approval.
8. **Communication:** 1-page strategy summary; management cascade.

**Rules:** plan growth must reconcile to capacity (people, capital, systems); a 3-year plan with >30% CAGR needs explicit evidence for capacity and demand; hockey-stick check: year-3 growth rate should not exceed years 1-2 without a named driver; every initiative >$250k needs a business case (2.17).

**Deliverable:** strategy deck (≤25 slides), financial model, initiative portfolio tracker, one-page plan.

---

### 2.17 `business-case-evaluator`

**Inputs:** investment amount by period (capex, working capital, one-time costs), incremental revenue/cost savings by period, useful life/terminal value, tax rate, depreciation method (post-2025: 100% bonus depreciation permanently restored for property acquired after January 19, 2025 under OBBBA; Section 179 limit increased to $2.5M with phaseout beginning at $4.0M for 2025 [V - confirm indexation for 2026]), working capital change, financing (analyze unlevered first), discount rate, risk class, downside/upside cases.

**Method:**
1. Build incremental after-tax cash flow by year: ΔEBITDA − ΔCash taxes − Capex − ΔNWC (+ terminal value / salvage). Use cash taxes with actual depreciation (tax shield matters: with 100% bonus, the year-1 tax shield = capex × tax rate - verify state conformity; many states decouple from federal bonus).
2. Metrics:
   - **NPV** = Σ CFt/(1+r)^t − I (Excel: `=NPV(rate, CF1:CFn)+CF0`; use `XNPV` for irregular dates).
   - **IRR** (Excel `IRR`/`XIRR`); **MIRR** (Excel `MIRR(values, finance_rate, reinvest_rate)`) when cash flows change sign repeatedly.
   - **Payback** = years until cumulative CF ≥ 0; **discounted payback** same with discounted CFs.
   - **Profitability index** = PV of inflows / initial investment (capital-constrained ranking).
   - **ROIC on the project** = steady-state NOPAT / total capital invested.
   - **EVA/economic profit** = (ROIC − WACC) × capital.
3. **Hurdle by risk class** [B practitioner ladder; set the base WACC with Damodaran's industry data and company capital structure; small private companies often use a size/illiquidity premium]:

| Risk class | Examples | Hurdle (IRR, after-tax unless noted) |
|---|---|---|
| 1 Compliance/safety/mandatory | Regulatory | Cost-minimization (no hurdle) |
| 2 Cost reduction / maintenance replacement | Equipment replace, automation | WACC + 0-2 pts; payback ≤3 yrs |
| 3 Capacity expansion in existing products | New line, 2nd location | WACC + 3-5 pts; payback ≤4 yrs |
| 4 New product/service/market | Entry | WACC + 6-10 pts; payback ≤5 yrs |
| 5 Acquisition (platform/ bolt-on) | LMM buyout | 20-25%+ unlevered IRR for platform, 15-20% for bolt-on at integration multiples [B]; Constellation/TransDigm style 20% typical public statements [V] |
| 6 Venture/speculative | New tech | WACC + 12-20 pts; treat as options |

   WACC for LMM private companies commonly 12-18% [B]; a "single company-wide hurdle of 15%" is acceptable only if risk classes are within a narrow band.
4. **Sensitivity and breakeven:** tornado (±20% on price, volume, cost, delay 6 months, capex +15%); breakeven volume/price at NPV=0; scenario table (downside/base/upside) and probability-weighted NPV; **real options** note (value of waiting/staging) for phased projects.
5. **Strategic/non-financial gating:** capacity, management bandwidth, strategic fit, reversibility (cost to exit), financing availability.
6. **Decision memo (1 page):** recommendation (approve/reject/defer/stage), investment, base-case NPV/IRR/payback vs hurdle, downside NPV, key assumptions with owners, risks and mitigants, kill criteria and post-audit date (12 months), approval signatures per delegation of authority (e.g., <$25k GM; $25-100k CEO; >$100k board/investment committee).

**Hire ROI variant:** fully loaded cost (salary × 1.25-1.35 for taxes/benefits + equipment/software + recruiting 15-25% of salary [B]), ramp time (sales: 4-6 months to productivity), incremental gross profit; break-even gross profit/month; payback months.

**Lease vs buy / buy vs build variants:** compare PV of after-tax cash flows at after-tax cost of debt; include residual value, maintenance, ASC 842 balance sheet effects.

**Common mistakes:** sunk costs; ignoring working capital and ramp; IRR on non-conventional flows; double counting synergies; terminal value >60-70% of NPV without sensitivity; using accounting profit not cash; discount rate that doesn't match risk; no post-audit.

**Deliverable:** business case workbook (assumptions, CF, metrics, tornado, scenarios) + decision memo.

---

### 2.18 `exec-comp-equity-design` (private companies)

**Decision tree by entity type:**
- **C-corp:** ISOs (incentive stock options) and NSOs; restricted stock (83(b) election within 30 days of grant [P]); RSUs (rare in private cos because of double-trigger issues); phantom stock; SARs. 
- **S-corp:** cannot issue a second class of stock; options/phantom/SARs are possible but must avoid creating a second class (Treas. Reg. 1.1361-1(l) [P]); phantom equity and SARs commonly used; stock grants require care (one class; voting differences OK). 
- **LLC taxed as partnership:** **profits interests** (the standard), options on LLC units (taxable complexity), phantom units, SARs.

**Option pool sizing benchmarks** [B]: venture-backed startups: seed 10-15% reserved pool, Series A ~10-15% post-money unallocated pool, later rounds 5-10%; typical grants: CEO (post-seed) 4-10%, C-level 1-3%, VP 0.5-1.5%, director 0.25-0.5%, senior engineer 0.1-0.4% (Carta/Pave/Option Impact/Holloway data series) [V - cite the specific year/dataset when quoting]. For **LMM/PE-backed businesses**: management incentive pool typically 8-15% of fully diluted equity (profits interests or options with a threshold at deal value), allocated to 3-10 key managers; for **owner-operated** SMBs: 2-10% total, vesting over 4-5 years, to key employees, often tied to a sale event.

**Profits interests in LLCs** [P]:
- Revenue Procedures 93-27 and 2001-43 provide safe harbor: a profits interest received for services is not taxable at grant if it is not related to a substantially certain and predictable income stream, not disposed of within two years, and not a publicly-traded partnership interest; economically a "threshold/hurdle" equal to current liquidation value (participates only in future appreciation above the grant-date value). Protective 83(b) election recommended within 30 days under Rev. Proc. 2001-43 treatment (vesting-based).
- Mechanics: LLC agreement amendment creating "Class B/Profits Interest Units" with a **participation threshold** (distribution threshold) set at fair market value at grant (needs a valuation, a "liquidation value" analysis, commonly a 409A-type appraisal); vesting (time 4-5 years and/or performance/sale event), forfeiture, repurchase rights, drag-along, transfer restrictions; tax distributions; capital account book-ups (revaluations under Treas. Reg. 1.704-1(b)(2)(iv)(f) [P]).
- Holder is a **partner**: receives K-1 (not W-2), pays self-employment tax where applicable, makes estimated payments, cannot be an employee for payroll/benefit purposes in the same capacity (Rev. Rul. 69-184 [P]); consider "double-dip" issues and withholding for state taxes.
- Section 1061 (3-year holding for applicable partnership interests) mostly targets investment fund managers; operating-business profits interests generally outside "applicable trade or business" [P - confirm with tax counsel].
- Conversion to C-corp (blockers/IPO): requires a plan; profits interests convert into stock at value.

**Phantom equity / SARs** [P]:
- **Phantom equity**: contractual right to cash (or equity) equal to value of notional units/shares; no actual ownership; payable upon a liquidity event, vesting, or fixed date; taxable as ordinary W-2 income when paid; employer gets deduction at payment. Subject to **IRC 409A** unless exempt (short-term deferral); must specify permissible payment events (separation from service, death, disability, change in control event as defined, fixed date/schedule, unforeseeable emergency) - violating 409A triggers 20% additional tax plus interest on the employee [P]; six-month delay for specified employees of public companies only.
- **SARs**: right to appreciation over strike price (FMV on grant) - exempt from 409A if on "service recipient stock" (common stock), strike ≥ FMV at grant, no deferral feature beyond exercise [P: Treas. Reg. 1.409A-1(b)(5)(i)(B)]. Settle in cash or stock.
- Typical design: units = % of equity value above a base value; pool 5-10%; 4-year vest; accelerate on change in control (single or double trigger); forfeit on termination for cause; payout in a 3-year installment after a sale (aligned to buyer payment); cap/floor; "good leaver/bad leaver" repurchase rules.

**409A valuations:** options/SARs need strike ≥ FMV; **safe harbor**: independent appraisal presumed reasonable if performed within 12 months and no material events (financing, large contract, M&A offer) since [P: Treas. Reg. 1.409A-1(b)(5)(iv)(B)]; refresh annually and after material events. For profits interests, an equivalent valuation supports the threshold.

**ISO limits** [P]: $100,000 of ISOs first exercisable per employee per calendar year at grant-date FMV; 10-year term; 10%-holder 5-year term and 110% strike; AMT on exercise spread; disqualifying disposition rules. **83(b) rule:** election within 30 days of transfer for restricted stock (or early-exercised options) - missing it means ordinary income at each vest.

**QSBS (Section 1202) - post-OBBBA** [P: One Big Beautiful Bill Act (P.L. 119-21), signed July 4, 2025; IRC 1202 amended]: for stock issued **after July 4, 2025**: tiered exclusion of 50% (hold ≥3 years), 75% (≥4 years), 100% (≥5 years); per-issuer gain cap raised from $10M to **$15M** (indexed for inflation after 2026) or 10x basis; aggregate gross assets threshold increased from $50M to **$75M** (indexed). Stock issued before July 5, 2025 follows the old rules (100% after 5 years, $10M cap, $50M gross asset test). Applies to C-corporations in qualified trades; excludes services businesses (health, law, accounting, consulting, financial services, hospitality, etc.). [V - confirm the 2026 indexed figures on IRS/Joint Committee publications.] Implication: for C-corp holdco structures, issuing original-issue stock to managers and investors can qualify; LLC profits interests do not qualify unless the LLC converts to a C-corp (holding period starts at conversion).

**Section 199A** (20% QBI deduction) made permanent by OBBBA [P], with enhanced phase-in and minimum deduction changes [V - confirm specifics] - affects pass-through comp structure (guaranteed payments/W-2 wage limits).

**Process:** (1) goals and who/why (retain, attract, align to exit); (2) choose instrument by entity type; (3) valuation to set threshold/strike; (4) size pool (dilution table at exit values: 1x, 2x, 3x EV); (5) vest/forfeit/leaver terms; (6) legal docs (counsel); (7) approvals (board/members written consent); (8) tax filings (83(b), K-1 mechanics, 409A documentation); (9) communications package (value illustration at three exit prices); (10) annual review.

**Cash comp frameworks:** base at 50th-75th percentile for key roles; annual bonus 10-30% of base for managers, 30-60% executives [B]; plan metrics = same KPIs as the scorecard, with gates (EBITDA ≥ 90% of budget, covenant compliance) and cap/curve; sales commissions 8-12% of first-year revenue [B] with clawbacks; sale-event bonus pool (typically 3-10% of transaction proceeds [B]) for transaction incentive plans (TIPs). Benchmark with Salary.com/Pave/Radford/Culpepper/Mercer surveys [V].

**Deliverable:** instrument recommendation memo, dilution/payout waterfall at multiple exit values, term sheet for award agreements, approval resolutions, tax checklist. **Red flags:** granting options at stale 409A; S-corp second-class-of-stock risk; phantom plan payable on employee election (409A violation); promising "equity" without paper; no repurchase mechanics (cap-table mess at departure); pool created post-money vs pre-money confusion.

---

### 2.19 `finance-org-design`

**Role ladder and when to hire (practitioner consensus [B]; no published standard):**

| Revenue / complexity | Typical finance structure |
|---|---|
| <$2M, single entity | Outsourced bookkeeper + CPA (tax) |
| $2-5M | Outsourced accounting (monthly close) + fractional CFO advisory (4-10 hrs/mo) |
| $5-15M | Staff accountant/AP-AR clerk + controller (outsourced or part-time) + fractional CFO (20-40 hrs/mo) |
| $10-30M | Full-time controller (+ AP/AR/payroll staff 1-3) + fractional CFO or first FT CFO if raising capital/M&A |
| $30-100M | CFO (FT) + controller + FP&A analyst + AP/AR/payroll team (4-8 FTE) |
| >$100M multi-entity | CFO, VP Finance/controller, FP&A lead, tax lead, treasury, internal audit/controls, shared service center |

**Controller vs CFO decision rules:** hire/upgrade a **controller** when: books close >BD10 repeatedly; >2 entities or >1 currency; audit/reviewed statements required; revenue recognition judgments; headcount >50; the owner is still approving every transaction. Hire a **CFO** (FT) when: raising institutional capital or debt >$5M; ≥2 acquisitions per year planned; board with outside directors; strategic planning/capital allocation needs >20 hrs/week; covenant complexity; exit within 24 months. Keep **fractional** when needs <25 hrs/week and no direct reports beyond controller.

**Benchmarks - cost of finance (as % of revenue)** [B; sources: APQC Open Standards Benchmarking, Hackett Group Finance benchmark, Gartner finance staffing]: large-company median total cost of the finance function is roughly 1% of revenue, with top performers about 0.6-0.8% and bottom quartile >1.5% [V]; finance FTEs per $1B revenue ~ 40-65 median [V]. SMB reality: finance costs commonly 2-4% of revenue at $5-30M revenue, with outsourced + fractional models at 1.5-3% [B practitioner; no published source]. Use: compute actual cost of finance = (salaries+benefits+outsourced fees+software+audit/tax fees allocated) / revenue; compare to ranges; if >4% at >$10M revenue check duplication, manual processes, or outside spend.

**Process:** inventory finance work (activities × hours); map to roles; calculate cost of finance and per-transaction cost (AP invoice cost, close days); design target structure with spans (controller:staff 1:5-8); define role scorecards (3-5 outcome KPIs, e.g., controller: close by BD8, <2% post-close adjustments, audit PBC <5 BD); backup matrix; comp bands; sequence hires by risk (control, then capacity, then analytics); consider offshore/outsourced AP (cost 40-60% lower [B]) with controls.

**Hiring scorecard (controller):** technical (GAAP, multi-entity consolidation, revenue recognition), systems (ERP implementation), audit liaison, team leadership, communication; interview exercise: reconcile a messy trial balance and explain an unexplained variance in 60 minutes; references: CFO and auditor.

**Deliverable:** org design memo, cost-of-finance calculation, role scorecards, hiring plan with trigger metrics. **Red flags:** CFO hired before controller capability exists; all knowledge in one bookkeeper; owner is the only approver; finance cost cut by removing review/controls.

---

### 2.20 `compliance-calendar-entities`

**Principle:** one master calendar per legal entity listing authority, form, due date, owner, status, document link. Verify all dates annually; dates below are common federal/Delaware/major-state items [P/V]; treat as a template, not a substitute for state-specific verification.

**Federal (calendar-year entities):**
- Jan 15: Q4 estimated tax (individuals, C-corp use own schedule: April 15, June 15, Sept 15, Dec 15 for calendar-year C-corps) [P]
- Jan 31: W-2 and 1099-NEC to recipients/filing; Form 941 Q4; Form 940 [P]
- Feb 28 / Mar 31: 1099/1096 paper/e-file (1099-NEC due Jan 31) [P]
- **Mar 15:** Form 1120-S and 1065 (and K-1s); extension via Form 7004 → Sept 15 [P]
- **Apr 15:** Form 1120 (C-corp), individual returns, Q1 estimates; 1120 extension to Oct 15 [P]
- Apr 30, Jul 31, Oct 31, Jan 31: Form 941 quarterly payroll returns [P]
- Jul 31: Form 5500 (plan year = calendar) or extend with Form 5558 to Oct 15 [P]
- Sept 15: partnership/S-corp extended returns; Q3 estimate; Oct 15 extended individual/C-corp.
- Dec 31: year-end planning: 100% bonus depreciation purchases placed in service (OBBBA restored 100% bonus for property acquired after Jan 19, 2025 [V - confirm]); retirement plan contributions; owner comp reasonableness (S-corp); equity grants before year-end valuation.
- **Beneficial Ownership (CTA/BOI)**: As of March 2025, FinCEN interim final rule exempts U.S.-formed companies and U.S. persons from BOI reporting (only foreign-formed entities registered in the U.S. report) [V - verify latest status/ final rule].

**State/entity items (verify per state):**
- **Delaware:** corporation annual report and franchise tax due **March 1** (min tax and annual report fee [V]; Authorized Shares Method often overstates - use Assumed Par Value Capital Method; e.g., 5M authorized shares method tax ~$85k vs APVC min $400 [V]); LLC/LP/GP annual tax $300 due **June 1** [P].
- **California:** LLC/LLP minimum franchise tax $800 due by 15th day of 4th month; LLC fee based on gross receipts (≥$250k); corporations $800 minimum tax (S-corp 1.5% tax); Statement of Information filing every 2 years (LLC/corporation: biennially; some annually for corporations) [V].
- **Texas:** franchise (margin) tax report/payment due **May 15**; Public Information Report [P/V].
- **New York:** LLC publication requirement within 120 days of formation (costly in NYC) [V]; biennial statement.
- **Other items:** registered agent annual renewal (and address changes); foreign qualification in states where doing business; sales tax nexus (economic nexus thresholds: typically $100,000 or 200 transactions per *South Dakota v. Wayfair* (2018) standards [P]) review annually; business licenses; professional licenses; DOT/permits; insurance renewals (workers' comp audit, GL, D&O, cyber); trademark/Madrid renewals; domain/SSL; UCC-1 lapse (5 years; continuation within 6 months before lapse) for lender relationships.
- **Entity governance:** annual shareholder/member meeting or written consent; elect directors/managers/officers; ratify prior acts; minutes book; stock ledger and cap table reconciliation; operating agreement updates after ownership changes; bank signer resolutions; BOI N/A; S-corp election validity (Form 2553 filed timely; shareholder eligibility); intercompany agreements dated; related-party loan notes; fixed asset and debt schedules.

**Entity cleanup procedure (inherited messy structures):** inventory all entities (EIN, state of formation, status, owners, tax classification, bank accounts, registered agents); check good standing certificates (state SOS); identify dormant entities → dissolve (file final returns, tax clearance) or reinstate (back-fees); confirm each state registration; reconcile org chart to cap tables and tax returns.

**Deliverable:** master calendar (Sheet/ICS), entity register, good-standing tracker, quarterly "next 60 days" alert. **Red flags:** administratively dissolved entity still operating; missed Delaware franchise tax (void status); S-corp with ineligible shareholder (terminated election); unfiled state returns where payroll exists; registered agent lapses (service of process missed).

---

### 2.21 `turnaround-cfo-playbook`

(13-week cash is a separate skill; this covers everything around it.)

**Phase 0: Triage (days 0-3)**
1. Take control of cash: identify all bank accounts and signers; daily cash report; cash is the only metric that matters now; centralize disbursement approval (CFO/owner signs everything >$1k).
2. Build 13-week cash (existing skill) with weekly **variance reporting**; stress with downside. Quantify **runway in weeks** and the first date cash <0.
3. **Payment priorities (creditor hierarchy for survival; not legal advice):** (i) trust fund taxes (payroll withholding, sales tax collected) - responsible persons face personal liability under IRC 6672 (Trust Fund Recovery Penalty = 100% of unpaid trust fund taxes) [P]; (ii) payroll (wage claims; state wage laws can create personal liability for officers); (iii) critical vendors (those whose stoppage halts revenue); (iv) secured lender debt service as negotiated; (v) rent/leases; (vi) unsecured vendors; (vii) insiders last. Avoid insider preferences: transfers to insiders within 1 year and to others within 90 days before bankruptcy are avoidable (11 U.S.C. 547 [P]).
4. Stop-the-bleeding actions: hiring/spend freeze, halt discretionary capex, hold distributions and bonuses, cancel unneeded subscriptions, review commitments, collect AR aggressively, stop shipping to credit-risk customers on credit.
5. **Legal counsel and lender-lawyer:** engage restructuring counsel early (≥ 30 days before expected default if possible) - **privilege**; board/manager actions documented (business judgment). When near/in insolvency, directors/managers' duties are owed to the enterprise (Delaware: *Gheewalla* (2007) - creditors can bring derivative claims upon insolvency) [P]; avoid fraudulent transfers (distributions while insolvent).

**Phase 1: Stabilize (weeks 1-4)**
6. Diagnose root cause: revenue (volume/price/mix/customer loss), margin (cost inflation, discounting), working capital (AR/inventory), overhead, capital structure (too much debt/maturity), single-event (litigation). Use the driver tree (2.10) and a 12-month trailing contribution-margin waterfall by product/customer/location - find the 20% of activities causing >100% of losses.
7. Create the **turnaround plan** with quantified levers: revenue actions, gross margin actions, SG&A/headcount, working capital release, asset sales; each with owner/date/annualized and in-year savings and execution cost; track weekly on a "savings tracker" vs plan; target EBITDA run-rate bridge.
8. **Stakeholder communication map (cadence and owner):**

| Stakeholder | What they need | Cadence | Messenger |
|---|---|---|---|
| Lenders | Honest 13-week, plan, ask | Weekly call + written report | CEO + CFO |
| Employees | Job security facts, plan, behavior expectations | At least weekly short update; all-hands at major decisions | CEO |
| Key customers | Continuity assurance, service levels | Direct calls within 48 hrs of decision | Sales leader/CEO |
| Critical vendors | Payment plan, COD/cash-in-advance if needed | Direct calls; written terms | CFO/COO |
| Investors/board | Cash, plan, decisions needed | Weekly written; board call every 1-2 weeks | CEO |
| Landlords/lessors | Rent deferral/abatement | As needed | CFO |
| Tax authorities | Installment agreement, penalty abatement | As needed | CFO/tax counsel |

   Principles: be first with bad news; say what is known/unknown/next step/when you'll update; never promise what cannot be funded; one source of truth (CFO's weekly report).

**Phase 2: Negotiate (weeks 2-8)**
9. **Lender negotiation sequence:** (a) know the documents: covenants, defaults, cross-defaults, collateral/liens, guarantees, cash dominion/DACA, rights on default (acceleration, default interest typically +2%), cure periods, reservation-of-rights letters; (b) approach **before** breach if possible (60-90 days ahead); (c) deliver: 13-week cash, turnaround plan, covenant forecast, collateral coverage view (liquidation analysis: AR 70-85%, inventory 30-60%, equipment 20-50% of book [B]), management credibility plan (possibly hire a CRO); (d) request: waiver/amendment (covenant reset or holiday), PIK interest, term-out, payment deferral, additional collateral/guarantee from owner (be careful), overadvance; (e) lender's likely asks: fees (1-2%), higher rate, milestones (CRO, sale process, minimum liquidity, weekly variance ≤10-15% by disbursements), cash dominion, tighter reporting, equity infusion (equity cure), personal guarantees, board observer.
10. **Forbearance agreement key terms:** acknowledgment of debt and defaults (no defenses/counterclaims); lender agrees not to exercise remedies for a **forbearance period** (30-120 days) conditioned on performance; milestones (13-week variance ≤15%/cumulative; delivery of plan, sale process steps, minimum liquidity); fees; default interest; budget approval; borrowing availability; **general release of lender claims** (company releases lender; counsel review); termination events; reservation of rights; cross-default alignment with other creditors; no waiver unless in writing. Lender counsel will draft; your counsel negotiates; do not sign without restructuring counsel.
11. **Other creditors:** critical-vendor agreements (pay arrears over 8-26 weeks in exchange for terms), landlord concessions, IRS installment agreement (Form 433-F/433-A; payment plans up to 72 months for balances under certain thresholds [V]), sales-tax payment plan, settlements at discount (typically 40-70 cents on dollar for unsecured trade [B]).
12. **Capital options:** owner/insider subordinated loans (with intercreditor/subordination), new money from existing investors with seniority/premium, asset-based loans, sale-leaseback, factoring, equity at lower valuation (anti-dilution effects), government/state programs.

**Phase 3: Decide the path (weeks 4-12) - Options tree**
- **Operational turnaround** (cash-flow positive within 13 weeks plan) - continue with forbearance/amendment.
- **Sale of company** (out-of-court M&A, 3-6 months timeline; consider 363 sale if needed).
- **Out-of-court restructuring/exchange** (debt-for-equity; requires near-unanimous holders).
- **ABC (assignment for the benefit of creditors)** - state-law liquidation alternative, faster/cheaper than bankruptcy.
- **Chapter 11** - reorganization; **Subchapter V** for small business debtors (debt limit reverted to $3.0M in June 2024 then CPI-adjusted to about $3.4M in April 2025; Congress considered restoring $7.5M in 2025) [V - confirm current threshold]; Section 363 sale; DIP financing; plan confirmation timelines 3-9 months.
- **Chapter 7** liquidation.
 Decision rule: pursue the path with highest recovery net of time and cost; compare plan NPV vs liquidation value; engage investment banker early if sale is an option; **kill criteria**: if two consecutive weeks of >20% negative variance to 13-week or lender milestone missed → escalate to options decision within 7 days.

**Phase 4: Execute and rebuild**
- Weekly turnaround steering committee (CEO, CFO, COO, counsel as needed); KPI scorecard (cash, EBITDA run-rate, savings achieved, customer retention, headcount); governance of lenders (weekly reports).
- Exit criteria: 13-week cash positive 4+ consecutive weeks; covenants met 2 consecutive quarters; liquidity ≥ minimum cash policy; restructure plan done; rebuild: capex backlog, retention bonuses (key employee retention plans with cliff-vesting), customer repair, relationships.

**Roles:** CFO leads cash, lender, reporting; CEO leads strategy and people; consider **Chief Restructuring Officer (CRO)** if lender requires or leadership credibility is low (typical CRO fee $25k-$75k/month [B]); restructuring counsel; investment banker for sale; tax counsel.

**Deliverables:** triage checklist, creditor payment-priority ladder, 13-week cash (existing), lender package, forbearance term sheet checklist, stakeholder comms plan and scripts, savings tracker, options tree memo. **Red flags:** paying insiders first; moving cash to owner; late payroll taxes; hiding covenant breach; giving personal guarantees without counsel; missing the lender's reporting dates; relying on hope-based forecasts; forbearance without a release/milestone check.

---

## 3. Existing skills/repos found

Search results only (file content reads returned HTTP 403 - repo access not enabled in this session; none were read). All are third-party/community skills; quality unverified.

| Repo / path | Relevance | Notes |
|---|---|---|
| `LeoYeAI/agent-master-skills` skills/fractional-cfo-playbook/SKILL.md | Fractional CFO playbook | Closest topical match; review before borrowing structure; unverified depth |
| `borghei/Claude-Skills` c-level-advisor/cfo-advisor/SKILL.md | Generic CFO advisor | Likely persona-level; check if it has frameworks vs fluff |
| `hermes-hq/hodios-dist` skills/fractional-cfo/SKILL.md | Fractional CFO | Multi-agent (Codex/Gemini) distribution |
| `anthomakr/finance-team-template` | "Repo template for CFOs and fractional CFOs building with AI: skills, FINANCE.md conventions, tie-out checks, review loop, company data kept out by design" | Worth reading for tie-out check and review-loop conventions; 1 star |
| `shawnpang/startup-founder-skills` skills/board-update/SKILL.md; `GTMify/aigtm` skills/board-update; `majiayu000/claude-skill-registry-data` startup-board-update, board-deck-builder; `mohitagw15856/pm-claude-skills` board-deck-narrative; `komunite/kalfa` startup/board-deck; `rootcastleco/rei-skills` board-deck-builder | Board update/deck skills | Startup-focused; likely missing lender/covenant, pre-read discipline, audit committee |
| `lebobo88/ExecutiveSuite` scenario-planning; `ashutoshsrivastava17/skill-library` finance/skills/financial-scenario-planning; `ricneves-ai/flowgrammers-skills` c-level-advisor/scenario-war-room | Scenario planning | Check for reverse stress and trigger-action plans (likely missing) |
| `theneoai/awesome-skills` skills/persona/executive/cfo | CFO persona | Persona-style, likely low operational precision |

**Also available in the user's Claude environment (from the skill list):** `anthropic-skills:fpa-analyst`, `annual-budget`, `cash-flow-model-builder`, `cfo-cash-dashboard`, `cb5-client-report`, `advisory:*` (benchmark, cashflow, dashboard, flux, management-report), `close:*`, `private-equity:portfolio / value-creation-plan / returns`, `corporate-legal:board-minutes / written-consent / entity-compliance`, `human-resources:comp-analysis / org-planning`, `finance:*`. New skills should **call into these** rather than duplicate: `portfolio-review-keep-fix-sell` → `private-equity:portfolio`; `board-governance-cadence` → `corporate-legal:board-minutes`; `compliance-calendar-entities` → `corporate-legal:entity-compliance`; `exec-comp-equity-design` → `human-resources:comp-analysis`; `business-case-evaluator` → `private-equity:returns` for IRR sensitivity; `finance-org-design` → `human-resources:org-planning`.

**Gaps across all found repos (what the new stack must supply):** rubric-scored finance diagnostic, engagement scoping/change control, multi-client calendar and capacity plan, covenant map with headroom math, hold-vs-sell IRR test, holdco intercompany/management-fee documentation, 409A/profits-interest mechanics by entity type, reverse stress and trigger-action plans, forbearance term checklist.

---

## 4. Open questions / items not verified

1. **Live source verification not completed this session.** No primary-source fetches (IRS, Deloitte, McKinsey, Gartner, APQC, Hackett, Carta) succeeded; GitHub skill file reads were blocked (403). All [B]/[V] tags above need confirmation before external use. Recommended verification pass: IRS Pub 535/946, Rev. Proc. 93-27 & 2001-43, Treas. Reg. 1.409A-1(b)(5), 1.482-9(b), IRC 1202 as amended by P.L. 119-21, FinCEN CTA status page, Delaware Division of Corporations fee schedule, SBA/Bankruptcy Subchapter V threshold notice.
2. **OBBBA specifics to confirm:** 2026 indexed values for Section 179 ($2.5M/$4.0M for 2025), QSBS $15M cap and $75M asset test indexing, 199A modifications, treatment of bonus depreciation effective date (property acquired after Jan 19, 2025), domestic R&E (new IRC 174A) - relevant to business-case after-tax cash flow modeling.
3. **Gartner/McKinsey CFO survey figures:** I could not confirm 2025-2026 percentages; skills must not quote numbers from them.
4. **Constellation Software hurdle rate and leadership status:** current hurdle statements (20% vs lower) and Mark Leonard's 2025 transition should be confirmed from the latest annual report/letters.
5. **APQC/Hackett cost-of-finance and FTE-per-$1B figures:** my ranges are approximate; the actual benchmark tables are paywalled; also, SMB (<$100M) benchmarks are practitioner-derived and have no authoritative published source.
6. **Fractional CFO pricing and market rate ranges:** practitioner ranges only; recommend validating against the user's own historical rates and local market.
7. **Vendor facts:** Brex/Capital One transaction status, Causal/LucaNet, new AI-native ERPs, and NetSuite/Intacct pricing/implementation ranges must be rechecked at selection time.
8. **BOI/CTA reporting:** status of the March 2025 FinCEN interim final rule and any subsequent final rule or litigation outcome as of December 2026.
9. **Subchapter V debt limit** current figure (reverted June 2024; Congress considered restoration); confirm before advising a small-business debtor.
10. **Board deck template attributions:** the deck order is a synthesis; if the skill cites "Sequoia/a16z/Bessemer template," verify the exact current template pages before quoting.
11. **State-specific compliance dates and fees (CA, TX, NY, DE):** treat as templates; each client state needs a verified calendar.
12. **Legal/tax boundaries:** profits interests, 409A, intercompany pricing, forbearance/release terms, preference/fraudulent transfer analysis, and entity structuring require attorney/CPA sign-off; the skills should state this explicitly in outputs.

### Suggested sources (URLs to verify and cite in the final SKILL.md files)
- Deloitte, "The Four Faces of the CFO": https://www2.deloitte.com (search the title)
- Gartner CFO research: https://www.gartner.com/en/finance
- McKinsey Finance Practice/CFO insights: https://www.mckinsey.com/capabilities/strategy-and-corporate-finance
- AFP: https://www.afponline.org
- APQC Finance benchmarking: https://www.apqc.org/
- Hackett Group finance benchmarks: https://www.thehackettgroup.com
- IRS: Rev. Proc. 93-27 (irs.gov/pub/irs-drop/rp-93-27.pdf), Rev. Proc. 2001-43, Treas. Reg. 1.409A-1, IRC 1202, 482, 7872, 6672 (law.cornell.edu/uscode/text/26/XXXX)
- OBBBA (P.L. 119-21): https://www.congress.gov/bill/119th-congress/house-bill/1 ; IRS summary: irs.gov newsroom/OBBBA provisions
- FinCEN BOI: https://www.fincen.gov/boi
- Delaware franchise tax: https://corp.delaware.gov/paytaxes/
- COSO Internal Control Integrated Framework (2013): https://www.coso.org
- AICPA AU-C 260/265, AR-C 80/90: https://www.aicpa-cima.com
- Thorndike, *The Outsiders*; Feld & Ramsinghani, *Startup Boards*; Wickman, *Traction*; Doerr, *Measure What Matters*; McChesney/Covey/Huling, *The 4 Disciplines of Execution*; Bryar & Carr, *Working Backwards*; Koller et al., *Valuation* (McKinsey); Damodaran datasets: https://pages.stern.nyu.edu/~adamodar/
- Constellation Software shareholder letters: https://www.csisoftware.com/
