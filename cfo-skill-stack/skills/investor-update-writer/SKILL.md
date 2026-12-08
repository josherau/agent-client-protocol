---
name: investor-update-writer
description: >-
  Drafts the monthly or quarterly investor, shareholder or LP update (email plus one-page financial summary) with a
  fixed metric table, bad-news protocol, specific asks and a number-by-number tie-out to the close package. Use when
  a user says "investor update", "shareholder letter", "monthly update to investors", "LP letter", "update the
  board and investors", "how do I tell investors we missed", or "draft this month's update". Not for the board deck
  (board-pack-builder), the lender package (lender-reporting-package), the equity raise itself
  (equity-fundraising-playbook), or the close (close:close).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, close:close, fpa-analyst, cash-flow-model-builder, covenant-compliance-tracker, deliverable-tieout-review]
  feeds: [board-pack-builder, equity-fundraising-playbook, exit-readiness-program]
---

# Investor Update Writer

Produces the periodic update that goes from management to equity holders: a 400-600 word email, a fixed metric table, and a one-page financial summary, with every figure tied to the closed books. Audience: angels, VCs, PE sponsors, family-office co-investors, or holdco minority owners. The update is also a record: it is discoverable, and an investor will compare it with the next one. Consistency of definitions and cadence is the product; prose is secondary.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to investor communication. Lenses firing by default: stakeholders and communication, people. No tax or pricing bullet: this skill reports closed numbers, it makes no commercial decision.

- **Write for the decision each investor can make.** The lead investor decides on follow-on or bridge capital, a strategic holder on introductions and a sponsor on covenant consent; the TL;DR must lead with the result that affects that decision and the one ask. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#the-8-rs-of-reporting-and-the-three-page-board-pack); [FW](../../resources/secret-cfo/FRAMEWORKS.md#audience-belief-gap-and-the-right-surface-story))
- **Same numbers, same time, bad news by phone first.** The lead investor and the chair hear a runway drop or a covenant alert before the email lands; no recipient learns it from the table. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line))
- **Cash is the headline; runway is the metric investors act on.** Report usable cash and runway on the same definition each month with the 13-week low point, and flag a change of definition by restating the prior three periods. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast))
- **Label timing, one-off and performance in the miss bullets.** A variance called "timing" twice in a row is a forecast-accuracy problem; say so and show the driver rather than repeating the word. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor))
- **Fact is labelled apart from judgment.** Closed actuals and the outlook sit in separate sections, and optimism goes in the outlook only; an upside-only update erodes credibility at the next raise. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#forecast-co-signer-test))
- **The CEO owns the message; the CFO owns the numbers.** Name who signs each; the CFO corrects a misleading framing before it is sent, and disagreements are settled privately. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#rules-of-engagement-in-a-sponsor-owned-finance-role))

## When to use / when not

| Use | Route instead |
|---|---|
| Monthly or quarterly update to investors/owners | Board meeting deck, pre-read, minutes → `board-pack-builder` |
| Bad-news update (miss, covenant alert, runway cut) | Lender package → `lender-reporting-package` |
| Updating the metric definitions list | KPI definitions and driver tree → `kpi-architecture` |
| Holdco LP/co-investor letter with NAV commentary | Valuation of the stake → `financial-analysis:dcf-model`, `cost-of-capital` |
| Pre-raise "warm" updates | The raise process → `equity-fundraising-playbook` |
| Distress-period weekly updates | `turnaround-cfo-playbook` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Closed month/quarter P&L, BS, CF (final, not flash) | `close:close`, QBO/NetSuite/Xero | Yes | STOP. Never send figures from an unclosed period as final. Offer a clearly labeled "flash, unreviewed" variant only if the CFO approves. |
| Approved plan/budget and latest forecast | `fpa-analyst`, `annual-budget` | Yes | STOP and ask for the plan. Without plan there is no "vs plan" column. |
| Prior two updates (metric list, definitions, asks) | Sent folder, `clients/<client>/` | Yes | Ask. If this is the first update, fix the definitions and record them in a metrics dictionary. |
| Cash balance per bank statements; 13-week low point | Mercury/bank, `cash-flow-model-builder` | Yes | STOP. An update with no cash figure is a red flag. |
| Covenant status | `covenant-compliance-tracker` | If any debt | State "not provided" in Not checked. |
| Operating KPIs (pipeline, churn, NPS, backlog, utilization) | CRM, ops systems | Yes, 2-4 | Use only KPIs whose definition is already fixed; never invent. |
| Distribution list, confidentiality terms, information-rights clauses | Shareholders' agreement, side letters | Yes | Ask who receives it. Do not assume. |
| Asks from management | CEO | Yes | Ask. An update without a specific ask is a status report. |

## Procedure

**Model routing:** steps 1-3 and 9 (pulls, metric table, tie-out) are mechanical: script or Haiku subagent. Steps 4-8 (narrative, bad-news framing, asks) need the top model.

1. **Fix the calendar and the lock.** Send by BD10-15 after month-end, on the same business day every month (practitioner norm; Visible, Hunter Walk, Fred Wilson, YC templates are the source of the format [Est]). Do not draft until the close is locked. *Check:* close status = final; the send date is on the calendar.
2. **Build the metric table: the same 6-10 rows every period.** Columns: actual, plan, prior month, change, YTD. Rows: revenue/ARR, gross margin %, EBITDA or net burn, cash, runway months, headcount, plus 2-4 operating KPIs. Definitions are footnoted once and never changed silently; a change is announced with a restated prior period. *Check:* every row has a definition and a source cell; the row set equals last month's (diff the lists).
3. **Compute runway the same way every time.** Runway (months) = (unrestricted cash + undrawn committed availability) ÷ trailing-3-month average net cash burn; show the 13-week low point beside it. If burn ≤ 0, state "cash-flow positive" and show TTM FCF. *Check:* recompute from bank balance and three monthly burns.
4. **Write the TL;DR (3 lines):** result vs plan with the number and driver, runway, the one ask. Conclusion first. *Check:* TL;DR contains a currency figure with period; no adjective without a number.
5. **Wins (3 bullets), each with a number. Misses (2-3 bullets), each with cause, USD impact, action underway and date.** Bad news gets the same prominence and position as good news. *Check:* count of misses ≥ 1 whenever any plan variance is adverse by more than the materiality in `CLIENT.md` (default 5% of the line); omitting a material miss is a defect.
6. **Cash and financing paragraph:** cash, runway, 13-week low point, covenant status (Green/Watch/Alert/Breach from `covenant-compliance-tracker`), next financing event and date. Distinguish what has been agreed from what is hoped.
7. **Hiring and org changes**, then **asks**: every ask names a person or company and a deliverable ("intro to [CFO of X] for a pilot of [Y] by Jan 31"). Generic asks ("any intros") are removed. *Check:* each ask has name + deliverable + date.
8. **Bad-news protocol (any adverse change in runway ≥2 months, covenant Alert/Breach, loss of a >10% customer, key-person exit, litigation).** Call the lead investor or chair before the email goes out. The email states fact, cause, financial impact, response plan, and what is needed, with the quantified change ("runway shortened from 14 to 11 months"). No euphemisms ("headwinds", "right-sizing") unless immediately followed by the number. *Check:* the call is logged with date/time; the email contains the before/after number.
9. **Tie out.** Run `deliverable-tieout-review`: each number in the email and table traces to a cell in the close package (TB, P&L, bank statement). Forecast-vs-actual accuracy is tracked: compare last update's forecast to this period's actual. *Check:* tie-out table with zero unexplained differences; Not-checked list present.
10. **Disclosure screen.** Confirm distribution list vs information rights; mark Confidential; for ≥10 recipients use BCC or an update platform; no material non-public information on third parties or on a pending transaction beyond those under NDA; for securities-law sensitivity (forward-looking statements, pending raise) route wording to counsel. For LP/holdco-investor letters add portfolio-level commentary and quarterly financials. *Check:* recipient list approved by the CEO.
11. **Stage, never send.** Output is `proposed` draft; the CEO or authorized officer sends.

## Email template

```
Subject: [Company] - [Month Year] Investor Update: [headline with key number]

TL;DR
- Result: [metric] USD x.xM vs plan USD x.xM ([+/-]x.x%), driver: [driver]
- Runway: xx months (cash USD x.xM; 13-week low point USD x.xM on [date])
- Ask: [named person/company] for [deliverable] by [date]

Metrics (definitions footnoted; same rows every month)
| Metric | Actual | Plan | Prior month | Change | YTD |

Wins (3, each with a number) / Misses (2-3: cause, USD impact, action, date)
Cash and financing: cash, runway, covenant status, next financing event
Hiring and org: [roles opened/filled/departed]
Asks: 1) [name] - [deliverable] - [date]
Next 30 days: [3 priorities with owners]
Attachment: one-page financial summary (P&L, cash, balance sheet)
```

Subject line carries the number; the body stays under 600 words; the attachment carries the detail.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Revenue or EBITDA variance to plan >5% (or CLIENT.md materiality) | Must be explained with driver split: volume / price / mix / timing |
| Runway <12 months (or <6 months of fixed costs in cash) | TL;DR leads with it; ask includes financing plan |
| Runway change ≥2 months vs prior update | Bad-news protocol (call before send) |
| Covenant Watch/Alert/Breach | Include status line; Alert/Breach → call lender-facing investors/chair first |
| Metric definition changed | Restate prior 3 periods in the same email; flag with "Definition change" |
| Month with no news | Still send, with the same table (a skipped bad month is the strongest negative signal investors report [Est, practitioner consensus]) |
| Update >600 words | Cut narrative; keep the table and asks |
| Forecast miss two updates in a row | Add a forecast-accuracy line and state the cause (driver, not "timing") |

## Formulas

- **Runway (months)** = (cash + undrawn committed availability) ÷ average monthly net cash burn, trailing 3 months
- **Net burn** = operating cash outflow + capex − operating cash inflow, excluding financing
- **Variance %** = (Actual − Plan) ÷ |Plan|
- **Gross margin %** = (Revenue − COGS) ÷ Revenue, on the dictionary's COGS definition
- **Forecast accuracy** = 1 − |Actual − Forecast| ÷ |Actual| for the prior update's forecast

**Worked example** (USD, Nov FY26) [Calc]: revenue 0.84M vs plan 0.90M = **−6.7%** (variance beyond 5%, so a driver explanation is required). Cash 2.46M, trailing-3-month burns 0.19M / 0.21M / 0.215M, average 0.205M, so runway = 2.46 ÷ 0.205 = **12.0 months**. Prior update showed 14.0 months, a 2.0-month cut, so the bad-news protocol applies: "Runway shortened from 14 to 12 months because the USD 0.12M Q4 enterprise renewal slipped to January."

## Deliverable

1. **Email draft** (subject: `[Company] - [Month Year] Investor Update: [headline with key number]`), ≤600 words: TL;DR, metric table, wins, misses, cash and financing, hiring, asks, next-30-day priorities.
2. **One-page financial summary** (P&L, cash, balance sheet vs plan and prior year).
3. **Tie-out table:** statement figure | source cell | tied (Y/N).
4. **Metrics dictionary** (definitions and any changes), and the **Not checked** list.
5. Labeled `proposed`; nothing is sent.

House style: conclusion first; currency, units and period on every figure; [Data]/[Calc]/[Est] tags in the tie-out, not in the email body.

## Red flags

- Metric definitions or row set change without a restatement.
- Vanity metrics only (downloads, pipeline) and no cash number.
- Updates stop or shorten when results worsen.
- Adjusted EBITDA without a bridge to GAAP.
- Forecast never compared to actuals.
- Asks with no named target; "momentum" language with no numbers.
- Runway computed on gross rather than net burn, or counting uncommitted financing.
- Investors learn of a covenant breach from the update rather than a call.

## Common mistakes

- Sending before the close locks, then restating.
- Burying the miss in paragraph four.
- Mixing GAAP and cash figures in one row.
- Using BCC lists that include people without information rights.
- Forward-looking statements without the basis for them.
- Skipping the pre-call to the lead investor.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| BD8 | Metric table and tie-out | Controller prepares; CFO reviews |
| BD10 | Draft to CEO; bad-news calls | CEO/CFO |
| BD10-15, fixed day | Send | CEO sends |
| Quarterly | Add quarterly financials and plan-vs-actual narrative | CFO |
| Annually | Review definitions, list, information rights | CFO and counsel |

## Sources

- Format synthesis: Visible.vc, Hunter Walk, Fred Wilson, Y Combinator investor-update templates (research `06` §2.8; format is synthesis [Est]).
- Securities-law sensitivity of forward-looking statements and Regulation D communications: route to counsel; verify current as of 2026-12-07.
- Research corpus: `research/06-strategic-cfo-holdco.md` §2.8.
