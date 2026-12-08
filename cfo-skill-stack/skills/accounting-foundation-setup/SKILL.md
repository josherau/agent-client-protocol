---
name: accounting-foundation-setup
description: >-
  Sets up the accounting foundation for a US private company: cash-to-accrual/GAAP conversion with a cash-to-GAAP
  bridge, chart of accounts design, accounting policy manual, the private-company-alternative election register,
  and an ASU adoption tracker with verified non-PBE effective dates. Use when a user says "convert to GAAP",
  "cash to accrual", "chart of accounts", "policy manual", "which private company elections", "ASU tracker", "what
  standards hit us next year", or a lender or buyer wants reviewed or audited statements. Not for the monthly close
  (close-process-design, close:close), ASC position memos (technical-accounting-memo), or tax method changes
  (accounting-method-changes).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, close:categorize, close:reconcile]
  feeds: [technical-accounting-memo, revenue-recognition-606, audit-readiness, close-process-design, income-tax-provision, internal-controls-design]
---

# Accounting Foundation Setup

Produces the base layer everything else rests on: GAAP opening balance sheet and cash-to-GAAP bridge, a chart of accounts that supports gross margin, covenants and consolidation, a policy manual, an election register (every private-company alternative with a decision and date), and an ASU tracker. Audience: auditor, lender, buyer, controller.

Principle: **choose the cheapest framework that satisfies every user of the statements, then make the elections once, in writing, applied consistently.** Elections made implicitly by habit are the most common finding in a first-year audit.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to accounting foundations. No tax or pricing bullet: this skill sets the reporting base and election register, not commercial terms or a tax position.

- **Start from who reads the statements.** The decision is which framework (GAAP, tax basis, modified cash) satisfies every named user; get the lender's, buyer's and auditor's requirements in writing before scoping the conversion. A tax-basis report that satisfies the lender can save a quarter of work; a buyer who wants GAAP will price its absence. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#manual-to-managed-minimum-viable-finance-function-mvff))
- **Read the cash-to-GAAP bridge as timing, then as cash.** Every bridge line (AR, deferred revenue, accruals, inventory) is a timing effect; show which part of GAAP profit above cash profit is working capital that growth is absorbing and that reverses if growth stops, so owners do not read GAAP income as distributable cash. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#profit-versus-cash-worked-example-ccc-maths); [FW](../../resources/secret-cfo/FRAMEWORKS.md#negative-working-capital-and-marginal-cash-economics))
- **Design the chart for the questions the numbers must answer.** Put the COGS and operating-expense boundary where the lender's covenant definition and a buyer's gross-margin analysis need it, and carry dimensions for entity, location and product so no one later twists the data to fit the chart. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#own-the-accounting-and-fix-the-chart-of-accounts-when-data-needs-twisting))
- **Spend conversion effort by balance-sheet size.** Full schedules and third-party evidence for accounts above materiality (AR, inventory, deferred revenue, debt); a reasoned estimate below it. Opening balances come before P&L comparatives, and an unexplained opening-equity difference stops the conversion. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target); [FW](../../resources/secret-cfo/FRAMEWORKS.md#year-end-as-a-bigger-month-end))
- **Treat each election as a door to a future buyer's EBITDA.** Private-company alternatives change reported earnings and are hard to reverse under the preferability test, so record each with the exit buyer's likely view next to it, a named approver and an effective date; no policy changes mid-year. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accounting-policy-changes-not-mid-year); [FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist))

## When to use / when not

| Use | Route instead |
|---|---|
| Client books are cash or tax basis; GAAP needed | Monthly close execution → `close:close`, `close-process-design` |
| New or rebuilt chart of accounts | Memo for one transaction → `technical-accounting-memo` |
| Policy manual and election register | Revenue contract analysis → `revenue-recognition-606` |
| Annual Q4 ASU scan | Tax book-to-tax or Form 3115 → `year-end-tax-close`, `accounting-method-changes` |
| Framework decision (GAAP vs tax-basis/modified cash) | Review/audit level and auditor selection → `audit-readiness` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Who uses the statements and what each requires (credit agreement, investor rights, franchise, bonding) | Agreements, lenders | Yes | STOP the framework decision. List the documents needed. |
| Entity list, type, PBE status, FYE | `client-context-setup` | Yes | Ask; PBE status gates every alternative. |
| Trial balance and 24 months GL by account | QBO, NetSuite, Xero | Yes | STOP. |
| Bank/card statements, AR aging, AP open bills, subsequent disbursements 60-90 days, payroll registers, fixed asset invoices, debt statements, lease contracts, deferred revenue contracts | Systems and data room | Yes for conversion | STOP and list which accounts cannot be built. |
| Prior financials, footnotes, policy notes, auditor memos | Prior audit/review | Optional | Draft policies from the TB; mark [Est]. |
| Existing election history | Prior footnotes | Optional | Treat each election as not made; flag. |

## Procedure

**Model routing:** TB mapping, aging builds, bridge arithmetic, tracker date lookups are mechanical (Haiku/script). Framework choice, election decisions, preferability assessments and the unrecorded-liabilities judgment are top model.

1. **Framework gate (30 minutes, documented).** Is GAAP required? Alternatives: tax basis, modified cash, AICPA FRF for SMEs (special-purpose frameworks under AU-C 800 / AR-C 80) [unverified at primary source: aicpa-cima.com unreachable]. Test PBE status (ASC Master Glossary), narrower than SEC registrant. *Check:* a one-page memo names each user of the statements, the requirement, and the cheapest compliant framework.
2. **Define opening dates.** Audit of year N needs 12/31/N−1 and 12/31/N; comparatives need 12/31/N−2. Decide single-year vs comparative. *Check:* dates and presentation agreed with the auditor.
3. **Build accounts in sequence, each with a schedule and source documents** (`references/cash-to-accrual-conversion.md`): cash; AR and unbilled (606); inventory (count and cost roll-back, LCNRV); prepaids; fixed assets (rebuild from invoices above the cap threshold); intangibles; leases (842); AP plus **unrecorded-liabilities search** (every disbursement and invoice received 60-90 days after cutoff); accruals (payroll, PTO under ASC 710-10-25 [unverified at primary source: ASC login-only; fasb.org 403], bonuses, commissions, taxes, interest, sales tax, card balances, gift cards); deferred revenue; debt; income taxes; equity roll-forward from inception. *Check:* each account has a tie-out cell to a third-party document; opening retained earnings is explainable as cumulative effect, with a tie-out difference documented below 0.5% of total assets [H].
4. **Cash-to-GAAP bridge for every year presented.** Net income GAAP = cash net income + ΔAR + Δprepaids + Δinventory + capex expensed − ΔAP − Δaccruals − Δdeferred revenue − depreciation ± other. *Check:* bridge foots to the GAAP P&L; this is the key auditor schedule.
5. **Presentation of the conversion.** Moving from non-GAAP to GAAP is not an ASC 250 change in principle [unverified at primary source: ASC login-only; fasb.org 403]; present as a cumulative adjustment to opening retained earnings and disclose "conversion from [cash/tax] basis to US GAAP"; auditors may require a net income and equity reconciliation [M, confirm with auditor]. *Check:* wording cleared with the auditor.
6. **Tax follow-through.** If tax stays cash (small business, §448), C-corps carry deferred taxes; pass-throughs track M-1/M-3. If tax must move to accrual: Form 3115 with §481(a) (positive adjustment over 4 years, negative in 1 year); route `accounting-method-changes`. Gross-receipts threshold (IRC §448(c)): USD 31M for 2025 (Rev. Proc. 2024-40 §2.31) and USD 32M for 2026 (Rev. Proc. 2025-32 §4.30). The §481(a) adjustment period is 4 years (positive) or 1 year (negative) under Rev. Proc. 2015-13 §7.03(1). *Check:* tax agent confirms.
7. **Chart of accounts design** (`references/coa-design.md`): accounts = nature, dimensions = who/where/why; 5-digit numbering; gross margin integrity; tax-line and consolidation mapping fields; zero "Uncategorized" and "Ask my accountant" at close. *Check:* the mapped TB reproduces prior-year statements within USD 1.
8. **Election register** (`references/election-register.md`). For each row: election, option, effective date, ASC cite, rationale, approver, auditor concurrence. Rule: ASU 2014-18 requires the ASU 2014-02 goodwill election first; elections apply to all like items. *Check:* no blank "decision" cells; changes to an applied principle get an ASC 250-10-45 preferability assessment [unverified at primary source: ASC login-only; fasb.org 403].
9. **Policy manual** (10-30 pages): per balance-sheet and income-statement caption a policy paragraph; per process (O2C, P2P, payroll, treasury, fixed assets, inventory, leases, equity, close) a half-page of treatment, system of record, control owner (RCM ID from `internal-controls-design`). Thresholds appendix scaled to revenue (`close-process-design`). Version log, CFO approval, annual board acknowledgement. *Check:* every threshold is numeric.
10. **ASU tracker** (`references/asu-tracker.md`). Quarterly: pull FASB's issued-ASU list and KPMG/Deloitte/EY effective-date matrices; filter to non-PBE; classify applies / n.a. / elect; owner, effort, effective period, disclosure of recently issued standards; adoption plan 12 months ahead. *Check:* every ASU issued since the last run has a row; dates carry source and "verified" date.
11. **Recurring accrual register and monthly routines** after conversion; hand off to `close-process-design`. *Check:* register lists each accrual, basis, owner, reversal rule.
12. **Hand-offs:** open judgment items to `technical-accounting-memo`; controls to `internal-controls-design`; PBC readiness to `audit-readiness`.

## Decision rules & thresholds

| Condition | Rule | Source |
|---|---|---|
| Lender or investor requires only tax-basis or modified-cash audit | Do not convert to GAAP; AU-C 800 report | AU-C 800 [unverified at primary source: AICPA host unreachable] |
| Goodwill election wanted with ASU 2014-18 | 2014-02 election must be made first | ASC 805-20-25-29 [unverified at primary source: ASC login-only; fasb.org 403] |
| Chart size | 120-250 accounts for USD 10-50M company; > 400 means bloat | practitioner [H] |
| Account with < 3 transactions in 12 months | Merge candidate | [H] |
| Conversion duration | 6-10 weeks single-year; 12-16 weeks with comparatives, inventory, leases | [H] |
| Opening equity tie-out difference | ≤ 0.5% of total assets | [H] |
| De minimis safe harbor (tax) | USD 2,500 per invoice or item without AFS; USD 5,000 with AFS | Treas. Reg. §1.263(a)-1(f)(1)(i)(D), (f)(1)(ii)(D); Notice 2015-82 |
| ASU effective date drives a change | Calendar non-PBE: first period is the fiscal year beginning after the stated date | `references/asu-tracker.md` |

## Formulas

- GAAP NI = Cash NI + ΔAR + Δprepaids + Δinventory + capex expensed − ΔAP − Δaccrued liabilities − Δdeferred revenue − depreciation.
- Accrual for payroll = daily payroll × days from last pay date through period end.
- Equity roll-forward: opening + net income + contributions − distributions = closing.
- Total assets tie-out test = |unexplained opening equity difference| ÷ total assets.

**Worked example** (USD, FY25 vs FY24 balances) [Calc]. Cash-basis net income 500,000. Changes during the year: AR +120,000; prepaids +15,000; inventory +60,000; AP +45,000; accrued liabilities +30,000; deferred revenue +25,000; equipment purchases expensed 70,000; depreciation on those assets under GAAP 40,000.

| Step | USD |
|---|---|
| Cash-basis net income | 500,000 |
| + ΔAR, prepaids, inventory (120,000 + 15,000 + 60,000) | +195,000 |
| − ΔAP, accrued, deferred revenue (45,000 + 30,000 + 25,000) | −100,000 |
| + Capex expensed | +70,000 |
| − Depreciation | −40,000 |
| **GAAP net income** | **625,000** |

Bridge ties; GAAP income is 125,000 (25%) above cash income, a driver the lender will ask about. Tie-out: if opening equity cannot be proven to within 0.5% of total assets (e.g. USD 3,000,000 total assets → USD 15,000), the difference is a scope or evidence problem, not a plug.

**ASU snapshot for a calendar-year non-PBE** (verified 2026-12-07 by Big-4 and mid-tier summaries; ASU texts not opened; full tracker in `references/asu-tracker.md`):

| ASU | What changes | First annual period | Action by |
|---|---|---|---|
| 2023-09 | Income tax disclosures: taxes paid by jurisdiction; qualitative rate-reconciliation categories for non-PBEs | FY2026 | Capture cash taxes by jurisdiction from 1/1/2026 |
| 2025-05 | CECL expedient and non-PBE collections election for current AR/contract assets | FY2026 | Elect and disclose in FY2026 statements |
| 2025-06 | Internal-use software: probable-to-complete threshold, stages removed | FY2028 (early adoption allowed) | Parallel run in 2027 |
| 2026-01 | PIK dividends on equity-classified preferred | FY2027 | Review preferred terms in 2027 |
| 2026-02 | Environmental credits (new topic) | FY2029 (non-PBE) | Only if credits held or owed |
No 2026 ASU targeted only at private companies was found; the PCC met June 1-2, 2026 with no new alternative found. Run the live fasb.org check before relying on this list.

**Framework decision ladder** (apply top to bottom, stop at the first that satisfies all users):

| Rung | Framework | Typical user | Cost vs GAAP audit [H] |
|---|---|---|---|
| 1 | Tax-basis or modified-cash compilation | Internal, small lender | Lowest; no assurance |
| 2 | Tax-basis or modified-cash review/audit (AU-C 800) | Community bank, bonding | 20-40% lower than GAAP |
| 3 | GAAP review (AR-C 90) | Mid-size loans, minority investors | About 40-60% of GAAP audit fee |
| 4 | GAAP audit | Institutional lenders, VC/PE, M&A, franchisors | Baseline |
Document why a lower rung was rejected; if the next 24 months likely need rung 4 (sale, institutional round), convert once rather than twice (`audit-readiness`).

**Election example, ASU 2014-02/2014-18 decision** (USD) [Calc]. Client expects two add-on acquisitions in 24 months, each about USD 4,000,000 with USD 800,000 of customer relationships and USD 100,000 non-compete. Without the elections, each deal needs valuation of both intangibles (about USD 25,000-40,000 of specialist fees [H]) and amortizes them over their own lives. With both elections goodwill absorbs USD 900,000 per deal and amortizes over at most 10 years: USD 90,000 per year per deal. Decision: elect now (applies to all existing and future goodwill), record the date in the register, and confirm the auditor agrees before the first closing.

## Deliverable

1. **Verdict first:** `Convert FY25 to GAAP: GAAP net income USD 625,000 vs cash USD 500,000 (+USD 125,000); opening retained earnings adjusted USD +X [Calc]; 6 elections recorded, 1 open; 2 ASUs hit FY26.`
2. Framework memo; opening balance sheet with tie-outs; cash-to-GAAP bridge per year; supporting schedules; restated chart with mapping.
3. Policy manual (docx) and election register (xlsx) and thresholds sheet.
4. ASU tracker (xlsx) with source and verification date per row.
5. **Not checked:** accounts without third-party evidence, elections awaiting auditor concurrence, ASUs not individually verified.

Label everything `proposed` until the controller and auditor approve.

## Red flags

- Revenue on cash receipt (no unbilled/deferred); AP built only from open bills; no equity roll-forward.
- Credit-card liabilities expensed when paid; sales tax payable ignored; payroll paid in arrears with no accrual.
- Elections applied to one entity but not others; "Uncategorized" balances at close.
- Policy says GAAP but books are cash; owner personal expenses in revenue/COGS accounts.
- Goodwill amortization election while customer intangibles are still separately valued.

## Common mistakes

- Converting to GAAP when a tax-basis audit would satisfy the lender.
- Treating the conversion as an ASC 250 change in principle [unverified at primary source: ASC login-only; fasb.org 403].
- Making an election to solve a one-time problem without applying it to all like items.
- Copying another client's election register.
- Dating ASU effectiveness by issue date instead of the non-PBE column.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Once, then at each new entity or acquisition | Conversion, chart, policy manual | Controller; CFO approves; auditor concurs on elections |
| Quarterly | ASU tracker refresh | Controller |
| Annual Q4 | Policy manual re-read; thresholds vs revenue; elections still applied consistently | CFO; board acknowledgement |

## Sources

- FASB ASC 250, 350-20, 805-20, 810-10, 842, 326-20, 718; FASB Private Company Council alternatives (fasb.org/pcc); AICPA AU-C 800, AR-C 80. Verify as of 2026-12-07.
- ASU effective dates: fasb.org/standards/accounting-standard-updated-effective-date; KPMG ASU effective dates (kpmg.com/us/en/frv/reference-library/asu); PwC viewpoint nonpublic effective dates; EY effective date matrix (30 Sept 2026).
- Research: `research/01-accounting-audit-controls.md` §2.1, 2.12-2.14.
