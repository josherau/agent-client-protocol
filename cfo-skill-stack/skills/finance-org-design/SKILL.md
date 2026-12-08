---
name: finance-org-design
description: >-
  Designs the finance team structure and hire sequence by revenue and complexity (outsourced bookkeeper to controller to
  full-time CFO), computes cost of finance as a percentage of revenue against benchmark ranges, writes role scorecards,
  backup matrix and hiring triggers, and decides controller vs CFO vs fractional. Use for "do I need a controller",
  "when do I hire a CFO", "finance team structure", "cost of finance", "org design", "who should approve what", "hiring
  plan for finance", "offshore AP". Not for fully loaded comp modeling (headcount-cost-modeling), approval matrices and
  segregation of duties (internal-controls-design), or engagement pricing (fractional-engagement-os).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, finance-health-diagnostic]
  feeds: [cfo-router, headcount-cost-modeling, internal-controls-design, close-process-design, strategic-plan-3yr]
---

# Finance Org Design

Produces the target finance structure for a company, the order in which to hire into it, and the cost-of-finance calculation that tests whether the current spend is sane. Audience: owner/CEO and board (budget and hires), controller/CFO (role scorecards), lender or auditor (who reviews what). Benchmarks for SMB are practitioner ranges [Est] with no authoritative published source; the large-company figures are labeled with their (paywalled, unverified) publishers.

Governing rule: **hire for control first, then capacity, then analytics.** A CFO hired before controller capability exists will do the controller's job.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to finance org design. No tax or pricing bullet: this skill sets structure and hiring order, not commercial terms.

- **Design the structure for the decisions the owner makes.** Start from which decisions (lender call, pricing, hiring, distributions) are waiting on finance and who makes them; a role that serves no decision is overhead however well benchmarked. Place the client on the maturity curve by where decisions are made, not by revenue. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#finance-maturity-framework-fmf))
- **Cost of finance is a cash line with a service-level pair.** Pair the percent-of-revenue figure with close days and post-close adjustments; a cheap function with late, restated numbers is under-invested, an expensive one with duplicated steps is process debt. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#finance-maturity-framework-fmf); [FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-finance-function-repair-while-running))
- **Hiring is a one-way-ish door; stage it on triggers.** A full-time CFO or a second controller is fixed cost that is far easier to add than remove. Write the metric trigger and a fractional or contract bridge for each hire, and revisit when the trigger is hit, not on the budget calendar. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#manual-to-managed-minimum-viable-finance-function-mvff))
- **Offshore or outsourced AP moves the control point.** The saving is real only if vendor-master changes and bank-detail callbacks stay with a named in-house approver; otherwise the approver owns an error they cannot see. Price the oversight hours into the comparison. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#offshore-accounting-talent); [FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response))
- **Role scorecards must not reward the wrong behaviour.** A controller scored only on close speed will push adjustments past BD5; pair speed with post-close adjustments and reconciliation completeness, and test each KPI for a causal line from the role's action. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Backup matrix tests survival without a hero.** For payroll, bank release and close, the real test is whether the backup has actually run the task in the last quarter; a named but untrained backup is a key-person risk reported as covered. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-control-environment))

## When to use / when not

| Use | Route instead |
|---|---|
| "Do we need a controller / full-time CFO?" | Cost of a specific hire (salary, taxes, benefits, recruiter) → `headcount-cost-modeling` |
| Designing roles, spans, backups, scorecards | Approval limits, SoD matrix → `internal-controls-design` |
| Cost of finance looks high | Selecting the systems that drive it → `finance-stack-selector` |
| Preparing a controller or CFO job spec and interview | Fractional scope and pricing → `fractional-engagement-os` |
| Succession or key-person risk found in the diagnostic | Offshore/outsourced AP controls → `payment-fraud-controls` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Revenue (TTM), entity count, currencies, headcount, growth plan | `CLIENT.md`, TB | Yes | STOP |
| Current finance roster: role, FTE, pay, tenure; outsourced fees; software; audit and tax fees | Payroll, AP | Yes | STOP for the cost-of-finance calculation; do not estimate fees |
| Activity inventory: tasks x hours x person (close, AP, AR, payroll, recs, reporting, tax coordination, audit) | Interviews, 2-week time sample | Yes | Build the sample; mark estimates `[Est]` |
| Diagnostic domains 1, 5, 10 | `finance-health-diagnostic` | Yes | Run lite |
| Planned events in 24 months (raise, debt > USD 5M, acquisitions, audit, exit) | Owner | Yes | Ask |

## Procedure

**Model routing:** Inventory consolidation, cost-of-finance arithmetic and the benchmark comparison are mechanical (Haiku/script). Structure choice, hire sequencing, scorecards and the controller-vs-CFO call are judgment (top model).

1. **Inventory finance work.** List every recurring finance activity with hours per month and who performs it (a 2-week sample or interviews). Include work done by the owner and by non-finance staff. *Check:* hours sum to a plausible total (within 15% of paid finance FTE hours plus outsourced hours); the remainder is the hidden finance cost.
2. **Compute cost of finance.** Formula below. Compare to the benchmark ranges. *Check:* every cost line ties to payroll or AP; the denominator is TTM revenue from the closed TB.
3. **Map activities to the target structure** from the role ladder (table below), using revenue and complexity. Add roles in this order: (1) control and close capacity (bookkeeper/staff accountant, controller), (2) transactional capacity (AP/AR/payroll), (3) analysis (FP&A), (4) leadership (CFO). *Check:* every activity has exactly one owner and one named backup.
4. **Controller vs CFO decision** using the rules below. A controller owns close, recs, audit liaison and the accounting team; a CFO owns capital, planning, lenders, board and strategy. *Check:* the decision cites at least two triggers with evidence.
5. **Design spans.** Controller to staff 1:5-8. A fractional CFO should not carry direct reports beyond the controller. *Check:* no manager over 8 reports; no single-threaded process.
6. **Role scorecards.** Each role has 3-5 outcome KPIs, for example controller: close by BD8, post-close adjustments < 2% of period revenue [Est target], PBC list produced in < 5 BD, all balance-sheet accounts reconciled by BD10; AP lead: invoice cycle time, duplicate payments = 0, vendor bank-change call-backs 100%; FP&A: forecast accuracy (MAPE) target set. *Check:* each KPI is in the KPI dictionary (`kpi-architecture`) with owner and source.
7. **Backup matrix.** For each critical task (payroll, bank release, close, tax deposits, AR), name primary, backup, and cross-training date; no task has a backup who is also its approver. *Check:* zero tasks with a single point of failure.
8. **Sourcing options.** Compare in-house, outsourced accounting, and offshore AP. Offshore or outsourced AP is commonly 40-60% cheaper [Est] but needs controls: vendor master changes by the client only, dual approval, call-back, positive pay (`payment-fraud-controls`). *Check:* controls listed before the savings are counted.
9. **Hiring plan with trigger metrics.** For each hire: trigger (metric and threshold), target start date, cost range, decision owner. Example triggers in Decision rules. *Check:* each hire has a measurable trigger, not a calendar date alone.
10. **Hiring scorecard** for a controller: technical (GAAP, multi-entity consolidation, revenue recognition), systems (ERP implementation), audit liaison, team leadership, communication. Interview exercise: reconcile a messy trial balance and explain an unexplained variance in 60 minutes; references from a prior CFO and auditor. *Check:* scoring rubric 1-5 per dimension with anchored examples.

### Role ladder [Est, practitioner consensus]

| Revenue / complexity | Typical finance structure |
|---|---|
| < USD 2M, single entity | Outsourced bookkeeper + CPA for tax |
| USD 2-5M | Outsourced accounting (monthly close) + fractional CFO advisory (4-10 h/month) |
| USD 5-15M | Staff accountant or AP/AR clerk + controller (outsourced or part-time) + fractional CFO (20-40 h/month) |
| USD 10-30M | Full-time controller (+ 1-3 AP/AR/payroll staff) + fractional CFO, or first full-time CFO if raising capital or doing M&A |
| USD 30-100M | Full-time CFO + controller + FP&A analyst + AP/AR/payroll team (4-8 FTE) |
| > USD 100M, multi-entity | CFO, VP Finance/controller, FP&A lead, tax lead, treasury, internal audit/controls, shared service center |

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Books close > BD10 repeatedly; > 2 entities or > 1 currency; audit or review required; revenue-recognition judgments; headcount > 50; owner approving every transaction | Hire or upgrade to a **controller** (any 2 true) |
| Raising institutional capital or debt > USD 5M; >= 2 acquisitions per year planned; board with outside directors; strategy and capital allocation needs > 20 hours/week; covenant complexity; exit within 24 months | Hire a **full-time CFO** (any 2 true) |
| CFO-level needs < 25 hours/week and no direct reports beyond the controller | Keep **fractional** |
| Cost of finance > 4% of revenue at > USD 10M revenue | Investigate duplication, manual processes, outside spend |
| Cost of finance < 1.5% at USD 5-30M revenue | Check for under-investment: unreviewed recs, missing controls, key-person risk |
| Single person holds payroll, bank release and reconciliation | Fix before any other hire (`internal-controls-design`) |
| Any hire proposed to remove review or controls to cut cost | Reject; remove duplication instead |
| Offshore AP proposed without vendor-master and call-back controls | Reject until controls exist |

Benchmark ranges (cost of finance as % of revenue): large-company median about 1%, top performers 0.6-0.8%, bottom quartile > 1.5%, and 40-65 finance FTE per USD 1B revenue [Est; APQC Open Standards Benchmarking, Hackett Group, Gartner finance staffing: paywalled, unverified; do not quote externally]. SMB at USD 5-30M revenue: 2-4%, outsourced plus fractional 1.5-3% [Est, practitioner; no published source].

### Secret CFO playbook additions
- **Place the client on the maturity curve first.** Stages: manual, managed, specialised, connected, integrated, across financial operations, accounting and reporting, FP&A, and strategic finance, with people, tools and data as the muscles; the weakest muscle caps growth and the stage is set by where decisions are made, not headcount. Most businesses can stop at specialised. Founder-run finance usually breaks somewhere around USD 1-3M revenue (author's estimate): build a minimum viable finance function, usually led by a fractional CFO. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#finance-maturity-framework-fmf), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#manual-to-managed-minimum-viable-finance-function-mvff)
- **Rebuild order.** Controllership, then FP&A, then strategic finance. Do not add heads to a broken process. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-finance-function-repair-while-running)
- **Five-bucket operating model.** Finance operations, business partnering, technical specialists, planning, leadership. Design the structure blind, then fit people; generalists in small teams, specialists in large; a business partner should spend about 90% of time with their function. Coordination load grows roughly with the square of team size. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#five-bucket-finance-operating-model), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#seven-principles-for-attracting-and-keeping-a-team)

## Formulas

- **Cost of finance** = (salaries + benefits + payroll taxes of finance staff + outsourced accounting fees + fractional CFO fees + finance software + audit/review/tax fees allocated to finance + share of owner/GM time spent on finance x loaded cost) / TTM revenue.
- **Span** = direct reports per manager.
- **Per-invoice AP cost** = (AP staff cost + AP software + payment fees) / invoices processed.
- **Hire trigger ratio** = actual metric / threshold (>= 1.0 triggers).

**Worked example** (USD 12.0M revenue, TTM FY26) [Calc]:

| Line | USD |
|---|---|
| Outsourced bookkeeper | 36,000 |
| Part-time controller | 48,000 |
| Fractional CFO: 30 h x 300 x 12 | 108,000 |
| Finance software | 18,000 |
| Audit/review/tax fees | 40,000 |
| **Total cost of finance** | **250,000** |
| % of revenue | 250,000 / 12,000,000 = **2.08%** |

2.08% is inside the 2-4% SMB range [Est]. Controller trigger: books close at BD13 (> BD10) and the client is moving to a reviewed statement (audit/review required) = 2 true, so upgrade the part-time controller to full-time: add about USD 70K [Est] and the ratio rises to (250,000 + 70,000 - 48,000) / 12,000,000 = 2.27%. The CFO stays fractional: 30 hours/month is about 7 hours/week, well under 25.

## Deliverable

1. **Verdict line:** `Cost of finance USD 250,000 = 2.08% of USD 12.0M revenue, FY26 TTM (inside the 2-4% SMB range [Est]). Upgrade controller to full-time (2 of 6 triggers true); keep CFO fractional.`
2. **Current vs target structure** (org chart and RACI by activity).
3. **Cost-of-finance table** and benchmark comparison with source and vintage per row.
4. **Role scorecards** (3-5 KPIs per role).
5. **Backup matrix.**
6. **Hiring plan** with trigger metrics, cost range, decision owner, date.
7. **Controller interview kit** (scorecard and exercise).
8. **Not checked:** benchmark figures not verified; hours inventory estimated.

Labeled `proposed`; no offers, no contracts.

## Red flags

- CFO hired before controller capability exists.
- All knowledge in one bookkeeper; no backup for payroll or bank release.
- Owner is the only approver and the only reviewer.
- Finance cost cut by removing review or controls.
- Cost of finance > 4% of revenue at > USD 10M with manual spreadsheets still primary.
- Offshore AP with no call-back and vendor-master separation.
- Controller with > 8 direct reports, or outsourced accountant performing both preparation and review.

## Common mistakes

- Benchmarking against large-company ratios (1%) for a USD 10M company.
- Counting only salaries; omitting owner time, software, audit and outsourced fees.
- Hiring analysts before the close is reliable.
- Promoting the bookkeeper to controller without a technical scorecard.
- Treating fractional CFO hours as a controller substitute.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Annual, with budget | Cost-of-finance calc and structure review | CFO; owner approves |
| At each hire trigger | Hire decision memo | CFO; owner/board |
| Semi-annual | Backup matrix and cross-training check | Controller |
| After a promotion or departure | Re-run backup matrix and SoD | CFO |

## Sources

- APQC Open Standards Benchmarking (finance): https://www.apqc.org/; The Hackett Group finance benchmarks: https://www.thehackettgroup.com; Gartner finance staffing research: https://www.gartner.com/en/finance. All paywalled; ranges `[Est]`, verify current before external use.
- COSO Internal Control - Integrated Framework (2013), control environment and segregation principles: https://www.coso.org.
- Practitioner ladder, triggers and SMB ranges: `research/06-strategic-cfo-holdco.md` §2.19 [Est].
