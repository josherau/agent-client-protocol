---
name: finance-stack-selector
description: >-
  Selects and sequences the finance system stack by company stage (GL/ERP, AP and spend, cards, payroll, FP&A, cap table,
  consolidation) with a 3-year TCO, scripted-demo test, migration plan and go-live review. Applies the "outgrown QBO"
  trigger test (2+ of 8 triggers) before recommending Sage Intacct, NetSuite or Dynamics. Use for "should we move off
  QuickBooks", "which ERP", "pick an FP&A tool", "Ramp vs Brex", "NetSuite vs Intacct", "stack review", "TCO". Not for
  chart-of-accounts design (accounting-foundation-setup), the close process (close-process-design), or SaaS license
  cleanup (saas-spend-audit).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, finance-health-diagnostic]
  feeds: [cfo-router, finance-org-design, close-process-design, internal-controls-design, holdco-consolidation-pack]
---

# Finance Stack Selector

Produces a 2-page recommendation memo: which systems the company should run at its current stage, whether it has genuinely outgrown its GL, what it will cost over 3 years including the cost of the workarounds it replaces, and how to migrate without losing the audit trail. Audience: owner/CEO (approve spend), controller (implement), auditor and lender (system of record and controls).

Vendor facts, prices and ownership change. Every vendor statement here is `[Est]` or dated; the executing agent re-verifies at selection time. Governing rule: **fix the process before buying the tool.** Do not buy FP&A software before the GL closes by BD10 on a stable chart of accounts; do not buy an ERP to fix a process problem.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to systems selection. Lenses firing by default: cash and capital (TCO), risk and controls, people. No tax or pricing bullet: this skill sets tooling, not commercial terms.

- **Start from the failing decision, not the feature list.** Name the decision the current stack cannot support (consolidate for the lender, pass audit, close by BD10); no named failure means "stay and fix the process". Premise-check "we have outgrown it" against the trigger count before any demo. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#erp-change-decision-and-rollout-rules))
- **TCO is cash by year, not a three-year total.** Show implementation and migration cash in year 1 against the workaround hours retired, and the month the replaced manual cost actually stops; a tool that pays back in year 3 on paper often pays back never if the workaround persists. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#erp-selection-five-areas-10-year-tco-lock-in))
- **Lock-in is the second-order cost.** Price the exit: data export, integration rebuild, auto-renew uplift and the cost of changing again in year 5. A cheaper vendor with weak export terms can cost more over the whole life than the leader. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#erp-selection-five-areas-10-year-tco-lock-in); [FW](../../resources/secret-cfo/FRAMEWORKS.md#unbundle-the-erp-into-a-four-layer-stack))
- **Technology risk divided by culture readiness.** A migration is a one-way door the team must be able to staff: if the controller is also the implementation lead and the month-end preparer, defer the go-live past a quarter-end or audit. Name the senior owner and the backfill. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#erp-change-decision-and-rollout-rules))
- **Vendor demos are incentive-shaped.** Score on the client's own scenarios and reference calls with customers of similar size, not on the vendor's rep or roadmap; the implementer's fee rises with scope, so a low quote can mean under-scoping. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#fpa-tool-flexibility-test))
- **Set a revisit trigger on the decision to stay.** If the answer is "not yet", write the metric (close days, entity count, audit finding) that reopens it rather than a calendar date. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#erp-change-decision-and-rollout-rules))

## When to use / when not

| Use | Route instead |
|---|---|
| Considering a move from QBO/Xero to Intacct, NetSuite, Dynamics | CoA, policy manual, GAAP conversion → `accounting-foundation-setup` |
| New client stack review or stage change | Close calendar and thresholds → `close-process-design` |
| Choosing card/AP/payroll/FP&A/cap-table tools | Reducing license waste → `saas-spend-audit` |
| Multi-entity consolidation tooling | Consolidation procedure itself → `holdco-consolidation-pack` |
| Controls requirements driving the system choice | Control design → `internal-controls-design` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Revenue, entity count, currencies, transaction volume (JE lines/month) | Accounting system, `CLIENT.md` | Yes | STOP; request an export of 3 months of JE counts |
| Current stack inventory: system per data domain, owner, annual cost, integrations | Client, bank/card statements (recurring software charges) | Yes | Build from the last 12 months of card/AP statements; flag unknowns |
| Close days (last 3 closes), hours spent on spreadsheet workarounds | Controller | Yes | STOP for trigger scoring; estimate marked `[Est]` only with owner consent |
| Audit/lender/investor requirements (GAAP, audited, system controls) | Credit agreement, investor docs | Yes | Ask; assume none and say so |
| Finance diagnostic (domains 1, 9) | `finance-health-diagnostic` | Yes | Run lite; if domain 1 < 2, recommend process fix before any purchase |
| Vendor quotes (license, implementation) | Vendors, implementer | For TCO | Use placeholder ranges labeled `[Est]`; mark TCO "indicative" |

## Procedure

**Model routing:** Inventory pull from statements, trigger counting and TCO arithmetic are mechanical (Haiku/script). Requirements ranking, vendor fit, demo design and the recommendation are judgment (top model).

1. **Inventory the current stack.** One row per data domain (GL, AP, AR/billing, expense/cards, payroll/HRIS, inventory, FP&A, equity, BI, consolidation). Record system of record, owner, annual cost, integration method and whether any business-critical process lives only in a spreadsheet. *Check:* every domain has a row or "none"; costs tie to the last 12 months of statements within 5%.
2. **Run the "outgrown QBO" trigger test.** Count the true triggers (evidence required for each):
   1. Multi-entity consolidation with intercompany eliminations needed monthly (QBO has no native consolidation or intercompany automation; the workaround spreadsheet is the signal).
   2. More than 5-10 entities, multiple currencies, or intercompany loans needing automated elimination.
   3. Revenue above about USD 10-20M [Est] **and** audited statements or lender-required GAAP.
   4. ASC 606 complexity: multi-element contracts, usage-based pricing, subscription deferrals, percentage-of-completion (project accounting).
   5. Inventory costing beyond simple FIFO (landed cost, lot/serial, multi-warehouse).
   6. Close takes > 10 BD primarily because of spreadsheet work.
   7. Approval workflows, audit trail and role-based permissions needed for SOX-like controls or investors.
   8. Volume above about 5,000 JE lines per month or performance issues [Est].

   **Two or more true triggers** supports moving up; fewer means fix process first. *Check:* a trigger table with evidence reference per row.
3. **Place the company on the stage table** (below) and shortlist 2-3 vendors for each domain that fails the fit test. One tool per job; avoid stacking. *Check:* each shortlisted vendor satisfies SSO/MFA and has an open API.
4. **Rank requirements** (15-30; must/should/nice) and weight them. Requirements to include by default: audit trail and JE approval workflow; intercompany; role-based access; ASC 606 schedules where relevant; dimension reporting; API; SSO/MFA; consolidation and multi-currency; cost. *Check:* weights sum to 100; each must-have is testable in the demo.
5. **Run a scripted demo on the client's own scenarios**: an intercompany transaction between two entities; a deferred-revenue schedule from a real contract; a consolidated P&L with eliminations; an approval workflow with a rejected entry; a month-end close checklist; an audit-trail extract for a sampled JE. Score each 0-5. Implementer quality matters more than the software: obtain 2 partner references for similar clients and ask for implementation hours by phase. *Check:* scoring sheet saved with scenarios and evidence screenshots.
6. **3-year TCO** = license + implementation + integrations + admin headcount + training + data migration, **minus** the replaced workaround cost (hours x rate x 36). Budget implementation at 1-2x annual license [Est]; mid-market NetSuite implementations commonly run USD 25-150K+ [Est, verify with partner quotes]. Show the TCO of staying put (workaround hours, audit overruns, error cost). *Check:* both TCOs on one table; delta and break-even month stated.
7. **Migration plan.** Freeze at a month-end; migrate balances plus open items plus 24 months of history, not full history; parallel-run one closed month; opening trial balance reconciled and signed by controller and CFO; user access matrix before go-live; retain the legacy export for the audit retention period. *Check:* migrated TB equals legacy TB at the cutover date to USD 0; open AR/AP detail ties to control accounts.
8. **Post-go-live review at 30/60/90 days:** close days, error rate (post-close adjustments), adoption (users logging in, manual JEs), integration failures. *Check:* targets set in the memo (for example close <= BD8 by day 90).
9. **Memo and decision.** Recommend, with the 2 runner-ups and why they lost. Never sign contracts or commit spend; label `proposed`. Route contract terms to `commercial-legal:vendor-agreement-review`.

### Stage reference architecture [Est]

| Stage (annual revenue) | GL | Spend / cards / AP | Payroll / HR | FP&A | Equity |
|---|---|---|---|---|---|
| Seed to USD 3M | QBO Plus | Card with bill pay (Ramp, Brex, Mercury) | Gusto | Templated spreadsheet | Carta (if venture) |
| USD 3-10M | QBO Advanced or Xero; Sage Intacct if multi-entity, inventory or project accounting | Ramp or Brex + bill.com / Ramp Bill Pay | Gusto, Rippling, Paycom | Spreadsheet driver model, or Jirav, Fathom, Runway, Mosaic | Carta |
| USD 10-30M | Sage Intacct, NetSuite (entry), Dynamics 365 Business Central | Card + AP automation (Bill, Tipalti, Coupa for larger) | Rippling, ADP, Paylocity | Mosaic, Cube, Planful, Pigment, Drivetrain, Abacum, Datarails | Carta |
| USD 30-100M+ | NetSuite, Sage Intacct, Dynamics 365 | Full P2P (Coupa, Ramp procurement) | ADP, Workday, Rippling | Anaplan, Pigment, Planful, Cube, Adaptive | Carta |

Vendor-status notes (verify at selection): Capital One completed its acquisition of Brex on 2026-04-07 (Capital One newsroom, 10-Q Q1/Q3 2026; verified 2026-12-07), so confirm Brex product, pricing and credit policy terms post-close. Causal was acquired by LucaNet (2024) [unverified]. AI-native GL/ERP entrants (Rillet, Campfire, Digits) compete for USD 5-50M companies [unverified]; assess audit-readiness and auditor acceptance before recommending for audited entities. Carta's 409A product: the safe harbor requires an independent appraisal (Treas. Reg. §1.409A-1(b)(5)(iv)); see `equity-incentive-design`.

Card/spend comparison axes: credit-limit method (cash-balance vs underwriting), GL integrations, bill-pay fees, rewards/fees, reimbursements, procurement features, international. Payroll: Gusto (small), Rippling (HRIS + IT + payroll), ADP/Paycor/Paylocity (multi-state, benefits administration).

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| < 2 triggers true | Stay; fix process (close checklist, CoA, recs) first |
| >= 2 triggers true, TCO delta negative (stay is cheaper) | Move only if triggers 3, 4, 7 (audit, rev rec, controls) are among them; state the risk cost explicitly |
| >= 2 triggers true and delta positive | Recommend move; schedule at a fiscal-year boundary |
| Diagnostic domain 1 < 2 (close or recs unreliable) | No ERP and no FP&A purchase; remediation first |
| GL closes > BD10 or CoA unstable | Do not buy FP&A software |
| Candidate lacks SSO/MFA or open API | Disqualify |
| Two tools doing one job | Consolidate before adding |
| Implementation quote < 0.5x annual license for multi-entity | Treat as under-scoped; request a fixed-scope SOW |
| Audited entity | Confirm auditor accepts the system and its SOC 1 Type 2 report (`internal-controls-design`) |
| Contract term > 3 years or auto-renew uplift > 7% | Negotiate; route `commercial-legal:vendor-agreement-review` |

### Secret CFO playbook additions
- **Change only under a burning platform.** Replace the ERP only if the business cannot consolidate, fails audit or cannot close; otherwise re-review in about 12 months. Ignore sunk cost; early manufacturers choose the MRP first. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#erp-change-decision-and-rollout-rules)
- **Whole-life view for core systems.** Beside the 3-year TCO, show a 10-year discounted whole-life cost including the cost of failure, and score vendor strength (independent references) and exit cost (customer or hostage?). (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#erp-selection-five-areas-10-year-tco-lock-in)
- **Buy core, build edge; unbundle consciously.** Never build an ERP; build bespoke tools only at edges the team can maintain, behind a market scan, sandbox and review gate. For each ERP role decide: eliminate, ERP, point tool or spreadsheet. Target stack: transactions, accounting system of record, data integration, intelligence layer. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#buy-core-build-edge-and-vibe-coding-governance), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#unbundle-the-erp-into-a-four-layer-stack)
- **Rollout rules.** Master data first; best people backfilled and full-time; off-the-shelf over custom code (custom code once cost over USD 500k to change a year-end); a single senior owner with a PMO; a fallback plan; brief auditors early; reconcile BI to the ledger. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#erp-change-decision-and-rollout-rules)

## Formulas

- **Trigger count** = number of triggers with evidence (>= 2 supports a move).
- **3-year TCO (new)** = 3 x annual license + implementation + integrations + 3 x admin cost + training + migration.
- **3-year cost (stay)** = 3 x current license + 36 x monthly workaround hours x loaded hourly rate + quantified error/audit-overrun cost.
- **TCO delta** = TCO(new) - cost(stay). **Break-even** = months until cumulative savings from workaround removal cover the delta.
- **Weighted score** = Sum(weight x score) over requirements.

**Worked example** (Client X, 4 entities, USD 18M revenue, audited, FY26) [Calc, inputs `[Est]`]:

| Item | New (NetSuite entry) | Stay (QBO + spreadsheets) |
|---|---|---|
| License, 3 years | 3 x 30,000 = USD 90,000 | 3 x 1,500 = USD 4,500 |
| Implementation (1.5x annual license) | USD 45,000 | 0 |
| Integrations | USD 15,000 | 0 |
| Admin (0.25 FTE at USD 120,000, 3 yrs) | USD 90,000 | 0 |
| Consolidation workaround: 40 h/month at USD 75 x 36 | 0 | USD 108,000 |
| **3-year total** | **USD 240,000** | **USD 112,500** |

Triggers true: 1 (monthly consolidation), 2 (4 entities with intercompany loans), 3 (USD 18M revenue and audited), 6 (close BD13 from spreadsheets) = 4 of 8. TCO delta = USD 127,500 against the move. Recommendation: **move**, because triggers 3 and 6 carry cost not in the table (audit fee overrun and error risk), but the memo must quantify those; if they total less than USD 127,500 over 3 years, defer one year and fix process first. Break-even is not reached on workaround savings alone.

## Deliverable

1. **Verdict line:** `Move to Sage Intacct or NetSuite at FY27 start: 4 of 8 triggers true. 3-year TCO USD 240,000 vs USD 112,500 to stay [Est]; the USD 127,500 premium is justified only if audit-overrun and control risk exceed it.`
2. **Trigger table** (trigger | true/false | evidence).
3. **Stack map** (current vs recommended by domain, with annual cost).
4. **Scoring matrix** (weights x scores, demo evidence).
5. **TCO table** (new vs stay, 3 years) and break-even.
6. **Implementation timeline** (freeze date, parallel month, go-live, 30/60/90 review) and risk list.
7. **Not checked:** vendor quotes not obtained, references not called.

Two pages plus appendices. Label `proposed`.

## Red flags

- Buying an ERP to fix a close that is slow because nobody owns the checklist.
- Single bookkeeper holds all credentials and process knowledge.
- Spreadsheet is the only record for revenue, inventory or intercompany.
- Implementation quote with no named implementer references.
- No SSO/MFA on finance systems; shared logins.
- FP&A tool purchased while the GL still closes after BD10.
- Parallel run skipped; opening balances not tied to legacy TB.

## Common mistakes

- Comparing license prices and ignoring implementation, admin and workaround costs.
- Migrating full history instead of balances, open items and 24 months.
- Demoing vendor scripts instead of the client's scenarios.
- Cutting over mid-month.
- Stacking a second AP or expense tool instead of configuring the first.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Annual, with budget | Stack review against trigger test | CFO; owner approves spend |
| At stage change (revenue, entities, audit, raise) | Full selection | CFO; controller implements |
| 30/60/90 days after go-live | Post-implementation review | Controller; CFO signs |
| Contract renewal minus 120 days | Renewal and replacement check | CFO |

## Sources

- Treas. Reg. §1.409A-1(b)(5)(iv)(B)(2)(i) (independent appraisal within 12 months presumed reasonable) and (iii) (start-up illiquid stock): eCFR title 26 §1.409A-1.
- Capital One, "Capital One completes acquisition of Brex" (April 2026): https://www.capitalone.com/about/newsroom/capital-one-completes-acquisition-of-brex/ (verified 2026-12-07).
- AICPA SOC 1 / SOC 2 reporting guidance for vendor reliance: https://www.aicpa-cima.com.
- Trigger list, stage table and implementation ranges: `research/06-strategic-cfo-holdco.md` §2.5 [Est, practitioner]; vendor pricing must be re-quoted.
