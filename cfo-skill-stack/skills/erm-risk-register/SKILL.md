---
name: erm-risk-register
description: >-
  Builds and maintains an enterprise risk register for a lower-middle-market company or holdco on COSO ERM 2017 and
  ISO 31000: numeric risk appetite, cause-event-consequence risk statements, 5x5 scoring with impact scaled to
  EBITDA, control effectiveness and residual score, KRIs with thresholds, owners, insurance cross-reference, heat
  map and board report. Use for "risk register", "ERM", "heat map", "risk appetite", "top risks for the board",
  "KRI", "what could break this business", "risk review". Not for the SOX/COSO internal control matrix
  (internal-controls-design), insurance gap work itself (insurance-program-review), or scenario modeling (scenario-stress-test).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, kpi-architecture, covenant-compliance-tracker, insurance-program-review, bank-counterparty-risk, payment-fraud-controls]
  feeds: [board-pack-builder, insurance-program-review, scenario-stress-test, strategic-plan-3yr, audit-readiness]
---

# ERM Risk Register

Produces a living register of 10–20 risks that are each tied to a dollar-scaled impact, an owner, a control, a leading indicator with a threshold, a response (accept, reduce, transfer, avoid) and, where transferred, the insurance policy and limit. Audience: owner/CEO, board or lender-required risk committee, auditor (entity-level risk assessment, COSO principle 6–9), insurance broker.

Governing principle (COSO ERM 2017, five components: governance and culture; strategy and objective-setting; performance; review and revision; information, communication and reporting): **a risk is only managed if it has a numeric threshold, an owner and a date.** A register of "medium" risks without owners is a finding.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the risk register. Lenses firing by default: risk and controls, people, stakeholders. No tax or pricing bullet: this skill ranks and owns risks, it does not make commercial decisions.

- **Scale each impact against cash and covenants as well as EBITDA.** A 3% EBITDA loss reads as low on an EBITDA scale but can erase the covenant cushion or push liquidity under the floor; for each risk record the effect on the cash low point and on covenant headroom beside the EBITDA hit. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method); [FW](../../resources/secret-cfo/FRAMEWORKS.md#liquidity-sizing-the-18--95-rule-and-armageddon-buffer))
- **Add a joint-event row.** Customer concentration, receivable slowdown and a covenant tightening usually arrive together; score the combined scenario and its cash effect separately from the three single rows, so the register does not understate the one event that matters. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing))
- **Logging a risk is not owning it.** Executives log risks faster than opportunities because the entry hands the problem to the register; each row needs an owner who accepts the action and the date, and the register shows opportunities alongside. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#risks-and-opportunities-ro-challenge))
- **Would the policy pay on this event?** The coverage ratio uses the limit that responds to the specific loss, after exclusions, retention and the waiting period; where the policy would not respond, treat the risk as untransferred in the residual score. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#insurance-reality-check))
- **Buy the leanest control that moves the score.** Record the control's benefit as points of residual removed against its cost and friction, and prefer the cheapest control that takes a critical risk below the high band; "Unknown" effectiveness stays Ineffective until tested. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules); [FW](../../resources/secret-cfo/FRAMEWORKS.md#five-stage-control-evolution))
- **Give every KRI a ripcord.** Each indicator names the threshold, the pre-approved action at that threshold and who pulls it, so a breach prompts a decision made in advance rather than a meeting. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#vulnerability-analysis-and-the-pre-approved-ripcord); [FW](../../resources/secret-cfo/FRAMEWORKS.md#unfunded-model-and-conditional-triggers))

## When to use / when not

| Use | Route instead |
|---|---|
| Annual risk refresh; board asks "what are our top risks?" | Internal control design and SoD matrix → `internal-controls-design` |
| Post-event refresh (acquisition, new debt, key loss) | Quantified scenarios and downside cases → `scenario-stress-test` |
| Linking risks to insurance | Coverage gap analysis and renewal → `insurance-program-review` |
| Setting thresholds for covenant, liquidity, concentration | `covenant-compliance-tracker`, `kpi-architecture` |
| Strategic plan risk section | `strategic-plan-3yr` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| EBITDA (TTM and forecast), revenue, liquidity, covenant cushions | `close:*`, `fpa-analyst`, `covenant-compliance-tracker` | Yes | STOP: impact scale cannot be dollarized. |
| Customer, vendor and employee concentration data | ERP/CRM/HR | Yes | STOP for concentration risks; note which are omitted. |
| Existing controls evidence (control matrix, policies, tests) | `internal-controls-design`, `payment-fraud-controls` | Yes | Score control effectiveness "unknown" = Ineffective until evidenced. |
| Insurance schedule | Broker, `insurance-program-review` | Yes for the transfer column | Leave insurance column "not checked". |
| Management and owner interviews (top-10 worries, incident history) | CEO, CFO, ops lead | Yes | Ask the 5 intake questions: biggest customer loss, key person gap, worst incident in 3 years, lender restrictions, regulatory exposure. |
| Prior register | Client | Optional | Build fresh; note no trend. |

## Procedure

**Model routing:** Steps 2 (data pulls for KRIs), 6 (heat-map and scoring arithmetic) and 7 (KRI refresh) are mechanical: Haiku or a script. Steps 1, 3, 4, 5, 8 and 9 need judgment: top model.

1. **Set risk appetite and tolerance in numbers** (COSO ERM component 2). Template [Est]: covenant EBITDA cushion ≥15% (`covenant-compliance-tracker`); minimum liquidity ≥3 months of operating disbursements (`treasury-investment-policy` Tier 1+2); single customer ≤25% of revenue, top 5 ≤60%; single critical vendor ≤40% of COGS; uninsured bank cash ≤25% of liquidity (`bank-counterparty-risk`); cyber recovery time objective ≤24 h; no single loss event >8% of EBITDA uninsured. *Check:* every appetite statement is a number and a measurement source.
2. **Dollarize the impact scale** from EBITDA (TTM):

| Impact | % of EBITDA (one event, 12 months) | USD if EBITDA = 6.0M |
|---|---|---|
| 1 Minor | <1% | <60K |
| 2 Moderate | 1–3% | 60K–180K |
| 3 Significant | 3–8% | 180K–480K |
| 4 Major | 8–20% | 480K–1.2M |
| 5 Severe | >20% of EBITDA, or covenant breach, or going-concern doubt | >1.2M |

   Likelihood over 12 months: 1 <5%; 2 5–15%; 3 15–35%; 4 35–60%; 5 >60% [Est, adapt]. *Check:* scale table is in the register header with the EBITDA used and date.
3. **Build the register** (one row per risk): ID; risk statement written as cause → event → consequence ("Because 41% of revenue is one customer on a 12-month evergreen contract, loss of the contract would cut EBITDA by USD 2.4M"); category (strategic, operational, financial, compliance, cyber, people, reputational); owner (a named executive, not a department); inherent L×I; velocity (days, weeks, months); existing controls; control effectiveness (Effective, Partial, Ineffective, or Unknown); residual L×I; KRI and threshold; response (accept, reduce, transfer, avoid); mitigation action with owner and date; insurance link (policy, limit, retention); last review date. *Check:* no blank cells in owner, KRI, review date.
4. **Seed the long list, then cut to 10–20.** LMM seed: customer concentration; key-person (owner/CFO/lead engineer); single-source supplier; cyber/ransomware; payment fraud/BEC (`payment-fraud-controls`); bank counterparty (`bank-counterparty-risk`); covenant breach or refinancing (`covenant-compliance-tracker`); interest rate; FX (`fx-risk-policy`); wage inflation and turnover; regulatory or licensing; data privacy; product liability or recall; business interruption; litigation; sales-tax nexus (`sales-use-tax-compliance`); insurance gaps; succession; technology obsolescence; lender ESG or reporting requirements; reps and warranties (M&A). Full descriptions and starter KRIs in `references/seed-risk-library.md`.
5. **Score residual** with an explicit convention ([Est]; state it in the header): control Effective reduces likelihood by 2 levels, Partial by 1, Ineffective or Unknown by 0 (floor 1). Impact reduces by 1 only if insurance responds with a verified limit ≥100% of the dollar impact at the 3–5 impact levels and the retention is within appetite. Residual score = L × I. *Check:* each residual shows the control evidence reference; scoring changes between versions are logged.
6. **Rank and classify.** Score ≥15 critical (monthly review, board visibility); 8–14 high (quarterly); <8 monitor (annual). Break ties by velocity (faster first) then impact. Produce the 5×5 heat map for inherent and residual. *Check:* count per band; flag if >40% of risks share one score (calibration failure) or if fewer than 2 risks are rated ≥15 in a concentrated business.
7. **Attach KRIs with thresholds** and a data source (leading, not lagging): AR >60 days %; top-1 and top-5 customer %; covenant cushion %; liquidity months; uninsured cash %; phishing click rate; MFA coverage %; patch compliance; voluntary turnover; DSO trend; gross margin trend; open audit findings; customer churn; payments with dual approval %. Each KRI has green/amber/red cutoffs aligned to the appetite in step 1. *Check:* each critical risk has at least one KRI refreshed in the last 30 days.
8. **Link to insurance and controls** (`insurance-program-review`): for each transfer response, list policy, limit, retention, and loss scenario coverage ratio. Risks rated ≥15 with no control owner or no tested control go to the top of the action list.
9. **Report.** One-page board report: top 5 risk movements since last review, KRI breaches (red/amber), mitigation progress (on track, late), appetite breaches, insurance cross-reference, and decisions requested. Full register as appendix. Label every score `[Est]` (judgment) and every KRI `[Data]`.

All outputs `proposed` until the owner and CEO accept scores. The register never states a risk is "mitigated" without control evidence.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Residual ≥15 | Critical: monthly management review, quarterly board, funded mitigation plan with date. |
| Residual 8–14 | High: quarterly review, named action. |
| Residual <8 | Monitor: annual review, KRI only. |
| Any appetite metric breached (e.g., cushion <15%, customer >25%) | Escalate to CEO within 5 business days; board at next meeting. |
| Control effectiveness "Unknown" | Treated as Ineffective for residual scoring until tested. |
| Register older than 12 months or not refreshed after an event | Stale: red flag; refresh within 30 days. |
| Risk with response "accept" and impact ≥4 | Needs CEO and board sign-off recorded. |
| Risk with response "transfer" | Insurance coverage ratio (limit ÷ largest plausible loss) <50% means buy up (`insurance-program-review`). |

## Formulas

- **Inherent score** = L × I; **residual score** = L_res × I_res under the step 5 convention.
- **Impact USD for a risk** = EBITDA effect over 12 months (lost contribution margin + direct costs + one-time costs − insurance recovery).
- **Customer-loss impact** = revenue × contribution margin % − avoidable fixed cost relief.
- **KRI trend** = current − prior (same units); breach if beyond threshold or three consecutive worsening readings.
- **Coverage ratio** = policy limit ÷ largest plausible loss.

**Worked example** (USD, TTM EBITDA 6.0M, revenue 42.0M) [Calc]:

| ID | Risk (cause → event → consequence) | Inh L×I | Control | Resid L×I | Score | Band |
|---|---|---|---|---|---|---|
| R1 | Customer A is 28% of revenue on a 12-month evergreen contract → non-renewal → EBITDA falls USD 2.6M (revenue 11.8M × 22% contribution) | 4×5 = 20 | Partial (new-logo plan) | 3×5 | **15** | Critical |
| R2 | Fraudulent vendor bank change (callback exceptions 32%) → USD 500K misdirected → loss above USD 75K net insured | 3×4 = 12 | Ineffective | 3×4 | **12** | High |
| R3 | Ransomware → 3-week outage → contribution loss USD 0.725M + response USD 0.400M = USD 1.125M | 3×4 = 12 | Partial (EDR, offline backups untested) | 2×4 | **8** | High (insured USD 2M limit, coverage ratio 178%) |
| R4 | Bank A uninsured USD 3.95M vs limit USD 2.25M | 2×3 = 6 | Ineffective | 2×3 | **6** | Monitor (moves to 12 if bank scores red) |

Notes: R1 impact = 2.6M ÷ 6.0M = 43% of EBITDA ⇒ 5. R2 impact USD 500K ÷ 6.0M = 8.3% ⇒ 4; a callback exception rate of 32% means the control is Ineffective, so residual equals inherent. R3 insurance does not lower impact because the retention of USD 25K is within appetite but waiting-period losses are excluded; impact stays 4. R1 appears in the top-5 table; covenant cushion KRI 12% (<15% appetite) is an appetite breach to escalate.

Heat map layout: likelihood on the vertical axis (5 at top), impact on the horizontal, cells shaded by score band (≥15 red, 8–14 amber, <8 green). Plot residual as filled markers and inherent as hollow markers joined by an arrow, so the board sees how much each control buys. Plot only risks with owners; unowned risks sit in a "no owner" strip below the map as a finding.

## Deliverable

1. **Verdict line:** `4 risks scored; 1 critical (R1 customer concentration, residual 15), 2 high, 1 monitor. 2 appetite breaches: customer 28% vs 25% max; covenant cushion 12% vs 15% min.`
2. **Register workbook** (`Risk-Register.xlsx`): scales sheet, register sheet with formulas computing scores and bands, KRI sheet, change log (timestamp, risk ID, old/new score, reason, approver).
3. **5×5 heat maps** (inherent and residual).
4. **Top-10 table** with owner, action, due date, KRI status.
5. **One-page board report** and the decision requests.
6. **Insurance cross-reference** table.
7. **Not checked** list.

House style applies; scores are `[Est]`, KRIs `[Data]`.

## Red flags

- No owners or dates; all risks scored "medium".
- No link between risks and financial thresholds or covenants.
- Register >12 months old; board never sees it.
- Controls cited with no test evidence; "Unknown" scored as Effective.
- Risk statements are labels ("cyber risk") instead of cause → event → consequence.
- Top risks in the register differ from the risks management actually discusses.
- Insurance listed as mitigation without limit or coverage ratio.
- Fewer than 10 risks in a concentrated or leveraged business, or more than 25 (diluted).

## Common mistakes

- Using generic likelihood words instead of probabilities and impact in dollars.
- Scoring inherent and residual identically.
- Treating insurance as eliminating the risk (retentions, exclusions, sublimits remain).
- Single-point risk owners who cannot act (use a decision-maker).
- Refreshing annually only; no event trigger.
- Double counting correlated risks (cyber and business interruption) in the board total.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Monthly | KRI refresh; critical risks reviewed | CFO |
| Quarterly | Full register review; board report | CEO, board |
| Annual | Appetite re-set; full refresh with interviews | CEO, board |
| Event | Acquisition, new debt, loss of key customer/person, incident | CFO within 30 days |

## Sources

- COSO, Enterprise Risk Management: Integrating with Strategy and Performance (2017), coso.org; COSO Internal Control Integrated Framework (2013), principles 6–9 (risk assessment).
- ISO 31000:2018 Risk management guidelines.
- AICPA small-business risk resources; NACD risk-oversight guidance.
- Research corpus: `research/04-treasury-capital-risk.md` §2.17. Scales and weights are practitioner conventions [Est]; adapt per client.
