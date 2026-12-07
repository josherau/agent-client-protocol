# 02 - US Business Tax (Compliance + Strategy) - Research for CFO Skill Stack

As-of date: 2026-12-07. Audience: fractional CFO/COO serving C-corps, S-corps, partnerships/LLCs, multi-entity holdcos and their owners.

## Verification legend (read first)

- **[V]** = confirmed in this session by web search against 2025-2026 secondary sources (EY, KPMG, PwC, BDO, Grant Thornton, RSM, Thomson Reuters, Bloomberg Law, Tax Adviser, ABA, FinCEN-linked coverage). Primary IRS pages were not fetched directly (search tool returned summaries only), so every [V] still deserves a one-click check on irs.gov before it goes in a client deliverable.
- **[K]** = from the author's background knowledge of the statute/IRS guidance; NOT re-verified this session. Skills must treat these as "confirm before relying".
- **[?]** = uncertain/likely changed; must be checked.
- Inflation-adjusted 2026 numbers come from Rev. Proc. 2025-32 (issued Oct 2025 after OBBBA). Skills should load these from a single editable `tax-parameters-2026.md` table, never hard-code them in prose.

Key sources used:
- IRS OBBBA hub: https://www.irs.gov/newsroom/one-big-beautiful-bill-provisions [K - not fetched]
- Rev. Proc. 2025-32 (2026 inflation adjustments): https://www.irs.gov/pub/irs-drop/rp-25-32.pdf ; Bloomberg Law summary: https://news.bloomberglaw.com/daily-tax-report/irs-rev-proc-2026-inflation-adjusted-tax-items-following-obbba
- Rev. Proc. 2025-28 (174A elections/method changes): EY https://taxnews.ey.com/news/2025-1914-irs-issues-guidance-on-obbba-elections-and-method-changes-for-research-or-experimental-expenditures ; KPMG https://kpmg.com/us/en/taxnewsflash/news/2025/08/tnf-rev-proc-2025-28-research-and-experimental-expenditures-under-ob3.html ; PwC https://www.pwc.com/us/en/tax-services/publications/insights/assets/pwc-irs-provides-clear-path-on-options-for-domestic-re-expenditures.pdf
- QSBS: Thomson Reuters https://tax.thomsonreuters.com/news/obbb-enhancements-to-qualified-small-business-stock-rules/ ; EY https://taxnews.ey.com/news/2025-1407 ; Cooley https://www.cooley.com/news/insight/2025/2025-07-11-the-one-big-beautiful-bill-act-expands-qsbs-benefits
- SALT cap: Thomson Reuters https://tax.thomsonreuters.com/blog/how-the-one-big-beautiful-bill-reshapes-salt-planning/ ; Tax Adviser https://www.thetaxadviser.com/issues/2026/mar/cap-raised-strings-attached-the-2025-salt-shake-up.html
- 1099 thresholds: RSM https://www.rsmus.com/insights/tax-alerts/2025/tips-navigating-obbba-new-changes-us-tax-reporting-withholding-rules ; CPA Practice Advisor https://cpapracticeadvisor.com/2025/07/30/one-big-beautiful-bill-act-changes-1099-thresholds/165863/
- BOI/CTA: KPMG https://kpmg.com/us/en/articles/2026/cta-beneficial-ownership-info-boi-reporting-fincen-final-rule.html ; Harvard Corp Gov https://corpgov.law.harvard.edu/2026/08/27/fincen-permanently-eliminates-boi-reporting-requirements-for-us-companies-and-us-persons/ ; Mayer Brown https://www.mayerbrown.com/de/insights/publications/2026/08/the-final-chapter-fincen-permanently-eliminates-boi-reporting-requirements-for-us-companies-and-us-persons

---

## 0. OBBBA (P.L. 119-21, signed July 4, 2025) - master change table for the skills

| Provision | Rule as enacted | Effective date | Status |
|---|---|---|---|
| Bonus depreciation (§168(k)) | 100% permanent for qualified property **acquired after Jan 19, 2025** (binding written contract date controls "acquired"). Property acquired on/before Jan 19, 2025 stays on phase-down (40% for 2025 placed in service, 20% for 2026). Taxpayer may elect 40% (60% longer-production) for first tax year ending after Jan 19, 2025. | Acquired after 1/19/2025 | [V] via UWorld/EY summaries; election detail [K] |
| §179 | 2025: $2.5M limit / $4.0M phase-out threshold (OBBBA doubled from $1.25M/$3.13M). 2026 (Rev. Proc. 2025-32 §4.24): **$2,560,000 / $4,090,000**, fully phased out at $6,650,000; heavy-SUV (>6,000 lb GVWR) cap **$32,000** | Property placed in service after 12/31/2024 | [V] |
| §174A domestic R&E | Domestic research/experimental (incl. software development) costs **currently deductible**; foreign R&E still 15-yr amortization (§174). | Tax years beginning after 12/31/2024 | [V] |
| 174A transition | (a) Unamortized domestic 2022-2024 costs: deduct entirely in 2025 or ratably over 2025-2026 (taxpayer choice); (b) "small business" (§448(c) gross receipts test; $31M for 2025, avg of prior 3 yrs) may elect **retroactive** application to tax years beginning after 12/31/2021, via amended returns/AARs or (for 2024 return) method change; Rev. Proc. 2025-28 gives the mechanics (statement + §481(a) / automatic Form 3115 path). Statutory window for the retroactive amended-return route was **one year from enactment, i.e. closed ~July 4, 2026**. | Elections made on 2025 return (or 2024 superseding) | [V] mechanics; "$31M" and "July 2026 window closed" [K]/[?] |
| §163(j) | ATI computed **EBITDA-style** (add back depreciation, amortization, depletion) | Tax years beginning after 12/31/2024 | [K] widely reported |
| §199A QBI | **Permanent** 20% deduction; phase-in range widened ($75K single / $150K MFJ vs. $50K/$100K) for years after 12/31/2025; $400 minimum deduction for taxpayers with >= $1,000 of active QBI | Tax years beginning after 12/31/2025 | [K] |
| SALT cap (§164(b)(7)) | **$40,000** (2025), 1% annual growth through 2029 ($40,400 for 2026 [K]), phased down by 30% of MAGI over **$500,000** (threshold also +1%/yr; $505,000 for 2026 [K]), floor $10,000; **reverts to $10,000 in 2030**. $20K/$250K for MFS. PTET workaround for pass-throughs left intact (final law dropped Senate/House attempts to restrict it). | 2025-2029 | [V] cap/phase-down/2030 reversion; 2026 figures and PTET intact [K] |
| QSBS §1202 | Stock **issued after July 4, 2025**: 50% exclusion at 3 yrs, 75% at 4 yrs, 100% at 5 yrs; per-issuer cap **$15M** (or 10x basis, greater of; indexed from 2027); gross-asset test **$75M** (indexed from 2027). Non-excluded gain taxed at 28% max. Earlier stock keeps old rules (5-yr, $10M, $50M). | Stock issued after 7/4/2025 | [V] |
| 1099-NEC / 1099-MISC threshold | **$2,000** (from $600) for payments made after 12/31/2025; indexed for inflation from 2027. Backup-withholding threshold conformed. | Payments in 2026 → forms filed Jan/Feb 2027 | [V] |
| 1099-K | Reverted to **$20,000 AND 200 transactions** retroactive to 2022 (no $600 regime) | Retroactive | [V] |
| BOI / CTA | FinCEN interim final rule 3/26/2025 exempted all domestic companies and US persons; **made permanent by final rule issued Aug 2026** (91 Fed. Reg. 52508; sources differ on Aug 11 vs 14 issuance date). Only foreign reporting companies must file. FinCEN to delete domestic data. | 3/26/2025 (IFR); final rule Aug 2026 | [V] |
| §461(l) excess business loss | Made permanent (no 2028 sunset) | Post-2025 | [K] |
| Corporate charitable | C-corp deduction only for contributions exceeding **1% of taxable income** (10% ceiling stays); disallowed excess carries 5 yrs | Tax years beginning after 12/31/2025 | [K] |
| Qualified production property §168(n) | 100% expensing of nonresidential real property used in manufacturing; construction begins after 1/19/2025 and before 1/1/2029, placed in service before 1/1/2031 | | [K] |
| FDII/GILTI | Renamed FDDEI/NCTI; rates ~14%/12.6% effective post-2025 | Post-2025 | [K] - only relevant to clients with foreign ops |
| ERC | Claims for Q3/Q4 2021 filed after 1/31/2024 disallowed; IRS assessment SOL extended to 6 years for those quarters | Enactment | [K] |
| Opportunity Zones 2.0 | Permanent rolling 10-yr designations from 1/1/2027 | | [K] |
| WOTC | Expired for hires after 12/31/2025 (not extended in OBBBA) | | [?] verify any 2026 extension |
| Tips/overtime deductions | Individual deductions; employers report on W-2 (new Box 12 codes) and 1099s; transition relief for 2025 | 2025-2028 | [K] |

---

## 1. Proposed skills (exhaustive, non-overlapping)

| # | Skill name | One-line purpose | Trigger phrases |
|---|---|---|---|
| 1 | `tax-compliance-calendar` | Build/maintain the federal + state + payroll filing calendar per entity, with extension and estimate logic | "tax calendar", "what's due", "extension", "7004", "estimated tax due", "K-1 deadline" |
| 2 | `year-end-tax-close` | Year-end tax close checklist from final TB to CPA hand-off | "year-end tax close", "tax prep checklist", "get ready for the CPA" |
| 3 | `tax-workpaper-package` | Book-to-tax reconciliation (M-1/M-3), basis/AAA/E&P schedules and the CPA binder | "M-1", "M-3", "book tax difference", "workpapers for the CPA", "S-corp basis" |
| 4 | `fixed-assets-tax-depreciation` | Bonus/§179/MACRS/de minimis/cost segregation decisions and fixed-asset tax register | "bonus depreciation", "179", "cost segregation", "capitalize vs expense", "placed in service" |
| 5 | `rd-expensing-and-credit` | §174A expensing, 2022-2024 catch-up, §41 credit (4-part test, ASC), payroll offset, §280C | "R&D credit", "section 174", "software development costs", "R&E" |
| 6 | `interest-limitation-163j` | Compute/plan the business interest limitation (EBITDA basis, small-business exemption) | "163(j)", "interest deduction limit", "ATI" |
| 7 | `state-income-tax-nexus` | State income/franchise nexus, apportionment, PTE withholding, remote-employee exposure | "nexus", "apportionment", "P.L. 86-272", "which states do we file in" |
| 8 | `sales-use-tax` | Economic nexus tracking, taxability matrix (SaaS), marketplace, VDA | "sales tax", "Wayfair", "SaaS taxable", "VDA", "economic nexus" |
| 9 | `payroll-tax-compliance` | 941/940/W-2/1099 mechanics, deposits, worker classification, multi-state withholding | "941", "940", "W-2", "1099-NEC", "contractor vs employee", "remote employee withholding" |
| 10 | `entity-selection-conversion` | C vs S vs LLC/partnership modeling, conversions, 21% rate, built-in gains | "which entity", "convert to S corp", "C corp vs LLC", "reorganize" |
| 11 | `qsbs-1202-planning` | Qualify, document, and preserve §1202 exclusion | "QSBS", "1202", "small business stock" |
| 12 | `s-corp-owner-compensation` | Reasonable comp study, distributions, basis, health insurance, accountable plan | "reasonable compensation", "owner salary", "S corp payroll", "accountable plan" |
| 13 | `ptet-salt-planning` | PTET elections by state, SALT-cap math, payment timing | "PTET", "pass-through entity tax", "SALT cap", "elective tax" |
| 14 | `qbi-199a-planning` | §199A deduction calc, SSTB, W-2/UBIA limits, aggregation | "QBI", "199A", "20% deduction" |
| 15 | `deferral-1031-installment` | §1031, installment sales, OZ, deferral decision rules | "1031", "installment sale", "defer gain", "opportunity zone" |
| 16 | `ma-tax-structuring` | Asset vs stock, §338(h)(10)/336(e), F-reorg, rollover, earnouts, allocation | "sell the company", "338(h)(10)", "F reorg", "rollover equity", "earnout tax" |
| 17 | `retirement-plan-tax-design` | 401(k)/profit-sharing/cash balance design and funding deadlines | "cash balance plan", "solo 401k", "SEP", "owner retirement deduction" |
| 18 | `multi-entity-intercompany-tax` | Consolidated vs separate filing, transfer pricing basics, management fees, intercompany loans | "intercompany", "management fee", "holdco taxes", "consolidated return" |
| 19 | `accounting-method-changes` | Form 3115 identification, automatic vs non-automatic, §481(a) | "3115", "change accounting method", "cash vs accrual" |
| 20 | `tax-risk-avoid-list` | Screen proposed strategies against listed/reportable transactions and promoter red flags | "is this strategy legit", "micro-captive", "conservation easement", "ERC" |
| 21 | `audit-defense-penalty-abatement` | IRS/state notice triage, IDR response, FTA, reasonable cause | "IRS notice", "audit", "penalty abatement", "CP2000/CP", "Form 2848" |
| 22 | `tax-planning-meeting` | Q3/Q4 projection → strategy menu → quantified savings → implementation tracker | "tax planning", "projection", "year-end planning meeting" |

Skills 1-3, 22 are the "spine"; 4-9 are compliance modules; 10-21 are strategy modules. Skill 22 orchestrates the others.

---

## 2. Skill-by-skill playbooks

### 2.1 `tax-compliance-calendar`

**Inputs:** entity list (EIN, type, tax year-end, states of nexus, payroll states), prior-year returns, extension status, estimate history.

**Federal calendar for calendar-year entities, tax year 2026 (dates verified against the 2027 calendar: Jan 31 = Sun, Mar 15 = Mon, Apr 15 = Thu)** [K - IRC §6072, §6081, §6655; weekend roll per §7503]:

| Date | Item | Notes |
|---|---|---|
| Dec 15, 2026 (passed) / Dec 31, 2026 | Last C-corp estimate (4th installment due 15th day of 12th month); year-end planning deadline | Corp estimates: 4/15, 6/15, 9/15, 12/15 |
| Feb 1, 2027 (Jan 31 is Sunday) | W-2/W-3 to SSA and employees; 1099-NEC to recipients and IRS; Form 941 Q4; Form 940 (Feb 10 if all FUTA deposited on time); Form 945 | Penalties tiered by lateness (§6721/6722) |
| Feb 1, 2027 | 1099-MISC to recipients (to IRS Mar 31 e-file) | 1099-NEC/MISC threshold now **$2,000** for 2026 payments [V] |
| Mar 15, 2027 (Mon) | **Form 1120-S, Form 1065**, Schedules K-1; S-corp election due date for 2027 effective (Form 2553, 2 months 15 days after start of year) | Late 1065/1120-S penalty = $/owner/month up to 12 months ($245 for 2024 returns; 2025/2026 amounts ~$255 [?]) |
| Mar 15, 2027 | Automatic 6-month extension via **Form 7004** (S-corp/partnership) → Sept 15, 2027 | Extension to file, NOT to pay |
| Apr 15, 2027 (Thu) | **Form 1120** (C-corp, calendar year); Form 7004 → Oct 15, 2027; first 2027 estimate; payment of balance due | C-corp FY ending other than Dec: due 15th day of 4th month after YE (June 30 FYE special rule: Sept 15→ now Oct 15 under 2025+ rules) [K] |
| Apr 15, 2027 | Owner 1040 and 4868 (→ Oct 15) | S/partnership K-1s must be done before this or the owner extends |
| Jun 15, Sep 15, 2027 | Estimates | |
| Sep 15, 2027 | Extended 1065/1120-S | |
| Oct 15, 2027 | Extended 1120, 1040 | |
| Jan 15, 2027 | Individual Q4 2026 estimate (owners) | |
| Quarterly | 941 due last day of month after quarter (Apr 30, Jul 31, Oct 31, Jan 31) | |

**State overlay (examples to encode as lookups, not memorize):** state PTET election deadlines vary (many due with first estimate or by return due date; some require Dec 31 payment to deduct in the year; check each state) [K]; annual report/franchise tax (DE franchise tax Mar 1 for corps; Texas franchise tax May 15; CA LLC $800 minimum due 15th day of 4th month, plus LLC fee by gross receipts at $250K+ ) [K]; sales tax monthly/quarterly returns by 20th typical [K].

**Process:**
1. Build entity master (type, FYE, states, payroll states, elections: S, PTET by state, partnership representative).
2. Generate dated tasks per entity: filing, extension decision date (default: decide 30 days before due date), estimate dates, payroll quarterlies, state annuals.
3. Extension rule: file 7004 for **every** pass-through unless K-1 package is complete by Mar 1 and owners have confirmed they will not need extension; always extend C-corp if the tax provision is not final by Mar 15.
4. Estimate rule (C-corp, §6655): required annual payment = lesser of 100% of current-year tax or 100% of prior-year tax (prior-year safe harbor unavailable to "large corporations" with taxable income >= $1M in any of the 3 prior years; large corp can use prior-year only for the first installment). Annualized-income installment method (Form 2220 Sched A) for seasonal/lumpy income. Underpayment rate is set quarterly - verify the current rate before computing penalties [?].
5. Owners: 100% of prior-year tax (110% if AGI > $150K) or 90% of current-year; PTET payments count as entity-level deduction and are tracked separately.
6. Output: calendar (CSV/ICS), RACI (CFO preps, CPA files, CEO signs), "next 60 days" view, red/amber/green status.

**CTA/BOI:** No filings for US entities after the March 2025 IFR; permanent per Aug 2026 final rule. Only foreign reporting companies file. Remove BOI from the calendar; keep a "foreign-owned entity" exception check. Flag state-level beneficial ownership laws (e.g., New York LLC Transparency Act, effective 2026) as **[?] must verify current scope**. [V federal; ? state]

**Red flags:** Partnership/S-corp with no extension and no K-1s by Mar 15; entity with a state PTET election lapse; new state with payroll but no registration; 1099 vendor W-9s missing before year-end (new $2,000 threshold means fewer forms but still collect W-9 for all vendors > $600 as buffer for 2027 indexation and state rules, since some states keep $600 thresholds [?]).

### 2.2 `year-end-tax-close`

**Cadence:** Starts Oct 15 (pre-close), peaks Dec 31–Jan 31, hand-off to CPA by Feb 15 for pass-throughs, Mar 15 target for C-corp provision.

Steps:
1. **Oct-Nov: projection + decisions** (feeds skill 22). Freeze strategy list by Dec 1 - purchases must be **placed in service** by Dec 31 for bonus/§179, not merely ordered.
2. **Dec: execute** timing levers (Section 4 below).
3. **Jan 1-15: books closed for cash/AR/AP cutoff**; bank recs for all accounts through 12/31; payroll year-end reconciliation: 4 quarterly 941s = W-3 = GL wages + taxes (variance tolerance $0 for tax, <$50 for rounding); issue W-2s and 1099-NEC by Feb 1.
4. **Jan 15-31: tax adjusting entries**: depreciation true-up on tax register; accrued bonus/vacation (§404/§461(h) timing); inventory (§263A, LCM/NRV), bad debt (specific charge-off only), prepaid expenses (12-month rule), meals 50% split, entertainment 0%, penalties/fines nondeductible, §162(m) comp for public cos (n/a most), charitable contributions, life insurance, related party transactions.
5. **Owner items:** S-corp stock/debt basis (Form 7203), distributions vs basis, loans from shareholders, partner capital accounts on tax-basis method (required on 1065 K-1 since 2020), guaranteed payments, health insurance >2% shareholder (include in W-2 Box 1; deduct on 1040).
6. **Entity items:** intercompany eliminations tie out, due-to/due-from agree, state apportionment data (sales by state, payroll by state, property by state), nexus changes, fixed-asset adds/disposals with in-service dates, vehicle logs, cost-seg candidates.
7. **Compile** package per skill 3; QC checklist; Hand-off meeting with CPA (30 min); CPA issues open-items list; CFO clears within 3 business days.

**Decision rule for close vs. extend:** if book close is not final by Feb 10 for pass-throughs, file 7004 on Feb 25 rather than rush K-1s.

**Common mistakes:** booking owner personal expenses to COGS; capitalizing asset additions by invoice date rather than in-service date; missing Form 1099 for attorneys (gross proceeds, always reportable, even to corporations); sales of QSBS without basis docs; forgetting to remove PTET payments from state-tax-expense add-back for M-1; booking PTET as income-tax expense on book vs taxes (S-corp books: expense in operating, GAAP presentation varies).

### 2.3 `tax-workpaper-package` (book-to-tax, M-1/M-3)

**When M-1 vs M-3:** C-corp (1120) and S-corp/partnership with total assets **< $10M** use Schedule M-1; **>= $10M** must file Schedule M-3 (voluntary at lower sizes; M-3 Part I must indicate whether financial statements are audited/GAAP/non-GAAP) [K - Instructions for 1120 Sch M-3; 1120-S/1065 have the same $10M trigger; 1065 M-3 also triggers at $35M adjusted assets/ $50M receipts if reportable-entity partners [?]]. Small entities can skip Sch L/M-1/M-2 only if total receipts AND total assets < $250,000 [K].

**Standard M-1 reconciliation lines (C-corp):** net income per books (+) federal income tax expense, excess capital losses, taxable income not on books, expenses on books not on return (depreciation book vs tax, meals 50%, penalties, life insurance premiums, stock comp book vs tax, accrued bonus not paid within 2.5 months, §174 under old law), (-) income on books not on return (tax-exempt interest), deductions on return not on books (tax depreciation in excess of book, §179, 174A catch-up). Total = taxable income before NOL & special deductions.

**Workpaper package contents (what a top CPA firm wants - mirrors Big 4 "PBC lists"):**
1. Final adjusted trial balance (tab = GL accounts mapped to tax line items; use a tax-code mapping: each GL account → 1120 line #/Sch K item).
2. Book-tax difference schedule (permanent vs temporary; deferred tax balance roll if audited).
3. Fixed asset register with tax basis, method (MACRS/§168(k)/§179/ADS), convention, in-service dates, disposals, Form 4562 summary; cost-seg studies; vehicle logs.
4. Payroll reconciliation (941s, W-2s/W-3, FUTA/SUTA, owner comp, officer comp for 1125-E).
5. 1099 file (vendor TIN matching, W-9s).
6. Equity schedules: S-corp AAA, OAA, stock & debt basis (Form 7203), distributions, shareholder loans; partnership tax capital, §704(b) vs tax, §754/743(b), liabilities (recourse/nonrecourse), guaranteed payments, special allocations; C-corp E&P and retained earnings, dividends (Form 1099-DIV).
7. Interest: debt schedule, §163(j) calculation (skill 6).
8. R&D: project list, wages, contractor cost, supplies, time studies (skill 5).
9. State: apportionment factors by state, nexus memo, sales tax filings, PTET elections and payments, nonresident withholding.
10. Intercompany: eliminations, management fees, loan balances with interest at AFR.
11. Other: charitable contributions (C-corp 1% floor 2026), related party, foreign (5471/5472/8938 flags), 1099-K/ marketplace, Form 8300 (cash > $10K).
12. Open items log + prior year return diagnostics (carryovers: NOL, §163(j), charity, §179, credits).

**Deliverable format:** Excel workbook with tabbed index + PDF cover memo (what changed vs. prior year, positions taken, open questions). **Sign-off:** CFO prepares, controller reviews, owner/officer reps; CPA is preparer of record.

**Red flags:** net book income wildly different from taxable income with no M-1 explanation; negative AAA while distributions are positive; shareholder basis negative (distribution taxed as gain); partnership capital accounts not tied to balance sheet; 1099 vendor with no TIN.

### 2.4 `fixed-assets-tax-depreciation`

**Rules (2026):**
- **Bonus 100%** for property acquired after 1/19/2025, new or used (used if not previously used by taxpayer, not related-party), MACRS recovery period <= 20 years, computer software, QIP (15-yr). [V]  No dollar limit, no income limit; creates NOLs. Applies by class unless the taxpayer **elects out** per class for the year (Form 4562 election).
- **§179:** $2.56M limit, $4.09M phase-out (2026) [V]; limited to taxable income from active trade/business; can be partial; works for qualified real property improvements (roofs, HVAC, fire/alarm, security) and QIP; vehicles >6,000 lb GVWR limited to $32,000 (2026) [V]. S-corp/partnership limits apply at entity and owner level.
- **Section 280F** luxury-auto caps (passenger autos <= 6,000 lb): first-year cap with bonus ≈ $20,000 range for 2025-2026 [?] check Rev. Proc. 2025-32 table.
- **De minimis safe harbor** (Reg. 1.263(a)-1(f)): expense items <= $2,500 per invoice/item without an applicable financial statement (AFS) or <= $5,000 with AFS; requires annual election statement attached to timely filed return and consistent book policy [K].
- **Routine maintenance safe harbor** and **small taxpayer safe harbor for buildings** (avg gross receipts <= $10M, building unadjusted basis <= $1M, repairs <= lesser of $10,000 or 2% of UBIA) [K].
- **Qualified production property** §168(n) [K].
- **Mid-quarter convention test:** if > 40% of depreciable basis (excluding real property and amounts expensed under §179) placed in service in Q4, mid-quarter applies - bonus largely moots this but not for non-bonus classes; plan Q4 acquisitions accordingly [K].
- **Cost segregation:** engineering study reclassifies 39-/27.5-year building components into 5-, 7-, 15-year classes; with 100% bonus a study often yields year-1 deductions of 15%-40% of building basis (benchmark from practitioners; cost $5K-$20K+ for $1-5M buildings; **rule of thumb: study if building basis >= $750K-$1M and holding period >= 3 years or planning to hold**) [K - practitioner heuristic, not authoritative]. Recapture (§1245) on sale is ordinary income; model against sale horizon. Catch-up for prior-year acquisitions via Form 3115 (DCN 7, automatic) with §481(a) adjustment in current year, no amended return [K].
- **Placed in service ≠ purchased:** ready and available for its specific use by 12/31; delivery + installation + test run; invoice alone insufficient. Financing: leased equipment (true lease vs conditional sale) - lessee claims only if conditional sale/finance lease.

**Process:** (1) Pull FA additions listing and AP for capex-coded items and all invoices > $2,500 in expense accounts; (2) classify (property type, recovery period, new/used, acquisition date, in-service date); (3) run depreciation alternatives table: Option A 100% bonus; Option B §179 (taxable-income-limited); Option C MACRS only (preserve deduction for low-bracket year or for QBI/PTET/state conformity reasons); (4) state conformity check - many states **decouple** from bonus (e.g., CA, NY partly, IL addback, PA) so maintain a state depreciation register [K]; (5) record in tax FA register; (6) attach Form 4562.

**Decision rules:** Elect out of bonus when: expected NOL wasted (owner's marginal rate this year << future), §163(j)/§461(l)/QBI interplay reduces value (bonus lowers QBI! taxable income cap on the 20% deduction), state decoupling creates admin cost, or AMT/CAMT. Prefer §179 for vehicle-heavy SUVs within $32K cap; **combine** with bonus for remainder.

**Red flags:** 100% bonus claimed on property under binding contract before 1/20/2025; real property land mixed into basis; personal-use vehicles without mileage logs; related-party used equipment; QIP not interior/ not nonresidential.

### 2.5 `rd-expensing-and-credit`

**§174A (post-OBBBA)** [V]: Specified research or experimental expenditures (incl. software development) incurred in tax years beginning after 12/31/2024 are deductible when paid/incurred, or the taxpayer may elect to capitalize and amortize over >= 60 months from first benefit (§174A(c)) or §59(e) 10-year amortization election. Foreign research: 15-year amortization (§174). Research performed outside US is not eligible for §174A.

**Transition options (Rev. Proc. 2025-28)** [V]:
1. **Domestic unamortized balance (2022-2024):** deduct in full in 2025, or ratably over 2025 and 2026; method change via automatic Form 3115 (or statement), §481(a) adjustment, with a short window to file with the 2025 return.
2. **Small business retroactive election** (gross receipts <= §448(c) threshold; $31M for 2025 [K]): restate 2022, 2023, 2024 as if §174A applied: amended returns (or an AAR for partnerships), or for 2024 a superseding return/method change; requires §280C coordination and interplay with §41 credit; election is all-or-nothing on all open years. **The statutory window to file the amended returns closed on July 4, 2026 (one year after enactment) [K/?] - confirm; for current clients this option is likely unavailable and the playbook should say so unless the IRS extended.**
3. **Rev. Proc. 2025-28** also provides ordinary-course method changes for the first 174A year (2025 or later) to deduct post-2024 costs.

**§41 credit:** 
- **Four-part test** (§41(d)): (1) permitted purpose (new/improved function, performance, reliability, quality); (2) technological in nature (relies on physical/biological sciences, engineering, computer science); (3) elimination of uncertainty (capability, method, or design); (4) process of experimentation (evaluate alternatives, modeling, simulation, trial and error) - at least 80% of activities of the research must be experimentation for a permitted purpose. Exclusions: after commercial production, adaptation, duplication, surveys, research funded by another party, foreign research.
- **Qualified research expenses (QREs):** W-2 wages for qualified services (direct performing, supervising, supporting), supplies, 65% of contract research, computer rental. 
- **Credit methods:** Regular credit (20% of QREs above base amount; base = fixed-base % x avg gross receipts of prior 4 years, min 50% of current QREs) vs **ASC** (14% of QREs above 50% of avg QREs of prior 3 years; 6% if no prior QREs). ASC is the default for most small/mid companies. Form 6765. §280C(c) reduced credit election (reduce credit by 21%) avoids disallowing deduction - make on timely original return.
- **Startup payroll tax offset** (§41(h)): qualified small business = gross receipts < $5M and no gross receipts before 5 tax years ago; offset up to **$500,000** per year against employer **Social Security (OASDI, $250K) + Medicare ($250K from IRA 2022)** portions; elected on Form 6765 (attached to income tax return) then claimed on Form 8974 against Q2+ 941. Made on timely filed original return, cannot be amended; 5-year cap. [K]
- **Documentation (what wins audits):** project list with business-component (Form 6765 §G / business component reporting required for tax years beginning after 2025 [?]), contemporaneous time tracking or reasonable estimate from technical lead, wages by employee, contract with "substantial rights" and "economic risk" language for contractors, test plans/results, dev tickets (Jira/GitHub) as evidence of experimentation. IRS audit technique guide: IRS has required supporting statement with refund claims (claim for refund must list all business components, info on research, QRE total) for amended returns since Jan 10, 2022 [K].
- **Software specifics:** internal-use software has extra "high threshold of innovation" test; software developed for sale or hosting by third parties doesn't.

**Process:** (1) kickoff - identify projects and personnel; (2) allocate wages (survey/time-sheet %); (3) contractor and supply QRE; (4) compute regular vs ASC; (5) interplay with §280C, §174A and state R&D credits; (6) decide payroll offset; (7) workpaper: project memo (1 page per business component with the 4 tests) + QRE calc workbook; (8) CPA review, Form 6765, 8974.

**Benchmarks:** practitioner claim: credit ≈ 6-10% of total qualified wages for software firms with ASC [?]; verify per client. Credit study fees 10-30% of benefit (avoid contingency fee studies without documentation).

### 2.6 `interest-limitation-163j`

- Limit: business interest expense deduction <= business interest income + 30% of ATI + floor plan financing interest. **ATI for tax years beginning after 12/31/2024 is EBITDA-based** (add back depreciation, amortization, depletion) [K widely reported]; 2022-2024 used EBIT.
- **Small business exemption:** average annual gross receipts for prior 3 years <= **$31M (2025) / ~$32M (2026) [K/?]** (same as §448(c)); tax shelters excluded. Exempt taxpayers skip Form 8990.
- Real property trade or business and farming businesses can elect out (permanent ADS for real property/QIP; costs bonus eligibility).
- Partnerships: limit applied at partnership level; excess business interest expense allocated to partners (carries forward at partner level, released against excess taxable income/EBIE). S-corps: no carryforward to shareholders; corporate level.
- **Steps:** (1) test exemption; (2) compute taxable income without NOL, business items; (3) add back D&A (new EBITDA rule); (4) compute 30% cap; (5) carryforward schedule; (6) Plan: leveraged recap or PE-backed holdco: model EBITDA basis × 30% vs. interest burden; with higher-leverage deals, consider using partner-level debt-financing or move debt to profitable sub in consolidated group.
- **Red flags:** interest on debt to buy S-corp stock (interest tracing, Reg. 1.163-8T; investment interest vs trade/business); capitalized interest under §263A feeds ATI deductions and carryover interplay [K].

### 2.7 `state-income-tax-nexus`

**Concepts and rules** [K - verify each state's rule table before using]:
1. **Physical nexus** (employees, inventory, property, even one remote employee), **economic nexus for income/franchise tax** (many states: CA $735,019 for 2024, indexed [?]; others $500K or $100K sales; "factor presence" tests e.g., property $50K/ payroll $50K/ sales $500K at MTC model), **attributional nexus** (affiliates).
2. **P.L. 86-272 (15 U.S.C. §381):** protects out-of-state sellers of **tangible personal property** whose only in-state activity is **solicitation of orders** approved/shipped from out of state. Does NOT protect services, SaaS, leases, or states imposing gross receipts/franchise taxes not on net income; MTC 2021 revised Statement lists internet activities that exceed solicitation (e.g., post-sale support chat, installing apps, cookies). [K]
3. **Apportionment:** Most states use **single sales factor**; **market-based sourcing** for services/intangibles (customer location) vs costs-of-performance in a few (e.g., [K] some remain). **Throwback/throwout** rules in a few states.
4. **Entity-level exposures for pass-throughs:** composite returns, **nonresident withholding** on pass-through income (typical 5-10%; composite filing needed), **PTET** (skill 13), partner-level nexus.
5. **Remote employees:** create state income tax nexus + withholding + SUTA + sometimes sales tax nexus. "Convenience of the employer" states (NY, PA, DE, NE, CT-retaliatory, NJ - retaliatory) tax remote nonresident wages; reciprocity agreements exempt certain border-state pairs [K].
6. **Combined/unitary** reporting (CA, IL, TX, NY, etc.) for holdcos: a single combined return including all unitary affiliates regardless of nexus; water's-edge elections.

**Process:** (1) build **nexus questionnaire**: sales by state by year, employees/contractors by state, property/inventory (3PL/ FBA counts!), marketplace sales, remote employees, events/trade shows, affiliates; (2) check thresholds; (3) rank states by exposure = (apportioned income × rate) + penalties; (4) decide: register prospectively; VDA for look-back; or accept risk with documented position; (5) set up filings + calendar; (6) review apportionment methodology annually; (7) memo to file.
**Exposure formula:** annual exposure ≈ pre-tax income × state sales factor × state rate (+ interest + penalty 5-25%) × open years (no SOL if no return filed).
**Red flags:** FBA inventory in 20+ states (nexus), remote employees in states without payroll registration, SaaS revenue sourced by billing address not usage location, PTE nonresident withholding missed.

### 2.8 `sales-use-tax`

**Economic nexus** (post-*South Dakota v. Wayfair*, 2018; all states with a sales tax have adopted) [K]: typical **$100,000 in sales OR 200 transactions** into the state in current or prior calendar year; several states dropped the 200-transaction prong; **CA, TX: $500,000**; **NY: $500,000 AND 100 transactions** [K - confirm each, thresholds change yearly]. Measurement: gross sales (some count exempt/wholesale, some taxable only). Marketplace facilitator laws: marketplace collects and remits for third-party sellers in every sales-tax state; sellers still count marketplace sales toward nexus in some states (e.g., about half) [K/?].

**Taxability:** SaaS/digital goods vary: taxable in e.g., TX (80% data processing), NY, WA (digital automated services expanded Oct 2025 [?]), PA, DC, CT (reduced), UT, OH (business use), IL (Chicago lease tax); not taxable in e.g., CA, FL, CO, VA, GA, etc.; maintain a **state × product taxability matrix** with citations; exemption certificate (resale, manufacturing, nonprofit) collection and 4-year retention; use-tax accrual on untaxed purchases.

**Process (quarterly):** (1) pull ship-to/sold-to revenue by state × product; (2) compare to threshold with 80% early warning; (3) register on crossing (some states: collect from the first sale after crossing; some: first day of next month); (4) configure engine (Avalara, Vertex, TaxJar/Stripe Tax); (5) reconcile tax collected GL vs returns vs engine; (6) exposure: look-back for periods where threshold crossed, w/o collection.
**VDA:** apply anonymously through counsel/CPA **before** state contact; typical look-back 3-4 years; waives penalties; may waive interest; requires registering, remitting; **cannot** apply if previously collected tax and not remitted (trust fund) or if state has contacted. Multi-state: Multistate Tax Commission National Nexus Program (MTC NNP) can handle many states. [K]
**Red flags:** SaaS company selling in 15+ states with 0 registrations; exempt customers with no certificates; marketplace-facilitated sales included/excluded inconsistently; sales tax collected but not remitted (personal liability for responsible persons).

### 2.9 `payroll-tax-compliance`

**2026 parameters** [K - verify SSA/IRS]: Social Security wage base **$184,500** (2026); employee/employer FICA 7.65% each; Additional Medicare 0.9% on wages > $200,000 (employer withholds, no match); FUTA 6.0% less 5.4% credit = 0.6% on first $7,000 (credit reduction states e.g., CA, USVI applies) [?]; 401(k) deferral $24,500, catch-up $8,000 (age 50+), **super catch-up $11,250 (age 60-63)**; **mandatory Roth catch-up for prior-year FICA wages > $150,000** effective 2026 [K]; IRA $7,500; §415(c) $72,000; comp limit $360,000 [?]; standard mileage 72.5¢/mi for 2026 [?].
**Deposit rules:** monthly depositor if lookback-period tax <= $50,000; semiweekly otherwise; next-day if >= $100,000 accumulated; Form 941 quarterly, due last day of the following month (Feb 1 for Q4) [K].
**Information returns:** e-file mandatory if >= 10 returns aggregate (all types); W-2/1099-NEC Jan 31 (Feb 1, 2027). 1099-NEC/MISC threshold **$2,000** payments made 2026 onward; IRS TIN Matching; 1099-K $20K/200 [V].
**Worker classification:** IRS common-law test (behavioral, financial, relationship) and DOL economic-reality test; state ABC tests (CA, MA, NJ, IL, ...) are stricter. Relief: Section 530; **VCSP (Form 8952)**: pay ~10% of one year's employment tax liability (computed at reduced rates, ≈ 1% of wages) with no penalties/interest and no prior-year audit for those workers; must have filed 1099s for prior 3 years [K].
**Multi-state withholding:** withhold for the state where services performed (unless reciprocity), plus resident-state; register for SUI where the employee's work is **localized** (UI 4-part test); local taxes (PA EIT, OH municipal, NYC, etc.); new-hire reporting 20 days; paid family leave (CA SDI, NJ, NY PFL, WA PFML, MA, CO, etc.) [K].
**Owner issues:** S-corp >2% shareholder health insurance in W-2 Box 1 (not FICA); fringe benefits; owner comp (skill 12); partners cannot be W-2 employees (guaranteed payments).
**Payroll internal control:** quarterly reconciliation 941 ↔ GL ↔ payroll register; trust fund recovery penalty (§6672, 100%) exposure for responsible persons.
**OBBBA items:** "no tax on tips/overtime" - employer W-2 reporting of qualified tips/overtime premium, new Box 12 codes (2026 W-2 for 2026 wages; 2025 transition relief) [K]; Trump accounts; **expanded 45F childcare credit** (40% / 50% for small business, cap $500K/$600K) from 2026; **45S paid family leave credit permanent**; dependent care FSA limit $7,500 from 2026; student loan repayment §127 $5,250 permanent [K]. Verify before advising.

### 2.10 `entity-selection-conversion`

**Rates (2026):** C-corp 21% flat (permanent); dividend/capital gains 20% + 3.8% NIIT = 23.8% [K]. Pass-through owners: 37% top bracket; §199A up to 20% deduction → 29.6% effective on qualifying QBI; plus SE tax (15.3% to $184,500, 2.9% above, +0.9% > $200K single) for partnership/sole prop (active LLC members) vs S-corp payroll-only on W-2 wages.

**Decision matrix (use total-tax model, multi-year, including exit):**

| Factor | C-corp | S-corp | Partnership/LLC |
|---|---|---|---|
| Entity-level tax | 21% (+state) | None (except BIG §1374, some states) | None |
| Owner-level on distributions | 23.8% on dividends (qualified) | None (basis) | None |
| SE/payroll tax | W-2 only | W-2 only (distributions exempt) | SE on ordinary income (unless limited partner exception) |
| §199A | None | Yes | Yes |
| Exit: stock sale | QSBS potential up to $15M tax free (stock issued after 7/4/2025) | Basis step-up only through asset/338(h)(10) | Asset-like sale; step-up via 754 |
| Equity flexibility | Preferred, multiple classes, any holders | 1 class, ≤100 shareholders, US individuals/qualifying trusts/estates only (no corporations, partnerships, nonresident aliens) | Anything; special allocations |
| Losses | Trapped (NOL 80% limit) | Pass to owners (basis, at-risk, §469, §461(l)) | Pass through, includes debt basis |
| Fringe | Full deduction | >2% shareholders taxed on fringe | Guaranteed-payment treatment |

**Rules of thumb (practitioner, not law):** C-corp wins when profits are heavily reinvested (<~30% payout), VC-backed/QSBS eligible, or when there is a sale to a strategic with stock rollovers; S-corp wins for owner-operators distributing most earnings with profit > ~$80K-$100K above reasonable comp; LLC taxed as partnership for real estate, funds, multi-owner with special allocations. Run the model, don't use the thumb.

**Conversions:**
- **LLC/partnership → S-corp:** file Form 2553 within 2 months 15 days of effective date (or late election relief Rev. Proc. 2013-30); formation via §351 (check liabilities > basis §357(c)); partnership termination consequences; must satisfy one class of stock; if previously C, **built-in gains tax (§1374)** on recognition within **5 years** at 21%; LIFO recapture; passive-income tax §1375; accumulated E&P issues.
- **S → C:** revoke (Form 2553 revocation >50% shareholders), 5-year wait to re-elect; post-termination transition period distributions (AAA 1 year).
- **LLC → C-corp:** check-the-box Form 8832, or state-law conversion (taxed as §351 contribution; Rev. Rul. 2004-59). For **QSBS** start the holding period when the C-corp stock is issued: for converted LLCs, basis at FMV on date of conversion limits exclusion to FMV at conversion (the "pre-conversion appreciation" is not excluded) [K].
- **C → S:** typically unattractive unless low basis/low E&P; BIG tax.
- **Holdco structures:** parent LLC taxed as partnership holding S-corps is NOT permitted (S-corp shareholders can't be partnerships); S-corp parent can own QSubs (100% owned S-corp subs, Form 8869) = single entity for tax; C-corp parent consolidated group (80% vote and value, Form 1122/851).
- **State overlays:** CA 1.5% S-corp tax, NYC UBT, TX margin tax, etc. Check.

**Process:** (1) collect 3-yr financials, owner W-2 comp, distributions, state mix, exit horizon, equity needs; (2) model Year 1-5 + exit: tax under each; (3) include transaction costs (legal $5-25K, plus state fees), (4) recommendation memo with sensitivity (payout ratio, growth, rate scenario), (5) CPA/attorney sign-off, board/member consent; (6) filing timeline.

**Red flags:** S-election with disproportionate distributions (second class of stock); ineligible shareholder (LLC taxed as partnership, nonresident alien) - inadvertent termination fixed via Rev. Proc. 2022-19 / PLR; late-election relief availability.

### 2.11 `qsbs-1202-planning`

- **Eligibility checklist** [V for numbers; K for tests]: domestic C-corporation (not S, not LLC taxed as partnership during the holding period); **original issuance** for money, property, or services (not purchase from existing shareholders, except gift/inheritance/partnership distribution); aggregate gross assets <= **$75M** immediately before and after issuance (post 7/4/2025; **$50M** earlier); **active business** during substantially all of holding period: >= 80% of assets used in qualified active trade; excluded businesses: health, law, accounting, consulting, financial services, performing arts, athletics, farming, hotels, restaurants, mining, banking, insurance, any business where reputation/skill of employees is principal asset; redemption limits (significant redemptions 2 years before/after issuance - 5% of stock value; 1-year/2-year windows) [K].
- **Holding period/exclusion:** <3 yrs: 0%; 3 yrs: 50%; 4 yrs: 75%; 5+ yrs: 100% [V]. Cap per taxpayer per issuer: greater of **$15M** (indexed after 2026) or 10x aggregate adjusted basis [V]. Residual gain: taxed at up to 28% (collectibles-type) plus NIIT 3.8% on non-excluded gain [V/K].
- **§1045 rollover:** sell after >= 6 months (old law; for new OBBBA stock changed to 3 years?? [?]) and reinvest within 60 days into new QSBS; defers. **[?] verify post-OBBBA §1045 holding period** - not confirmed this session.
- **Multiplication strategies:** gift to non-grantor trusts/family members (stacking cap per taxpayer); each donee gets own $15M cap; avoid anti-abuse (substance); partner/members share (pass-through of QSBS from partnership/S needs holding at time of acquisition).
- **Documentation to maintain from day one:** issuance date, board resolution, stock purchase agreement, §1202(c)(1) representation: gross assets at issuance, **annual gross assets certificate**, 80% active business test log, redemption log, basis for stock (for property contributed - FMV).
- **Sale structure:** stock sale is required (asset sale at C-corp level triggers corporate tax + shareholder tax; no QSBS benefit unless liquidated? - complex); earnout: installment method allowed, exclusion applies as received but cap per issuer determined by year of sale. 
- **State conformity:** CA, NY? CA does not conform (taxes gain), PA, NJ, MS, AL, HI don't [K/?].
- **Red flag:** QSBS counts on S-corp converting to C or LLC converting - clock starts on conversion; **LLC conversion** value step-up at conversion (limit = FMV at conversion; consider *pre-conversion* gain taxed).

### 2.12 `s-corp-owner-compensation`

- **Rule:** S-corp officers who perform more than minor services must receive **reasonable compensation** as W-2 wages before taking distributions (Rev. Rul. 74-44; *Spicer Accounting v. US* (9th Cir. 1990), *JD & Associates v. US* (D.N.D. 2004), *Watson v. US* (8th Cir. 2012: $24K vs $91K), *Sean McAlary Ltd* (2013), *David E. Watson PC*). IRS recharacterizes distributions as wages: employment tax + penalties + interest [K].
- **No statutory bright line; "60/40" rule has no authority.** Courts weigh: training/experience, duties, time devoted, comparable pay (BLS OES, Robert Half, RCReports, industry), company profits, compensation history, multiple owner roles (CEO + sales), gross vs net.
- **Method (document it):** (1) job-role decomposition with % of time to CEO/CFO/sales/ops; (2) market data per role (BLS OEWS percentile, salary surveys, RCReports/ERI); (3) pick range (25th-75th); (4) tie to profitability (if profit < salary use lower end, though cannot be below the value of services); (5) memorialize in board minutes; (6) update annually; (7) run payroll through regular schedule.
- **Cost-benefit:** each $1,000 distributed instead of wages saves 15.3% FICA (up to $184,500; above that 2.9% (+0.9%)); but lower W-2 reduces §199A (W-2 wage limit) and retirement contributions (compensation based); net benefit diminishes at high QBI due to the 20% deduction interplay: **W-2 wages should be >= amounts needed to maximize 199A** (50% of W-2 wages limit above threshold) and to support retirement plan funding.
- **Distributions:** pro rata by shares; non-pro rata → second class of stock risk (Reg. 1.1361-1(l)). Basis ordering: stock basis, then debt basis; Form 7203.
- **Other owner benefits:** health insurance for >2% shareholders: include in Box 1 wages, deduct on 1040 above-the-line (§162(l)) (and qualifies for **QBI** reduction); HSAs: no pre-tax payroll; **accountable plan** (Reg. 1.62-2): reimbursed expenses must have business connection, substantiation within 60 days, return excess within 120 days; mileage at IRS rate 72.5¢ (2026) [?]; home office rent paid by corp to owner (taxable to owner). Set up written plan; **no accountable plan = reimbursements treated as wages** and, post-TCJA/OBBBA, employees can't deduct unreimbursed employee expenses (permanently eliminated by OBBBA) [K].
- **Red flags:** $0 W-2 with large distributions; W-2 at SS wage base only while profits $1M+; no minutes; officer on 1125-E at $0 comp; owner loans to corp unpapered.

### 2.13 `ptet-salt-planning`

- **Mechanism:** state elective PTET taxes pass-through income at entity level; Notice 2020-75 confirms deduction at entity level (not subject to SALT cap) and prop. regs/Notice 2020-75 preserve. About 36+ states plus NYC offer PTET [K]; **OBBBA preserved**; the House/Senate drafts to curb SSTB PTET deductions were dropped [K/?].
- **SALT cap 2025-2029:** $40,000 (+1%/yr, $40,400 in 2026 [K]), phased down at 30% of MAGI above $500,000 (+1%/yr; $505,000 for 2026 [K]), floor $10,000; $10,000 again from 2030 [V]. Example: MAGI $520K → cap $34,000 [V]. Effective marginal rate on income $500K-$600K+ includes the "SALT torpedo" 45.5%-ish marginal effects for high earners [V/NBC].
- **Decision rule:** PTET beneficial when owner's itemized SALT (property + income taxes + PTET-like) exceed the cap, and the owner's federal marginal rate × state tax paid > cost of timing/credit mismatch. Often **still beneficial** at MAGI > $600K (cap floors at $10K) and for owners in high-tax states (CA, NY, NJ, IL, ...). For MAGI < $500K and moderate state tax, PTET gain may be small/zero since owner's $40K cap fits; but PTET still reduces AGI (matters for phase-outs). Include QBI interplay: PTET reduces QBI (it is deductible against QBI) [K], and state credit mismatch (resident state credit for taxes paid to other states).
- **Process:** (1) per state list election deadline (annual election on timely filed return or by estimated payment), payment deadlines (some require **year-end payment** (e.g., NJ estimated by 4/15 of following year for 2025? ), others fall with Mar 15 return), (2) estimate taxable income allocable to each state; (3) compute payment; (4) allocate credit to owners; (5) collect owner consent where required; (6) deduct on entity return; (7) ensure books show it as tax distribution vs expense; (8) track mandatory estimated payments (e.g., CA 50% of the prior year first payment by 6/15?) [?]. 
- **Red flags:** PTET payments made in wrong year; owner has no state liability to absorb credit (credit carryforward); nonresident owner state credits; **S-corp with partnerships tiering** (some states restrict).

### 2.14 `qbi-199a-planning`

- **Deduction** = lesser of (a) 20% of QBI (+ 20% qualified REIT dividends/PTP income) or (b) 20% of taxable income less net capital gain. Permanent [V enough via OBBBA summaries]. Thresholds 2026 ~ $201,750 single / $403,500 MFJ [?] (2025: $197,300/$394,600); phase-in range widened to $75K/$150K starting 2026 [K]; $400 minimum for active QBI >= $1,000 [K].
- Above threshold: W-2 wage / UBIA limit (greater of 50% W-2 wages, or 25% W-2 wages + 2.5% UBIA); **SSTB** excluded fully (above range): health, law, accounting, actuarial, performing arts, consulting, athletics, financial services, brokerage, investing, trading, or reputation/skill. Aggregation rule (Reg. 1.199A-4): commonly controlled trades with ≥50% ownership each for majority of year may aggregate if they meet 2 of 3 factors (same products, shared facilities/centralized functions, operate in coordination).
- **Planning levers:** reasonable comp setting (skill 12); shift SSTB parts to separate entity (watch crack/pack rules 1.199A-5(c)(2): <= 5% outside gross receipts de minimis, >=10% related parties 'cracking'); real estate rental "safe harbor" (Rev. Proc. 2019-38: 250 hours); PTET effect; retirement contributions reduce QBI; self-employed health insurance reduce QBI; §179/bonus lowers QBI; owner's taxable income below threshold via retirement/cash-balance plan; "Qualified business income loss carryforward".
- **Red flags:** above-threshold client with SSTB + no W-2 wages; rental activity not meeting §162 trade or business; mis-aggregation.

### 2.15 `deferral-1031-installment`

**§1031:** real property only post-2017, held for investment/business (not dealer, not primary residence); like-kind: any real property for any real property (US to US). **45-day** identification (3 property rule, 200% rule, 95% rule), **180-day** closing (or tax return due date incl. extensions, if earlier); **qualified intermediary** mandatory, no constructive receipt; reverse exchanges Rev. Proc. 2000-37 (EAT; park 180 days); improvement exchange; boot taxed (cash boot, mortgage boot unless offset); depreciation recapture preserved (carryover basis). **Form 8824**; state clawback (CA, MA, MT, OR require filing for out-of-state property) [K]. Related-party swaps: 2-year hold. Partnership issues: "drop and swap"/"swap and drop"- risk (Magneson, Bolker); **decide at partnership level**; "§1031 for partner who wants out" via 'partnership-level exit'. OBBBA did not change 1031 [K].
**Installment sale (§453):** gain recognized as payments received (gross profit %); **not available for** inventory, publicly traded securities, depreciation recapture (§1245/1250 recapture recognized in year of sale **§453(i)**), dealer dispositions; **interest charge (§453A)** if > $5M of installment obligations outstanding at year end (interest on deferred tax); related-party resale rule (§453(e), 2-year cut-off); pledge rule (§453A(d)); promissory note must bear adequate interest (AFR; §§483/1274); in M&A, **earnout** reported under installment method with imputed interest, basis recovered pro rata; **election out** on return if prefer upfront capital gains (e.g., NOL usage, rate sunset, or QSBS cap).
**Opportunity zones:** (new permanent regime from 1/1/2027 [K]) 5-year deferral; 10-yr basis step-up on appreciation. For client sales in 2026: legacy QOF rules, deferred gain recognized 12/31/2026! **Reminder: all deferred OZ 1.0 gains are taxable on Dec 31, 2026 (tax due Apr 2027)** [K].
**Rule of thumb for decision:** model PV of deferral at 5-8% discount rate; if deferral > 10 years w/ appreciation in portfolio, 1031/DST better; selling at rate sunset: 2026 rates are permanent (no rate cliff) so deferral value is time value only.

### 2.16 `ma-tax-structuring`

1. **Asset sale vs stock sale:** Buyer wants step-up (amortize goodwill 15 yrs §197, depreciate assets with 100% bonus for used assets acquired after 1/19/2025 - makes asset deals more valuable) → price premium; seller prefers stock sale (single level, capital gains 20%+3.8%).
   - **C-corp target:** asset sale = double tax (21% + 23.8% on liquidation) unless NOLs; stock sale single; QSBS 1202 exclusion eliminates tax for qualifying holders.
   - **S-corp target:** asset sale mostly flow-through with ordinary recapture (§1245), inventory/AR ordinary; goodwill capital; §1374 BIG tax if converted from C in last 5 years.
   - **Partnership/LLC target:** purchase of interests = deemed asset purchase by buyer (Rev. Rul. 99-6/ 99-5); hot assets §751 ordinary.
2. **Elections yielding stock-sale form but asset treatment:** **§338(h)(10)** (S-corp target or consolidated sub; joint election Form 8023, all S-shareholders consent, due 15th day of 9th month after acquisition month; buyer must acquire ≥80% in 'qualified stock purchase' within 12 months); **§336(e)** (seller-initiated; sale/distribution of ≥80% of stock; Form 8883; no corporate purchaser required). **§338(g)** (buyer-only; double tax; rarely used except foreign/NOL). Gross-up payment to seller for incremental tax.
3. **F-reorganization pre-closing (Rev. Rul. 2008-18 structure; the PE standard):** Shareholders form NewCo S-corp ("Holdco"), contribute old S-corp stock, QSub election (Form 8869) for old target, convert old target to LLC under state law (disregarded), buyer buys LLC interests → asset purchase for tax; **rollover of equity** at seller side via §721 contribution to buyer's partnership (or §351 to corporate). Advantages: protects against invalid S-election risk (buyer's step-up preserved); contracts/permits stay; allows tax-deferred rollover, seller-friendly; costs: ~$25-75K legal/tax; must be done before signing; timing: ~2-4 weeks.
4. **Rollover equity:** §721 (partnership) or §351 (C-corp) or §368 reorg; typical 10-30% of seller proceeds in PE deals; basis carryover; taxable "boot" for cash; **profits interests** for management (Rev. Proc. 93-27/2001-43; 83(b) protective election within 30 days); QSBS interplay.
5. **Earnouts:** purchase price vs compensation (if contingent on employment, treated as comp (ordinary, deductible by buyer, payroll tax)); installment method §453 for contingent price; imputed interest §483/1274 (interest portion ordinary); maximum period & basis recovery (Reg. 15a.453-1(c)); **Form 8594** consistent; **escrow/holdback** taxed when released (installment) vs treated as current (if seller has no substantial restrictions). Plan for **non-compete allocation** (ordinary income seller; 15-yr amortization buyer).
6. **Purchase price allocation:** §1060 / Form 8594 with residual method Classes I-VII; seller wants goodwill (capital), buyer wants short-lived assets (bonus). Negotiate before signing; schedule attached to APA.
7. **Transaction costs:** capitalized (§263(a)) except success-based fee **70% safe harbor** election (Rev. Proc. 2011-29) with statement on timely return; employee bonuses/transaction bonuses: deduct (subject to 280G); **§280G** golden parachute: for private companies a >75% shareholder vote exempts [K]; **§409A** for earnout payments to employees; debt payoff; accrued liabilities/ tax indemnity; **tax-sharing and straddle-period** allocation; **R&D credit and 174A** attributes; NOL limits §382 for buyer on C-corp target; state sales tax on asset sale (bulk sale clearance certificates).
8. **Diligence (sell-side tax readiness list):** 3 yrs returns, S-election validity (Form 2553 acceptance letter CP261), shareholder eligibility, sales tax nexus (VDA before sale!), payroll classification, §174 treatment, unclaimed property, 409A valuations, ERC claims (OBBBA/ERC risk), PTET elections, transfer pricing/intercompany, foreign filings. Fix before the QoE: tax issues typically cost price chip 1-3x exposure or escrows.
9. **Deliverable:** tax structure memo with matrix: seller net after-tax proceeds under each structure (asset/stock/F-reorg/338(h)(10)), buyer NPV of step-up (use discount rate 8-10%, 15-yr amortization, 21% federal + state), gross-up price needed.
**Buyer step-up value ≈ basis step-up × 21-27% × PV factor** (e.g., $10M goodwill × 25% ≈ $2.5M nominal; PV ≈ $1.6M at 8%).

### 2.17 `retirement-plan-tax-design`

- **Limits 2026 [K - verify Notice 2025-67 / Rev. Proc. 2025-32]:** 401(k) deferral $24,500; catch-up $8,000; ages 60-63 $11,250; total §415(c) $72,000 (+ catch-up); compensation limit $360,000; DB §415(b) $290,000 [?]; SIMPLE $17,000; SEP 25% up to $72,000.
- **Plan menu by situation:** solo 401(k) (owner-only; Roth option; SECURE 2.0 §317 allows retroactive adoption of new plan for sole owner up to filing due date for **employee deferrals** for first year); safe-harbor 401(k) + profit-sharing (age-weighted/new comparability allocation to maximize owner share; passes §401(a)(4) with gateway); **cash balance (CB) plan**: defined benefit hybrid; owner (age 50+, high income, stable cash flow, ≥ 3-5 year horizon) can add $100K-$300K+ deduction on top of 401(k) [K practitioner range]; requires actuary (cost $3-10K/yr), mandatory annual funding, PBGC premiums; **must be adopted by 12/31 of the plan year (adopted by the employer's tax-filing deadline for new plans under SECURE?? Actually, SECURE 2.0 doesn't change DB: adopt by year-end; contributions by 8.5 months after year-end/ return due date)** [K - confirm: DB plan can be adopted by the tax return due date (with extensions) for a new plan? Rev. SECURE Act 2019 §201 allows adoption up to filing deadline for **DC/401(k) profit-sharing** plans; DB: SECURE 2.0 §317 limited to solo 401(k) deferrals]. [?]
- **Employer credits:** SECURE 2.0 startup credit: 100% of admin cost up to $5,000/yr for 3 yrs (employers <= 50 employees); +$1,000/employee employer contribution credit phased (100%/ 75%/50%/25%) for <=50 emps; auto-enrollment credit $500/yr for 3 yrs. [K]
- **Decision rules:** CB plan viable if (i) owner age >= 45-50 and gap to non-owner employee cost, (ii) cash flow is stable for 3+ years (termination costs), (iii) nonowner employee funding < ~30% of total contribution (testing), (iv) not blocking QBI: contributions reduce QBI; compute net.
- **Deadlines:** CB plan: contributions due by employer return due date including extension (8.5 months after year-end for min funding); 401(k) employee deferrals must be elected by 12/31 (payroll) for W-2 owners; S-corp owner deferral based on W-2 wages, so the plan interacts with reasonable comp (skill 12).
- **Red flags:** top-heavy test failing; late deposits of employee deferrals (DOL: 7 business days safe harbor small plans; fiduciary breach); Form 5500 missed ($250/day penalty up to $150K; DFVCP relief) [K].

### 2.18 `multi-entity-intercompany-tax`

- **Filing structure:** (a) C-corp **consolidated return** (Form 1122 sub consents, Form 851 affiliations; >=80% vote/value (§1504(a)); deferral of intercompany gains; losses offset; "excess loss account" ELA; tax sharing agreement allocation (separate return or percentage method)); (b) S-corp + QSub (Form 8869) = disregarded; (c) partnership holdcos; (d) brother-sister LLCs taxed as partnerships/disregarded. **Avoid** accidental brother-sister controlled group issues: benefits plan aggregation, §448 gross receipts aggregation (§52 controlled group: >=80% common control) - a holdco with 3 clients crosses the $31M/$32M small-business test combined.
- **Transfer pricing (§482 and state analogues):** intercompany services, IP licenses, loans, rent, management fees. **Arm's length** per Reg. 1.482-1. Practical SMB rules: **services cost method** (Reg. 1.482-9(b): low-margin covered services at cost, no markup, when margin < 7% [K]) vs cost-plus 5-10% markup for non-routine; management fee agreement signed with benchmarks; **intercompany loans:** written note, interest at least **AFR** (safe harbor for loans ≤ 9 years; Reg. 1.482-2(a)(2)(iii)(B) allows 100%-130% of AFR) [K], repayment schedule, §7872 below-market rules; book interest income/expense, 1099-INT for related individuals; allocation basis (revenue/headcount/time) consistent and documented; state add-back and combined reporting regs; sales tax on intercompany transfers; payroll (common paymaster, §3121(s)).
- **Documentation:** annual intercompany agreement, TP memo (functional analysis + benchmarking comparables) for contested/large; penalties §6662(e)/(h): 20% substantial valuation misstatement (transfer price 200%/50% of correct); 40% gross; documentation to avoid [K].
- **Process:** annual: (1) org chart with ownership %, tax classification; (2) map intercompany flows (fees, loans, rent, shared payroll); (3) check TP agreements and markups; (4) compute eliminations; (5) state allocation; (6) review for tax leakage (e.g., unreimbursed expenses, owner-level transactions): "constructive dividend" risk in C-corp; (7) update calendar.
- **Red flags:** management fee flowing from S-corp to owner's other LLC with no services; loans with 0% interest to related partnership; payments to foreign sub w/o 1042 withholding; no TSA in consolidated group.

### 2.19 `accounting-method-changes`

- **Why:** correct impermissible method (2 consecutive returns on same method = adopted, needs consent), adopt favorable method (cash method for small business, completed-contract, §263A exemption), cost seg catch-up, §174A, inventory methods, de minimis safe harbor, advance payments (§451(c) 1-year deferral).
- **Form 3115 mechanics:** automatic changes listed in Rev. Proc. 2025-23 [K - confirm it's the current list; supersedes Rev. Proc. 2024-23]: file with timely filed (including extensions) return for year of change; copy to IRS Ogden/National Office by the same date; DCN identifies; non-automatic requires Rev. Proc. 2015-13 procedures, user fee (**$13,225 in 2025 [?]** - check Rev. Proc. 2026-1 user-fee), advance filing before year-end of change; **§481(a) adjustment:** positive (income-increasing) usually 4-year spread; negative (favorable) in one year; Section 481(a) adjustment for CFC. Audit protection: change filed before IRS contact.
- **Cash method eligibility:** gross receipts <= §448(c) threshold ($31M 2025 [K]; $32M 2026 [?]) and not tax shelter; also exempts inventory accounting (use "books and records" method) and §263A / UNICAP; **for the $5M+ cases** change from accrual to cash gives one-time deferral from AR/A P net; **partnerships with C-corp partners** need the test.
- **Process:** (1) Identify: run "method inventory" - revenue recognition, inventory, depreciation, capitalization policy, prepaid, bad debt, bonus accrual, UNICAP; (2) classify automatic/non-automatic; (3) compute §481(a) and cash tax effect over spread; (4) CPA signs; (5) file 3115 with return; (6) document to file & update books.
- **Red flags:** change without consent; double deduction/omission (duplication or omission rule); changing method year after year (IRS views as impermissible).

### 2.20 `tax-risk-avoid-list`

**Screen every promoted strategy with this gate:** (1) Is it on IRS "Dirty Dozen" (annual list of scams) or in a notice/regulation as listed/transaction of interest? (2) Is the promoter paid on contingency or fee as % of deduction? (3) Does the deduction exceed investment by > 2:1? (4) Is there a "tax opinion" from the promoter's counsel? (5) Does it require a confidentiality agreement? → any 'yes' to 2-5 = escalate to counsel before acting.
Known problem areas (law as of late 2026; confirm status of each at irs.gov/businesses/corporations/listed-transactions and Dirty Dozen) [K]:
- **Syndicated conservation easements** - listed transaction (Notice 2017-10, finalized via regs/§6011 and enforced; *Green Valley Investors* (11th Cir., 2022?) held Notice 2017-10 invalid under APA procedurally, but Congress enacted in SECURE 2.0 §605 limit: deductions > 2.5x sum of partners' adjusted basis disallowed for contributions after 12/29/2022; Tax Court *Oakbrook* etc.). Penalty 40% gross valuation + §6662A.
- **Micro-captive insurance (§831(b))** - Notice 2016-66 transaction of interest, then Notice 2025-? / regs - *Avrahami* (2017), *Reserve Mechanical* (10th Cir., 2022 partial), *Caylor Land*, *Syzygy*, *Royalty Management* (Tax Court 2024: failed); IRS Dirty Dozen item; material adviser reporting (Form 8918). **Avoid unless true risk distribution (>= 12 insureds or pooling), arm's length premium, actuarial support**; do not sell as tax planning.
- **ERC claims** (Employee Retention Credit): IRS stopped processing claims Sep 2023 for new claims; **claims filed after 1/31/2024 for Q3/Q4 2021 are barred by OBBBA** [K]; withdrawal program/ voluntary disclosure (closed); 6-year SOL; promoter advance-fee; clients with prior ERC claims should get an eligibility review (gov't order test, gross receipts test, supply chain) and consider repayment; penalties; letters 105C disallowances (appeal 30 days).
- **Monetized installment sales; Basket options; Son-of-BOSS; Deferred compensation 419 plans; "Maltese/ foreign pensions"; abusive "Section 962"?; Employee-owned S-corp "ESOP abuses"; "Charitable remainder annuity trusts to avoid basis" (Notice 2024-?); "Abusive trusts"; "Section 1202 'stacking' using sham gifts"** [?].
- **Reporting duties:** Form 8886 reportable transactions (penalty §6707A: $10K individual/$50K entity reportable; $100K/$200K listed), Form 8918 material advisor, **§6662A 20%/30% accuracy penalty**; SOL open indefinitely if not disclosed (§6501(c)(10)).
- **Safe harbors for legitimate planning:** substantial authority/ reasonable basis; **reasonable cause + written opinion from qualified adviser** (reliance defense; Neonatology factors).

### 2.21 `audit-defense-penalty-abatement`

**Notice triage:** (1) read notice type (CP2000 info mismatch, CP14 balance due, CP504/LT11 levy intent, 972CG, 5071C ID verification, 4564 IDR (audit), 30-day letter, 90-day letter (SNOD) = **Tax Court petition 90 days, jurisdictional**) [K]; (2) date deadline (typically 30 days; 'Notice response date'); (3) get **Form 2848** (POA) signed → send; (4) request extension in writing; (5) collect documents; (6) response with transmittal letter + index.
**Audit types:** correspondence, office, field; IRS limited-scope; **BBA centralized partnership audit** (partnership representative; imputed underpayment at highest rate 37%; **push-out election (§6226) within 45 days of FPA**; **modification** with partner reports/amended returns; election out for ≤100 eligible partners each year, Schedule B-2/B-1 on 1065) [K]. SOL: 3 years from filing (§6501(a)); 6 years if omit > 25% of gross income; unlimited if fraud/no return; extension via Form 872 (negotiate scope). Refund SOL 3 years from filing/2 years from payment.
**IDR response discipline:** respond only to the question asked; Bates-number documents; use summary schedules tied to GL; practitioner reviews all before issue; ask for 'contact log'; seek 'Fast Track Settlement'; **Appeals** (written protest for >$25K; small case request <= $25K).
**Penalties and relief:** FTF §6651(a)(1): 5%/month (up to 25%); FTP 0.5%/month (up to 25%); accuracy 20% (§6662); late partnership/S-corp return: per-owner $/month (§6698/6699) **Rev. Proc. 84-35: automatic relief for small partnerships (<=10 partners, all individuals/estates, all returns filed timely, each partner reported)**; FTD 2%/5%/10%/15% (§6656). **First-Time Abatement (IRM 20.1.1.3.3.2.1):** requires clean 3 prior years (no penalties, or penalties abated for reasons other than FTA), all required returns filed (or extension), tax paid/ payment plan; waives FTF, FTP, FTD for **one** tax period; apply by phone/ letter/Form 843 (no formal form needed for FTA). **Reasonable cause** (Reg. 301.6651-1(c)): ordinary business care and prudence - death/serious illness, fire/natural disaster, inability to obtain records, reliance on adviser (*Boyle* limited: filing deadline is nondelegable), IRS error; document facts & timeline. **Interest not abated** except for IRS delay (§6404(e)) or penalty-related. Submit within notice window; appeal denial to Appeals.
**State:** replicate; most states have analogous voluntary disclosure and penalty abatement programs. 
**Process:** triage → POA → deadline calendar → fact gathering → response → status log (CFO dashboard: notice, deadline, owner, $ exposure, status).
**Red flags:** responding without POA; answering IDR with unsupported verbal claims; missing the 90-day Tax Court window; not tracking IRS 'CP' letters from registered agent / old addresses (update Form 8822-B within 60 days of change of responsible party).

### 2.22 `tax-planning-meeting` (how top firms run it)

Synthesis of practitioner approach (Big 4 / large regional firm "year-end planning" pattern; sources: PwC/EY/KPMG/BDO/Baker Tilly planning insights, Thomson Reuters; the structure below is the author's synthesis [K], not a quoted process):

**Cadence:** Q1 - kickoff after return filed (prior-year lessons, entity/structure); Q2 - mid-year projection (June 30 YTD + forecast; check estimates); **Q3 (Sept-Oct) - projection meeting** with full-year forecast; **Q4 (Nov 15-Dec 5) - decision meeting**; Dec 31 execution; Jan - true-up and calendar.

**Inputs required (send 7 days before):** YTD P&L and balance sheet (through Sep 30 or Oct 31); forecast Q4; prior 2 years' returns; owner K-1 data and personal income (W-2, capital gains, rental, spouse); capex plan (placed-in-service by 12/31); planned distributions; debt/ equity events; planned transactions (M&A, real estate); payroll registers; states of activity; current estimated payments; open items from last year; retirement plan status; entity chart.

**Agenda (90 min):**
1. (10 min) Business update: YTD results vs plan and forecast; profit drivers (CFO).
2. (15 min) **Tax projection:** projected 2026 taxable income per entity and per owner (federal + state + SE + NIIT); effective rate vs 2025; estimate safe-harbor status (C-corp 100% current/ prior-year; owners 100%/110% prior-year); expected balance due; "do-nothing" baseline tax.
3. (30 min) **Strategy menu (ranked by $ savings ÷ effort ÷ risk):** each line has: lever, mechanism, savings (= amount shifted × marginal rate delta, net of cost and timing), cash needs, deadline, risk rating (low = statute/regs; medium = facts-intensive; high = promoter/ aggressive), required inputs, owner of action. Menu: (a) capex timing/bonus/§179 (savings = purchase × marginal rate; **note: spending $1 to save $0.37 is not savings; only buy what you need**); (b) cost seg study; (c) accrued bonuses/ expenses within 2.5 months (accrual-basis) / prepay (12-month rule); (d) PTET payments and election; (e) retirement plan max (401(k)+PS+CB); (f) S-corp comp adjustment; (g) R&D credit/ 174A; (h) accounting method changes (Form 3115) for catch-up deductions; (i) bad debt/inventory write-offs; (j) charitable (C-corp 1% floor; DAF bunching for owners; appreciated stock gift); (k) 1031/ installment/OZ; (l) income deferral (§451(c) advance payments); (m) entity restructuring/ QSBS; (n) family employment/ HSA etc.; (o) loss harvest; (p) state: PTET, nexus clean-up, VDAs; (q) buy vs lease; (r) §1244; (s) QBI: W-2 wages planning.
4. (15 min) **Quantified scenario table:** Do nothing vs Plan A vs Plan B; columns: federal tax, state tax, total cash tax now, deferred tax, PV benefit (discount 6-8%), cash cost, risk, deadline. Savings must be in after-tax cash, not "deductions".
5. (10 min) **Decisions & owners** - approve/decline each; capture 'client-declined' for audit trail.
6. (10 min) Implementation checklist: action, owner, due date, evidence to retain (invoice, in-service photo, payment confirmation, adoption resolution).
**Outputs:** (1) projection workbook; (2) 2-page memo (baseline, decisions, savings, risks); (3) implementation tracker (shared); (4) update of estimates (Dec 15 C-corp; Jan 15 owner); (5) follow-up in Jan.
**Quantification formulas:** Federal savings = Δ deduction × marginal rate (37% top; 21% C-corp; state × (1 − federal if SALT-capped is false → effective via SALT cap, usually state deduction is worthless to owner subject to cap)); **deduction acceleration PV benefit** = Δtax × (1 − 1/(1+r)^n) when reversing; **permanent savings** = full Δtax; retirement plan net = (contribution × rate) − (cost to fund employees × (1−rate)) − admin; PTET net = federal tax saved on deducted state tax (limited to amounts above $40K cap) − foregone SALT deduction under cap.
**Guardrails:** advisors must document substance: do not recommend a strategy where tax is the only motive (economic substance §7701(o) codified: both objective and subjective prongs); cap spend: **never spend $1 of cash to save < $0.50 in tax** unless asset is needed anyway.

**Year-end timing levers (checklist with rules)** [K]:
- Cash-method taxpayers: delay invoicing/collections (income) vs accelerate payments (Dec 31 check mailed and honored in following Jan - deduction when mailed/ charged on credit card); prepay up to 12 months of expenses (12-month rule Reg. 1.263(a)-4(f)); not rent for property beyond? rule; cash method doesn't allow prepayment deduction if "tax shelter".
- Accrual: **2.5-month rule** for bonuses/ accrued comp (Reg. 1.404(b)-1T: paid within 2.5 months after year-end; but §267(a)(2) related-party: amounts owed to >50% owner or S-corp shareholder are deductible only when paid, regardless of 2.5 months) [K]; all-events test + economic performance (§461(h)); recurring item exception 8.5 months; advance payments deferral (§451(c)).
- Bonus/§179/ vehicles: in service by 12/31.
- Inventory write-downs for obsolete goods (sold/destroyed or offered at reduced price); bad debt specific charge-off; abandonment of assets; worthless stock/securities (§165(g), §1244 ordinary loss up to $50K/$100K).
- Retirement: 401(k) deferrals through payroll by 12/31; PS and CB contributions by return due date (employer-level) - but plan must exist by 12/31 for CB.
- HSA: contributions by April 15; FSA; **QSBS** hold clocks - avoid selling before 3-yr anniversary tier etc.
- PTET payment dates; estimated tax payments (Q4) - **owner state estimates paid in December count for the SALT cap deduction when paid (if itemizing)** though cap and phase-down matter.
- Charitable: C-corp contributions only above 1% of taxable income now (2026) → bunching into 2025 ended; for 2026 plan >1% floor: contribute enough to exceed the floor if donating anyway; C-corp 10% cap and 5-yr carryforward; individuals: 0.5% floor on itemized charitable; 35% cap on value for 37% bracket [K].
- Entity: S-corp election effective Jan 1 → file Form 2553 by Mar 15 (or late election relief).
- Dividends/distributions: avoid exceeding basis; make S-corp 'tax distributions' pro rata.

---

## 3. Existing skills/repos found (GitHub scan)

Searched via `gh api` (repo search returned nothing useful; code search found some):
- **openaccountants/openaccountants** - `agent-skills/*-corporate-tax/SKILL.md` (state/country-level corporate tax skills: mt, me, ct, ia, ms, wv, sc ...). https://github.com/openaccountants/openaccountants . Worth borrowing: per-jurisdiction packaging (one SKILL per state) - a model for a `state-tax-rules/` lookup folder. Not read in depth (could not fetch full file content in this session). Gap: breadth by state, not by strategy.
- **CraftOS-dev/craftbot-agent-bundles** - `agents/tax-agent/skills/form-1120-corp-income-tax-filing/SKILL.md`: a Form 1120 filing workflow. https://github.com/CraftOS-dev/craftbot-agent-bundles . **Could not read**: GitHub access for this repo was not enabled for the session (HTTP 403). Gap: filing mechanics only; no planning or OBBBA.
- Available locally (system skill list) but not inspected: `small-business:tax-prep`, `small-business:tax-season-organizer`, `personal-business-deduction-scan`, `claude-for-financial-advisors:estate-and-tax-brief`, `finance:audit-support`. These indicate coverage of small-business tax prep/organizing but not entity strategy, M&A tax, state nexus, or planning meetings - **our stack's main gap-fill**.
- skills.sh / tessl / skillsdirectory were not scanned (no access verified in this session).
- Gusto MCP (`calculate_rd_tax_credit`, `save_reasonable_salary_estimate`) exposes R&D credit and S-corp reasonable salary helpers - useful hooks for skills 5 and 12.

**Gaps to fill with this stack:** OBBBA-current parameter tables; state PTET/nexus matrices; planning-meeting orchestration with quantified menu; M&A tax structuring; audit/penalty process; listed-transaction screening.

---

## 4. Open questions / unverified items (must be resolved before shipping skills)

1. **2026 inflation numbers** other than §179 ($2.56M/$4.09M/$32K SUV [V]): SALT cap $40,400 and $505,000 threshold, §199A thresholds, 401(k)/415 limits, SS wage base $184,500, mileage 72.5¢, §280F caps, small business gross-receipts $32M, EBL limits. Pull Rev. Proc. 2025-32, Notice 2025-67 (plan limits), SSA announcement, IRS Notice 2026-? (mileage).
2. **§174A small business retroactive window:** whether amended-return deadline (one year after enactment, ~July 4, 2026) was extended by IRS; Rev. Proc. 2025-28 exact election deadlines and $31M test.
3. **§163(j) 2026 small business threshold** and exact OBBBA ATI add-backs (NCTI/Subpart F exclusions).
4. **§1045 rollover holding period** after OBBBA; state QSBS conformity list.
5. **Per-state PTET deadlines/rates/ SSTB limits for 2026**; any state that changed regimes in 2026 (decoupling from federal SALT cap changes).
6. **State sales tax thresholds & SaaS taxability** (e.g., Washington's Oct 2025 expansion; 200-transaction repeal list) - needs a dated, cited matrix from Avalara/Sovos/Vertex state guides.
7. **1099 state reporting**: states keeping $600 thresholds (e.g., CA? MA, VT, VA, DC?) - Thomson Reuters https://tax.thomsonreuters.com/blog/state-tax-information-reporting-what-changed-in-2025-and-what-to-expect-for-2026/ not read.
8. **Late filing penalty per partner/shareholder for 2026 filings** ($/month).
9. **Cash balance plan adoption deadline** for new plans after SECURE 2.0 (DB vs DC distinction).
10. **ERC rules in OBBBA** (SOL, disallowance) and current IRS enforcement posture; **micro-captive**/conservation easement current notices and 2025-2026 litigation outcomes (Dirty Dozen 2026 list).
11. **State beneficial ownership laws** (NY LLC Transparency Act) post-federal elimination.
12. **Form 3115 user fee** and Rev. Proc. 2025-23 as current automatic-change list; Form 6765 section G required for which year.
13. WOTC status after 12/31/2025; any 2026 tax extenders legislation.
14. Whether Treasury issued 2026 final regs on PTET/ SALT cap interplay, or Notice 2020-75 amendments.
15. IRS enforcement/staffing context in 2026 (audit rates) - not researched.

*All [K] items must be checked against irs.gov or a Big 4/Thomson Reuters/Bloomberg Tax source at skill-authoring time. Skills should embed a "last verified" date and a link per parameter.*
