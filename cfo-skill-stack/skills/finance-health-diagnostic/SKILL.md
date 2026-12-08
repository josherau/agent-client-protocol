---
name: finance-health-diagnostic
description: >-
  Scores a company's finance function on a 12-domain, 0-4 evidence-based rubric (Four Faces of the CFO rollup: Steward,
  Operator, Strategist, Catalyst), returns a 0-100 index, applies the steward gate (any 0 in close, cash, controls or tax
  triggers a 14-day remediation sprint and marks strategy work provisional), and writes the Day-30 diagnostic memo with
  first-5-fixes and a 30/60/90 plan. Use for "new client", "assess the finance function", "how healthy are the books",
  "CFO capability assessment", "maturity model", "first 90 days", "rescore this quarter". Not for the client profile file
  (client-context-setup), a close (close:close), or a board pack (board-pack-builder).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, close:intake, cash-flow-model-builder, advisory:flux]
  feeds: [cfo-router, fractional-engagement-os, finance-stack-selector, finance-org-design, internal-controls-design, close-process-design, turnaround-cfo-playbook]
---

# Finance Health Diagnostic

Produces a scored, evidence-cited assessment of a finance function and the sequenced plan that follows from it. Audience: the owner/CEO (decision on what to fix first), the engagement CFO (scope and hours), and the board or lender where a baseline is required. It absorbs the former CFO capability assessment: the 12 domains roll up to the Deloitte "Four Faces of the CFO" (Steward, Operator, Strategist, Catalyst) so the same score answers "where is the function weak" and "which face of the CFO job can the client afford yet".

The governing rule: **no score without evidence, and steward domains gate strategy.** `cfo-router` reads this skill's output to decide whether strategy work is provisional.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the finance health diagnostic. Lenses firing by default: cash and capital, risk and controls, people, stakeholders. No tax or pricing bullet: this skill scores the function and sequences repairs, it makes no commercial or tax-position decision.

- **Open with runway on usable cash.** The first number the owner needs is weeks of runway after restricted, trapped and float cash and the known payment obligations are removed, not the bank balance; lead the verdict with it, and let a short runway reorder every other finding. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cash-first-crisis-sequence))
- **Repair the stage the function is in, not the next one.** An index in the Foundation band means controllership before FP&A tooling and strategy; a planning package or dashboard bought on top of an unreconciled ledger scores as spend with no gain. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#manual-to-managed-minimum-viable-finance-function-mvff); [FW](../../resources/secret-cfo/FRAMEWORKS.md#inherited-finance-function-first-look-diagnostics))
- **Normalized EBITDA is where the owner's interest shows.** Each add-back needs evidence and a class (one-off, recurring, owner-discretionary); an item that appears in three consecutive periods is run-rate, and an add-back that cannot be supported stays out of the figure. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#refusing-fraudulent-addbacks); [FW](../../resources/secret-cfo/FRAMEWORKS.md#adjusted-ebitda-bridge-review-and-mfcf-build))
- **Rank the first five fixes by consequence, not by dollars.** Unpaid payroll tax deposits carry personal exposure for the owner and outrank larger efficiency items; order by liquidity, lender, audit and tax consequence, and let materiality exclude fixes that change no decision. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target); [FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing))
- **A flat re-score is a capacity or authority finding.** If 90 days of hours moves the index by less than the threshold, the constraint is the team's skills, time or the authority to change a process, so name which in the owner memo and do not re-run the same plan. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#strategy-fit-and-the-team-stage-gap); [FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-finance-function-repair-while-running))
- **Tell the owner the worst finding first, in writing.** Unpaid deposits, bank-detail changes without callback and a closed steward gate go to the owner with the facts, the exposure and the next action before the full report, not inside it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line))

## When to use / when not

| Use | Route instead |
|---|---|
| New client or newly acquired portfolio company, first 30 days | Creating `CLIENT.md` → `client-context-setup` (run first) |
| Quarterly re-score (track delta) | Executing the close → `close:close`, `close:intake` |
| "Is this function ready for a raise / audit / sale?" baseline | Audit-specific readiness plan → `audit-readiness`; exit plan → `exit-readiness-program` |
| 1-hour lite scan before scoping a proposal | Control design detail → `internal-controls-design` |
| Distress signals found (unpaid payroll tax, no cash visibility) | Triage → `turnaround-cfo-playbook` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| `clients/<client>/CLIENT.md` | `client-context-setup` | Yes | Run it, or ask the 5 intake questions: entity type, FYE, accounting basis, systems, lenders |
| Bank statements, last 12 months, all accounts | Bank / Mercury | Yes | STOP for domains 1, 2 (score = `NS`, not 0) |
| Accounting system read access (TB, GL, AR/AP aging, bank recs for last 3 months) | QBO / NetSuite / Xero / Intacct | Yes | STOP: domain 1 cannot be scored |
| Payroll register + last 4 quarters of 941s, state deposit confirmations | Gusto / ADP / EFTPS | Yes | Score domain 7 `NS`; flag as top risk |
| Debt agreements, cap table / operating agreement, insurance schedule | Data room | Yes for domains 11, 12 | Score `NS`; list as missing |
| Last 2 years of tax returns and filing calendar | CPA | Yes for domain 8 | Score `NS` |
| Org chart, last 3 board/lender packages, budget file, systems list, approval matrix | Client | Optional | Domains 3, 4, 5, 9, 10 score on observed evidence only; state so |

**`NS` (not scored) is not 0.** Missing is not zero. A function with any steward domain `NS` cannot receive an index; report "Index withheld: domains X not scored" and treat the gate as open (see Decision rules).

## Procedure

**Model routing:** Steps 1-3 (access inventory, evidence pulls, the mechanical tests in `references/evidence-tests.md`) are mechanical; delegate to a Haiku subagent or script writing `diagnostic_evidence.csv`. Scoring (step 4), the gate (5), EBITDA normalization judgment (7), and the memo (9) stay with the top model.

1. **Pre-engagement access (1-3 hours).** Obtain read-only access listed in Inputs. Never accept admin credentials into the working notes; log which user IDs were granted. *Check:* an access log with system, role, grantor, date.
2. **Cash first (Day 1-7).** Reconcile today's cash to bank for every account; build the opening 13-week view (route to `cash-flow-model-builder`); list every payment due in 30 days and every debt maturity or covenant test in 12 months; name the 3 numbers the owner checks daily. *Check:* GL cash minus bank = 0 after listing reconciling items by date and amount; unexplained difference is a finding, never a plug.
3. **Risk inventory (Day 1-7).** List bank signers, payroll/admin users, merchant accounts, cards, ACH limits. Confirm payroll tax deposits current (EFTPS and state). Unpaid trust-fund taxes create personal liability under IRC §6672 (trust fund recovery penalty). *Check:* every stale user listed; dual approval status recorded.
4. **Score each of the 12 domains 0-4 with evidence.** Rubric anchors (0, 2, 4) are in `references/rubric-12-domains.md`; levels: 0 absent, 1 ad hoc/person-dependent, 2 defined and repeatable but manual, 3 measured, reviewed on a calendar, owner named, 4 optimized and used in decisions. For each score record the evidence file and date and which Level-3 test items were met. A score of 3 or 4 requires *all* Level-3 tests; one failed test caps the domain at 2. *Check:* every score has an evidence reference or is `NS`; spot-check 3 scores by re-deriving them.
5. **Apply the steward gate.** Domains 1 (accounting integrity and close), 2 (cash and treasury), 5 (controls and fraud risk), 8 (tax and compliance). Any single 0 here triggers a **14-day remediation sprint** regardless of index, and all strategy outputs for the client (board strategy, capital allocation, M&A, pricing redesign, 3-year plan) are labeled **provisional** until the domain re-scores >= 2. This matches the `cfo-router` steward gate. The owner may override; record the override, the person, the date and the exposure accepted. *Check:* gate status printed as the first line of the memo.
6. **Books-quality test (Week 2).** Run the checks in `references/evidence-tests.md`: last 3 bank recs; AR/AP aging tie to GL; payroll liabilities tie to 941s; loan balances tie to lender statements; equity roll-forward; suspense/uncategorized balance and age; negative balances; round-dollar manual JEs in the last 5 days of any period; owner personal expenses; commingling. *Check:* each test returns pass / fail / NS with the dollar difference.
7. **P&L truth test and normalized EBITDA (Week 2-3).** Recut 12 months to a standard chart; compute normalized EBITDA with each add-back listed, evidenced and classed Supported / Reasonable / Unsupported (same taxonomy as `quality-of-earnings`). Unsupported add-backs are excluded from the headline. Compute gross margin by product/customer/location, DSO/DPO/DIO, top-1/5/10 customer concentration. *Check:* bridge from GAAP net income to normalized EBITDA foots to USD 1.
8. **Roll up to the Four Faces.** Face average = simple average of its domains (mapping in `references/rubric-12-domains.md`). A face averaging < 2.0 blocks investment in the next face: fix Steward before Strategist. *Check:* radar inputs equal the domain table.
9. **Write the Day-30 memo** (format in Deliverable) with the **first 5 fixes**, ranked by consequence order: liquidity, lender, audit, tax, then efficiency; each with owner, date, cost estimate and the domain score it should move. Plan Days 31-60 (structure) and 61-90 (strategize) using the table below. *Check:* every fix traces to a domain score <= 2 or a red flag.
10. **Re-score at Day 90 and quarterly.** Report delta by domain. *Check:* same evidence tests, same rubric version.

### 30/60/90 plan skeleton

| Window | Theme | Installed by end of window | Exit test |
|---|---|---|---|
| Days 1-30 | Stabilize and see | Cash reconciled, opening 13-week, access/dual approval, books-quality results, normalized EBITDA, memo | Memo delivered; sprint closed if gate triggered |
| Days 31-60 | Structure | Written close calendar BD1-BD10 (first on-time close by day 45), CoA/dimension cleanup, prior periods locked, weekly flash (`operating-rhythm`), approval matrix, covenant tracker (`covenant-compliance-tracker`), tax/compliance calendar (`entity-governance-calendar`, `tax-compliance-calendar`) | Close on time once; flash delivered 4 consecutive Mondays |
| Days 61-90 | Strategize | Driver-based forecast (`fpa-analyst`), first scenario set (`scenario-stress-test`), KPI dictionary (`kpi-architecture`), stack decision (`finance-stack-selector`), 12-month roadmap | Re-score index up >= 15 points or all steward domains >= 2 |

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Any domain 1, 2, 5 or 8 = 0 | 14-day remediation sprint; strategy outputs provisional; remediation skill first (see below) |
| Any domain 1, 2, 5 or 8 = `NS` | Gate open: index withheld; request missing inputs; strategy provisional |
| Index < 40 | Foundation: fix domains 1, 2, 5, 8; no strategy work |
| Index 40-59 | Compliance: install reporting and planning |
| Index 60-80 | Management: decision support and capital allocation |
| Index > 80 | Strategic |
| Face average < 2.0 | Blocks investment in the next face (Steward -> Operator -> Strategist -> Catalyst) |
| Unpaid payroll tax deposits found | Immediate: bring current, IRC §6672 exposure to owner in writing; route `payroll-tax-compliance` |
| GL cash vs bank unexplained > 0.5% of cash or > USD 5,000 | Stop other work until explained |
| Bank-detail changes without call-back verification found | `payment-fraud-controls` same week |
| Re-score delta < +10 index points after 90 days with hours spent | Escalate to the owner: constraint is capacity or authority, not skill |

Remediation sprint routing: domain 1 -> `close-process-design` and `close:*`; domain 2 -> `cash-flow-model-builder` then `treasury-investment-policy`; domain 5 -> `internal-controls-design`, `payment-fraud-controls`; domain 8 -> `tax-compliance-calendar`, `payroll-tax-compliance`, `tax-controversy-and-risk`.

Index bands and the gate are the author's synthesis [Est]; they are judgment thresholds and not a published standard. The Four Faces taxonomy is Deloitte's (see Sources).

## Formulas

- **Weighted index** = Sum(weight_i x score_i) / (4 x Sum(weight_i)) x 100 = weighted average x 25. Weights: domains 1, 2, 5, 8 = 3; domains 3, 4, 6, 7, 11 = 2; domains 9, 10, 12 = 1. Sum of weights = 25.
- **Face average** = mean of its domain scores (unweighted).
- **Delta** = index(t) - index(t-1).
- **Normalized EBITDA** = GAAP net income + interest + taxes + D&A + Supported add-backs + Reasonable add-backs (shown separately) ; Unsupported add-backs excluded.

**Worked example** (client with USD 14.2M revenue, FY26) [Calc]:

| Domain | Score | Weight | Weight x score |
|---|---|---|---|
| 1 Accounting & close | 2 | 3 | 6 |
| 2 Cash & treasury | 1 | 3 | 3 |
| 3 Reporting & KPIs | 2 | 2 | 4 |
| 4 Planning | 1 | 2 | 2 |
| 5 Controls | 2 | 3 | 6 |
| 6 Working capital | 2 | 2 | 4 |
| 7 Payroll & HR | 3 | 2 | 6 |
| 8 Tax & compliance | 2 | 3 | 6 |
| 9 Systems | 2 | 1 | 2 |
| 10 People | 1 | 1 | 1 |
| 11 Debt & lenders | 2 | 2 | 4 |
| 12 Governance | 2 | 1 | 2 |
| **Total** | | 25 | **46** |

Weighted average 46 / 25 = 1.84; index = 1.84 x 25 = **46.0 -> Compliance band**. No steward domain is 0, so the gate is closed; Steward face = (2 + 1 + 2 + 2 + 2) / 5 = 1.80 (< 2.0, blocks Strategist-face spend); Strategist = (1 + 2) / 2 = 1.50. If domain 2 had scored 0 (no cash forecast and owner learns of shortfalls from the bank), the index would be 43.0 and the gate would open: 14-day sprint, strategy provisional.

## Deliverable

Day-30 Diagnostic Memo, 4-6 pages, conclusion first:

1. **Verdict line:** `Index 46.0/100 (Compliance), FY26. Steward gate: closed. Cash runway 11 weeks [Calc]. Top risks: no weekly cash forecast, planning static, 3 unreconciled accounts.`
2. **Executive finding** (one paragraph: runway, quality of the numbers, top 3 risks).
3. **Scorecard table:** domain | weight | score | evidence ref (file, date) | Level-3 tests failed.
4. **Four Faces radar inputs** and the face-blocking rule result.
5. **Normalized EBITDA bridge** with each add-back classed Supported / Reasonable / Unsupported.
6. **Cash and covenant view** (13-week low point, covenant map status from `covenant-compliance-tracker`).
7. **First 5 fixes:** owner, date, cost, target domain score.
8. **Decisions needed from the owner** and any gate override record.
9. **60/90-day plan.**
10. **Not scored / Not checked:** every `NS` domain and untested item, named.

Files: `Finance-Health-Diagnostic-<client>-<date>.docx` (memo), `diagnostic_scorecard.xlsx` (formulas, not hardcoded totals), `diagnostic_evidence.csv`. All labeled `proposed` until the owner accepts. House style applies (currency, units, period; `[Data]`/`[Calc]`/`[Est]`). Run `deliverable-tieout-review` before the memo goes to a lender or board.

## Red flags

- Unfiled payroll tax returns; deposits missed (IRC §6672 exposure).
- Bank balance differs from GL by an unexplained amount; accounts nobody reconciles.
- Owner loans without notes; commingled personal and business accounts.
- Revenue booked at invoice date while AR > 90 days is rising.
- Sales tax collected but not remitted.
- Round-dollar manual JEs in the last 5 days of a period; vendor bank-detail changes without verification.
- Payroll ghost-employee test hits (employee with no I-9, no 941 wages, or a bank account shared with a vendor).
- "CFO" role is 80% close and AP; nobody owns forecast accuracy.

## Common mistakes

- Scoring on interview answers instead of artifacts. No file, no score.
- Treating `NS` as 0 or as 2. Missing is missing.
- Promising forecasts before the books are reliable; changing systems before fixing process (`finance-stack-selector` rule).
- Scope creep into bookkeeping; the diagnostic describes, `close:*` fixes.
- Letting a strong index mask a steward 0. The gate is domain-level, not index-level.
- Re-scoring with a different rubric version; log the rubric version on every score.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Day 1-30 of engagement | Full diagnostic and memo | Engagement CFO prepares; owner/CEO accepts |
| Day 90 | Re-score and readout | CFO; owner |
| Quarterly | Re-score; deltas to board summary annually | CFO |
| Event (raise, audit, acquisition, new lender) | Targeted re-score of affected domains | CFO |

## Sources

- Deloitte, "The Four Faces of the CFO" (Deloitte CFO Program, 2013): Steward, Operator, Strategist, Catalyst; https://www2.deloitte.com (search title). Taxonomy only; no survey statistics quoted.
- IRC §6672(a) (trust fund recovery penalty equal to the total amount of tax not collected or paid over): Office of the Law Revision Counsel, 26 U.S.C. §6672.
- COSO, Internal Control - Integrated Framework (2013): https://www.coso.org (domain 5 anchors).
- AFP Treasury competency model for treasury rows: https://www.afponline.org.
- Rubric, weights, bands and gate thresholds: author synthesis from `research/06-strategic-cfo-holdco.md` §2.1-2.2 [Est]; the router gate is defined in `skills/cfo-router/SKILL.md`.
