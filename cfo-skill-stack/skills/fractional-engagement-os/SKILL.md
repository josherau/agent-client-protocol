---
name: fractional-engagement-os
description: >-
  Scopes and prices a fractional CFO/COO engagement (tier, hours, SOW with exclusions, change control, 90-day success
  metrics) and runs the multi-client operating calendar: close lanes, weekly slots, quarter-end collision rules, capacity
  and utilization view, hours-vs-budget tracker, and the Monday "what's due" brief. Use for "scope this engagement",
  "draft the SOW", "price this client", "how many clients can I take", "portfolio calendar", "capacity check", "change
  order", "decline or reprice". Not for the client profile (client-context-setup), the diagnostic (finance-health-diagnostic),
  holdco shared-services fees (holdco-operating-model), or tax deadlines per client (tax-compliance-calendar).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, finance-health-diagnostic]
  feeds: [cfo-router, operating-rhythm, board-pack-builder, entity-governance-calendar, tax-compliance-calendar]
---

# Fractional Engagement OS

Produces two things for a fractional CFO/COO: (1) a scoped, priced engagement with a Statement of Work that protects the practitioner from scope creep and independence problems; (2) the portfolio operating system that keeps every client's close, board, lender and tax dates from colliding with each other and with the practitioner's own holdco time. Audience: the prospective client's owner/CEO (SOW), and the practitioner (calendar, capacity).

Market ranges here are practitioner ranges [Est], not published standards. Validate against the user's own rate card and trailing-12-month realized rate before quoting.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to fractional engagements. Lenses firing by default: value (the practice's own pricing), cash, risk, people. No tax bullet: this skill sets scope and capacity, not a client tax position.

- **Scope is priced on stakeholders and distress, not on hours alone.** Each lender, investor or board adds recurring prep and call time that the transaction count never shows; price on the stakeholder count and add the distress uplift before quoting. Premise-check the ask ("get a loan next week") against what the client has decided. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#rules-of-engagement-in-a-sponsor-owned-finance-role))
- **Billing terms are the practice's price.** Retainer in advance, change orders before work and a late-payment stop rule move the practice's own cash more than a small rate change; show effective rate after unbilled hours, and set a trigger to reprice when a client runs over budget two months running. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker))
- **Capacity is the binding constraint, and it fails in clusters.** Quarter-end, audit season and a distressed client hit together; size the portfolio on the reasonable worst case calendar, not the average month, and count holdco and CEO time as a client. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **The co-signer test sets liability.** Decide per deliverable whether the practitioner is the adviser behind the numbers or the co-signer presenting them to a lender or investor; the SOW exclusions and the independence disclosure follow from that answer. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#rules-of-engagement-in-a-sponsor-owned-finance-role); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line))
- **Tier choice is a one-way-ish door for both sides.** Moving a client down a tier after a 90-day diagnostic is easy; moving up under distress is not. Write the metric that triggers a tier change into the SOW instead of renegotiating under pressure. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#first-time-or-inherited-cfo-seat-reset))
- **Make the work survive without the practitioner.** The 90-day success metrics and the handoff package test whether the client's team owns the close and the 13-week cash after offboarding; a client who cannot run it alone is a dependency, not a success. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-finance-function-repair-while-running))

## When to use / when not

| Use | Route instead |
|---|---|
| Discovery call done, need tier, hours and a fee | Scoring the function to size the first 90 days → `finance-health-diagnostic` (lite version) |
| Writing or revising an SOW; change order | Legal review of the contract → `commercial-legal:review` |
| "Can I take another client?" capacity check | Holdco-level service agreements and fees → `holdco-operating-model` |
| Building the master calendar and Monday brief | Per-client tax deadlines → `tax-compliance-calendar`; entity filings → `entity-governance-calendar` |
| Client hours > 120% of budget two months running | Meeting cadence design → `operating-rhythm` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Discovery notes: revenue, margin, entity map, stack, current bookkeeper/CPA, lenders/investors/board, last audit/review, 24-month planned events | Discovery call | Yes | STOP; use the 9 discovery questions in step 1 |
| Practitioner rate card, target blended rate, available hours | Practitioner | Yes | Ask; do not assume a rate |
| `clients/<client>/CLIENT.md` | `client-context-setup` | Yes for SOW | Run it |
| Lite diagnostic (12-domain, 2-hour data review) | `finance-health-diagnostic` | Yes to size hours | Size the tier from revenue only and mark `[Est]`; add a re-scope clause at day 30 |
| Existing client roster, tiers, hours budgets, close lanes | Tracker sheet | Yes for calendar | Build from scratch; ask for each client's tier and next dates |
| Practitioner's own holdco/CEO hours | Practitioner | Yes for capacity | Ask; default to treating holdco as a client with its own budget |

## Procedure

**Model routing:** Hours roll-ups, calendar generation, tracker refresh and the Monday brief are mechanical (script or Haiku). Tier choice, pricing, exclusions, independence analysis and the decline/reprice call are judgment (top model).

1. **Discovery (60-90 minutes).** Ask: revenue and gross margin; entity map; ERP and stack; who does the books and who prepares tax; lenders, investors, board; last audit/review/compilation; what keeps the owner up at night; planned events in 24 months (raise, sale, acquisition, covenant test, audit); who is the single decision-maker. *Check:* all 9 answered or listed as unknown.
2. **Light diagnostic.** Run the 12-domain rubric from a 2-hour data review (bank, TB, aging, payroll, debt). The result sizes the first-90-day effort and exposes distress. *Check:* index (or "withheld") and any steward 0 recorded in the SOW's risk notes.
3. **Choose the tier** using three drivers: (a) transaction volume and entity count, (b) stakeholder count (board, lenders, investors each add hours), (c) distress (add 25-50% hours for turnaround). Use the tier table below, then adjust. *Check:* the hours build-up by deliverable sums to the tier's range or the exception is explained.
4. **Price.** Retainer fee = included hours x target blended rate. Target effective rate USD 250-450/hour blended [Est]. Fixed-fee projects = estimated hours x rate x 1.25 contingency. Cap "advice" hours; overage at 1.2-1.5x the blended rate [Est]. Avoid unlimited hourly advice. *Check:* fee / hours >= target rate; show the calculation.
5. **Write the SOW** with every mandatory section in `references/sow-template.md`: scope (deliverables, cadence, due dates); explicit **exclusions** (bookkeeping, tax preparation, audit/attest, legal, payroll processing, unless added); client responsibilities (access within 5 business days, documents within 3 BD, one decision-maker); service levels (response within 1 BD; monthly package by BD12 if books closed by BD8); fees and expenses; term (6 months then month-to-month, 30-day notice); confidentiality; work-product/IP; independence statement (not an auditor, no assurance; AICPA independence applies only if attest services are also provided by the same firm); limitation of liability; signature-authority limits (no check signing, no personal guarantees); data security. *Check:* every mandatory section present; exclusions list names bookkeeping and tax preparation.
6. **Conflicts and independence screen.** If the practitioner holds equity, a board seat, or owns the holdco the client sits in, disclose in writing. Intercompany services to portfolio companies need a written service agreement and arm's-length fees (route `holdco-operating-model`, `intercompany-transfer-pricing`); do not mix personal client retainers with holdco shared services without disclosure to lenders and investors. *Check:* disclosure paragraph in the SOW or "none" stated.
7. **Change control.** Any new deliverable > 4 hours/month requires a written change order (scope, hours, fee, start date). Track hours in a time log by deliverable. *Check:* log reconciles to invoice hours within 0.25 hour.
8. **90-day success metrics** written into the SOW: close by BD10, 13-week cash live, first forecast delivered, covenant tracker live (if debt), diagnostic index +15 points or all steward domains >= 2. *Check:* each metric binary and dated.
9. **Offboarding terms:** handoff package (SOPs, calendars, login inventory, open items) and 30 days of transition support at the standard rate.
10. **Portfolio calendar (ongoing).** Apply the rules in Decision rules: assign each client a close lane, block weekly slots, freeze quarter-end intake, run the capacity check, and refresh the tracker every Friday. Generate the Monday "what's due" brief (next 10 business days: closes, boards, lender tests, tax dates, hours burn, risk flags). *Check:* no more than 2 clients in the same BD8-BD12 window; no two board meetings in the same week.

### Tier table [Est]

| Tier | Typical client revenue | Scope | Hours/month | Typical monthly fee |
|---|---|---|---|---|
| Advisory | USD 2-5M, owner-operated | Monthly review call, KPI pack review, annual budget, ad hoc | 6-12 | USD 2.5-5K |
| Core fractional CFO | USD 5-20M | Advisory + weekly cash, monthly close review and management report, covenant/lender reporting, board prep, forecast | 20-40 | USD 6-15K |
| Embedded CFO/COO | USD 20-100M | Core + team leadership, ERP/stack projects, M&A and financing support, board/investor relations, comp design | 60-100+ | USD 15-35K+ |
| Project | any | Diligence, financing, systems migration, valuation, turnaround | fixed fee or T&M | USD 10-100K+ |

### Standard cadence per Core client [Est]

| Cadence | Activity | Time |
|---|---|---|
| Daily (async) | Cash/bank alert triage, approvals queue | 10-15 min |
| Weekly | Monday cash refresh and flash; Tuesday 30-minute owner call; AR review | 2-3 hours |
| Monthly | BD1-8 close support; BD8-10 review and flux; BD10-12 package; BD12-15 performance meeting | 8-14 hours |
| Quarterly | Board/lender package, reforecast, tax-estimate planning, KPI reset | 10-20 hours |
| Annual | Budget (Oct-Dec), audit/tax coordination, insurance/benefits, comp review, 3-year plan, entity compliance | 40-80 hours |

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Owner will not share bank access | Decline |
| Books > 6 months behind with no cleanup budget | Insist on a separate cleanup SOW first (route `close:*`, `accounting-foundation-setup`) |
| "Need a CFO to get a loan next week" | Decline or fixed-fee project only; no promises on lender outcome |
| Client expects signing authority | Decline or reprice; SOW forbids it |
| Related-party revenue concentration | Disclose; reprice for audit/lender scrutiny |
| Distress (steward 0, covenant breach forecast, < 8 weeks cash) | Add 25-50% hours; route `turnaround-cfo-playbook` |
| Client hours > 120% of budget two months running | Reprice or change order |
| Client books slip past BD10 twice | Escalate to owner; reassign close lane |
| Capacity: planned billable hours > 75% of 160 productive hours (120) | No new intake; plan includes holdco/CEO time as a client |
| Quarter-end (Mar/Jun/Sep/Dec) | Freeze new project intake 3 weeks before quarter end; stagger boards 2nd-4th week after close |
| Close lanes | A = BD7-10, B = BD9-12, C = BD11-14; max 2 clients overlapping in BD8-BD12 |
| Weekly slots | Mon cash/flash (90 min max per client), Tue-Wed client calls, Thu deep work, Fri admin/invoicing/next-week prep |
| Annual heatmap | Jan: W-2/1099, year-end close, audit PBC. Mar: 1120-S and 1065 due Mar 15, 2027 for CY2026 (Monday; verify each year); Delaware corporation franchise tax and annual report due Mar 1. Apr: 1120 and Q1 estimates. Jun: Q2 estimates; Delaware LLC annual tax Jun 1. Sep-Oct: extension deadlines, budget kickoff. Nov-Dec: budget approval, tax planning, equity grants, 409A refresh. Verify each date against `tax-compliance-calendar` |

### Secret CFO playbook additions
- **Co-signer test.** Decide whether you are the adviser behind the spreadsheet or the co-signer presenting it; internal decision models must be realistic, an investor pitch may show upside but needs a floor you believe, a board-approved plan is near-binding. If a client's forecast crosses your red line, narrow your exposure in the SOW. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#forecast-co-signer-test)
- **Rules of engagement in sponsor-owned clients.** Agree in writing before starting: reporting line, standing board and sponsor access, who owns lender relationships, who presents liquidity and covenants, and the escalation path; give CEO and sponsor the same numbers at the same time. Without authority over reporting and protected board access, decline or restructure the role. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#rules-of-engagement-in-a-sponsor-owned-finance-role)

## Formulas

- **Retainer fee** = included hours x blended rate. **Effective rate** = (fees invoiced) / (hours logged incl. unbilled).
- **Fixed project fee** = estimated hours x rate x 1.25.
- **Overage** = hours over cap x rate x overage multiplier (1.2-1.5).
- **Distress uplift** = base hours x (1 + 0.25 to 0.50).
- **Billable capacity** = 160 productive hours x 75% = 120 hours/month.
- **Utilization** = planned billable hours / 120. **Hours burn** = hours used / hours budgeted.

**Worked example** (fractional practice, December 2026) [Calc]:

| Item | Calculation | Result |
|---|---|---|
| Core client A: 30 hours at USD 300 | 30 x 300 | USD 9,000/month |
| Distressed Core client B: base 30 hours + 25% | 30 x 1.25 = 37.5 hours x 300 | USD 11,250/month |
| Project (80 hours, fixed fee) | 80 x 300 x 1.25 | USD 30,000 |
| Overage: 6 hours at 1.25x | 6 x 300 x 1.25 | USD 2,250 |
| Portfolio: 2 Core (30 + 30) + 2 Advisory (9 + 9) + holdco 24 | 60 + 18 + 24 | 102 hours |
| Utilization | 102 / 120 | 85.0%, room for 18 hours; a third Core client (30 h) is declined or displaces Advisory |

## Deliverable

1. **Verdict line:** `Core tier, 30 hours/month at USD 300 = USD 9,000/month. Index 46.0 (Compliance); 90-day target: close by BD10 and 13-week cash live. Portfolio utilization 85.0% after this client.`
2. **Scoping worksheet:** hours by deliverable x rate; tier rationale; distress uplift.
3. **SOW** (`SOW-<client>-<date>.docx`) per `references/sow-template.md`; labeled `proposed`; never signed by the agent.
4. **Master tracker** (Sheet): client | tier | close lane | next board | next lender test | next tax/filing date | deliverable status | hours used vs budget | RAG. Plus ICS calendar export.
5. **Monday brief:** next 10 business days of obligations, red/amber items, capacity.
6. **Not checked:** items assumed from discovery and not verified.

House style applies. Fee figures are `[Est]` until the practitioner confirms the rate card.

## Red flags

- Practitioner is also owner/director/lender for the client with no written disclosure.
- Hours burn > 120% two months running.
- Two clients' board meetings or closes in the same week; quarter-end intake accepted.
- Client with all knowledge in one bookkeeper and no backup.
- Verbal scope additions with no change order; "unlimited advice" retainers.
- SOW silent on bookkeeping and tax preparation exclusions.

## Common mistakes

- Pricing from revenue band alone and ignoring stakeholder count and distress.
- Forgetting to budget the practitioner's own holdco time, so paid work absorbs it.
- Letting the Monday cash slot slide into other work; it is the one fixed slot.
- Treating an SOW exclusion as a courtesy rather than a boundary (scope creep into bookkeeping).
- Using one client's close lane and board dates for another.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Before each new engagement | Scoping, SOW, conflicts screen | Practitioner; client owner signs |
| Monday | Tracker refresh and brief | Practitioner (or delegate) |
| Friday | Review hours vs budget, next week prep | Practitioner |
| Monthly | Invoice reconciliation to time log | Practitioner |
| Quarterly | Re-tier, reprice, capacity plan | Practitioner |

## Sources

- AICPA Code of Professional Conduct, Independence (ET 1.200) and Statement on Standards for Consulting Services No. 1 (CS 100) for consulting engagement terms: https://www.aicpa-cima.com (verify current).
- Practitioner pricing and hours ranges: `research/06-strategic-cfo-holdco.md` §2.3-2.4 [Est]; no published source.
- Delaware annual tax dates: https://corp.delaware.gov/paytaxes/ (verify current); IRS filing due dates: https://www.irs.gov (verify current).

## Related

- `fractional-cfo-liability-shield`: personal exposure for the practitioner (trust fund recovery penalty, signature authority, D&O/E&O, rep letters, exit protocol); its clause bank extends this SOW's liability and exclusions terms.
