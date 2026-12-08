---
name: insurance-program-review
description: >-
  Audits a company's insurance program: coverage inventory, limit and retention adequacy against quantified loss
  scenarios (ransomware, BEC, fire, key-person), coinsurance and business-interruption checks, claims-made and
  retro-date traps, cyber and crime conditions (MFA warranties, social-engineering sublimit), D&O and tail, and runs
  the 120-day renewal process with a quote comparison matrix. Includes 2026 market pricing context. Use for
  "insurance review", "coverage gap", "cyber limit", "D&O", "renewal", "umbrella", "key man", "are we underinsured",
  "broker quotes", "COI requirements". Not for risk scoring (erm-risk-register), payment control design
  (payment-fraud-controls), or R&W insurance in M&A (acquisition-strategy-and-sourcing).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, erm-risk-register, payment-fraud-controls, covenant-compliance-tracker]
  feeds: [erm-risk-register, payment-fraud-controls, board-pack-builder, lender-reporting-package, exit-readiness-program]
---

# Insurance Program Review

Produces an Insurance Schedule, a gap analysis that sizes each major loss scenario in dollars against the limit that responds, a quote comparison matrix, and a renewal timeline. Audience: CEO/CFO, board, lender (loss payee, additional insured, minimum limits), customers (contract COIs), broker, auditor.

Governing principle: **limit adequacy is a ratio, not a feeling.** Buy up when limit ÷ largest plausible loss is below 50%; question every sublimit, exclusion and warranty before price.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the insurance program. Lenses firing by default: risk and controls, cash and capital. No tax or pricing bullet: this skill sizes cover, not commercial terms.

- **Ask whether the policy would actually pay.** Size each scenario against the responding limit net of sublimit, retention, exclusions and warranties; a cyber policy with a false control attestation, or a crime form without funds-transfer cover, is a premium paid for no cover. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#insurance-reality-check))
- **Insurance sits behind controls, not instead of them.** Where a loss can be prevented by a lean control (callback verification, MFA), buy that first and use insurance for the residual; cross-check the crime and cyber applications with the people who run the controls. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules); [FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response))
- **Retention is a cash decision.** A higher deductible lowers premium but converts a bad year into a cash call; size the retention against usable cash and the cash floor in the downside case, and against the covenant if a loss would cut EBITDA. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))
- **Size losses together, not one at a time.** A fire, a vendor outage and a ransomware event that share one supplier or one IT dependency are correlated; test the coverage ratio on the combined scenario and on concentration (top customer, single plant). ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing))
- **The decider accepts the uninsured gap in writing.** A coverage ratio below the policy line is a decision for the CEO and board, with the exposure and the cost to close it stated; the broker's silence is not acceptance. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#treasury-policy-buried-risk-and-the-flip-chart-test))
- **Revisit on events, not only at renewal.** Trigger a mid-term review on an acquisition, a new facility, a covenant amendment or a customer contract with new insurance clauses. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))

## When to use / when not

| Use | Route instead |
|---|---|
| Annual renewal (start 120 days out); new broker; first formal review | Scoring and ranking risks → `erm-risk-register` |
| Cyber, crime, D&O, key-person, BI, umbrella adequacy | Control design behind the crime/cyber conditions → `payment-fraud-controls` |
| Lender or customer insurance requirements | Lender package → `lender-reporting-package` |
| Pre-sale insurance clean-up (D&O tail, claims history) | `exit-readiness-program` |
| Buy-side R&W insurance | `acquisition-strategy-and-sourcing`, `closing-funds-flow-and-true-up` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Current policies and declarations (all lines), endorsements, forms | Broker | Yes | STOP. Never infer coverage from the invoice. |
| Schedule of values: locations, TIV by building/contents/inventory, 12-month gross earnings | Fixed-asset register, `close:*` | Yes | STOP for property/BI. |
| 5-year loss runs, open claims | Carriers/broker | Yes | STOP for pricing view; proceed with gap analysis, labeled "loss history not reviewed". |
| Revenue, payroll by class code, headcount, EBITDA | `close:*`, Gusto/payroll | Yes | STOP for rating-based items. |
| Contract and lender insurance requirements (limits, AI/loss payee, waiver of subrogation) | Contracts, credit agreement | Yes | Mark "requirements not checked". |
| Cyber/crime applications and control attestations (MFA, EDR, backups, callback) | IT, CFO | Yes for cyber/crime | STOP on warranties: unverified warranties are a rescission risk. |
| Risk register and loss scenarios | `erm-risk-register` | Optional | Build scenarios in step 3. |

## Procedure

**Model routing:** Steps 1 and 2 (inventory extraction, schedule assembly, COI tracking) are mechanical: Haiku or a script. Steps 3 to 8 need judgment: top model.

1. **Inventory every policy** into the Insurance Schedule: line, carrier and AM Best rating (A− VII or better is the usual floor), policy period, form (occurrence vs claims-made; retro date), limit (per occurrence/aggregate), sublimits, retention, premium, taxes and fees, named insureds, additional insureds and loss payees, cancellation terms. *Check:* every legal entity of the group appears as a named insured on every relevant policy (holdco structures commonly miss subsidiaries).
2. **Check each line against its test** (limit ranges are practitioner rules of thumb [Est]; broker quotes control):

| Line | Test | Rule of thumb [Est] |
|---|---|---|
| General liability | Occurrence form; AI, primary/non-contributory, waiver of subrogation as contracts require | USD 1M/2M + umbrella |
| Umbrella/excess | Follows form over GL, auto, employers liability | USD 5–10M for USD 10–100M revenue; or contract-driven |
| Property | Replacement cost vs ACV; coinsurance 80–100%; agreed value; appraisal every 3 years; flood/quake separate | Insure to value |
| Business income | Limit ≥ 12 months of gross earnings (net income + continuing expenses); extended period of indemnity 90–180 days; waiting period ≤72 h; contingent BI for key suppliers/customers | ≥ 6 months is the red-flag floor |
| Cyber | First-party (breach response, BI, extortion), third-party, regulatory, funds-transfer fraud; waiting period 8–12 h; dependent BI; social-engineering sublimit; war and infrastructure exclusions; MFA/EDR/backup conditions | USD 1–5M; scenario-sized |
| Crime | Employee theft, forgery, computer fraud, funds transfer fraud, **social engineering** (often USD 100–250K sublimit, endorsement required); verification condition | Employee theft ≥3 months average cash; SE sublimit sized per `payment-fraud-controls` |
| D&O (private) | Side A/B/C; entity coverage; investigation costs; insured-vs-insured exclusion; M&A change-in-control run-off (6-year tail) | USD 1–5M; VC-backed USD 2–10M |
| EPLI | Wage-and-hour exclusion; third-party; defense inside/outside limits | USD 1M |
| E&O / professional | Claims-made; retro date; prior acts; contractual liability | Largest fee × 5–10 |
| Key person | Term life/disability payable to company; lender collateral assignment; buy-sell funding | 2–5× annual comp, or EBITDA contribution × years to replace |
| Workers' comp | Experience mod (>1.0 = worse); class codes; payroll audit | Statutory |
| Fiduciary/ERISA bond | ERISA §412 fidelity bond ≥10% of funds handled (not plan assets), minimum USD 1,000, max USD 500K (USD 1M if the plan holds employer securities or is a pooled employer plan) | Statutory: 29 U.S.C. §1112(a) |
| Auto, product/recall | Hired and non-owned; recall limit | USD 1M CSL; USD 2–5M recall |

   *Check:* each cell in the schedule is "adequate / gap / not applicable" with the rule used.
3. **Quantify loss scenarios and compute coverage ratios.** Ratio = responding limit (net of sublimit and retention) ÷ largest plausible loss:
   - Ransomware: downtime days × daily contribution margin + incident response + notification/legal + data restoration.
   - BEC/social engineering: the larger of the bank-side wire cap for an approver pair and the largest 90-day payment to a vendor with recent bank changes.
   - Property fire: 6–12 months of gross earnings + rebuild at replacement cost, with coinsurance penalty applied.
   - Key-person: EBITDA contribution × years to replace + recruiting.
   - Liability: largest contract value × claim multiple; customer-required limits.
   Buy up when ratio <50%; investigate retention when premium savings per extra USD 1 of retention are <10 cents [Est]. *Check:* every scenario shows its arithmetic and the responding coverage part.
4. **Apply the trap checklist.** Claims-made with lapsed retro date; coinsurance penalty (see formula); BI limit below 6 months; cyber MFA/EDR warranty false on application (rescission risk); crime lacking funds-transfer-fraud or social-engineering part; cyber excluding voluntary transfers; D&O insured-vs-insured and holdco entity coverage; war/infrastructure exclusions; sublimits for dependent BI; missing COIs from subcontractors; last market review >4 years. *Check:* trap list answered yes/no per policy.
5. **Reconcile cyber and crime applications to reality** with IT and the CFO: MFA on email, remote access and admin; EDR coverage %; offline/immutable backups tested; patching SLA; training; callback verification (`payment-fraud-controls`). Document the date and source for each attested control. Any attestation that is not true is a **must-fix before binding**. *Check:* attestation table signed off by the control owner.
6. **Run the renewal calendar** (annual; start T−120):
   - T−120: kick-off; pull policies, schedules, loss runs, controls, contract and lender requirements.
   - T−100: broker market strategy; for programs above USD 100K premium go to market every 3 years; request 3–5 carrier quotes; test alternate structures (raising deductible from USD 2.5K to 10K saves roughly 10–20% of package premium [Est]).
   - T−90: gap analysis (steps 1–5) to CFO and CEO.
   - T−60: quotes in; compare in the matrix (below).
   - T−30: bind; verify endorsements, COIs to lenders/customers, update the compliance tracker.
   - Post-bind: claims protocol (who calls whom inside the notice period; cyber hotline), mid-term attestation calendar, tabletop.
7. **Quote comparison matrix** columns: carrier and rating; premium + taxes + fees; limits; retentions; sublimits (SE, dependent BI, regulatory, PCI); exclusions (war, infrastructure, prior acts, wage-and-hour, contingent BI); conditions (MFA, backups, callback); claims-made vs occurrence; defense inside or outside limits; panel counsel; notice requirements; cancellation terms; change-in-control provisions. Rank on adequacy first, price second. *Check:* like-for-like, no comparison across different retentions without adjustment.
8. **Report** to board: schedule, coverage ratios, top gaps with cost to fix, comparison vs prior year, the market context below, decisions requested. Nothing is bound, cancelled or changed by this skill; all actions `proposed` for the CFO and broker.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Coverage ratio <50% on a plausible scenario | Buy up or cap the exposure; document if accepted by CEO and board. |
| Annual premium >USD 250K and stable loss history | Consider higher retention or a captive/group program. |
| Key-person | Buy if EBITDA depends on ≤2 people, a lender requires it, or a buy-sell needs funding. |
| D&O | Required once outside investors or lenders exist. Keep a 6-year run-off on a sale. Check insured-vs-insured across holdco subsidiaries. |
| Policy in force >4 years without a market check | Go to market. |
| Cyber attestation not true | Fix or disclose before binding; never sign. |
| Crime lacks social engineering/funds-transfer coverage | Add or accept in writing; cross-check with `payment-fraud-controls`. |
| BI limit <6 months of gross earnings | Red flag; <12 months, justify. |
| Loss event | Notify carrier within the policy notice window; do not wait for a claim decision. |

**2026 market context** (verified Dec 2026; broker-reported indices, not quotes):

| Item | Finding | Source |
|---|---|---|
| Global commercial rates, Q3 2026 | Down about 5%, ninth consecutive quarterly decline | Marsh Global Insurance Market Index, Q3 2026 |
| Global cyber rates | Down 4%, 13th consecutive quarterly decline; **US cyber flat** after a long run of declines | Marsh Q3 2026; Insurance Journal Oct 2026 |
| D&O | Mixed: double-digit reductions in selected cases (global); US reported +1% with reduced capacity | Marsh release; Risk & Insurance Q3 2026 |
| Underwriting focus | Catastrophe, US casualty, D&O, AI/vendor-dependency/privacy/ransomware cyber | Marsh Q3 2026 |

Use these to frame renewal expectations (flat to modest decreases; leverage in cyber outside the US; scrutiny of controls), never to promise a price. Premium ranges for an LMM company ([Est], practitioner, replace with broker quotes): GL USD 1.5–10K small; umbrella USD 3–25K per USD 5M; property 0.1–0.5% of TIV; D&O USD 2–10K for USD 1M non-VC, USD 10–50K+ VC-backed; EPLI USD 1.5–10K per 10–50 employees; cyber USD 1.5–5K per USD 1M small, USD 10–40K for USD 5M mid-market; crime USD 1–5K; key person (USD 1M 20-year term at age 45) roughly USD 1–2K.

## Formulas

- **Coverage ratio** = responding limit ÷ largest plausible loss.
- **Coinsurance recovery** = loss × (insurance carried ÷ (coinsurance % × value)), capped at the limit, then less deductible.
- **BI gross earnings (12-month)** = net income + continuing expenses (including payroll retained) for the period of restoration.
- **Ransomware loss** = (days down × daily contribution margin) + response + notification + restoration.
- **Daily contribution margin** = revenue × contribution margin % ÷ 365.
- **Deductible trade-off** = premium saved ÷ additional retention.

**Worked example** (USD, FY26) [Calc]. Client: revenue 42.0M; contribution margin 30%; TIV 10.0M; insurance carried on property 7.0M; coinsurance 90%; BI limit USD 3.0M; cyber limit USD 2.0M; crime SE sublimit USD 100K.

| Test | Calc | Result |
|---|---|---|
| Property coinsurance penalty on a USD 1.0M loss | Required 0.90 × 10.0M = 9.0M; carried 7.0M; 7.0/9.0 = 77.8% | Recovery **USD 777,778** (before deductible); shortfall USD 222,222. Fix: insure to value 9.0M+. |
| Ransomware 3 weeks | Daily CM = 42.0M × 30% ÷ 365 = USD 34,521; × 21 days = 724,932; + response 300K + notification/legal 100K | Loss **USD 1,124,932**; cyber ratio 2.0M ÷ 1.125M = **178%** (adequate, if waiting period and BI sublimit apply) |
| BI adequacy | Annual contribution margin 12.6M; 6 months = 6.3M vs BI limit 3.0M | Ratio 3.0 ÷ 6.3 = **47.6% (<50%)**: gap, even before continuing-expense treatment |
| BEC | Largest plausible loss 500K; sublimit 100K, retention 25K | Net recovery 75K; ratio **20%**: gap (see `payment-fraud-controls`) |
| Deductible | Raising from 2.5K to 10K saves 15% of USD 180K = USD 27K per year | USD 27K ÷ 7.5K added retention = 3.6x; accept if claim frequency <1 per 3.6 years [Est] |

Result: two gaps (BI 47.6%, social engineering 20%) and one coinsurance fix; property premium impact to insure to value is quoted by the broker.

## Deliverable

1. **Verdict line:** `Cyber adequate (178%); gaps: business income (limit 47.6% of 6-month exposure, USD 3.0M vs USD 6.3M) and social engineering (20% of USD 500K). Property under-insured to value (coinsurance recovery 77.8%). Cyber ratio 178%.`
2. **Insurance Schedule** (`Insurance-Schedule.xlsx`) with expiry dates, named insureds, AI/loss payees.
3. **Gap Analysis memo** with scenario arithmetic and cost-to-fix.
4. **Quote Comparison matrix** and **Renewal timeline** with owners.
5. **COI and contract-requirement tracker.**
6. **Attestation table** for cyber/crime applications.
7. **Not checked** list (e.g., loss runs not provided).

House style applies; market indices cited with date; premium ranges labeled [Est].

## Red flags

- Claims-made policy with a lapsed or advanced retro date.
- Property under-insured to value (coinsurance penalty); no appraisal in 3+ years.
- BI limit below 6 months of gross earnings; no contingent BI for single-source suppliers.
- Cyber application attests MFA/EDR that is not deployed (rescission).
- Crime policy lacks funds-transfer-fraud or social-engineering coverage, or verification condition not met in practice.
- Named insured list omits subsidiaries; holdco and opco on different programs.
- No COIs for subcontractors; contract-required limits not met.
- Last market review >4 years; broker compensation undisclosed.
- No key-person cover although EBITDA depends on 1–2 people.

## Common mistakes

- Comparing premiums without matching limits, retentions and sublimits.
- Treating "cyber" as covering social engineering and funds transfer fraud.
- Ignoring the waiting period and sublimits on BI and dependent BI.
- Buying limits on the lender's minimum rather than the scenario.
- Renewing late (inside T−60), which removes negotiating leverage.
- Letting a D&O policy lapse at a sale without a 6-year run-off.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| T−120 to T−30 annually | Renewal process | CFO with broker; CEO approves binding |
| Quarterly | COI tracker; claims notices; entity changes reported to broker | Controller |
| Event | Acquisition, new location, new debt, major contract | CFO notifies broker within 30 days |
| Annual | Cyber/crime attestation refresh; scenario ratios | CFO, IT |

## Sources

- Marsh Global Insurance Market Index, Q3 2026 (marsh.com), Insurance Journal (2026-10-21), Risk & Insurance (Q3 2026): verify current quarterly release.
- ERISA §412, 29 U.S.C. §1112(a); DOL fidelity bond guidance (29 CFR part 2580).
- IRMI, WTW and Aon market reports; NAIC; AM Best ratings.
- FBI IC3 2025 Internet Crime Report, p. 25-26 (BEC USD 3,046,598,558 across 24,768 complaints, average about USD 123.0K per complaint, [Calc]); see `payment-fraud-controls` verification log.
- Research corpus: `research/04-treasury-capital-risk.md` §2.18, §4 item 8. Premium ranges are [Est]. Web verification: `references/verification-log.md`.
