---
name: reporting-package-system
description: >-
  Runs the CFO-level reporting operating system across audiences: who gets what (owner/CEO, management team, board,
  lenders, investors/LPs, holdco roll-up), on which cadence and due day after close, with which KPIs and who signs off.
  Sets the commentary standard, routes each deliverable to the right builder by brand (Closed by Five clients to
  cb5-client-report; Koen Advisors clients to advisory:management-report, dashboard or flux, then advisory:brand last),
  gates everything through tie-out, and keeps the per-client reporting calendar and version log. Use for "reporting
  calendar", "what do we send whom", "monthly package", "which report does this client get", "dashboard or PDF or flux",
  "set up reporting". Not for building the board deck, lender package or investor update themselves.
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, kpi-architecture, operating-rhythm, board-pack-builder, investor-update-writer, lender-reporting-package, holdco-consolidation-pack, deliverable-tieout-review, close:close, anthropic-skills:cb5-client-report, advisory:management-report, advisory:dashboard, advisory:flux, advisory:brand]
  feeds: [cfo-router, fractional-engagement-os, board-pack-builder, lender-reporting-package, investor-update-writer, cfo-benchmarking]
---

# Reporting Package System

Produces the reporting operating system for a client or holdco: an audience matrix (what each reader gets, when, with which metrics, signed by whom), one KPI pack definition per audience, a commentary standard, a brand-and-builder route for every deliverable, a tie-out gate, a per-client reporting calendar, and a version log. Audience: the fractional CFO running several clients, the owner/CEO, and every downstream reader (board, lender, investor, holdco). It is an orchestrator. It never computes a figure that a builder skill owns, and it never builds the artifact itself.

Governing rules: **one close, one set of numbers, many audiences.** Every audience's package draws from the same locked close and the same KPI dictionary; a figure that differs between the owner pack, the board deck and the lender package is a defect, not a presentation choice. **Nothing is sent by this stack.** The user reviews and sends.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the reporting system. No tax or pricing bullet: this skill sets what each reader gets and when, not commercial terms.

- **Each pack leads with the decision it supports.** The board pack opens on the decisions needed, the lender pack on headroom against defined terms, the investor update on cash and runway; a pack with no decision at the front is read and filed. Before adding a page, name the reader's action it changes. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#the-8-rs-of-reporting-and-the-three-page-board-pack))
- **Cash comes before profit on the page order.** For lender, investor and owner packs, put the 13-week position and runway ahead of the P&L; profit explains the past, while the cash page is where the next decision sits. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#monthly-cash-note-and-mbr-lite); [FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast))
- **Same word, one number, one bridge.** Covenant EBITDA, board Adjusted EBITDA and the investor figure differ for good reasons; publish them with a bridge between them so no reader sees two EBITDAs as a contradiction, and keep the holdco perimeter the same as the covenant's. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reporting-for-public-investors-versus-internal-metrics); [FW](../../resources/secret-cfo/FRAMEWORKS.md#management-accounts-eleven-principles))
- **Pair every KPI with its counter-metric.** Days-to-close alone pays for late adjustments, DSO alone for aggressive collections that raise disputes, and gross margin alone for under-booked costs; each pack row names its owner and the metric that catches the cheat. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#kpi-chain-reaction-system); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Spend commentary at the margins.** Write prose only where a variance clears the threshold and could change a decision; classify the rest in one line. Fifteen explained small lines teach readers to skip the one that matters. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#report-at-the-margins-and-carve-up-variances); [FW](../../resources/secret-cfo/FRAMEWORKS.md#drill-for-the-oil-rule-of-three-and-variance-classification))
- **Retire a pack that triggers no action.** At the quarterly health check, count actions each pack produced over the last three cycles; a pack with none is merged or cut, and the trigger is written in the calendar. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#monthly-performance-review-mpr-design); [FW](../../resources/secret-cfo/FRAMEWORKS.md#forecast-purpose-test-default-to-no-re-forecast))

## When to use / when not

| Use | Route instead |
|---|---|
| Setting up or auditing what a client receives each month, quarter, year | Building the board deck, pre-read, resolutions → `board-pack-builder` |
| "Which report does this client get: dashboard, PDF pack or flux memo?" | Building the lender package or certificate → `lender-reporting-package`, `covenant-compliance-tracker` |
| Reporting calendar across clients and due days after close | Writing the investor email → `investor-update-writer` |
| Brand routing (Closed by Five vs Koen Advisors vs board/lender/investor) | Multi-entity eliminations and NCI → `holdco-consolidation-pack` |
| Commentary standard and reporting-quality review | Choosing KPIs and definitions → `kpi-architecture` |
| Version control and distribution rules | Meeting cadence and the weekly flash → `operating-rhythm` |
| Multi-domain or unclear request | Front door → `cfo-router` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Client context: entity list, FYE, basis, materiality, approvers, lenders, investors, brand affiliation (`closed_by_five`, `koen_advisors`, `own_firm`) | `clients/<client>/CLIENT.md` | Yes | STOP; run `client-context-setup`. Brand cannot be inferred. |
| Close status and locked date for the period (books closed through, BD of lock) | `close:close`, `close:deliver` | Yes | STOP; never plan a send date on an open period. State which close step is open. |
| Audience list: who reads what, with contractual or governance deadlines (credit agreement reporting article, shareholders' agreement information rights, board calendar) | Credit agreement, side letters, minute book | Yes per audience | Mark that audience "not scheduled, contract not provided". Do not assume a deadline. |
| KPI dictionary and scorecard | `kpi-architecture` | Yes for KPI packs | Run `kpi-architecture`; do not list metrics from memory. |
| Statements with prior period and prior year (monthly columns) | QBO, NetSuite, Xero, Kick, Mercury Books | Yes | STOP and list the missing months. |
| Budget and latest forecast | `fpa-analyst`, `annual-budget` | For board, lender, investor | Deliver actuals-only; mark "Forecast not produced". |
| Prior package versions and send log | Client folder | Yes after period 1 | Treat as version 1; note that prior-send consistency was not checked. |

## Procedure

**Model routing:** Calendar generation, due-date arithmetic, version-log upkeep, metric pulls and the red-flag scan are mechanical (script or Haiku subagent writing to disk). Audience design, the dashboard/PDF/flux call, commentary, the release memo and every external-facing sentence are judgment (top model). Builder skills carry their own routing.

1. **Load context and lock the period.** Read `CLIENT.md`. Confirm entity, period, basis (cash or accrual), books-closed date, brand affiliation. *Check:* all five stated on the first line of the plan; period is closed or the plan says "preliminary, not for external send".
2. **Build the audience matrix** from the table below, then delete rows the client does not have and add contractual rows (lender deadlines, information rights). *Check:* each retained audience has cadence, due BD, owner of the content, signer and builder skill; contractual deadlines cite the clause.
3. **Convert due days to dates** for the next 12 months using the client's Business Day definition (federal holidays excluded by default). Set the internal date at least 5 calendar days inside any contractual date. *Check:* every row has an internal date earlier than its external date; any impossible row is flagged "Process red" 10 or more days out.
4. **Define one KPI pack per audience** from the `kpi-architecture` dictionary (table below). *Check:* every metric in every pack exists in the dictionary with one definition; metrics shared across packs show the same value at the same rounding.
5. **Route each deliverable to its builder** using the brand routing table. For Closed by Five clients use `anthropic-skills:cb5-client-report` and nothing else for the monthly client PDF. For Koen Advisors clients choose among `advisory:management-report`, `advisory:dashboard`, `advisory:flux` using the format rules, generate every artifact first, then run `advisory:brand` once, last, over the set. *Check:* the plan names the builder for each deliverable and the brand step is last.
6. **Pull once.** The close figures are pulled once into a shared scratch set (entity, period, comparison, basis, closed-through date, dimensions carried by the books) and every builder reads from it. *Check:* the same four labels (entity, period, basis, closed-through date) appear in every artifact header or footnote.
7. **Write commentary to the standard** (below) for every deliverable that carries prose. *Check:* each variance line leads with number and driver; every driver is split volume / price / mix / FX where the data allows; policy and timing effects are flagged separately from performance.
8. **Tie-out gate.** Run `deliverable-tieout-review` in a fresh context on every external deliverable and on any internal one likely to be forwarded. Apply the cross-audience check: the same metric and period must agree across the set to the displayed rounding. A `FAIL` blocks release. *Check:* verdict line recorded in the release memo with figures checked and the Not-checked list.
9. **Stage the release.** Write the release memo (what, to whom, version, tie-out verdict, who signs, open items). Label the package `proposed`. The user reviews; the user or the named signer sends. *Check:* no tool call, draft or script in this chain sends, posts or shares externally.
10. **Log and version.** Record version, date, builder, tie-out verdict, reviewer, sent date and recipient list in the send log. Any figure that changes after send is issued as a new version with a restatement note. *Check:* the log has one row per audience per period; no file was overwritten.
11. **Quarterly health check.** Run the reporting-quality red-flag scan (below), refresh the calendar, and confirm brand, deadlines and recipient lists against `CLIENT.md`. *Check:* findings recorded using the finding schema in STANDARDS.md.

### Audience matrix

Due day is business days (BD) after month-end close of the period reported. Defaults are practitioner conventions `[Est]`; the credit agreement, shareholders' agreement and bylaws override them.

| Audience | Cadence | Due (BD after period end) | Content | Builder | Signs off / sends |
|---|---|---|---|---|---|
| Owner/CEO | Monthly; flash weekly (Mon) | Monthly pack BD10; flash Mon 12:00 | Profitability summary, 12-month trends, cash, statements, 3-5 ranked insights, decisions needed | Closed by Five: `anthropic-skills:cb5-client-report`. Koen: `advisory:management-report` plus `advisory:dashboard`. Own firm: same engines, own brand. | CFO reviews; user sends |
| Management team | Weekly flash; monthly performance review | Flash Mon 12:00; review BD10-15 | Department scorecard slice, anomalies annotated, forecast, 3 decisions | `operating-rhythm` (flash, scorecard); `advisory:flux` for flagged lines | CFO prepares; CEO chairs |
| Board | Quarterly meeting; monthly written update | Pack to directors T-5 business days before meeting; monthly update BD12-15 | Decisions page, scorecard of 8-15, financial summary, forecast bridge, covenant table, risks | `board-pack-builder` | CFO builds; CEO approves and releases; chair called first on bad news |
| Lenders | Monthly or quarterly per agreement; annual | Monthly internal BD15 draft, BD20 delivery, at least 5 calendar days before the contractual date; quarterly certificate drafted at least 5 days early | Statements, agings, covenant workbook, certificate, BBC, 13-week forecast, debt schedule, cover memo | `lender-reporting-package` (consumes `covenant-compliance-tracker`, `abl-borrowing-base`) | Controller prepares; CFO reviews; Responsible Officer certifies and sends |
| Investors / LPs | Monthly or quarterly | BD10-15 on a fixed day each month | 6-10 fixed metric rows, wins, misses, cash and runway, asks, one-page financials | `investor-update-writer` | CFO reviews; CEO sends after bad-news calls |
| Holdco roll-up | Monthly | Opco closes BD8; consolidation BD12-15; portfolio WBR after | Consolidated statements, consolidating columns, IC matrix, NCI, one page per opco on one template | `holdco-consolidation-pack`; `operating-rhythm` (portfolio WBR) | Controller; CFO; auditor concurrence annually |

The board, lender and investor deliverables are never produced by the advisory or Closed by Five engines. They have their own skills because they carry governance, covenant or securities-sensitive content.

### KPI packs (definitions come from `kpi-architecture`)

| Audience | Pack size | Contents | Rule |
|---|---|---|---|
| Owner/CEO | Dashboard five plus 3-5 ranked insights | Growth, margin, cash, customer, people: one metric each | Same five every month; change only through the dictionary change log |
| Management team | 5-15 weekly measurables per leadership team; 3-7 per department | Layer 2 drivers and Layer 3 inputs, owner named, RAG against plan | A metric without an owner is not published |
| Board | 8-15 | North star on top, outcomes and drivers, actual vs plan vs prior year, RAG, trend | Definition changes footnoted with first date and prior periods restated |
| Lenders | As defined in the agreement | Defined terms only (Covenant EBITDA, Funded Debt, Fixed Charges) | Never substitute management EBITDA; show the bridge to GAAP net income |
| Investors / LPs | 6-10 rows, same every period | Revenue or ARR, gross margin %, EBITDA or net burn, cash, runway, headcount, 2-4 operating KPIs | Row set equals last period's; diff the lists before sending |
| Holdco | One template for every opco | Cash, covenant headroom, KPI RAG, rocks status, top 3 asks, plus consolidated view | Same units and definitions across opcos |

### Brand routing

| Client or audience | Builder | Notes |
|---|---|---|
| Closed by Five client, monthly report | `anthropic-skills:cb5-client-report` | One branded PDF from Kick or Mercury Books exports with monthly columns (13-24 months P&L and balance sheet). Normalization warnings (net income mismatch, balance sheet out of balance) must be cleared before anything is sent. Notes and discussion points are written by us; the engine's automatic commentary is acceptable for a draft only. Never send directly. |
| Closed by Five client, a requested dashboard, flux or benchmark | Not offered by cb5-client-report | Say so; if the client is also on the advisory plugin, route as Koen below, or deliver the analysis as an internal memo. |
| Koen Advisors / advisory client, monthly or quarterly financials | `advisory:management-report` (statement lines over time, PDF) | Engine bakes in the brand; the PDF takes no `theme.py` pass. Its sentences still follow the `advisory:brand` copy rules. |
| Koen client, explore the business (locations, products, customers, vendors) | `advisory:dashboard` (segments at a point in time, HTML) | Four hero tiles, no prose on the page; insights travel in the message. |
| Koen client, why a line moved | `advisory:flux` (HTML variance report that ties out) | Confirm the materiality threshold before computing. |
| Koen client, a mix of the above | `advisory:advisory` front door, or run the skills in order | One artifact per turn; the same pull for all; `advisory:brand` last over every HTML artifact and workbook, never fused into a build. |
| Board | `board-pack-builder` | Brand applied to the deck per client template; tie-out mandatory. |
| Lender | `lender-reporting-package` | Lender's form controls; no brand pass changes a number. |
| Investor / LP | `investor-update-writer` | Email plus one-page financials; counsel screens forward-looking language. |
| Holdco | `holdco-consolidation-pack` | Consolidated pack feeds board and lender; perimeter must match the covenant definition. |
| External benchmark in any artifact | `cfo-benchmarking` then `advisory:benchmark` | External figures enter only through a labeled reference set; no other skill sources one. |

Copy rules for Koen artifacts (`advisory:brand`): no em or en dashes, no semicolons, no emoji, sentence case, the plain word (profit, top customers, cash available), percentages to one decimal. These apply to Koen deliverables, not to this stack's internal memos.

### Format decision: dashboard, PDF pack or flux memo

| Situation | Deliver | Reason |
|---|---|---|
| Client needs a closed, filed record sent every month; accountant, bank or board will file it | PDF pack (`advisory:management-report` or `anthropic-skills:cb5-client-report`) | Statement lines over time; a record, not an argument |
| Owner asks "where do we make and lose money" and the books tag location, department, project, product or party | Dashboard (`advisory:dashboard`) | Segments at a point in time; ships a dimension only at or above about 40% coverage |
| Books carry no dimensions (a bare P&L) | PDF pack; dashboard shorter and P&L-only if asked | Do not build empty cards |
| Any P&L or balance sheet row moved by more than 10% and more than about 1% of period revenue vs comparison | Flux memo (`advisory:flux`) for that row, attached to or following the pack | Variance needs evidence, classification and tie-out |
| Same variance two periods running, or a covenant or board-level swing | Flux plus a line in the board or lender cover memo | Recurrence is a finding |
| Cash is the question | `cash-flow-model-builder` or `advisory:cashflow`, not a report | Forward, weekly, driver-based |
| Client wants both the filed record and exploration | PDF pack first, then dashboard second turn | Same pull; one artifact per turn |
| Closed by Five client | cb5 PDF only | The engine carries its own waterfall, scorecard and statements |

## Commentary standard

Every sentence of commentary in every deliverable follows this order: **number, then driver, then effect type, then action.**

1. **Lead with the figure and the comparison.** `Revenue USD 1.242M vs USD 1.300M prior year, -USD 58K / -4.5%, Oct FY26.`
2. **Split the driver** into volume, price, mix and FX where quantity and rate data exist; show operands. Volume = (current quantity - comparison quantity) x comparison rate; price = (current rate - comparison rate) x current quantity; mix is the remainder; isolate FX only with supplied rates. The effects re-sum to the total variance.
3. **Flag the effect type** separately from performance: `[timing]` (shifts between periods that reverse), `[policy]` (an accounting policy or estimate change, ASC 250 context), `[one-time]`, `[run-rate]`, `[reclass]`.
4. **Quantify the underlying figure** when timing or policy is present: reported variance, less the timing or policy effect, equals underlying variance.
5. **One action or owner per material variance.** If none exists, say "no action; explained".
6. **Threshold:** comment where the variance is at least 10% and above the client's dollar threshold in `CLIENT.md`; if none, use the lesser of USD 50,000 or 0.5% of revenue (the `board-pack-builder` default `[Est]`). Where `advisory:flux` runs, its confirmed threshold governs.
7. **Percent rules:** suppress a percentage when the base is zero, negative or near zero, the move crosses zero, or the magnitude exceeds 300%; print the absolute change and the reason. Margin and ratio moves are in percentage points.
8. **Provenance tags** `[Data]`, `[Calc]`, `[Est]` in tie-out and workpapers; externally branded text may carry them as footnotes per client preference.
9. **Non-GAAP and defined terms** are labeled and reconciled to GAAP; the same term never carries two values across audiences (convention modeled on SEC Regulation G, 17 CFR Part 244 (§244.100(a)), which binds public registrants only (§244.101(c)); verify current).

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Period not closed or lock date missing | Package is "preliminary, not for external send"; no external date set |
| Tie-out verdict FAIL, or CONDITIONAL without disclosure | Release blocked; fix and re-run in a fresh context |
| Same metric and period differs across two audiences | Block both; resolve to source before either goes out |
| Internal date not at least 5 calendar days inside a contractual date | Flag "Process red"; escalate 10 or more days out |
| Variance at least 10% and above dollar threshold | Commentary required; route the row to `advisory:flux` where the client is on the advisory plugin |
| Dimension coverage below about 40% | No dimensional cut; name the cleanup that unlocks it |
| Definition change in a KPI | Restate prior periods; footnote the first date; log it |
| Closed by Five client with normalization warnings open | Do not build or hand over; clear mapping warnings first |
| Figure changes after send | New version, restatement note, recipients informed by the sender |
| Bad news (covenant Alert or Breach, runway down 2 or more months, loss of a customer above 10% of revenue) | Calls before documents: chair, lender, lead investor; documents follow |
| Recipient not on the approved list or information rights | Remove; never widen a list for convenience |
| Deliverable asked to be sent by this stack | Decline; stage `proposed` for the user |
| Three consecutive late or day-of-deadline lender packages | Reset the calendar; move close earlier or cut package scope |

## Formulas

- **Internal due date** = contractual date - 5 calendar days, moved back to the prior Business Day.
- **Due date from close** = month-end + n Business Days (client calendar, holidays excluded).
- **On-time rate** = packages delivered by internal date / packages due, trailing 12 months. Target 100% for lender and board, at least 90% for others `[Est]`.
- **Days to deliver** = delivered date - period end date (calendar), tracked per audience.
- **Variance** $ = current - comparison; % = $ / |comparison|.
- **Price-volume split**: volume = (Q1 - Q0) x P0; price = (P1 - P0) x Q1; mix = remainder when several products; total = R1 - R0.
- **Underlying variance** = reported variance - timing effect - policy effect - one-time items.
- **Tie-out coverage** = figures re-derived / figures in deliverable; below 100% requires a Not-checked entry for each gap.

**Worked example 1: calendar, October 2026 close** (federal holidays 2026-11-11 and 2026-11-26 excluded) [Calc]:

| Item | BD | Date |
|---|---|---|
| Close complete (internal target) | BD8 | Thu 2026-11-12 |
| Owner pack due | BD10 | Mon 2026-11-16 |
| Holdco consolidation | BD12 | Wed 2026-11-18 |
| Lender draft | BD15 | Mon 2026-11-23 |
| Lender delivery | BD20 | Tue 2026-12-01 |
| Contractual lender deadline 2026-12-10 less 5 days | n/a | 2026-12-05 (Sat), moved back to Fri 2026-12-04, so BD20 on 12-01 clears it by 3 days |

**Worked example 2: commentary** (single product, Oct FY26, USD) [Calc]. Prior year 10,000 units x USD 130 = USD 1,300,000. Current 9,200 units x USD 135 = USD 1,242,000. Variance -USD 58,000 (-4.46%). Volume = (9,200 - 10,000) x 130 = -USD 104,000. Price = (135 - 130) x 9,200 = +USD 46,000. Sum = -USD 58,000. Mix = 0 (one product); FX = none. USD 40,000 of the volume shortfall is an invoice that slipped to November `[timing]`, so underlying volume is -USD 64,000 and underlying revenue variance is -USD 18,000.

Written: `Revenue USD 1.242M vs USD 1.300M prior year, -USD 58K / -4.5%, Oct FY26: volume -USD 104K (USD 40K is a slipped invoice, timing; underlying volume -USD 64K), price +USD 46K. Action: confirm November billing, owner: AR lead.`

## Deliverable

1. **Verdict line first:** `Reporting plan, Acme Corp, FY26: 5 audiences, 12-month calendar built, Oct FY26 package staged (owner, board update, lender BD20); tie-out PASS 138 of 141 figures; nothing sent.`
2. **Audience matrix** for the client: audience | cadence | due BD | internal date | external date | builder | signer | status.
3. **12-month reporting calendar** per client (and a portfolio view across clients) with Process-red flags.
4. **KPI pack per audience** referencing the dictionary entries.
5. **Format decision record** (dashboard / PDF / flux) with the rule that decided it.
6. **Commentary** for each deliverable, in the standard's order.
7. **Release memo:** version, tie-out verdict, reviewer, signer, open items, recipient list; label `proposed`.
8. **Send log and version log** (one row per audience per period).
9. **Not checked:** contracts not provided, forecast absent, dimensions below coverage.

Detail templates live in `references/calendar-and-version-templates.md`. House style applies: conclusion first, currency/units/period on every figure, derived calculations shown.

## Red flags

Reporting-quality red flags a lender, director, investor or auditor will catch:

- The same metric differs between owner pack, board deck and lender package, or a defined term (EBITDA) carries two values with no bridge.
- Row sets or definitions change between periods with no restatement; the investor table loses a row when the number worsens.
- A package built on an unclosed period, or YTD columns that do not match the elapsed fiscal months.
- Variances above threshold with no driver, or drivers stated as the account name rather than evidence.
- Timing or policy effects reported as performance (a slipped invoice described as lost demand).
- Percent changes printed on near-zero or sign-crossing bases.
- A dashboard with empty or sparse dimensional cards; a PDF pack carrying dimensional cuts.
- A Closed by Five report handed over with open normalization warnings; a Koen artifact that skipped the brand pass or was branded before the last artifact existed.
- Lender package delivered on the deadline day three periods running; no internal buffer.
- Recipients beyond information rights; a draft sent "to review" that is later treated as final.
- Estimates not labeled; external benchmarks without source and vintage.
- A file overwritten rather than versioned; no send log.

## Common mistakes

- Treating the board deck, lender package and owner pack as three analyses instead of three views of one close.
- Letting each builder re-pull data, so one report says USD 4,205,000 and the next USD 4,204,880.
- Choosing the format by habit: a dashboard for a client who needs a filed record, or a PDF for a client asking where money is lost.
- Building the advisory artifacts one by one and branding each as it finishes; brand runs once, last, over the set.
- Writing commentary that restates the table instead of giving driver and action.
- Skipping tie-out on "internal" reports that get forwarded.
- Hardcoding a due day instead of reading the agreement.
- Using management EBITDA in a lender document.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Client onboarding | Audience matrix, calendar, KPI packs, brand route | CFO; client approves |
| Weekly (Mon) | Flash | Finance prepares; CEO reads |
| Monthly BD8 to BD20 | Close lock, pack builds, tie-out, release memo, send log | Controller prepares; CFO reviews; named signer sends |
| Quarterly | Board pack cycle, lender certificate, health check and red-flag scan | CFO |
| Annually (December) | Calendar for next year, recipient and information-rights review, KPI dictionary review | CFO with counsel; CEO approves |
| On amendment, new lender, new investor, brand change | Rebuild matrix and calendar | CFO |

## Sources

- STANDARDS.md (house style, guardrails) and the skills named above: `kpi-architecture`, `operating-rhythm`, `board-pack-builder`, `investor-update-writer`, `lender-reporting-package`, `holdco-consolidation-pack`, `deliverable-tieout-review`.
- Advisory plugin skills `advisory:advisory`, `management-report`, `dashboard`, `flux`, `brand` (format distinctions, one artifact per turn, brand last, copy rules); `anthropic-skills:cb5-client-report` (engine, normalization checks, Kick/Mercury Books exports).
- FASB ASC 250 (accounting changes) for policy-effect flags; SEC Regulation G, 17 CFR Part 244, §244.100(a), §244.101(c) (non-GAAP labeling convention; public registrants only). Verify current as of 2026-12-08.
- Due days, BD conventions and the KPI pack sizes are practitioner conventions `[Est]` inherited from the skills above; contracts override.
