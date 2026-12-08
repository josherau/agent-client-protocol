---
name: operating-rhythm
description: >-
  Designs and installs the management operating rhythm: picks the system (EOS Level 10, OKRs, 4DX, Amazon-style WBR, or
  the flash report) by company size, then produces the cadence calendar (daily, weekly, monthly, quarterly, annual),
  the weekly one-page flash, scorecard, meeting agendas and a 12-week rollout. Use for "weekly flash", "set up a WBR",
  "EOS", "L10 meeting", "rocks", "OKRs", "monthly ops review", "QBR", "how should we run meetings", "operating cadence".
  Not for KPI selection (kpi-architecture), the board meeting itself (board-pack-builder), or the 13-week cash model
  (cash-flow-model-builder).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, kpi-architecture, cash-flow-model-builder, fpa-analyst]
  feeds: [cfo-router, board-pack-builder, fractional-engagement-os, finance-health-diagnostic, holdco-capital-allocation]
---

# Operating Rhythm

Produces the cadence by which a company reviews itself: what is looked at, by whom, how often, in what format, and what happens when a number is off. Audience: owner/CEO and the leadership team (the meetings), department heads (their scorecard slice), and the fractional CFO (the weekly flash and monthly package). For a holdco it adds a monthly portfolio WBR across operating companies.

Governing rule: **choose the lightest system that the company will actually run.** A system that dies in week 6 is worse than a flash report and a weekly call. Finance owns the numbers in every system; the CEO owns the meeting.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to management cadence. Lenses firing by default: people and incentives, cash and capital. No tax or pricing bullet: this skill sets cadence and ownership, not commercial terms.

- **Every meeting exists to make a decision.** Name the decision the weekly, monthly and quarterly sessions each make and who makes it; a meeting that only reads numbers is dropped, and the agenda opens with the red items and their written causes. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#the-8-rs-of-reporting-and-the-three-page-board-pack); [FW](../../resources/secret-cfo/FRAMEWORKS.md#what--why--so-what--now-what-commentary))
- **Weekly cash comes before weekly P&L.** The flash and the 13-week low point come first; the quarterly capital forum owns the larger decisions, so growth spend is not approved in a weekly ops meeting. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-operating-system-annual-to-daily-plus-crisis-switch); [FW](../../resources/secret-cfo/FRAMEWORKS.md#maintainable-free-cash-flow-mfcf-earn-vs-deploy))
- **Scorecards invite gaming; test them.** A weekly measurable that rolls into a bonus attracts period-end behaviour (customers asked to pay early on the measurement day); add an anti-gaming check and a counter-metric for each cash or speed measure. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Phase targets to the calendar.** Seasonal and lumpy metrics need monthly-phased targets so a red reading means performance, not timing; show YTD and rolling twelve months beside the week. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check))
- **Capacity is the limit on the rhythm.** Classify finance work as everyday, events, emergencies and evolution; when emergencies crowd out the everyday, cut meetings before cutting the close. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#monthly-cfo-calendar-design-weeks-1-5-magic-week))
- **Hold the rhythm without a hero.** The system survives if each role has a backup and a documented template; measure the rhythm itself (flash on time, actions closed) and reopen the design when it misses two periods. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid))

## When to use / when not

| Use | Route instead |
|---|---|
| No weekly or monthly management cadence; meetings are status readouts | Choosing which metrics → `kpi-architecture` |
| Installing the flash report and monthly package | Monthly package format → `advisory:management-report` |
| Holdco needs a monthly portfolio review | Keep/fix/sell logic → `holdco-capital-allocation` |
| Quarterly planning session design | 3-year plan content → `strategic-plan-3yr` |
| Board meeting prep | `board-pack-builder` |
| Weekly cash view | `cash-flow-model-builder`, `advisory:cashflow` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Headcount, number of functions, owner-led or professionally managed | `CLIENT.md`, org chart | Yes | STOP |
| KPI dictionary or at least a draft scorecard list | `kpi-architecture` | Yes | Run it first; do not invent measurables |
| Close calendar (BD by which actuals are final) | Controller, `close-process-design` | Yes | Ask; the monthly review cannot precede the close |
| Existing meetings (list, attendees, length) | Calendar export | Optional | Assume none; recommend an audit of the first 4 weeks |
| Data sources for flash (bank balances, AR/AP subledger, CRM, payroll calendar, backlog) | QBO/NetSuite, Mercury, CRM, Gusto | Yes | Mark each flash line `not yet measurable`; do not estimate |
| Existing system (EOS, OKR) and facilitator, if any | CEO | Optional | Default per the selection table |

## Procedure

**Model routing:** Flash assembly from bank/AR/AP pulls, scorecard refresh, RAG calculation and calendar generation are mechanical (script/Haiku, target <= 30 minutes once automated). System choice, agenda design, the anomaly commentary and the exceptions list are judgment (top model).

1. **Choose the system** using the table below. Headcount and culture decide, not preference. *Check:* the choice cites headcount, functions and the CEO's tolerance for ceremony.
2. **Define the scorecard** from `kpi-architecture`: 5-15 weekly measurables for the leadership team, each with owner, goal, actual, on/off track. Weekly numbers must be producible by Monday 09:00. *Check:* every measurable has a source and a named owner; any not producible weekly moves to the monthly review.
3. **Build the weekly flash** (Monday, one page, fits in a text message): cash (opening, receipts, disbursements, closing, 13-week low point date and amount vs minimum cash); sales (bookings/orders/billings WTD and MTD vs plan, pipeline coverage, new/lost customers); production/delivery (backlog, on-time %, utilization); collections (AR > 60 days, DSO, top 5 past due); payables/payroll (next payroll funded Y/N and date, critical vendor holds, large payments upcoming); people (headcount, open reqs); exceptions (3 items needing a decision this week). *Check:* the cash line ties to the bank balance as of Friday close within USD 1 and to the 13-week model's opening balance.
4. **Set the meeting calendar** (table below): fixed day and time, fixed attendees, agenda template, pre-read deadline, owner and scribe. *Check:* no meeting without an agenda template and a decision/action log.
5. **Install the anomaly rule.** Each metric owner annotates anomalies before the meeting ("the metric moved because..."); the meeting does not read numbers. React per `kpi-architecture` SPC rules (beyond +/-2 sigma or 3 consecutive weeks off trend). Misses create an action with owner and date in one log. *Check:* every red item has a written cause and an action before the meeting starts.
6. **Quarterly and annual sessions.** Quarterly (1 day): review rocks/OKRs, reset 90-day priorities, reforecast (`fpa-analyst`), tax-estimate check, KPI reset. Annual (2 days): next-year plan, budget (Oct-Dec; `annual-budget`), 3-year picture, accountability chart. *Check:* dates are on calendars 90 days ahead.
7. **Roll out in 12 weeks:** week 1-2 define the scorecard; week 3 first weekly meeting; week 4 set rocks/OKRs; week 8 first review of the process (is the meeting rated >= 8/10, are to-dos at 90%); week 12 retire and add measures. *Check:* week-8 and week-12 reviews held with the results written down.
8. **Holdco layer (if applicable).** Monthly portfolio WBR across operating companies: one page per company on the same template (cash, covenant headroom, KPI red/amber/green, rocks status, top 3 asks), plus a consolidated view. Chain to `holdco-capital-allocation` and `covenant-compliance-tracker`. *Check:* every opco reports in the same units and definitions.
9. **Measure the rhythm itself.** Track meeting rating, to-do completion, flash on-time rate, anomaly annotations present, actions closed within 7 days. *Check:* targets in Decision rules.

### System selection

| Headcount / profile | System | Why |
|---|---|---|
| < 15 employees | EOS-lite (scorecard + weekly L10 + quarterly rocks) or flash + 4DX | Minimal ceremony |
| 15-100, owner-led, USD 2-50M | **EOS** (Wickman, *Traction*, 2007) | Fits owner-led companies; clear weekly structure |
| > 100, or multi-function with alignment needs; outcome-based strategy | **OKRs** (Grove, *High Output Management*, 1983; Doerr, *Measure What Matters*, 2018) + WBR | Cross-team alignment |
| One or two stuck priorities in operations | **4DX** (McChesney, Covey, Huling, 2012) | WIG + lead measures + weekly commitments |
| Data-rich operating business, any size above 30 | **WBR** (Bryar and Carr, *Working Backwards*, 2021) | Metrics deck, anomaly ownership |
| Holdco | Monthly portfolio WBR across opcos | One format, comparable |

### Cadence calendar

| Cadence | Meeting | Length | Content |
|---|---|---|---|
| Daily, async | Cash/bank alerts, approvals queue | 10-15 min | Finance |
| Weekly Mon | Flash published | n/a | Section 3 |
| Weekly | L10 / WBR / WIG session | 90 min (L10), 60-90 min (WBR), 20-30 min (WIG) | See templates in `references/meeting-templates.md` |
| Monthly BD10-15 | Monthly performance review | 90 min | Package vs plan, flux (`advisory:flux`), forecast, 3 decisions |
| Quarterly | QBR / rocks session | 1 day | Review, reforecast, reset priorities |
| Annual | Planning | 2 days | Plan, budget, 3-year picture |

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| L10 meeting rating average < 8/10 over 4 weeks | Change the agenda or attendees; rating target >= 8 |
| To-do completion < 90% | Reduce to-dos per person; 90% is the EOS target (7-day items) |
| Rocks: 3-7 per person per quarter; binary done/not done | More than 7: cut. Company completion < 80% two quarters: scope less |
| OKR scoring | Stretch KR healthy at about 0.6-0.7; committed KR expected at 1.0; do not tie OKR score directly to compensation |
| WBR | One metrics deck, same format weekly; trailing 6-week weekly and trailing 12-month monthly charts with prior-year overlay; inputs get most time |
| WIG (4DX) | 1-2 per team, "from X to Y by when"; each person commits to 1-2 lead-measure actions weekly |
| Flash not delivered by Monday 12:00 | Process red; fix source feed |
| Red metric with no written cause before the meeting | Owner presents first; cause is the first agenda item |
| Metric added without removing/retiring one | Reject unless a definition owner conflict exists |
| Next payroll not funded (flash) | Same-day escalation to owner; `turnaround-cfo-playbook` if repeated |
| Weekly metric not producible by Monday 09:00 | Move to monthly |

### Secret CFO playbook additions
- **Cashflow accountability grid.** One named owner per cell (MFCF component by division, function or site); annual cash targets cascade into a monthly-phased target grid; a monthly performance grid shows variance, preferably YTD. Chase the red cells even when the total is ahead; variances that are favourable about 90% of the time mean the budget is soft. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid)
- **Weekly 13-week ritual.** Treasury owns the model, each input has exactly one owner, the whole team shares accuracy. If cash is in bonuses, add anti-gaming checks (customers paying early at period end, overdue payables at year end, the January unwind). (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#group-controls-cash-the-business-owns-cashflow)
- **Cash governance by cadence.** Weekly: 13-week as a scheduling tool. Monthly: MFCF review, a short board cash note (MFCF month and YTD, cash vs plan, timing vs real, one-off vs recurring) and one capital forum for capex, paid acquisition, R&D and dividends. Quarterly: the cash narrative and stable allocation rules. Crisis switch: daily bank visibility, 4-week daily forecast, central payment triage. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#cashflow-operating-system-annual-to-daily-plus-crisis-switch)
- **Monthly performance review roles.** CEO chairs; CFO challenges; the performance owner presents; a BU CFO or FP&A lead owns number integrity; a secretary logs actions. Hold it 3-5 days after accounts, use a mandated template (hero variances, bridges, risks and opportunities, KPIs), give every action one owner and a date, circulate actions the same day, meet in person at least quarterly. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#monthly-performance-review-mpr-design)
- **Four Es capacity check.** Classify finance work as Everyday, Events (raise, M&A, budget, system go-live), Emergencies (consequential and urgent) and Evolution. When emergencies crowd out Everyday and Evolution work, the team is in a doom loop: add temporary capacity (contract help, pause a project about three months) rather than turning monthly routines into weekly ones. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#the-four-es-operating-modes)

## Formulas

- **Scorecard status** = actual / plan (cost metrics inverted); green >= 100%, amber 90-99%, red < 90% [Est convention].
- **Meeting cost** = hours x attendees x loaded hourly rate x meetings per year.
- **To-do completion %** = completed to-dos / assigned to-dos (last 7 days).
- **Flash on-time rate** = flashes delivered by Monday 12:00 / weeks.
- **Rock completion %** = rocks done / rocks set.

**Worked example** (EOS, 8-person leadership team) [Calc]:

| Item | Value |
|---|---|
| L10 agenda minutes: Segue 5 + Scorecard 5 + Rocks 5 + Headlines 5 + To-dos 5 + IDS 60 + Conclude 5 | 90 min |
| Annual meeting cost: 1.5 h x 8 people x USD 75 x 52 | USD 46,800 |
| To-dos: 10 assigned, 9 done | 90.0% (at target) |
| Week-12 rocks: 28 set, 21 done | 75.0% (below 80%: reduce scope) |

The USD 46,800 is the price of the meeting; the test is whether decisions per meeting justify it (target: at least 2 IDS items solved per week).

## Deliverable

1. **Verdict line:** `EOS-lite fits (11 employees): weekly L10 Tuesday 09:00 (90 min), Monday flash by 12:00, quarterly rocks. Flash lines producible today: 9 of 12; 3 marked not yet measurable (backlog, on-time %, utilization).`
2. **Cadence calendar** (ICS or Sheet) with owners.
3. **Scorecard template** (measurable, owner, goal, actual, status, trend, annotation).
4. **Flash report template** (one page) and its source map.
5. **Meeting agenda templates** and the action/decision log.
6. **12-week rollout plan** with checkpoints.
7. **Holdco portfolio WBR template** (if applicable).
8. **Not checked:** data feeds not yet verified.

Labeled `proposed`. Figures in the flash follow house style; run `deliverable-tieout-review` on any flash that goes to a lender or investor.

## Red flags

- Meetings that read numbers aloud; no pre-read; no annotation.
- Scorecard with > 15 measurables or measurables nobody owns.
- Flash that does not tie to the bank or the 13-week model.
- Rocks and KPIs unrelated to the budget or board scorecard.
- Finance producing the numbers late (after BD12) so the monthly review argues about data.
- The CEO skipping the cadence; the meeting moved more than twice a month.
- OKR score tied directly to bonus.

## Common mistakes

- Installing EOS/OKRs at a 10-person company with full ceremony.
- Using the monthly review to do the weekly meeting's job.
- Adding metrics without retiring any.
- Mixing deep dives into the WBR; deep dives are scheduled separately.
- Letting the flash drift into a second management report.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Monday AM | Flash | Finance (fractional CFO/controller); CEO reads |
| Weekly | L10/WBR | CEO chairs; integrator/COO runs; finance supplies scorecard |
| Monthly BD10-15 | Performance review | CFO prepares; CEO chairs |
| Quarterly | Rocks/QBR | CEO; CFO supplies reforecast |
| Week 8 and 12 of rollout | Process review | CFO |

## Sources

- Wickman, *Traction* (2007): scorecard, rocks, Level 10 agenda.
- Grove, *High Output Management* (1983); Doerr, *Measure What Matters* (2018): OKR scoring conventions.
- McChesney, Covey, Huling, *The 4 Disciplines of Execution* (2012).
- Bryar and Carr, *Working Backwards* (2021): WBR conventions.
- Meeting rating (>= 8), to-do completion (90%) and rock limits are EOS conventions; the 80% rock-completion floor is a practitioner screen [Est].
- Research: `research/06-strategic-cfo-holdco.md` §2.11.
