---
name: board-pack-builder
description: >-
  Builds the board package and runs board governance: decisions-first deck, pre-read memo, draft resolutions, action
  tracker, minutes outline, audit committee charter and annual agenda, and the annual governance calendar. Chains to
  fpa-analyst (forecast), advisory:flux (variances), covenant-compliance-tracker (debt tables), and deliverable-tieout-review
  (mandatory before send). Use for "board deck", "board pack", "pre-read", "board meeting prep", "audit committee",
  "board minutes outline", "governance calendar", "resolutions", "what should the board see". Not for the investor
  update (investor-update-writer), final legal drafting of minutes or consents (corporate-legal:board-minutes,
  corporate-legal:written-consent), or the monthly management report (advisory:management-report).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, kpi-architecture, fpa-analyst, advisory:flux, covenant-compliance-tracker, deliverable-tieout-review, close:close]
  feeds: [cfo-router, investor-update-writer, operating-rhythm, entity-governance-calendar, audit-readiness]
---

# Board Pack Builder

Produces the board package for a private company (or holdco board) and the governance machinery around it: decisions requested up front, a scorecard that ties to the financial statements, covenant status, forecast bridge, the pre-read memo, draft resolutions, and an action tracker; plus the annual board calendar, audit committee charter and agenda, and a minutes outline. Audience: directors and investors (decide), lenders (copies of covenant tables), the auditor (committee communications). It absorbs board-governance-cadence.

Governing rules: **the meeting is for discussion and decisions, not for reading**; **no number reaches a director that has not been tied out**; **bad news goes to the chair by phone before the package**. Legal drafting of minutes and consents is routed to `corporate-legal:board-minutes` and `corporate-legal:written-consent`; this skill owns calendar, agenda, content and tie-out.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to board reporting. No tax or pricing bullet: this skill reports and tees up decisions, it does not make commercial ones.

- **Match each decision to the body that can take it.** The decisions page names, per resolution, whether it sits with management under the delegation of authority, the board, a committee or the stockholders, so the resolution is drafted for the right approving body and no director votes on something outside their remit. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#delegation-of-authority-doa-and-board-decision-hygiene); [FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda))
- **Same numbers, same time, for board and lender.** The covenant table that goes to directors is the one the lender receives, on the same day; before it circulates, tell the chair and any director who would be surprised, then lock the figures. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line); [FW](../../resources/secret-cfo/FRAMEWORKS.md#shareholder-types-and-communication-principles))
- **Variance commentary says timing or performance, and when it reverses.** A "timing" explanation names the month the effect unwinds; a one-off that appears a third time is shown as run-rate in the next pack. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf))
- **Put cash beside every profit line the board sees.** EBITDA and net income sit next to cash conversion, the 13-week low point and the 18-month downside liquidity position, so a profitable quarter that consumed cash does not read as good news. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#mfcf-conversion-ratios); [FW](../../resources/secret-cfo/FRAMEWORKS.md#liquidity-sizing-the-18--95-rule-and-armageddon-buffer))
- **Show the forecast with its breakpoint.** Directors approve a budget or amendment on the base case plus a reasonable worst case and the revenue or margin level at which a covenant or the cash floor breaks, with the trigger that would bring the question back to the board. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor); [FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))
- **Every KPI has a named owner and passes the perverse-metric test.** Before a metric appears on the scorecard, check it is controllable by its owner and that hitting it the wrong way (pulling revenue forward, deferring spend) would show up elsewhere in the pack. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-heading-kpi-selection); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))

## When to use / when not

| Use | Route instead |
|---|---|
| Quarterly or monthly board package | Investor update letter → `investor-update-writer` |
| Pre-read memo, resolutions list, action tracker | Final minutes wording, consents → `corporate-legal:board-minutes`, `corporate-legal:written-consent` |
| Audit committee setup and agenda | Auditor selection, PBC, SAS 145 timeline → `audit-readiness` |
| Annual governance calendar | Filings, franchise tax, registered agent → `entity-governance-calendar` |
| Debt table in the pack | Covenant calculations → `covenant-compliance-tracker` |
| Variances > 10% need explanations | Flux investigation → `advisory:flux`, `finance:variance-analysis` |
| Raise: data-room financials | `equity-fundraising-playbook` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Closed financials for the period (P&L, BS, CF) and a close status | `close:close` / `close:deliver` | Yes | STOP; do not build on an open period. Label any preliminary figure `[Est]` only with CFO consent |
| Budget and current forecast | `fpa-analyst`, `annual-budget` | Yes | STOP for forecast pages; deliver actuals-only and list "Forecast not produced" |
| KPI scorecard definitions and actuals | `kpi-architecture` | Yes | Run it; do not invent KPIs |
| Covenant table (if debt) | `covenant-compliance-tracker` | Yes if debt | STOP the covenant page |
| Prior package, prior minutes, open action items | Board portal / minute book | Yes | Ask; mark action status unknown |
| Director list, committee structure, charter, meeting date | `CLIENT.md`, minute book | Yes | Ask |
| CEO inputs: wins, misses, priorities, asks, strategic topics | CEO | Yes | Request by T-14; do not write the CEO's narrative |
| Governance items requiring votes (budget, option grants/409A, audit firm, debt, related-party) | CFO, counsel | Yes | List as "to be confirmed" |

## Procedure

**Model routing:** Pulling actuals, building comparison tables, the tie-out ledger and calendar generation are mechanical (script/Haiku). The decisions page, "so what" headlines, variance narrative, the director-objections pre-mortem and strategic-topic memos are judgment (top model).

1. **Set the calendar backward from the meeting date** (T = meeting). T-21 confirm date, agenda topics and which decisions need resolutions; T-14 outline and strategic-topic memo drafts, request executive inputs; T-10 books closed (BD10 of the prior month) and financials locked; T-7 draft deck to CEO and run the "board objections" pre-mortem (top 10 director questions); **T-5 send to the board (minimum 48 hours, never less)**; T-1 chair call; T+2 circulate draft minutes; T+5 action tracker with owners and dates. *Check:* each date exists on the calendar with an owner.
2. **Confirm the period is closed and the numbers are final.** Run `close:close` status check; run `advisory:flux` for P&L and balance sheet variances; pull the forecast from `fpa-analyst`; pull the covenant dashboard from `covenant-compliance-tracker` if debt exists. *Check:* the TB the deck cites is the closed TB; version and date stamped.
3. **Write the decisions page first.** List each resolution requested (budget, option grants and 409A, audit firm, debt, related-party transactions, officer elections) and each discussion topic with minutes allocated. *Check:* every decision has a draft resolution and a named presenter; every vote is traceable to authority in the charter/bylaws/operating agreement.
4. **Allocate time** (typical 2-3 hour quarterly meeting): about 15% CEO overview, 15% financial/KPI review, 50% strategic discussion (1-3 topics), 10% governance/votes, 10% executive session (board only, then CEO-only with chair). Reporting should take under 25% of the meeting. *Check:* minutes add to the meeting length (example below).
5. **Assemble the deck in this order** (about 20 main slides plus appendix): (1) agenda and decisions requested; (2) CEO summary: 3 wins, 3 misses, top 3 priorities, 1 "I need help with"; (3) scorecard of 8-15 KPIs, actual vs plan vs prior year, RAG, trend arrow, north star on top; (4) financial summary: P&L actual vs budget vs forecast, cash, burn/runway, balance sheet highlights, covenant table; (5) forecast update with bridge and base/downside range; (6) functions, one slide each (KPI, 2 bullets, risk); (7) customers: top accounts, retention, concentration, pipeline coverage; (8) people: headcount vs plan, key hires, attrition, comp/equity actions pending; (9) 1-3 strategic deep dives with options and a recommendation; (10) top 5 risks with owner and date; (11) governance: approvals, prior minutes, action status; (12) appendix: detailed financials, KPI definitions, cohorts, org chart, cap table summary. *Check:* each slide has a "so what" headline sentence.
6. **Explain variances.** Every variance > 10% **and** above the client's dollar threshold (default USD 50,000 or 0.5% of revenue, whichever is lower [Est]) gets one line: driver (volume, price, mix, FX, timing, policy), and an action. Separate performance from timing and accounting-policy effects. *Check:* flux coverage identity holds (explained variance sums to total variance).
7. **Add the covenant table** (test, agreement section, required, actual, EBITDA cushion, status, next test) exactly as produced by `covenant-compliance-tracker`; the board sees Watch/Alert/Breach status and the forward view. *Check:* identical to the tracker output.
8. **Write the 2-page pre-read memo:** the three things directors must know, decisions requested, what changed since last meeting, and one-sentence bad-news disclosure (already phoned to the chair). *Check:* no figure appears in the memo that is not in the deck.
9. **Governance block.** Audit committee items (see below), related-party schedule (ASC 850 disclosures) [unverified at primary source: ASC codification login-only; fasb.org unreachable], interested-director matters (record recusal), D&O renewal, indemnification agreements, stock ledger reconciled to the cap table tool, bank authority resolutions, conflict questionnaires. Draft resolutions are `proposed` and go to counsel via `corporate-legal:written-consent` for written consents. *Check:* each approval lists the approving body and vote required.
10. **Tie out.** Run `deliverable-tieout-review` in a fresh context on the deck, memo, covenant table and workbook. Required internal ties: revenue, EBITDA and cash on slides 3, 4 and 5 identical; deck vs workbook within the displayed rounding; deck vs last package for any definition or restated figure. A `FAIL` blocks sending. *Check:* verdict recorded in the pack cover note.
11. **After the meeting:** capture decisions and votes (counts, abstentions, recusals), documents reviewed by name/version, action items with owner and date, executive session held (not contents). Draft minutes within 5 business days; approve at next meeting; keep in the minute book. Do **not** record verbatim discussion, speculation, privileged legal advice or personal criticism; record the substance of deliberation on major decisions. *Check:* every resolution in the deck appears in the minutes with its vote.

### Audit committee (private company practical charter)

| Item | Content |
|---|---|
| Composition | 3 members, majority independent where feasible, chair not the CEO. Under USD 50M revenue with 3-5 directors, run audit and compensation as agenda segments of the full board with documented executive sessions |
| Responsibilities | Appoint and oversee the external auditor, reviewer or compiler and approve fees; review annual statements and the auditor's required communications (AU-C 260); review internal-control deficiency letters (AU-C 265); whistleblower/complaint channel; related-party transactions (ASC 850); significant estimates (revenue recognition, reserves, impairment, inventory); tax positions (ASC 740 uncertain positions) [unverified at primary source: AICPA/FASB standard text not reachable]; insurance and cybersecurity summary |
| Cadence | 3-4 meetings: pre-audit planning (Q3/Q4), year-end results and findings (Feb-Apr), mid-year controls and risk, executive session with the auditor without management at least annually |
| Assurance level | Audit (reasonable assurance, AU-C), Review (limited, SSARS AR-C 90), Compilation (no assurance, AR-C 80). Lenders with facilities > USD 5M, PE/VC investors or acquisition readiness typically require an audit; otherwise a review at USD 5-25M revenue; compilation only for small, low-risk entities. Read the covenant's financial-statement clause first [Est thresholds] |
| Annual agenda | Auditor independence confirmation, engagement letter, planned scope and materiality, significant risks, audit adjustments, uncorrected misstatements, management representation letter, fraud inquiry, related-party schedule, tax provision review |

Route the audit lifecycle to `audit-readiness` and `audit-close-out`.

### Governance calendar (annual)

| Quarter | Item |
|---|---|
| Q4 | Approve next-year budget, option pool and 409A refresh; audit planning with auditor |
| Q1 | Approve audited/reviewed financials; review auditor letters; annual shareholder/member action; officer and director slate; D&O renewal |
| Q2 | Strategic plan offsite |
| Q3 | CEO performance review and compensation |
| Monthly | Written update to directors |
| As needed | Special meeting: M&A, financing, CEO transition |

Written consent in lieu of a meeting: written consent of all directors (DGCL §141(f)(1)); of members of a Delaware LLC by the minimum votes needed at a meeting unless the LLC agreement says otherwise (DLLCA §18-302(d)); of managers likewise (DLLCA §18-404(d)); stockholders by the minimum votes needed at a meeting (DGCL §228(a)). Routine approvals (option grants, officer elections, bank resolutions, annual ratifications) suit written consent; contested or strategic matters do not.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Package ready < 48 hours before meeting | Do not send as a pre-read; move the meeting or send a short version flagged as late (chair's call) |
| Variance > 10% and above the dollar threshold | One-line driver and action required |
| Any figure on slides 3/4/5 differs | Block; fix before send |
| Tie-out verdict FAIL or CONDITIONAL without disclosure | Block or disclose in the cover note |
| Covenant status Alert or Breach | Covenant page leads the financial section; chair call before the package |
| Reporting > 25% of meeting time | Cut slides; move detail to appendix |
| Related-party or interested-director transaction | Disinterested approval; recusal recorded; consider the safe-harbor path under DGCL §144 as amended 2025 (see Sources) |
| New metric or changed definition | Footnote with first date; restate prior periods |
| Auditor requests executive session | Schedule before management presentations |
| KPI without owner | Not shown |
| Board approval requires a vote the charter reserves to stockholders/members | Separate the approving body in the resolution |

### Secret CFO playbook additions
- **Three-page cash-first pack option.** P&L month and YTD; EBIT variance waterfall by driver; cash flow with a YTD cash variance waterfall; bullets on each page. Screen every recurring report on the 8 Rs: right measures (under 15 KPIs, ideally under 8), data, benchmarks, format, people (only target, stakeholder and pressure-point readers), medium, time, frequency. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#the-8-rs-of-reporting-and-the-three-page-board-pack)
- **Label fact vs judgment.** Mark each statement as fact or judgment, link chart beats with "but" or "therefore" rather than "and then", and correct any misleading message in the pack. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#ceo-cfo-relationship-and-the-ceo-tightrope), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#causality-the-audience-2x2-and-the-simple-stick)
- **Pre-wire.** No director should meet a bad number for the first time in the room: one-to-ones with the Chair and committee chairs before circulation, proposals agreed with the CEO first, never blindside the CEO. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#board-relationships-for-the-cfo)

## Formulas

- **Variance $** = actual - budget; **variance %** = (actual - budget) / |budget|; favorable/unfavorable by line type.
- **Runway (weeks)** = unrestricted cash / average weekly net burn (trailing 13 weeks).
- **Meeting time** = total minutes x allocation %.
- **Pipeline coverage** = open pipeline / remaining quota (>= 3x as a practitioner screen [Est]).
- **Tie-out tolerance:** USD 1 on workbook; USD 500 on a deck in USD thousands; USD 50,000 on a deck in USD 0.1M.

**Worked example** (Q3 FY26 board, 180-minute meeting) [Calc]:

| Item | Calculation | Result |
|---|---|---|
| CEO overview 15% / financial review 15% / strategy 50% / governance 10% / executive session 10% | 27 + 27 + 90 + 18 + 18 | 180 min |
| Reporting share (CEO overview + financial review) | (27 + 27) / 180 | 30.0%, over the 25% screen: move 9 minutes to strategy, giving 45 / 180 = 25.0% |
| Revenue: budget USD 5.00M, actual USD 4.40M | (4.40 - 5.00) / 5.00 | -12.0%: explain |
| EBITDA: budget USD 0.80M, actual USD 0.62M | (0.62 - 0.80) / 0.80 | -22.5%: explain |
| Cash: budget USD 2.20M, actual USD 1.90M | (1.90 - 2.20) / 2.20 | -13.6%: explain |
| Send date for a Thursday meeting | T-5 business days | prior Thursday |

Each variance line reads: `Revenue USD 4.40M vs budget USD 5.00M, -USD 0.60M / -12.0%, Q3 FY26: volume -USD 0.45M (two project starts slipped to Q4, timing), price -USD 0.15M (discount on renewals). Action: ...` The slipped projects are a **timing** effect, not underlying demand, and the deck says so.

## Deliverable

1. **Verdict line (cover note):** `Q3 FY26 board pack: 3 decisions requested (FY27 budget, 409A refresh, revolver amendment); revenue USD 4.40M (-12.0% vs budget, timing), EBITDA USD 0.62M (-22.5%), covenants: Watch (total leverage cushion 11.4%). Tie-out: PASS, 138 of 141 figures checked.`
2. **Deck** (`Board-Deck-<period>.pptx` / `.pdf`), 20 main slides plus appendix.
3. **Pre-read memo** (2 pages).
4. **Draft resolutions** (labeled `proposed`; counsel to finalize).
5. **Action tracker** (owner, due, status; carried over from last meeting).
6. **Minutes outline** (attendees, quorum, each resolution with vote, documents reviewed, actions, executive session held).
7. **Audit committee agenda** and annual governance calendar.
8. **Tie-out verdict** from `deliverable-tieout-review` and the **Not checked** list.

House style applies: figures carry currency, units, period; `[Data]`/`[Calc]`/`[Est]`; conclusion first. Never send to directors or sign resolutions; the CEO/CFO release the package.

## Red flags

- CEO presenting numbers finance has not reviewed.
- Metrics change definition quarter to quarter.
- No discussion topics; package under 48 hours before the meeting.
- Bad news not delivered to the chair in advance.
- Revenue, EBITDA or cash differ across slides.
- Covenant Alert hidden in an appendix.
- Related-party transaction approved by an interested director.
- Minutes contain verbatim debate or privileged advice.

## Common mistakes

- Building the deck before the period is closed.
- Mirroring the management report instead of leading with decisions.
- Reporting 40% of the meeting; directors read the pre-read.
- Treating the minutes as a transcript.
- Citing a firm's board-deck template as authority; the order here is a synthesis [Est].
- Skipping the executive session with the auditor.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Quarterly (T-21 to T+5) | Board pack cycle | CFO builds; CEO approves; chair consulted |
| Monthly | Written director update | CEO; CFO supplies numbers |
| 3-4 per year | Audit committee | Committee chair; CFO and auditor attend |
| Annually | Governance checklist and calendar | CFO and corporate counsel |
| Every external send | Tie-out | Reviewer is not the preparer |

## Sources

- Feld and Ramsinghani, *Startup Boards* (Wiley, 2013); Feld and Mendelson, *Venture Deals*. Deck order is a synthesis [Est]; verify any attribution to Sequoia, Bessemer or a16z templates before citing.
- AICPA AU-C 260 (communication with those charged with governance), AU-C 265 (deficiencies in internal control), AR-C 80 (compilation), AR-C 90 (review): https://www.aicpa-cima.com (verify current).
- FASB ASC 850 (related parties), ASC 740 (uncertain tax positions). [unverified at primary source: ASC codification login-only; fasb.org unreachable]
- Delaware: DGCL §141(f), §228, §144 as amended by SB 21 (85 Del. Laws c. 6): §144(a) safe harbor for director/officer interest transactions needs approval by a majority of the disinterested directors (a committee of 2 or more disinterested directors if most directors are not disinterested), or a majority of votes cast by disinterested stockholders, or fairness; §144(b) controlling stockholder transactions need a committee of 2 or more disinterested directors, or disinterested stockholder approval, or fairness; §144(c) going-private transactions need both approvals or fairness (verified against 8 Del. C. §144, 2026-12-08); DLLCA §18-302(d), §18-404(d): https://delcode.delaware.gov (verify current). Counsel to confirm for the client's state of formation.
- FinCEN BOI: reporting companies need not report U.S. person beneficial owners (March 26, 2025 interim final rule, adopted as final with changes at 91 FR 52508, Aug 14, 2026, effective Aug 14, 2026; verified in the Federal Register text); remove BOI from the annual governance checklist unless the entity is foreign-formed.
- Research: `research/06-strategic-cfo-holdco.md` §2.6-2.7; `research/00-ecosystem.md` §5.1.
