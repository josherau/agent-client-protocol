---
name: internal-controls-design
description: >-
  Designs and assesses internal controls for a US private company with $2M-$100M revenue: COSO 2013 17-principle
  scorecard, one risk-and-control matrix (RCM) shared with the audit-readiness PBC list as SAS 145 requires,
  segregation-of-duties matrix with compensating controls, delegation of authority, fraud-risk assessment with ACFE
  data, vendor-bank-change and payment controls, SOC report reliance, and a SOX-readiness path. Use when a user
  says "internal controls", "COSO", "risk control matrix", "segregation of duties", "delegation of authority",
  "fraud risk", "BEC", "vendor bank change", "SOC 2 report", "SOX readiness", "control deficiency". Not for control
  testing at a public company (finance:sox-testing), payment-fraud tooling (payment-fraud-controls), or the audit
  itself (audit-readiness, audit-close-out).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, close-process-design, accounting-foundation-setup, finance:sox-testing]
  feeds: [audit-readiness, audit-close-out, payment-fraud-controls, erm-risk-register, board-pack-builder, exit-readiness-program, finance-health-diagnostic]
---

# Internal Controls Design

Produces a control environment that a small finance team can actually run: a scored COSO assessment, a single RCM, an SoD matrix with compensating controls, a delegation-of-authority (DOA) matrix, a fraud-risk register with analytics, and a path to SOX-style discipline if an IPO or public buyer is in view. Audience: CEO, board, auditor, lender, insurer.

Principle: **one matrix, two consumers.** The RCM built here is also the source for the audit PBC list in `audit-readiness` (SAS 145 asks for process narratives, significant-risk controls, journal-entry controls, IT environment and general IT controls). Every control row carries an RCM ID, and the PBC item cites that ID. Controls that exist only in someone's head do not exist for audit purposes. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to control design. Lenses firing by default: risk and controls, people. No tax or pricing bullet: this skill sets controls, not commercial terms.

- **Start from the loss that would change a decision, not the framework.** Rank processes by what an undetected error or theft would cost relative to materiality; spend the control budget on cash disbursement, vendor master, payroll and manual JEs, and accept lighter review elsewhere. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules); [FW](../../resources/secret-cfo/FRAMEWORKS.md#five-stage-control-evolution))
- **Each added control states its benefit and its owner.** A control with no measurable benefit and no named performer gets cut in the next review; test whether a deterministic automation (a payment block, a system-enforced approval) replaces a human check before adding one. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules))
- **The approver owns the error just under the limit.** Set each DOA limit knowing someone will cluster approvals beneath it; pair the limit with a split-transaction analytic and an independent review of the largest items below it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response); [FW](../../resources/secret-cfo/FRAMEWORKS.md#delegation-of-authority-doa-and-board-decision-hygiene))
- **Size fraud scenarios together.** Management override, a collusive vendor and a weak ERP access review are correlated; when the owner or CEO is the approver of last resort, the compensating control must sit with someone who can say no to them (board chair or CFO). ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing); [FW](../../resources/secret-cfo/FRAMEWORKS.md#balance-sheet-fraud-scan))
- **Balance sheet first when rebuilding.** Name an owner per balance-sheet account and classify each historical misstatement (innocent, negligent, deliberate) before adding monitoring layers; controls built over unreconciled accounts test nothing. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-control-environment))
- **Reopen on events.** A new entity, ERP, acquisition, a first lender covenant or an audit finding resets the control set; write that trigger into the roadmap instead of a calendar review. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#five-stage-control-evolution))

## When to use / when not

| Use | Route instead |
|---|---|
| Controls scorecard, gap list, roadmap | Testing controls at a public company → `finance:sox-testing` |
| Building the RCM; SAS 145 prep | PBC list and timeline → `audit-readiness` [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
| SoD conflicts, DOA matrix | Treasury and wire controls tooling → `payment-fraud-controls`, `bank-counterparty-risk` |
| Fraud risk assessment, analytics | Risk register across the enterprise → `erm-risk-register` |
| Vendor SOC report review | Insurance limits → `insurance-program-review` |
| IPO or PE-exit-to-public path | Exit program → `exit-readiness-program` |
| Fixing an AU-C 265 deficiency | Audit response → `audit-close-out` [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Entity list, revenue, headcount in finance, systems | `client-context-setup` | Yes | Ask the ≤5 intake questions; STOP the matrix without systems and roles. |
| Org chart with who does what in finance (names, roles) | CEO, controller | Yes | STOP the SoD matrix. |
| Process narratives or interviews: O2C, P2P, payroll, treasury, inventory, fixed assets, close, tax, IT | Process owners | Yes | Build narratives by interview; mark "unvalidated". |
| User and admin access lists for ERP, bank, payroll, billing, card, expense | Systems | Yes for ITGC rows | List each missing system. |
| Recent audit letter (AU-C 265), prior fraud incidents | Auditor, CEO | Optional | Note as not considered. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
| Materiality | `close-process-design` | Yes | Use [Est] and label. |
| Crime/fidelity policy limits | Broker | Optional | Note limit unknown. |

## Procedure

**Model routing:** populating the RCM from narratives, SoD conflict detection from access exports, DOA arithmetic, fraud analytics queries and sample-size lookup are mechanical (Haiku/script). Risk scoring, compensating-control design, deficiency classification and recommendations are top model.

1. **Scope.** Entities, significant accounts (above performance materiality or high risk), key processes (O2C, P2P, payroll, treasury, inventory, fixed assets, close, tax, IT). *Check:* scope table lists each process, owner, system of record, accounts touched.
2. **Document processes.** One-page narrative and flowchart each. *Check:* each narrative names the system, the people, and the points of approval.
3. **Entity-level assessment: COSO 2013 17 principles** (`references/coso-scorecard.md`). Score each 0 absent, 1 ad hoc, 2 documented, 3 operating, 4 monitored. Effective requires all five components and the relevant principles present and functioning and operating together; any principle scoring ≤ 1 is a gap. *Check:* each score cites evidence (signed code of conduct, board minutes, access reports).
4. **Build the RCM** (`references/rcm-template.md`): per risk (what could go wrong) → assertion (existence, completeness, accuracy, valuation, rights and obligations, presentation, cutoff) → control (who, what, when, evidence) → type (preventive or detective; manual or automated) → frequency → key or non-key → owner → system → evidence artifact (PBC item) → SAS 145 flag (SR significant risk, JE journal-entry control, SI substantive-insufficient, ITGC) → SoD note → test sample. *Check:* every key risk maps to at least one control, every key control to an evidence artifact and an owner. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
5. **Prioritize risks:** likelihood 1-5 × impact 1-5; score ≥ 15 requires a control; residual after controls ≥ 12 for fraud risks requires an added control. *Check:* the register shows inherent and residual scores.
6. **Segregation of duties** (`references/sod-and-doa.md`). Four duty families: authorization, custody, recording, reconciliation/review. Run the high-risk conflict list against the access export and org chart. Where separation is impossible, assign a compensating control from the ranked small-team list and name the independent reviewer. *Check:* every conflict has either separation or a compensating control with owner and evidence.
7. **DOA matrix.** Rows are decision types (spend, contracts, discounts, credit terms, credit memos and write-offs, hiring and comp, expense reports including executives, capex, payments, new bank accounts and signers, debt and guarantees, equity grants, related-party transactions, settlements, tax elections, policy exceptions, JEs); columns authority levels with USD limits, dual approval, and "must not approve own." Scale tiers by revenue (worked example). Rules: no self-approval; CEO-limit excess to the board; related-party and executive comp need independent consent; split purchases aggregated over 30 days; limits mirrored in the AP workflow and bank signer lists. *Check:* a quarterly sample of 25 transactions tested against the matrix.
8. **Fraud-risk assessment** (`references/fraud-acfe.md`): scheme inventory by process, likelihood and impact, existing controls, residual; management override always assessed (AU-C 240): JE review, estimate bias review, significant unusual transactions. Quarterly analytics: duplicate payments, Benford on invoices and expenses, vendor/employee address and bank matches, payments just under approval limits, JEs at weekends/post-close/round/executive, revenue spikes in the last 5 days of the quarter, voids and delayed deposits. *Check:* analytics scripts exist, run dates and exceptions logged. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
9. **Payment and vendor-master controls.** Bank-detail change: verify by callback to the number already on file, two people document, signed change form, 24-72 hour payment hold on new details, first payment above USD 10,000 to changed details approved by the CFO [H]; dual approval above threshold (USD 10,000 for USD 10-30M revenue, USD 25,000 for USD 30-100M [H]); release by someone who cannot edit vendors; positive pay; MFA; email authentication (SPF/DKIM/DMARC); payroll direct-deposit changes confirmed through HR with callback. *Check:* 100% of bank-detail changes with callback evidence; field-level vendor-master change log reviewed monthly by someone outside AP.
10. **IT general controls (SAS 145).** Access provisioning and termination within 24 hours; MFA; quarterly user-access review; privileged-access review; change management for ERP configuration; backups tested; SOC reports for key vendors. *Check:* access report and review sign-off dated within the quarter. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
11. **SOC report reliance** (`references/sox-readiness-and-soc.md`): for each financial-reporting vendor obtain the latest Type 2, bridge letter, check period vs fiscal year (gap above 3 months needs a bridge letter), opinion, scope, exceptions, subservice carve-outs, and map complementary user entity controls (CUECs) to your own controls. Conclude rely, partially rely, or do not rely. *Check:* vendor SOC register with next review date.
12. **Test key controls.** Sample sizes [H, standard SOX methodology]: annual 1; quarterly 2; monthly 2-5; weekly 5-15; daily 20-40; multiple per day 25-60; automated controls: one instance plus effective ITGCs. For SMB use the low end of each range. *Check:* test log with sample, exceptions, conclusion.
13. **Classify deficiencies:** control deficiency; significant deficiency; material weakness (reasonable possibility of a material misstatement not prevented or detected timely). Evaluate likelihood and magnitude, compensating controls, aggregation. *Check:* deficiency log with severity, owner, date, board reporting.
14. **Roadmap 30/60/90/180 days** with owners and cost; top 5 gaps ranked by risk × effort. *Check:* every gap has a control owner and an evidence artifact.
15. **SOX-readiness path** if IPO, SPAC or public-buyer exit within 12-36 months (`references/sox-readiness-and-soc.md`). *Check:* readiness score across 8 areas, 0-3 each.

## Decision rules & thresholds

| Condition | Rule | Source |
|---|---|---|
| Risk score (L × I) ≥ 15 | Key control required | [H] |
| Fraud residual ≥ 12 | Add a control | [H] |
| Owner or CEO approves own expense | Finding; board chair or CFO approves | COSO principle 1, 5 |
| Same person creates vendors and releases payments | Fatal SoD conflict; compensating control mandatory | ACFE billing schemes |
| Bank-detail change without callback to known number | Reject | [H] practice |
| Vendor SOC report period gap > 3 months | Bridge letter or alternative evidence | AICPA SOC guidance |
| CUEC not implemented by us | Control gap on our side | SOC 1/2 practice [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
| Auditor-found material misstatement not caught by controls | Indicator of material weakness | AU-C 265 [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
| Access termination > 24 hours | Finding | COSO principle 11 |
| First-time public filer | 404(a) management report from second annual report; 302/906 from first | SOX [M, verify] |

Fraud benchmarks (ACFE Report to the Nations, Occupational Fraud 2026, cases Jan 2024-Sep 2025; figures read from the ACFE PDF on 2026-12-08): median loss USD 104,000; mean USD 1.457M; 2,402 cases, 143 countries; median duration 12 months; tips detect 43% of cases (internal audit about 15%, management review about 13%, external audit about 2%); corruption in 45% of cases; financial-statement fraud 6% of cases at a median USD 1M; fewer than 100 employees: median USD 126,000 (vs USD 123,000 at over 10,000 employees); formal reporting mechanism: median USD 100,000 vs USD 150,000 without. The 2024 edition (comparator): median USD 145,000, duration 12 months, tips 43%. The lower 2026 median is not evidence that fraud shrank; case mix shifts between editions. Details and caveats in `references/fraud-acfe.md`.

### Secret CFO playbook additions
- **Match the control set to the stage.** Five stages: owner-controlled, accounting-controlled, distributed, distributed balance sheet (adds a balance-sheet accountability matrix and controller certifications), public-interest (SOX-style). Each has a minimum viable control set; internal audit is the airbag, not the seat belt. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#five-stage-control-evolution)
- **Leanest effective control.** Start from the legal minimum; every added control states a hard (measurable) or soft benefit; prefer principles to a rulebook. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules)
- **Rebuilding broken controls.** Balance sheet first: a named owner per balance-sheet account, controller certifications, a risks-and-opportunities register; classify each misstatement as innocent, negligent or fraudulent; fix people, then process, then systems. Allow about 12 months to clean a multi-ERP balance sheet. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-control-environment)
- **AI and automation controls.** Default to deterministic automation; use AI only for judgment tasks with a human reviewing. Keep a live inventory of AI in finance workflows with an accountable owner, tolerance per task, audit trail, kill switch and fallback; AI never signs financials. Scale review to materiality and cost senior review time into the case; exception-only review is for low-risk flows. Map which ledgers, payment rails and bank credentials any agent can touch, under which approvals; no AI-built tool touches the ledger or payments without review. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#automation-vs-ai-golden-rule-and-governed-workflow-design), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#ai-governance-in-finance), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#agent-and-cyber-risk-map-for-finance)

## Formulas

- Risk score = likelihood (1-5) × impact (1-5); residual = residual likelihood × impact.
- DOA tier (USD) = revenue × tier %: tier 1 0.02-0.05%, tier 2 0.1-0.25%, CEO 0.5-1% of revenue, above that board or investor consent [H].
- Risk reduction = inherent score − residual score; rank candidate controls by reduction per USD of annual cost.
- Detection lag exposure (screen) = monthly loss rate × months to detect; ACFE median duration is 12 months, so a monthly review control shortens exposure to at most 1 month for the reviewed population.
- Sample coverage = tested items ÷ population; document if below 100% of items above the DOA threshold.
- Maturity average = Σ principle scores (0-4) ÷ 17.

**Worked example** (USD, revenue USD 20,000,000) [Calc].
(1) **Risk scoring.** Vendor bank-detail fraud: likelihood 4, impact 5 → 20 (≥ 15, key control required). Control: callback to number on file, two-person documentation, 48-hour hold. Residual likelihood 2 × impact 5 = **10** (< 12). Evidence: callback log, change form, vendor-master change report (RCM ID P2P-03 in `references/rcm-template.md`), which is also PBC item 14 sample support.
(2) **DOA scaling.** Tier 1 manager 0.025% × 20,000,000 = **USD 5,000**; tier 2 director/VP 0.125% = **USD 25,000**; CFO 0.25% = **USD 50,000**; CEO 0.75% = **USD 150,000**; above USD 150,000 or any related-party, debt or equity item: board. Dual approval on payments above USD 10,000 [H].
(3) **Insurance sanity.** ACFE median loss for companies under 100 employees USD 126,000; social-engineering sub-limits on crime policies are often USD 100,000-250,000 [H]: confirm the limit at least equals the largest single wire the DOA allows plus margin.
(4) **COSO score.** 17 principles scored 3, 2, 2, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2, 2, 1, 1, 1 = 29; average 29 ÷ 17 = **1.7** of 4; gaps (≤ 1): principles 5, 8, 11, 15, 16, 17. Top gaps by risk × effort: user-access review (11), deficiency log (17), fraud assessment (8).

## Deliverable

1. **Verdict first:** `Controls maturity 1.7/4 (COSO, 17 principles); 6 gaps; 2 fatal SoD conflicts (AP clerk adds vendors and releases payments; bookkeeper posts and reconciles bank); residual vendor-bank-change risk 10 after callback control; 90-day plan cost USD 12,000 [Est].`
2. COSO scorecard (17 rows with evidence).
3. RCM (xlsx) with RCM ID, PBC ID and SAS 145 flag columns; process narratives; IT inventory. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
4. SoD matrix with compensating controls; DOA matrix (xlsx and 1-page PDF for the board); bank resolution checklist.
5. Fraud risk register; analytics scripts and exception log; whistleblower policy outline; response plan.
6. Vendor SOC register; deficiency log; roadmap 30/60/90/180.
7. **Not checked:** access exports not provided, processes not walked through, controls not tested, SOC reports not obtained.

All draft policies are `proposed`; the CEO or board adopts them.

## Red flags

- Owner approves own expenses; no board financial review; shared bank logins.
- Same person opens mail, deposits, records and reconciles; "we trust Janet."
- Founder has override on every approval; ERP admin rights for the bookkeeper; "temporary" access still active.
- Authority thresholds unchanged for 3+ years; DOA not mirrored in the AP tool.
- Vendor bank change by email only; urgent CEO wire requests; invoices clustering under the approval limit.
- No whistleblower channel when tips detect 43% of fraud; no mandatory vacation for cash handlers.
- Recent growth, new system or acquisition without a controls review.

## Common mistakes

- Building a control list unlinked to risks or to an evidence artifact.
- Writing an RCM for the auditor and a separate PBC list for the auditor.
- Copying SOX-scale controls to a 10-person finance team; scale by risk.
- Treating an outsourced CFO review as a control without sign-off evidence.
- Accepting a SOC report without mapping the CUECs.
- Using ACFE medians as company-specific loss estimates.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Annual | COSO scorecard, fraud assessment, DOA review, SoD re-run | CFO; board approves DOA |
| Quarterly | User access review; analytics; 25-transaction DOA sample; deficiency log | Controller; CFO |
| Monthly | Vendor-master change review; JE listing review; bank statement review by owner | Controller; CEO |
| On change (new system, entity, acquisition) | RCM update; walkthrough | CFO |
| Annually per vendor | SOC report review | Controller |
| Pre-audit | Hand RCM to `audit-readiness` | Controller |

## Sources

- COSO Internal Control - Integrated Framework (2013); COSO/ACFE Fraud Risk Management Guide (2016): coso.org, acfe.com.
- AICPA AU-C 315 (SAS 145), AU-C 240, AU-C 265, SSAE 18 AT-C 320 (SOC 1), SOC 2 Trust Services Criteria: verify current. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
- ACFE, Occupational Fraud 2026: A Report to the Nations (acfe.com/rttn) and Occupational Fraud 2024 (acfe.com): figures verified against the report PDFs on 2026-12-08.
- FBI IC3 2024 and 2025 Internet Crime Reports (BEC and total losses): verified against ic3.gov report PDFs on 2026-12-08.
- SOX §§302, 404, 906; SEC Reg S-K Item 308; PCAOB AS 2201. [unverified at primary source: pcaobus.org not reachable from this environment]
- Research: `research/01-accounting-audit-controls.md` §2.19-2.24.
