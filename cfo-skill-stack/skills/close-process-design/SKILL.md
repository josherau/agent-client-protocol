---
name: close-process-design
description: >-
  Designs the month-end and year-end close for a US private company: business-day calendar, task owners, materiality-
  scaled review thresholds, reconciliation risk-ratings, manual JE rules, close KPIs and a days-to-close improvement
  plan benchmarked against APQC data with its vintage. Execution routes to the existing close:* skills. Use when a
  user says "design our close", "close calendar", "faster close", "days to close", "review thresholds", "flux
  threshold", "recon risk rating", "manual JE policy", or the close runs on heroics. Not for running a close
  (close:close, close:prep, close:review, small-business:close-month) or journal entries (close:je).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, accounting-foundation-setup, close:close-setup]
  feeds: [close:close, close:reconcile, close:review, close:adjust, internal-controls-design, audit-readiness, board-pack-builder, covenant-compliance-tracker]
---

# Close Process Design

Produces the design that the close skills execute against: calendar by business day (BD), owner per task, review and flux thresholds sized to materiality, reconciliation risk-ratings that set frequency and reviewer, manual-JE rules, a close KPI tracker and a plan to shorten the cycle. Audience: controller, CFO, auditor (thresholds must not be looser than the auditor's), lender (package dates).

Principle: **design once, execute monthly.** This skill never runs a close, posts an entry or signs a reconciliation. It hands `close:close-setup` the profile, thresholds and calendar, and `close:close` runs them.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to close design. No tax or pricing bullet: this skill sets process, not commercial terms.

- **Design back from the decision the numbers feed.** The binding date is the earliest external use (lender certificate, board pack, owner distribution decision), not a benchmark; a BD5 close nobody reads until BD15 buys nothing. Ask who decides what on these numbers, and when, before setting the target. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#management-accounts-eleven-principles); [FW](../../resources/secret-cfo/FRAMEWORKS.md#quarterly-versus-monthly-close))
- **Materiality decides where precision goes.** Spend reviewer hours where an error could change a reader's decision; below clearly trivial, accept the estimate and move on. A day saved on Low-rated accounts is worth more than a perfect prepaid schedule. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target))
- **Balance sheet first, then P&L, then cash flow.** Sequence BD2–BD4 so every High account is reconciled before flux starts; a P&L variance explained on an unreconciled balance sheet is a guess. Reconciling items are signals about source data, not plugs. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accountant-in-chief-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#year-end-as-a-bigger-month-end))
- **Flux must say timing or performance.** Each flux explanation states whether the variance is timing (accrual, cutoff, reversal) or performance, and one-off or recurring; a "one-off" in three consecutive months is reclassified as run-rate in the review notes. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor))
- **Named owners, and the approver owns the error.** One preparer and one reviewer per task and per High account, by name. Whoever approves manual JEs up to performance materiality ÷ 4 owns the error just under that limit; set the limit with that in mind. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response); [FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-control-environment))
- **Remove dwell time before adding people or software.** Most delay sits between steps; move work outside the close window (accruals forward, cutoff a day early) and fix the process before sizing the team. Pair days-to-close with post-BD5 adjustments: a faster close with more than 3 late adjustments is not faster. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#faster-close-smed-and-dwell-time); [FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-finance-function-repair-while-running))

## When to use / when not

| Use | Route instead |
|---|---|
| New close calendar, new owner map, or a close that takes > BD10 | Run the close → `close:close`, `close:prep`, `close:review`, `close:deliver` |
| Setting flux, recon, JE-approval thresholds | Close profile interview → `close:close-setup` (reuse these outputs) |
| Reconciliation risk-rating and frequency | Doing reconciliations → `close:reconcile`; transactions → `close:categorize` |
| Days-to-close benchmark and improvement plan | Flux analysis itself → `advisory:flux`, `finance:variance-analysis` |
| Close design before an audit | Audit PBC → `audit-readiness`; control evidence → `internal-controls-design` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Revenue, total assets, pre-tax income (3 years) | Financials | Yes | STOP: thresholds cannot be sized. |
| Auditor planning materiality, if known | Auditor, prior audit file | Optional | Use 0.5-1% revenue as [Est]; label it. |
| Entity list, systems, current close timeline and last 3 closes' days and adjustment counts | Controller, close logs | Yes for improvement plan | Deliver design only; mark baseline "not measured". |
| Lender package and covenant dates; board dates; audit deadline | Credit agreement, board calendar | Yes | STOP the calendar back-solve; list the dates missing. |
| Staff and roles (preparer, reviewer) | Org chart | Yes | Ask; SoD cannot be checked without it. |
| Recon inventory with balances | GL, `close:reconcile` | Yes for risk-rating | Rate on account type only; flag balance-size factor unscored. |

## Procedure

**Model routing:** threshold arithmetic, recon-score tables, KPI computation and calendar formatting are mechanical (script/Haiku). Target selection, risk judgments, role assignment and the improvement plan are top model.

1. **Baseline.** Record the last 3 closes: days to final statements (BD and calendar), post-BD5 adjustments, reconciling items > 60 days, % reconciliations on time, manual JE % of count, restatements. *Check:* each metric has a source (close log, GL query) or is marked "not measured".
2. **Back-solve the calendar from the hard dates.** Lender package due date, board pack, covenant certificate, tax and audit milestones. Latest final-close day = earliest external deadline − review buffer (3 BD board, 5 BD lender certificate). *Check:* every external deadline appears with its buffer.
3. **Set the target** by size [H, practitioner]: under USD 10M revenue BD8; USD 10-30M BD6-7; USD 30-100M multi-entity BD5-6 flash and BD8 final package; hard close by BD10. Compare to benchmarks in `references/close-benchmarks.md` using the exact measure definition and vintage. *Check:* the benchmark cited states calendar vs business days and the year.
4. **Build the BD calendar** (`references/close-calendar-template.md`): BD-5 accrual confirmations and cutoff notices; BD-1 IC confirmations; BD0 billing lock and bank feeds final; BD1 cash/card categorization, payroll, subledgers closed; BD2 high-risk bank/card reconciliations, IC matrix, rev-rec waterfall tied; BD3 recurring JEs (accruals, prepaids, depreciation, leases, stock comp, tax); BD4 balance-sheet reconciliations complete with reviewer sign-off, first-pass flux; BD5 statements drafted, flash KPIs; BD6-7 CFO review and final adjustments; BD8-10 board and lender packages and covenant calc; quarterly +3 BD, year-end per audit plan. *Check:* each task has one owner, one reviewer, a BD due date, and the system of record.
5. **Size materiality.** Planning materiality (AU-C 320 convention): 0.5-1% of revenue, or 1-2% of total assets, or 5% of pre-tax income (3-year average if volatile). Performance materiality 50-75% of planning. Clearly trivial 3-5% of planning. *Check:* client thresholds are no looser than the auditor's; record the basis chosen and why. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
6. **Set review thresholds.**
   - Flux: flag when variance ≥ greater of USD X and Y%, X = performance materiality ÷ 12 rounded down, Y = 10% revenue/COGS, 15-20% opex lines; balance sheet: ≥ greater of 10% and X.
   - Manual JE second-person approval above performance materiality ÷ 4; all non-routine, top-side, post-close, round-dollar, revenue/cash/equity and by-executive JEs reviewed regardless of amount (AU-C 240 JE criteria). [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
   - Reconciliation tolerances: cash USD 0 unreconciled; AR/AP subledger to control USD 0; other accounts ≤ clearly trivial; items > 30 days escalated; > 60 days write off or act.
   *Check:* every threshold is a number in USD or %, with the formula that produced it.
7. **Risk-rate every balance-sheet account** (score 0-3 on each of: balance size vs materiality, volume, complexity/estimates, fraud susceptibility, error history; ≥ 10 High, 6-9 Medium, < 6 Low). High: monthly by BD4, independent reviewer with evidence. Medium: monthly or quarterly, reviewer samples. Low: quarterly or annual, self-review with annual spot check. Always High: cash, merchant clearing, AR, AP, deferred revenue, payroll and tax liabilities, debt, intercompany, equity, suspense. *Check:* the register lists account, score by factor, rating, frequency, preparer, reviewer.
8. **Assign owners and segregate.** Preparer ≠ poster ≠ reviewer for High accounts; backup per task; map to `internal-controls-design` RCM IDs. *Check:* no task where preparer and reviewer are the same person without a compensating control.
9. **Improvement plan** (when baseline > target): pick the top 3 bottlenecks by days lost (late subledger close, manual accruals, intercompany, late billing lock, review rework); for each: fix, owner, expected days saved, date. Typical levers: billing lock BD0, recurring-JE templates, bank-feed rules, standing accrual register, close checklist in a tracker, earlier IC confirmation. *Check:* expected days saved sum to the gap; no lever without an owner.
10. **KPI tracker** per close: days to close (target by size), post-close adjustments after BD5 < 3, reconciling items > 60 days = 0, recons on time ≥ 95%, manual JE % < 15%, restatements 0, unreconciled difference USD 0 for High accounts [H]. *Check:* KPIs recompute from logs.
11. **Hand-off** to `close:close-setup` (profile, thresholds, calendar) and `finance:close-management` if used. Label all output `proposed` until the controller approves. *Check:* handoff table lists each field passed.
12. **Annual re-set** after the audit and whenever revenue changes ≥ 25%: re-size thresholds, re-rate accounts, reset targets. *Check:* thresholds sheet shows revision date.

## Decision rules & thresholds

| Condition | Rule | Source |
|---|---|---|
| > 20% of reconciling items older than 90 days | Red; escalate | [H] |
| Recon prepared and reviewed by the same person (High account) | Finding; need compensating review | COSO principle 10-12 |
| > 5 post-BD5 adjustments in a month | Close design review | [H] |
| Close finishing by weekend work every month | Re-baseline the calendar | [H] |
| Thresholds unchanged after revenue ≥ 25% change | Re-size | [H] |
| Aggregate unreconciled High-account difference > clearly trivial | No sign-off; fix before BD5 | [H] |
| Final close later than lender certificate date minus 5 BD | Move calendar or ask lender in advance | credit agreement |

Benchmarks (vintage matters; full table `references/close-benchmarks.md`):

| Measure | Value | Source and vintage |
|---|---|---|
| Median monthly close, calendar days to consolidated statements | 6.4 | APQC via CFO.com, c.2018, about 2,300 organizations [unverified at primary source: APQC benchmark detail is members-only] |
| Top quartile | ≤ 4.8 days | same |
| Bottom quartile | ≥ 10 days | same |
| Alternative claim: median 6, top performers ≤ 5, bottom ≥ 10 | 6 / 5 / 10 | R&G Group citing APQC, more than 10,000 organizations, vintage unconfirmed [secondary] [unverified at primary source: APQC benchmark detail is members-only] |
APQC's current pages are members-only; benchmark against peers by size and industry and quote the exact measure. [unverified at primary source: APQC benchmark detail is members-only]

### Secret CFO playbook additions
- **Close-day target and balance-sheet-first sequence.** Aim to close by working day 8 and discuss performance by day 10, using materiality to decide where precision is needed. Year-end is a bigger month-end: agree risky balance-sheet judgments with auditors early in Q4, solve balance sheet, then P&L, then cash flow, keep a preparer/reviewer grid by account, and treat reconciling items as source-data signals. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#close-speed-target), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#year-end-as-a-bigger-month-end)

## Formulas

- Planning materiality = revenue × 0.5-1% (or assets × 1-2%, or pre-tax income × 5%); performance = 50-75% × planning; clearly trivial = 3-5% × planning.
- Flux threshold X = performance materiality ÷ 12; manual JE threshold = performance materiality ÷ 4.
- Recon risk score = sum of five factor scores (0-3 each); High ≥ 10.
- Days-to-close gap = baseline BD − target BD = Σ expected days saved per lever.

**Worked example** (USD, revenue USD 20,000,000; baseline close BD12) [Calc]:

| Item | Formula | USD |
|---|---|---|
| Planning materiality (0.75% revenue, auditor range 0.5-1%) | 20,000,000 × 0.75% | 150,000 |
| Performance materiality (50%) | 150,000 × 50% | 75,000 |
| Clearly trivial (5% of planning) | 150,000 × 5% | 7,500 |
| Monthly flux floor X | 75,000 ÷ 12 | 6,250 (flag ≥ greater of 6,250 and 10%) |
| Manual JE second approval | 75,000 ÷ 4 | 18,750 |

Recon rating: AR scores size 3, volume 3, complexity 2, fraud 2, history 1 = 11 → High, monthly by BD4. Prepaids 1+1+1+0+1 = 4 → Low, quarterly. Accrued liabilities 2+1+2+1+1 = 7 → Medium. Target for USD 10-30M revenue is BD6-7; baseline BD12; gap 5 BD; levers: billing lock at BD0 (1.5 BD), recurring-JE templates (1.5), standing accrual register (1), bank-feed rules (1) = 5.0 BD [Est].

**Risk-rating to cadence** (applies to every balance-sheet account):

| Rating | Score | Frequency | Preparer / reviewer | Evidence |
|---|---|---|---|---|
| High | ≥ 10 | Monthly by BD4 | Different people; reviewer signs | Third-party document, tie-out to GL, aged reconciling items |
| Medium | 6-9 | Monthly or quarterly | Preparer; reviewer samples | Schedule and tie-out |
| Low | < 6 | Quarterly or annual | Self-review, annual spot check | Schedule |

## Deliverable

1. **Verdict first:** `Close for FY27 designed to BD7 final from BD12; planning materiality USD 150,000 [Est, 0.75% of revenue]; 31 accounts rated (9 High, 12 Medium, 10 Low); 4 levers close the 5-day gap.`
2. Close calendar (xlsx Gantt) with BD, task, owner, reviewer, system, dependency.
3. Thresholds sheet (materiality basis and all derived thresholds with formulas).
4. Risk-rating register; manual-JE and reconciliation policy one-pager.
5. KPI tracker template; improvement plan with owners and dates.
6. Hand-off table to `close:close-setup`.
7. **Not checked:** auditor's actual materiality; baseline metrics not measured; roles not confirmed.

## Red flags

- More than 20% of recon items older than 90 days; recons signed by the person who posts.
- Thresholds not updated after revenue doubled; heroics every month.
- Manual JE rate above 15% with no approval workflow.
- Close targets below the lender or audit deadline minus buffer.
- Benchmarks quoted without definition (calendar vs business days) or year.

## Common mistakes

- Treating the APQC median as a target for a 3-person finance team without adjusting for size and systems. [unverified at primary source: APQC benchmark detail is members-only]
- Setting flux thresholds looser than the auditor's materiality.
- Rating accounts once and never again after system or volume changes.
- Designing a calendar that ignores intercompany and billing-system lock timing.
- Mixing calendar days (APQC) with business days (internal targets) in one chart. [unverified at primary source: APQC benchmark detail is members-only]

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Annual, after audit | Re-size thresholds, re-rate accounts, reset targets | Controller prepares; CFO approves |
| Monthly | KPI tracker update | Controller |
| Quarterly | Calendar +3 BD for tax/audit adjustments; improvement plan status | Controller; CFO |
| Event (system change, acquisition, revenue ±25%) | Re-baseline | CFO |

## Sources

- AU-C 320 (materiality), AU-C 240 (journal entry testing), AU-C 450 (misstatements): verify current as of 2026-12-07. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
- APQC "Cycle time in days to complete the monthly consolidated financial statements" (apqc.org open standards measure; members-only detail); CFO.com "Metric of the Month: cycle time for monthly close" (2018); R&G Group "How long should month-end close take?" (secondary, vintage unconfirmed). [unverified at primary source: APQC benchmark detail is members-only]
- COSO Internal Control - Integrated Framework (2013), principles 10-12, 16.
- Research: `research/01-accounting-audit-controls.md` §2.15; `research/00-ecosystem.md` §5.2 (close timeline references in secondary skills are unsourced; validated here against APQC-type benchmarks). [unverified at primary source: APQC benchmark detail is members-only]
