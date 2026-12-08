---
name: finance-ai-roadmap
description: >-
  Plans how a CFO deploys AI and automation inside the finance function: a use-case inventory scored by hours saved
  times manual error exposure times control uplift, a gate on AI-output risk, controls over AI outputs (SOX/ICFR-style
  review evidence, sampling, change management, COSO 2013 principles by number), data readiness, build versus buy, a
  90-day and 12-month roadmap, and an ROI calculation with payback in months. Use when a user says "where should we
  use AI in finance", "automate the close", "AI for AP and reconciliations", "finance AI roadmap", "can we trust AI
  coded entries", "payback on a finance automation tool". Not for pricing an AI product (ai-and-usage-based-pricing),
  selecting the ERP or core stack (finance-stack-selector) or designing the control matrix itself (internal-controls-design).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, finance-stack-selector, internal-controls-design, close-process-design, finance-org-design, business-case-evaluator, spend-and-vendor-optimization]
  feeds: [internal-controls-design, close-process-design, finance-org-design, audit-readiness, board-pack-builder, kpi-architecture, operating-rhythm]
---

# Finance AI Roadmap

Produces the plan to put AI and automation into the finance function without weakening the controls: a scored inventory of use cases, the phase each belongs in, the control and review evidence each needs, a data-readiness score, a build-or-buy decision, a 90-day plan and a 12-month roadmap, and the ROI with payback in months. Audience: the CFO who funds it, the controller who runs it, the auditor who tests it, and the CEO or board who approves spend. Governing rule: **automate the work, never the accountability; a named human signs every output that reaches the books, and the evidence of the review is kept.** Deterministic rules and matching come before AI; AI comes before nothing that posts, pays or reports without review.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to finance automation. Lenses firing by default: risk and controls, cash and capital (payback), people and incentives (who owns each output), stakeholders (auditor, board). No pricing bullet: this skill sets internal process, not commercial terms.

- **Deterministic first, AI second.** Rules, matching and templates fix most exceptions at lower risk and cost. Use AI only where the input is unstructured (invoices, contracts, emails) or the work is drafting. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules))
- **Value is hours times exposure times uplift, gated by output risk.** A use case that saves 120 hours but produces wrong entries that post unseen is a control failure, not a saving. Score value and AI-output risk separately, and let risk set the review design. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **Payback is on cash, and on net hours.** Count hours saved net of review time, tool subscription, implementation and oversight. Fund projects that pay back inside 18 months `[Est]`, or that close a named audit finding. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#subscriber-cash-lifecycle-versus-cac-payback); [FW](../../resources/secret-cfo/FRAMEWORKS.md#false-financialization-and-discovery-stage-ai-spend))
- **One named owner per output.** Each AI output has a preparer (the tool), a reviewer (a named person) and an owner of the number. Saved hours are redeployed or removed in the plan, or the saving does not exist. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#attribution-only-where-defensible-squad-roi))
- **Data is the constraint.** Messy vendor masters and an inconsistent chart of accounts make every tool look bad. Fix the data custody and mapping first. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#data-custodianship-seven-steps-to-win-the-data-mandate))
- **Stakeholders: the auditor sees it first.** Tell the audit partner before go-live: what the tool does, which controls rely on it, and the evidence retained. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#ai-audit-quality-tracking-and-quality-first-fee-stance))

## When to use / when not

| Use | Route instead |
|---|---|
| Deciding where to deploy AI in AP, close, reconciliations, forecasting, reporting | Selecting the core ERP, AP or FP&A system → `finance-stack-selector` |
| Control design and review evidence for AI outputs | The full risk and control matrix, SoD, SOX readiness → `internal-controls-design` |
| ROI and payback of a finance automation project | Large capital case with NPV and hurdle rates → `business-case-evaluator` |
| Close acceleration targets | Close calendar and thresholds → `close-process-design` |
| Team shape after automation | `finance-org-design` |
| Month-end journal drafting with a cited source | **[existing]** `close:je`, `close:categorize` |
| Pricing an AI product the company sells | `ai-and-usage-based-pricing`, `ai-unit-economics` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Finance process inventory with monthly hours by task and by role | Time study, close checklist, controller interview | Yes | STOP. Run a 2-week time sample; do not guess hours. |
| Loaded cost per hour by role | Payroll (Gusto), benefits | Yes | Use USD 60 per hour `[Est]` and mark it. |
| Error and rework history: restatements, audit adjustments, duplicate payments, late closes | Audit PBC, AP records, close log | Yes | Score error exposure from the controller's judgment; flag `[Est]`. |
| Current systems and data: ERP, bank feeds, document sources, vendor master quality | `CLIENT.md`, IT | Yes | Data-readiness score defaults to 0 until reviewed. |
| Control environment: key controls, SoD, auditor reliance | `internal-controls-design` files, auditor letters | Yes | Run `internal-controls-design` scorecard first. |
| Data and privacy constraints: contracts, customer data, regulated data | Legal | Yes | No client or patient data into any tool until cleared. |
| Budget, headcount constraints, tool preferences | CFO, CEO | Yes | Ask once. |
| Auditor and board expectations | Audit partner, board chair | Yes if audited | Schedule a pre-implementation call. |

## Procedure

**Model routing:** Steps 2, 3, 6 and 9 (scoring, sample sizes, ROI) are mechanical: script or Haiku subagent using `references/scoring-and-roi-model.md`. Steps 1, 4, 5, 7, 8 and 10 (scope, controls, data readiness, build or buy, roadmap, recommendation) need the top model.

1. **Frame the decision.** Options include "no AI project; fix process and data first". Name the decider and the funding limit. State the target outcome in USD and days (for example, 2 working days off the close and USD 120,000 of annual run-rate cost avoided). *Check:* the goal is a number with a date.
2. **Build the use-case inventory.** For each task: owner, monthly hours, input type (structured, semi-structured, unstructured), system, current control, and errors in the last 12 months. *Check:* at least 15 tasks from AP, AR, close, reconciliations, forecasting and reporting, with hours that tie to the time sample.
3. **Score each use case.** Value score = net hours saved per month × manual error exposure (1-5) × control uplift (1-5). Manual error exposure = likelihood × size of loss in the current process. Control uplift = how much the control improves (for example, 100% of the population tested instead of a sample). Separately set **AI-output risk** (1-5): 1 = reversible, low-stakes draft; 3 = feeds a review; 5 = posts or pays. *Check:* every use case has four numbers and a one-line rationale.
4. **Assign phase by risk.** AI-output risk 1-2 and score above 400: phase 1 (days 0-90). Risk 3-4 and score above 200: phase 2 (months 4-12), with full review evidence. Risk 5: suggest-only; the AI never posts, pays or files. Score below 100: use existing licensed tools under the written policy, no project. *Check:* each phase has no more than 3 use cases at once.
5. **Design controls over AI outputs.** For each use case, specify (a) the **information produced by the entity** (IPE) the tool reads: source, completeness and accuracy check; (b) the **review**: named reviewer, what they compare to, tolerance in USD, and the evidence kept (sign-off, timestamp, exception list); (c) the **sampling plan** for reliance (below); (d) **change management**: model, prompt and rule versions logged, tested on a fixed regression set before change; (e) **access and segregation**: the tool has read access only unless approved, and no one approves an output they prepared; (f) **fallback**: manual procedure and the owner. Map to COSO 2013 by number: risk assessment (Principles 7, 8 and 9 for fraud and change), control activities (Principles 10, 11 for technology general controls, and 12 for policies), information (Principle 13), monitoring (Principles 16 and 17) [unverified at primary source: COSO 2013 is a paid publication; principle numbering from the framework as published]. For an SEC registrant, management's ICFR evaluation must use a suitable, recognized control framework (17 CFR 240.13a-15(c)). *Check:* the control file can be handed to the auditor with no verbal explanation.
6. **Size the sample to earn trust.** To claim an error rate below 5% at 95% confidence with zero errors in the sample, test 59 items; for below 2%, 149 items (n = ln 0.05 ÷ ln (1 − p) rounded up) `[Calc]`. Move a use case from 100% review to sampled review only after the sample passes and the next two months stay inside tolerance. *Check:* the move rule is written and dated.
7. **Score data readiness (0-2 each, total 0-10).** Chart of accounts consistent and mapped; vendor and customer masters deduplicated; documents accessible in one repository; API or export access to the ERP and bank; retention and permissions defined. Below 6: fix data first (phase 0, 30 days). *Check:* the readiness table is dated and each fix has an owner.
8. **Decide build or buy.** Buy when the use case is common (AP capture, bank matching, reconciliations), the vendor has a SOC report, and exit is easy. Build or configure in-house when the logic is specific to the company, the volume is high, or the data cannot leave. Pilot with a bake-off on the same 200 documents: accuracy, exceptions, time to review, cost per item. *Check:* a one-page decision with 3-year cost, exit plan and vendor SOC status.
9. **Compute ROI and payback.** Net monthly benefit = hours saved × loaded cost − tool cost − oversight hours × loaded cost. Payback (months from go-live) = one-time cost ÷ net monthly benefit. 12-month ROI = (benefit months × net benefit − one-time cost) ÷ one-time cost. Fund when payback ≤ 18 months `[Est]`, or when the use case closes a named audit finding. *Check:* benefits are cash or capacity that the plan removes or redeploys.
10. **Recommend and set triggers.** One recommendation, a confidence, and a trigger: stop or pause a use case when exception rate exceeds tolerance for two consecutive months, a control deficiency is reported, or payback slips beyond 24 months. *Check:* each trigger has a metric, a threshold, an owner and a date.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| AI-output risk 5 (posts, pays, files) | Suggest-only; named human posts; no autonomous execution |
| Score > 400, risk ≤ 2, data readiness ≥ 6 | Phase 1; start now |
| Score > 200, risk 3-4 | Phase 2; 100% review at first; sampled after the sample test passes |
| Data readiness < 6 | Phase 0 data fixes before any tool |
| Payback > 18 months and no audit finding | Defer or do deterministically |
| Tool needs client, patient or regulated data and legal has not cleared | Stop |
| Vendor has no SOC report and the output feeds the books | Do not buy; or compensating control approved by the controller |
| Exception rate above tolerance 2 months running | Pause; root-cause; revert to manual |
| Saved hours not redeployed or removed in the plan | Benefit is zero in the ROI |
| Auditor not told before go-live | Hold go-live |

**Phase plan**

| Window | Deliver | Gate |
|---|---|---|
| Days 0-30 | Time sample, inventory, scores, data readiness, AI use policy, auditor briefing | Readiness ≥ 6 or data plan |
| Days 31-60 | Bake-off on 200 items, controls file, regression set, pilot on one entity | Accuracy ≥ 98% on bake-off `[Est]` |
| Days 61-90 | Go-live for phase 1 with 100% review, evidence retained, month-end checked | Zero unreconciled exceptions at close |
| Months 4-6 | Move to sampled review where the sample test passes; start phase 2 pilots | Sample test passed twice |
| Months 7-12 | Phase 2 go-live, cost review, org changes, annual control test with auditor | Payback on track; no deficiency |

## Formulas

- **Value score** = net hours saved per month × manual error exposure (1-5) × control uplift (1-5).
- **Net monthly benefit** = hours saved × loaded USD per hour − tool USD per month − oversight hours × loaded USD per hour.
- **Payback (months)** = one-time cost ÷ net monthly benefit. **12-month ROI** = (months live × net benefit − one-time cost) ÷ one-time cost.
- **Sample size for zero errors** n = ln(0.05) ÷ ln(1 − p) for error-rate bound p at 95% confidence (59 for p = 5%; 149 for p = 2%).
- **FTE equivalent** = hours saved per month ÷ 160.

**Worked example** `[Calc]`. A company with USD 40M revenue, one finance team, loaded cost USD 60 per hour `[Est]`. Hours saved are net of review time. All figures hypothetical.

| Use case | Hours/mo | Error exposure | Control uplift | Score | AI risk | Net benefit USD/mo | One-time USD | Payback (months) | Phase |
|---|---|---|---|---|---|---|---|---|---|
| A. AP invoice capture and coding suggestion | 120 | 3 | 4 | 1,440 | 2 | 4,400 | 26,000 | 5.9 | 1 |
| C. Bank and subledger reconciliation matching | 60 | 4 | 5 | 1,200 | 2 | 1,620 | 18,000 | 11.1 | 1 |
| F. Accrual and journal-entry suggestions | 50 | 4 | 4 | 800 | 4 | 1,280 | 20,000 | 15.6 | 2 |
| E. Contract data extraction for revenue review | 30 | 5 | 4 | 600 | 4 | 420 | 15,000 | 35.7 | Defer |
| B. Card and bank transaction categorisation | 80 | 2 | 3 | 480 | 2 | 4,040 | 6,000 | 1.5 | 1 |
| D. Flux commentary drafting | 40 | 3 | 2 | 240 | 4 | 1,200 | 5,000 | 4.2 | 2 |
| H. Board narrative first drafts | 25 | 2 | 1 | 50 | 3 | policy only | 0 | n/a | Policy |
| G. Collections email drafts | 45 | 1 | 1 | 45 | 1 | policy only | 0 | n/a | Policy |

Net benefit for A: 120 × 60 = USD 7,200 − tool USD 2,200 − oversight 10 × 60 = USD 600 = **USD 4,400 per month**. C: 60 × 60 = 3,600 − 1,500 − 8 × 60 (480) = **USD 1,620**. B: 80 × 60 = 4,800 − 400 − 6 × 60 (360) = **USD 4,040**. F: 3,000 − 1,000 − 12 × 60 (720) = **USD 1,280**. D: 2,400 − 300 − 15 × 60 (900) = **USD 1,200**. E: 1,800 − 900 − 8 × 60 (480) = **USD 420**.

**Phase 1 (A, B, C):** net benefit 4,400 + 4,040 + 1,620 = **USD 10,060 per month**; one-time 26,000 + 6,000 + 18,000 = **USD 50,000**; payback = 50,000 ÷ 10,060 = **5.0 months** from go-live. Hours saved 260 per month (1.6 FTE). If go-live is month 3, 9 months of benefit in year 1: 9 × 10,060 − 50,000 = **USD 40,540**, 12-month ROI 81%. **Phase 2 (D, F):** net 2,480 per month, one-time USD 25,000, payback **10.1 months**. **E** is deferred: payback 35.7 months exceeds 18; revisit only if it closes a named audit finding. Zero-cost uses (G, H) run under the written policy on existing licences.

*Control sizing for A:* to move invoice coding from 100% review to 10% sampled review at a 2% error bound, the pilot needs 149 coded invoices with zero errors (0.98^149 = 4.9%). At 120 hours saved the review burden falls from about 10 hours to 4 hours per month `[Est]`; the extra saving is not counted in the base case.

## Deliverable

1. **Verdict first:** `Phase 1 (AP coding, bank categorisation, reconciliation matching): USD 10,060 per month net, USD 50,000 one-time, payback 5.0 months, USD 40,540 net in year 1, 260 hours (1.6 FTE) redeployed. Phase 2 (flux, accruals): payback 10.1 months. Defer contract extraction (35.7 months). Confidence 70% that phase 1 hits payback within 8 months; pause any use case if exceptions exceed tolerance for two months.`
2. **Inventory and scoring table** (task | hours | exposure | uplift | score | AI risk | phase).
3. **Controls file per use case:** IPE check, reviewer, tolerance, evidence retained, sample plan, change log, fallback; COSO principle numbers.
4. **Data-readiness table** with owners and dates.
5. **Build-or-buy memo:** options, 3-year cost, SOC status, exit.
6. **90-day plan and 12-month roadmap** with gates.
7. **ROI table:** use case | net benefit | one-time | payback | 12-month ROI; sensitivity at 50% hours realised.
8. **AI use policy** (one page): approved tools, data allowed, who reviews, who signs.
9. **Not checked:** auditor acceptance, privacy and contract review, tool security assessment, and tax or legal effects of any data transfer. Status `proposed`.

## Red flags

- Hours saved quoted gross of review time, with no oversight cost in the ROI.
- An AI tool that posts journal entries, releases payments or files returns without a named human.
- A pilot judged on demos, not on a fixed test set of 200 or more real items.
- No log of model, prompt or rule versions; no regression test before a change.
- Client or patient data pasted into an unapproved tool.
- Saved hours with no redeployment plan.
- Vendor with no SOC report feeding the ledger.
- Sampling a handful of items and declaring accuracy above 98%.
- Auditor learns of the tool during fieldwork.

## Common mistakes

- Starting with the flashiest use case (narrative, forecasting) instead of the high-volume, low-risk ones.
- Scoring value without error exposure, so a boring reconciliation loses to a drafting tool.
- Treating AI accuracy as fixed; it drifts with vendor changes, input mix and prompt edits.
- Buying five tools for five tasks that one platform with a rule engine handles.
- Forgetting the cost of exceptions: 2% wrong on 5,000 items is 100 items to fix.
- Counting FTE savings when no one leaves and no work is added.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Quarterly | Use-case inventory refresh, score and phase review | CFO; controller |
| Monthly | Exception rate, review evidence completeness, hours and cost vs plan, version log | Controller |
| Before any change to a model, prompt or rule | Regression test and sign-off | Controller; IT |
| Annually | Control test with the auditor; payback true-up; policy review | CFO; auditor; audit committee |

## Sources

- 17 CFR 240.13a-15(c) (eCFR as of 2026-12-01): ICFR evaluation uses a suitable, recognized control framework. 
- COSO, *Internal Control - Integrated Framework* (2013): principles cited by number only [unverified at primary source: paid publication].
- Sampling arithmetic: standard zero-failure binomial bound `[Calc]`. Cost and hours are `[Est]` inputs from the client's time sample.
- Related stack skills: `internal-controls-design`, `close-process-design`, `finance-stack-selector`, `finance-org-design`, `business-case-evaluator`.
- Verification log: `verification/spinout-ai-results.jsonl`. Model: `references/scoring-and-roi-model.md`. Verify current as of 2026-12-08.
