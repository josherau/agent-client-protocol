---
name: audit-readiness
description: >-
  Gets a US private company ready for a review or audit: chooses the assurance level (compilation, review, audit)
  from the financing and equity documents, runs the auditor RFP, scores readiness, and builds the SAS 145-ready
  PBC list and timeline as a view of the shared risk-and-control matrix. Covers first-year audit opening balances
  (AU-C 510). Use when a user says "do we need an audit", "review vs audit", "pick an auditor", "audit RFP", "PBC
  list", "audit readiness", "first-year audit", "SAS 145", "what will the auditor ask for". Not for fieldwork
  management, adjustments and rep letters (audit-close-out), building controls (internal-controls-design), or
  buy-side diligence (quality-of-earnings).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, accounting-foundation-setup, internal-controls-design, close-process-design, technical-accounting-memo]
  feeds: [audit-close-out, equity-fundraising-playbook, exit-readiness-program, lender-reporting-package, finance-health-diagnostic]
---

# Audit Readiness

Produces three things: the assurance-level decision (cheapest level that satisfies every contract), a readiness score with a remediation plan, and the PBC (prepared-by-client) list and calendar. Audience: CFO, controller, auditor, lender, investors.

Principle: **the PBC list is a view of the risk-and-control matrix, not a separate document.** SAS 145 (AU-C 315, revised) requires auditors to understand the entity, its IT environment and its controls for significant risks, journal entries and areas where substantive testing alone is insufficient. The same matrix built in `internal-controls-design` (RCM IDs) generates the process narratives, the IT inventory, and the evidence list. One matrix, two consumers. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to audit readiness. No tax or pricing bullet: this skill picks an assurance level and builds the evidence trail, it does not set commercial terms.

- **Set the assurance level by the earliest contract trigger and the exit calendar.** The decision is the cheapest level every reader accepts today, and whether a sale or institutional round inside the next two years makes a first audit during a live process the costlier path; decide now, with the date of the first covenant or buyer demand written beside it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist))
- **Price the engagement in total hours, not the fee.** A low quote that excludes opening-balance work or pushes PBC rework back to the team costs more in internal hours; compare quotes on scope delivered and expected requests, and buy outcomes rather than hours. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#audit-fee-negotiation); [FW](../../resources/secret-cfo/FRAMEWORKS.md#buying-professional-services-on-outcomes-not-hours))
- **Spend remediation where an opinion could change.** A score of 0 or 1 on opening balances, inventory or going concern outranks ten cosmetic items; triage items by the effect on the opinion and by the account's size against materiality. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#speed-read-of-an-account-set-four-steps); [FW](../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target))
- **Read the auditor's incentives, including independence.** A firm offering to prepare the books and audit them is selling fee growth, not assurance; keep a second firm warm and decide who inside the company owns the relationship. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#advisor-conflict-clearance-and-warm-bench); [FW](../../resources/secret-cfo/FRAMEWORKS.md#audit-relationship-rule))
- **Pre-mortem the report date.** Ask what a late report, a qualified opinion or going-concern language would trigger in the credit agreement and investor rights agreement; where the answer is a default or a reporting step-up, schedule the lender conversation at the readiness review, not after fieldwork. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line); [FW](../../resources/secret-cfo/FRAMEWORKS.md#refinancing-timing-and-readiness))

## When to use / when not

| Use | Route instead |
|---|---|
| "Do we need an audit?" "Review or audit?" | Fieldwork, adjustments, rep letter → `audit-close-out` |
| Auditor selection and RFP | Building or fixing controls → `internal-controls-design` |
| PBC list and timeline; first-year audit planning | Closing the books → `close-process-design`, `close:close` |
| Pre-audit readiness score | Sell-side QoE → `quality-of-earnings`; exit program → `exit-readiness-program` |
| Raise readiness (audited financials requested by investors) | Fundraise process → `equity-fundraising-playbook` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Every financing, equity, franchise, bonding, insurance and regulatory document with a financial-statement clause | Data room, counsel | Yes | STOP the assurance decision. List the documents; do not guess the requirement. |
| Prior financials and reports (compilation, review, audit), management letters | Prior firm | Yes if exist | State "no prior assurance"; plan for first-year audit. |
| Trial balance, GL, entity list, systems list | GL, `client-context-setup` | Yes | STOP the scorecard. |
| Risk-and-control matrix (RCM) | `internal-controls-design` | Yes for SAS 145 PBC | Build a seed RCM first; mark PBC "not control-linked". [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
| Planned events in 24 months (sale, institutional round, IPO) | CEO, board | Yes | Ask; drives the level and the auditor. |
| Auditor quotes | Firms | Optional | Use [H] ranges and label them. |

## Procedure

**Model routing:** document scanning for financial-statement clauses, PBC tracker generation from the RCM, date back-solving and fee-range lookup are mechanical (Haiku/script). Level choice, auditor scoring, readiness judgments and remediation priorities are top model.

1. **Read every contract for the financial-statement requirement and deadline.** Credit agreements (often audited, 90-120 days after year-end), investor rights agreements (annual audited statements within 90-120 days), franchise disclosure (FTC Franchise Rule: audited opening/most recent statements, phased for new franchisors), surety bonding (reviewed or audited for larger programs), ERISA 401(k) plans with 100 or more participants (separate plan audit; counting rules after SECURE 2.0: confirm with DOL), government contracts (DCAA, Single Audit for nonprofits), SBA loans (varies; confirm lender requirement), insurance and regulated industries. *Check:* a table of clause, section, requirement, deadline.
2. **Choose the cheapest level that satisfies all** (`references/assurance-and-auditor-selection.md`): preparation (none), compilation (AR-C 80, no assurance), review (AR-C 90, limited assurance), audit (AU-C, reasonable assurance); consider tax-basis/modified-cash audit (AU-C 800) if GAAP is not required. Then test the 24-month horizon: if a sale or institutional round is likely, avoid a first-year audit during the process. *Check:* a one-page assurance memo with user, requirement, level, cost range [H]. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
3. **Run the auditor selection** (RFP 10-12 weeks before the planning meeting): scope; long list of 4-6 firms (two local/regional, one mid-tier national); screen on industry (10+ clients in the NAICS), AICPA peer review result (pass, pass with deficiencies, fail), independence (AICPA ET 1.200 and nonattest limits), team continuity and busy-season capacity, technology. Weighted scorecard [H]: fee 25%, industry fit 20%, team/partner time 20%, responsiveness 15%, technology 10%, references 10%. Fee structure: fixed with overrun cap, rate card for out-of-scope, multi-year lock (increase ≤ 3-5%). *Check:* reference calls cover change orders, partner presence, adjustment surprises, management-letter tone.
4. **Engagement letter (AU-C 210) and predecessor communication (AU-C 510).** Management authorizes predecessor contact. *Check:* letter covers scope, responsibilities, fees, report dates, access, independence limits. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
5. **First-year specifics (AU-C 510).** If the prior year is unaudited, the auditor must obtain evidence that opening balances do not contain material misstatements: cash, AR, inventory (may need observation of current counts rolled back), fixed assets, liabilities, equity, deferred revenue. If it cannot be evidenced, expect a scope limitation on results of operations and cash flows (balance sheet opinion may stand). Mitigate: a two-year audit, or accept a limited P&L opinion. Expect 5-15 audit adjustments in year 1; more than 2% of pre-tax income net or any single adjustment above performance materiality indicates a control problem [H]. Equity roll-forward from inception, complete minutes, stock ledger tied to the cap table (Carta), prior tax filings, transition entries for ASC 842, 326, 606. *Check:* opening-balance evidence plan per account. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment; fasb.org not reachable from this environment]
6. **SAS 145 readiness package.** The auditor separately assesses inherent risk (spectrum of likelihood and magnitude) and control risk, identifies significant classes of transactions, balances and disclosures, and requires walkthroughs of revenue, procurement/payables, payroll, treasury, inventory, close/reporting and estimates. Controls evaluated for design and implementation: those over significant risks, journal entries, and where substantive testing alone cannot suffice. The IT environment: applications, databases, operating systems, networks; general IT controls (access, program change, IT operations). Prepare: process narratives and flowcharts (from the RCM), IT system inventory and user/admin access lists, MFA status, journal-entry listing with preparer/approver, SOC reports for key vendors, answers on management override and fraud (AU-C 240). Related: SAS 142 (audit evidence), SAS 143 (estimates, effective for periods ending on or after Dec 15, 2023), firm-level SQMS 1 (effective Dec 15, 2025, raises client-acceptance scrutiny): verify years with AICPA. *Check:* every RCM row marked significant-risk/JE/substantive-insufficient has an evidence file. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
7. **Generate the PBC list from the RCM** (`references/pbc-list.md`): each key control's evidence artifact becomes a PBC item with owner, due date, tie-out, and RCM ID. Add account-balance items not control-driven (confirmations, count sheets). Single tracker: item #, description, RCM ID, owner, due, delivered, auditor status (open/provided/follow-up), tie-out Y/N. Deliver in three tranches: A (30 days before year-end: TB, structure, policies), B (BD10-15: subledgers, bank recs, debt), C (rest by T+30). Rules: every schedule has a tie-out cell to the GL at USD 0 difference; PDF plus Excel; naming Section-Item-Description-Date; one contact; no raw system dumps without totals. *Check:* 100% of items have an owner; none lack a tie-out.
8. **Score readiness** with the 30-item scorecard, each item 0/1/2 (max 60): ≥ 48 ready; 36-47 remediate before fieldwork; < 36 postpone or stage. Items: TB ties to subledgers; bank recs; AR aging and allowance method; unrecorded-liabilities search; fixed-asset register; inventory support; deferred revenue; debt schedule to lender statements; lease register and 842; equity roll-forward; stock comp schedule; tax provision; payroll tie-out (941/W-3/GL); sales tax; related-party list; revenue memo; estimates memo; policy manual; JE listing with approvers; user access and change evidence; entity-level controls evidence; fraud inquiry readiness; legal letter list; subsequent-events process; going-concern assessment; draft statements with disclosure checklist; PBC owners named; shared portal; dates set; rep letter draft. *Check:* each score cites evidence.
9. **Timeline back-solved from the report date** (calendar-year audit; dates in the worked example): T-120 auditor engaged, PBC list received; T-90 to T-60 planning and walkthroughs, inventory observation plan; T-45 mock October close, memos drafted; year-end count and cutoff; T+30 audit-ready TB (BD10-15) and PBC A/B; T+30 to T+60 fieldwork (1-3 weeks) and confirmations; T+60 to T+75 draft statements, AJEs, rep letter; T+75 to T+90 report. If lender deadlines are 90-120 days, request an extension before the deadline, not after. *Check:* external deadline minus 2-4 weeks equals the fieldwork-complete date.
10. **Remediation plan** for every item scoring 0 or 1: owner, fix, date, cost. Escalate items affecting opinion (opening balances, inventory, going concern). *Check:* no 0-scored item without a date before fieldwork.

## Decision rules & thresholds

| Condition | Rule | Source |
|---|---|---|
| Lender, equity investor, franchisor, institutional buyer requires audit | Audit; do not accept a review | contract |
| Only internal use or small lender | Compilation or review | AR-C 80/90 [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
| Cash-basis client and lender accepts tax-basis | Tax-basis audit or review (AU-C 800) | AU-C 800 [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
| Readiness score < 36 of 60 | Stage fieldwork; do not start until remediated | [H] |
| 24-month sale or institutional round | Build to audit level now; avoid first-year audit mid-process | [H] |
| Year-1 audit adjustments > 2% of pre-tax income net, or single > performance materiality | Control deficiency flag | [H] |
| Auditor offers to prepare your books and audit | Independence red flag (ET 1.295) [unverified at primary source: AICPA Code of Professional Conduct (aicpa-cima.com) not reachable from this environment] | AICPA |
| Fee quote excludes first-year opening-balance work | Reject or re-quote | [H] |

Cost anchors (all [H] planning ranges from regional-firm practice and vendor pages, not authoritative; replace with actual quotes): compilation USD 3,000-10,000; review USD 12,000-35,000; audit USD 25,000-60,000 at USD 5-15M revenue, USD 50,000-120,000 at USD 15-50M, USD 100,000-250,000 at USD 50-100M or multi-entity/PE-backed/complex revenue; first-year audit +20-40%; review about 40-60% of audit; audit fee 0.5-1% of revenue at USD 10M, 0.2-0.5% at USD 50M. Vendor blog figures of USD 7,000-15,000 for under USD 5M revenue are lower than regional-firm pricing.

## Formulas

- Readiness score = Σ item scores (0-2) over 30 items; percent = score ÷ 60.
- First-year fee range = base range × (1 + 20% to 40%).
- Back-solved fieldwork start = report date − (fieldwork 1-3 weeks + 2-4 weeks draft/partner review).
- Tie-out difference per PBC schedule = schedule total − GL balance (must equal USD 0).

**Worked example** (USD, FYE 12/31/2027, revenue USD 20,000,000, first-year audit) [Calc]. Fee range for USD 15-50M revenue: 50,000-120,000; first-year uplift 20-40% gives **USD 60,000-168,000** [Est]. Back-solve dates: T-120 = 2027-09-02 (engagement letter signed, PBC list received); T-90 = 2027-10-02 (planning, walkthroughs); T-60 = 2027-11-01; T-45 = 2027-11-16 (mock October close); T+30 = 2028-01-30 (TB and tranche A/B); T+60 = 2028-02-29 (fieldwork complete); T+75 = 2028-03-15 (draft statements, rep letter); T+90 = 2028-03-30 (report; lender deadline 2028-04-29 at 120 days leaves 30 days of float). Readiness score: 18 items at 2, 8 at 1, 4 at 0 = 36 + 8 + 0 = **44 of 60 (73%)**: remediate before fieldwork; the four zero items (JE listing with approvers, user-access evidence, going-concern assessment, rep letter draft) get dates before 2027-11-16. For the 12/31/2026 year-end the T-120 date has passed (today is 2026-12-07): compress to engagement signing by 2026-12-31 and accept a longer first-year timeline.

**Timeline table** (calendar-year audit; offsets from year-end) [H, common firm practice]:

| Offset | Milestone | Owner | Evidence |
|---|---|---|---|
| T-120 | Auditor selected, engagement letter signed, PBC list received | CFO | Signed letter |
| T-90 to T-60 | Planning meeting, walkthroughs (revenue, P2P, payroll, treasury, close, JEs, IT), count plan | Controller | Narratives from RCM |
| T-45 | Mock October close; contract, lease, debt memos drafted | Controller | Memo log |
| T+0 | Inventory count observed; cutoff documents | Ops, controller | Count sheets |
| T+30 | Audit-ready TB (BD10-15); PBC tranches A and B | Controller | Tie-out cells |
| T+30 to T+60 | Fieldwork 1-3 weeks; confirmations; AJE list | Controller | Tracker |
| T+60 to T+75 | Draft statements, footnotes, rep letter | CFO | Disclosure checklist |
| T+75 to T+90 | Report issued | CFO | Report |
Fieldwork to report typically 3-6 weeks at USD 10-50M revenue; first year 6-10 weeks [H].

**SAS 145 evidence matrix** (what the auditor asks, where it comes from in the RCM): [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]

| Auditor request | RCM column | Artifact |
|---|---|---|
| Process walkthrough | Process, risk, control description | One-page narrative and flowchart |
| Significant risk controls | SAS 145 flag = SR | Control evidence file, design and implementation test [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
| Journal-entry controls | SAS 145 flag = JE | JE listing with preparer/approver, user list [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
| Where substantive testing alone is insufficient | SAS 145 flag = SI | Automated-control evidence plus ITGC support [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
| IT environment and general IT controls | ITGC dependency | Application inventory, access lists, change tickets, SOC reports |
| Management override and fraud inquiries | Fraud-risk row | Fraud assessment memo, whistleblower log |

## Deliverable

1. **Verdict first:** `Audit required (credit agreement §7.1 and investor rights agreement §4.2); readiness 44/60, remediate 4 zero-score items by 2027-11-16; first-year fee USD 60,000-168,000 [Est]; report 2028-03-30.`
2. Assurance-level memo (clause table, level, cost, horizon).
3. Auditor RFP package, weighted scorecard, reference-call notes, engagement-letter checklist.
4. Readiness scorecard with evidence cites and remediation plan.
5. PBC tracker generated from the RCM, three tranches, tie-out column; timeline Gantt.
6. **Not checked:** contracts not provided, prior-year workpapers, auditor independence confirmation, SAS 145 IT evidence not yet collected. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]

Everything is `proposed`; engagement letters are signed by management, not by this skill.

## Red flags

- PBC dump in the final week; no owner per item; schedules not tied to the GL.
- Draft statements not ready at fieldwork start; one person knows the GL.
- No JE listing with user IDs; unreconciled accounts; large post-year-end entries.
- Auditor with no industry experience, no partner on site, no peer review report.
- Lender covenants measured on pre-audit numbers; sudden auditor change mid-year.

## Common mistakes

- Choosing an audit when a review satisfies every contract, or a review when an investor clause requires an audit.
- Treating SAS 145 as an IT-only request; it asks for process narratives and risk-control linkage. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
- Building the PBC list from a generic template instead of from the RCM.
- Forgetting the 401(k) plan audit is separate.
- Quoting fee ranges without labeling them estimates.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| T-120 | Level decision, RFP, engagement | CFO; board/audit committee approves |
| Quarterly | Readiness rescore; RCM evidence check | Controller |
| T-45 to T+30 | PBC tranches | Controller owns tracker; item owners deliver |
| After report | Hand to `audit-close-out` | CFO |

## Sources

- AICPA AR-C 80, AR-C 90, AU-C 210, 240, 315 (revised by SAS 145, periods ending on or after Dec 15, 2023), 510, 800; SAS 142, 143; SQMS 1: verify effective dates with AICPA as of 2026-12-07. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
- AICPA Peer Review public file; AICPA ET 1.200, 1.295 [unverified at primary source: AICPA Code of Professional Conduct (aicpa-cima.com) not reachable from this environment].
- FTC Franchise Rule (16 CFR 436.5(u), Item 21, audited statements); ERISA plan audit waiver for plans with fewer than 100 participants (29 CFR 2520.104-46); the participant-counting rule (Form 5500 instructions, dol.gov) was not opened [unverified at primary source: dol.gov not reachable].
- Research: `research/01-accounting-audit-controls.md` §2.16-2.18. The research 30-point scorecard scored 0/1/2 per item, which maxes at 60; thresholds here are rescaled to 48 / 36.
