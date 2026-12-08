---
name: health-system-contracting-and-value-based-pricing
description: >-
  Prices and structures the commercial contract for a clinical AI or screening service sold to hospitals, health
  systems, physician groups and payers: buyer map (value analysis committee, CFO, service-line leader, IT and security,
  compliance), procurement and group-purchasing dynamics, paid pilots with credit toward year 1 and success criteria,
  multi-year terms with escalators and reopeners, minimum commitments and true-ups, outcomes-based and shared-savings
  terms (baseline, attribution, caps, floors), how reimbursement status (Category III, OPPS New Technology APC, Category
  I) moves price over time, and Anti-Kickback guardrails for value-based arrangements. Use when a user says "hospital
  contract", "pilot to contract", "minimum commit", "shared savings", "value-based pricing", "3-year contract value".
  Not for the reimbursement anchor table and counsel gates (healthcare-pricing-and-reimbursement) or the generic rate card
  (ai-and-usage-based-pricing).
metadata:
  as_of: 2026-12-08
  jurisdiction: US (federal)
  depends_on: [cfo-operating-doctrine, healthcare-pricing-and-reimbursement, ai-and-usage-based-pricing, willingness-to-pay-research, discount-governance-deal-desk, revenue-recognition-606, client-context-setup]
  feeds: [healthcare-pricing-and-reimbursement, ai-and-usage-based-pricing, discount-governance-deal-desk, sales-comp-margin-design, business-case-evaluator, board-pack-builder, commercial-legal:review]
---

# Health-System Contracting and Value-Based Pricing

Produces the commercial structure of a hospital, health-system, physician-group or payer deal for a clinical AI or screening service: the buyer map and who signs, the procurement path and net price after any purchasing-organisation fee, the paid-pilot terms and conversion price, the multi-year price schedule with escalator and reopener, the minimum commitment and true-up, an optional outcomes or shared-savings term with baseline, attribution, cap and floor, the reimbursement-stage view of price over time, and a guardrail matrix with counsel gates. It reports three-year contract value as forecast, committed and cash, and the downside if the minimum is missed. Audience: the CEO and CFO, the deal desk, healthcare regulatory counsel who must sign, and the board when a contract exceeds 10% of annual revenue `[Est]`.

Governing rules: **fix every price element in advance, in one signed writing, at fair market value, and independent of federal-programme referrals or findings** (the gates are in `healthcare-pricing-and-reimbursement`, linked, not repeated here); **reimbursement is a value reference, never a price formula**. This is a pricing-design input, not legal advice.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to hospital and payer contracting. Lenses firing by default: value/pricing, cash and capital, risk and controls (AKS, FMV file), stakeholders (counsel, clinical champions), people and incentives (commission, measurement owner).

- **Quote three numbers, not one.** Contract value is forecast, committed and cash. A reported USD 1,798,158 three-year value hides a committed USD 1,261,068 and a cash profile that starts with a USD 30,000 pilot. Board and commission plans use committed value. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker))
- **A multi-year minimum is a one-way door for both sides.** The hospital cannot shed it; the vendor cannot raise price inside the term. Cross it only after the p90 floor, the repricing clause and the reimbursement reopener are written. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#ai-dark-debt-and-contract-flexibility))
- **The pilot price is the next hospital's reference price and an AKS exhibit.** A free or deeply discounted first site is quoted back to you by every later buyer and read by counsel as remuneration. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Reimbursement and volume can fail together.** Stress a 50% payment cut, a slower go-live and a purchasing-organisation fee in one case; a 3% escalator will not offset them. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **Shared savings need an independent measurer.** The party paid on the saving must not own the baseline or the attribution. Name the hospital finance owner and an audit right. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Counsel signs before the term sheet leaves the building.** Law is a line, not a range. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-lines-for-ethical-grey-zones))
- **Pay reps on committed margin, not total contract value.** Commission on forecast TCV pays for volume the hospital never has to buy. → `sales-comp-margin-design`.

## When to use / when not

| Use | Route instead |
|---|---|
| Hospital, health system, physician group or payer deal for an AI read, screening or decision-support service | Reimbursement anchor table, billing map, MSO-PC, Stark, §4958 → `healthcare-pricing-and-reimbursement` |
| Paid pilot, conversion terms, multi-year schedule, minimum commit, true-up | Generic rate card, p90 cost floors → `ai-and-usage-based-pricing` |
| Shared-savings, outcomes or fee-at-risk term | Revenue recognition of minimums, credits, variable fees → `revenue-recognition-606` |
| Pricing research for a health buyer | Method and sample size → `willingness-to-pay-research` |
| Concession or exception request | Approval matrix → `discount-governance-deal-desk` |
| Contract drafting | `commercial-legal:review` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Buyer type, billing status (bills Medicare, Medicaid or other federal programme?) and the billing entity for each component | Buyer, `healthcare-pricing-and-reimbursement` Step 2 | Yes | STOP. Assume it bills and run the gates. |
| Unit definition, variable cost at p90, fixed rails cost per site-year, minimum CM% | `ai-and-usage-based-pricing` | Yes | STOP the floors. |
| Expected volume per year (p10/p50/p90) and ramp | Buyer data, pilot telemetry | Yes | Three scenarios, labelled `[Est]`. |
| Reimbursement status of any billable code (Category III, New Technology APC, Category I), setting, CY2026 and CY2027 amounts | `healthcare-pricing-and-reimbursement` anchor table; `_claims.jsonl` | If the buyer bills | Price on operating value only; no anchor claimed. |
| Procurement path: direct, purchasing organisation, consortium; fee terms | Buyer procurement | Yes | Ask before quoting; model a 3% fee as the test case. |
| Baseline data for any shared-savings measure (12-24 months pre-period, control cohort) | Buyer finance and quality | If outcomes term | No outcomes term; per-unit fee only. |
| Every financial relationship among us, the buyer, readers and referral sources | Legal, CRM, cap table | Yes | Assume one exists; gate G5. |

## Procedure

**Model routing:** Steps 4, 7, 8 and 12 (net price after fee, escalator schedule, minimum and true-up arithmetic, three-year value, downside) are mechanical: script or a Haiku subagent, using `references/three-year-contract-model.md`. Steps 1-3, 5, 6, 9-11 and 13 (buyer map, pilot design, outcome terms, reimbursement stage, guardrails) need the top model, and their conclusions go to counsel.

1. **Frame the decision and run the legal line first.** Options: sell per unit with no pilot; paid pilot then contract; multi-year with minimum; outcomes term; do not sell to this buyer. Name the signer and the delegation limit. If the buyer or any reader bills a federal programme, list gates G1-G9 of `healthcare-pricing-and-reimbursement` and mark which this deal triggers. *Check:* decision, decider, deadline, gates triggered on one line.
2. **Map the buyer committee** (`references/buyer-map-and-procurement.md`): value analysis committee, CFO or finance, service-line leader, clinical champion, IT and security, compliance and legal, procurement, revenue cycle (for any billed code). Record for each: what they need, their veto, the evidence to bring. *Check:* every veto holder is named and has a dated next step.
3. **Map procurement and purchasing-organisation dynamics.** Describe generically; do not state any named organisation's terms. A purchasing organisation can sit between you and the hospital; vendor administrative fees to it are lawful only inside the conditions in 42 CFR 1001.952(j): a written agreement with each member stating a fee of 3 percent or less of purchase price (or a specified amount), and written annual disclosure of the amount received from each vendor to the provider (verified quotes in `verification/pricing-depth-results.jsonl`). *Check:* net price after the fee still clears the floor.
4. **Compute the floor and the net price.** Per-unit floor = p90 variable cost ÷ (1 − minimum CM%); rails floor = fixed rails cost ÷ (1 − minimum rails CM%). Net per-unit price = list × (1 − purchasing-organisation fee %). *Check:* net price ≥ floor with the headroom stated in USD per unit; if negative, change scope, not the floor.
5. **Design the paid pilot.** 60-90 days `[Est]`, one site, a written end date, a flat fee at or above the pilot's variable cost, an agreed unit cap, and operational success criteria fixed in advance (integration live in 30 days, turnaround at p90, uptime, share of eligible studies processed, local validation against pre-agreed accuracy bars used as acceptance, never as a price trigger). No metric in the pilot may be the count of positive findings or downstream procedures. *Check:* the pilot fee ≥ variable cost of the capped units and every criterion has a metric, threshold, owner and date.
6. **Write the conversion path.** The pilot fee credit toward the year-1 platform fee is a fixed USD amount set at signing, applied to one invoice line, shown on that invoice, and disclosed as a price reduction on the same service (statute: a discount must be "properly disclosed and appropriately reflected in the costs claimed or charges made", 42 USC 1320a-7b(b)(3)(A)). The year-1 contract price is stated in the pilot agreement, not "to be agreed". Free pilots, free platforms and free devices are remuneration analysis territory: the statute reaches remuneration "in cash or in kind" (42 USC 1320a-7b(b)(2)); no safe harbor for free pilots was identified `[unverified at primary source: absence cannot be quoted; counsel gate G1]`. *Check:* credit USD, application line, conversion price and expiry date are in the signed pilot writing.
7. **Set multi-year terms.** Term at least 1 year (personal-services conditions, row 9); 3 years is the working case. Escalator: a fixed percentage written at signing for both fee lines (3% in the worked example `[Est]`), rounded to the cent by a stated rule. Add two reopeners: an input-cost repricing clause (model or cloud vendor price index with a cap) and a reimbursement-change reopener triggered by publication of a CMS final rule, which resets the fixed fee by negotiation at FMV, never by formula off a code amount. *Check:* no clause references the hospital's collections or a code payment.
8. **Set the minimum commitment and true-up.** Minimum annual units at about 80% of the year-1 forecast `[Est]`; shortfall billed after each contract year at 100% of the per-unit rate for that year; overage at or above the committed rate; no unilateral discretion to reset price. Optional levers with a cost: carry-forward of up to 50% of a shortfall into the next year if that year exceeds its minimum; a lower year-1 minimum (ramp). The minimum must also be at FMV and fixed in advance. *Check:* the table of committed value by year ties to the contract schedule.
9. **Add an outcomes or shared-savings term only if all four are true:** a measure from clinical evidence (not satisfaction), a baseline from 12-24 months of pre-period data adjusted by a control cohort, a named hospital-finance measurer with audit rights, and counsel sign-off (gate G6). Set the cap, the floor (zero, with no clawback of fixed fees unless counsel clears a fee-at-risk design), a noise threshold below which nothing is paid, and guardrail metrics (readmissions, mortality, safety events) that zero the payment if worse than baseline. *Check:* baseline, attribution method, cap, floor, threshold, guardrails, measurer, audit right and dispute path are all written.
10. **Place the product on the reimbursement path.** Use the stage table in Decision rules: Category III with no or contractor pricing; OPPS New Technology APC (temporary, cost-banded); Category I with a clinical APC or RVU-based amount. Re-anchor each November on the final rules. Value test only: downstream reimbursement per study shows the fee sits below the buyer's revenue, never a price input. *Check:* the contract states the status assumed on the signing date and the reopener trigger.
11. **Test every element against the value-based guardrails.** Use the matrix in Decision rules; fill rule, safe harbor relied on, FMV evidence, pass or fail and gate. The value-based safe harbors (ee)-(gg) are unlikely to protect a vendor selling reads (see the matrix); the working position is a fixed FMV fee under the personal-services conditions with an outcomes term only if it fits (d)(2). *Check:* no element is untested; each "pass" names the rule and the evidence.
12. **Build the three-year value and the downside.** Compute forecast value, committed value and cash by year; then the shortfall if volume is 15,000 studies against a 24,000 minimum; then the margin if the minimum is waived. Show the pilot's net investment against three-year contribution. *Check:* forecast − committed equals the usage above the minimum; committed − waived-case revenue equals the shortfall total.
13. **Govern and record.** One master agreement covers every arrangement (platform, per-unit, pilot credit, outcomes, data rights); no side letters or verbal credits; the deal desk records exceptions with expiry; accounting routes minimums, credits and variable fees to `revenue-recognition-606` before signing. *Check:* the agreement index lists every document; the 606 note exists.

## Decision rules & thresholds

**Buyer type and price structure**

| Buyer | Revenue lens | Default structure | Watch |
|---|---|---|---|
| Hospital outpatient department billing a code | Billed code under OPPS | Platform fee + per-unit, minimum, escalator | Reimbursement status can change each January |
| Physician group billing a professional read | PFS component | Per-unit fee at FMV; no pass-through of code amount | Percentage-of-collections fees fail "set in advance" |
| Health-system service line, no billable code | Cost avoided, throughput | Per-site platform + per-unit; optional shared savings | Savings attribution disputes |
| Payer (plan, Medicaid managed-care plan) | Medical cost, quality scores | Per-screen or per-member fixed fee; outcomes term only with counsel | Per-member fees that vary with referrals or claims |
| Purchasing-organisation member | Contract price tier | Pre-negotiated tier; model the vendor fee in net price | Fee above 3% needs a specified amount in the written agreement |

**Reimbursement stage and price** (CMS amounts from `_claims.jsonl`; "row N" = line N)

| Stage | Payment status | Price implication | Re-anchor trigger |
|---|---|---|---|
| Category III code, new | CMS describes Category III codes as describing "new and emerging technologies, services, and procedures"; under the PFS the Category III codes CMS discusses are contractor-priced, and its health-coaching examples carry a January 2030 sunset date | Price on operating value; make no reimbursement claim | AMA or CMS code action |
| OPPS New Technology APC | Cost-banded and "generally temporary" until claims data exist; 0764T CY2026 USD 135.93 (status S, APC 5734, row 65), CY2027 USD 150.50 (status O1, APC 1503, row 63), +10.7% `[Calc]`; CMS calls the SaMS policy "an interim first step" | Fixed fee supportable by operating value; hospital may bill; fee unrelated to the amount | November OPPS final rule |
| Category I code, RVU-based under PFS | 93010 CY2026 USD 8.35 (row 56), CY2027 USD 8.16 (row 60); CY2027 non-qualifying conversion factor down 2.31% (row 53) | Amounts can fall; escalator needs a reopener | November PFS final rule |
| Coverage | Medicare pays only for items and services that are "reasonable and necessary" (42 USC 1395y(a)(1)(A)); payment code and coverage are separate questions | Do not assume a payable code is covered in every setting | Coverage determination |

The Category III to Category I conversion runs through the CPT Editorial Panel (CMS records one such conversion approved at the September 2024 panel). Whether 0764T and 0765T carry Category III status, and AMA sunset and conversion rules, are `[unverified at primary source: AMA CPT pages not reachable from this session]`.

**Minimum commitment and true-up**

| Situation | Action |
|---|---|
| Platform fee waived or reduced | Minimum commit required, billed at the committed unit rate |
| Hospital cannot forecast volume | Lower year-1 minimum (about 60% of forecast `[Est]`) stepping to 80%, written at signing |
| Shortfall at year-end | Bill 100% of the unit rate for the shortfall; carry-forward only if written, capped at 50% |
| Requested overage below committed rate | Reject |
| Minimum waived to win | Treat as a discount: deal-desk approval, in the agreement, expires at renewal |
| Reimbursement drops more than 25% after signing | Reopener triggers negotiation at FMV; no automatic price cut |

**Shared-savings term design**

| Element | Rule |
|---|---|
| Baseline | 12-24 months pre-period, adjusted for volume and case mix; control cohort to strip secular trend (difference-in-differences) |
| Attribution | Only the target cohort; exclude concurrent initiatives listed in the contract |
| Measurer | Hospital finance validates; audit right for the vendor; dispute path set |
| Noise threshold | Nothing paid below it (USD 150,000 of verified savings in the example `[Est]`) |
| Cap | Annual cap per contract year (USD 60,000, 12.5% of year-1 fixed and unit fees in the example) |
| Floor | Zero; fixed fees never clawed back unless counsel clears a design |
| Guardrails | Readmissions, mortality and safety events no worse than baseline, or payment is zero |
| Safe-harbor fit | Outcomes-based payments must not be "related solely to the achievement of internal cost savings for the principal" and must not "induce any party to reduce or limit medically necessary items or services" (42 CFR 1001.952(d)(2)(iii)(B), (iv)); a pure internal-savings kicker has no (d)(2) protection: counsel gate G6 |

**Value-based guardrail matrix** (42 CFR 1001.952; eCFR as of 2026-12-01)

| Element | Rule | Observation | Gate |
|---|---|---|---|
| Per-unit and platform fee | Personal services, (d)(1): methodology "set in advance", FMV, written, 1 year or more (row 9) | Fixed, not tied to findings or collections | G2 |
| Paid pilot with credit | Statutory discount, (b)(3)(A) | Credit fixed in advance, disclosed on invoice | G1 |
| Free pilot, free platform, free device | (b)(2): remuneration "in cash or in kind" | No safe harbor identified | G1, G3 |
| Purchasing-organisation fee | (j): 3 percent or less, or a specified amount; annual disclosure | Model in net price | none if conditions met |
| Care-coordination (ee) | In-kind only; recipient pays at least 15 percent; device manufacturers excluded unless a limited technology participant, and a limited technology participant's remuneration may not be conditioned on "exclusive use or minimum purchase" | A deal with a minimum commit cannot lean on (ee) | G6 |
| Substantial downside (ff), full risk (gg) | The entity must have assumed risk from a payor for at least 1 year; device manufacturers are listed as excluded offerors | A read vendor is unlikely to fit | G6 |
| Outcomes-based (d)(2) | Clinical-evidence measures; methodology set in advance; excludes payments made by a device manufacturer (as defined by reference to 42 CFR 403.902, a device that requires premarket approval or notification) | A vendor-paid refund for missed outcomes may be caught; whether FDA-cleared software makes the vendor a device manufacturer is a counsel question | G6 |
| Data rights | HIPAA and BAA | Price separately | G8 |

## Formulas

- **Floors**: per-unit = p90 variable cost ÷ (1 − min CM%); rails = fixed rails cost ÷ (1 − min rails CM%).
- **Net per-unit price** = list × (1 − purchasing-organisation fee %).
- **Escalated fee, year t** = fee at year t−1 × (1 + escalator), rounded to USD 0.01.
- **Year contract value, forecast** = platform fee + unit price × forecast units. **Committed** = platform fee + unit price × minimum units.
- **Shortfall true-up** = max(0, minimum units − actual units) × that year's unit price.
- **Cash, three years** = pilot fee − pilot credit + Σ yearly forecast values (invoiced as contracted).
- **Waiver cost** = shortfall units × unit price (revenue lost if the minimum is not enforced).
- **Value test (never a price input)** = vendor fees ÷ (billable studies × OPPS amount).
- **Shared saving** = bed-days avoided × variable cost per bed-day; payment = min(cap, share × saving) if saving ≥ threshold and guardrails hold, else 0.

**Worked example** `[Calc]` (hypothetical `[Est]`; arithmetic in `references/three-year-contract-model.md`). A hospital outpatient AI ECG add-on. Variable cost USD 6.80 per study at p90; rails cost USD 60,000 per site-year; minimum CM 40% (units) and 30% (rails).

Floors: 6.80 ÷ 0.60 = **USD 11.33** per study; 60,000 ÷ 0.70 = **USD 85,714** per site-year. List USD 12.00 per study and USD 120,000 platform clear both. If the hospital buys through a purchasing organisation at a 3% fee: 12.00 × 0.97 = USD 11.64, headroom over the floor USD 0.31 per study (2.7% of the floor).

Pilot: 90 days, one site, up to 4,000 studies, flat fee **USD 30,000**; USD 15,000 credited against the year-1 platform invoice on conversion. Vendor cost: variable 4,000 × 6.80 = USD 27,200 plus onboarding USD 18,000 = USD 45,200. Net investment after the credit: 45,200 − (30,000 − 15,000) = **USD 30,200**.

| | Year 1 | Year 2 | Year 3 | 3-year |
|---|---|---|---|---|
| Platform fee, USD | 120,000 | 123,600 | 127,308 | 370,908 |
| Per-study fee, USD | 12.00 | 12.36 | 12.73 | n/a |
| Forecast studies | 30,000 | 40,000 | 45,000 | 115,000 |
| Per-study revenue, USD | 360,000 | 494,400 | 572,850 | 1,427,250 |
| **Forecast value, USD** | 480,000 | 618,000 | 700,158 | **1,798,158** |
| Minimum 24,000 studies, USD | 288,000 | 296,640 | 305,520 | 890,160 |
| **Committed value, USD** | 408,000 | 420,240 | 432,828 | **1,261,068** |

Escalator 3%: 120,000 × 1.03 = 123,600; × 1.03 = 127,308; 12.00 × 1.03 = 12.36; 12.36 × 1.03 = 12.7308, rounded **12.73**. Cash over the term: pilot 30,000 − credit 15,000 + 1,798,158 = **USD 1,813,158**; committed cash 30,000 − 15,000 + 1,261,068 = **USD 1,276,068**. Year-1 all-in price 480,000 ÷ 30,000 = USD 16.00 per study.

Contribution (forecast, p90 cost, rails USD 60,000): Year 1 480,000 − 204,000 − 60,000 = 216,000 (45.0%); Year 2 286,000; Year 3 334,158; three-year **USD 836,158**. Pilot net investment USD 30,200 is 3.6% of it: the paid component is a compliance and commitment device, not a profit centre.

**Downside if the minimum is missed.** If volume is 15,000 studies a year (9,000 below the minimum): shortfall Year 1 9,000 × 12.00 = USD 108,000; Year 2 9,000 × 12.36 = 111,240; Year 3 9,000 × 12.73 = 114,570; total **USD 333,810**. Billed as written, revenue stays at the committed USD 408,000 in Year 1, with contribution 408,000 − (15,000 × 6.80 = 102,000) − 60,000 = USD 246,000; the risk is dispute, renewal and collection, not the arithmetic. If the minimum is waived to keep the account: Year 1 revenue 120,000 + 15,000 × 12.00 = USD 300,000, contribution USD 138,000 (46.0%), and committed value falls by USD 333,810 over three years to USD 927,258. A waiver is a discount: deal-desk approval and a written amendment.

**Shared-savings kicker.** Measure: avoided bed-days in the ED-triage cohort. Baseline 12 months: 6,000 admissions, length of stay 4.50 days. Post-period 4.35 days (−0.15); control cohort −0.05 over the same period; attributable −0.10 days × 6,000 = 600 bed-days × USD 900 hospital-validated variable cost per bed-day = **USD 540,000** verified saving (≥ USD 150,000 threshold). 20% share = USD 108,000; cap USD 60,000, so payment **USD 60,000** a year, upside USD 180,000 over three years, excluded from committed value. It has no (d)(2) protection as a pure internal-savings measure: gate G6.

**Value test (not a price input).** 25% of 30,000 studies, 7,500, are Medicare outpatient and billable at the 0764T national unadjusted OPPS amount: 7,500 × 150.50 = USD 1,128,750 (CY2027); Year-1 vendor fees USD 480,000 = 42.5% of it. At half the payment (USD 564,375) fees are 85.0%: the stress case that the reopener exists for.

## Deliverable

1. **Verdict first:** `Hospital deal: USD 120,000 platform + USD 12.00 per study, 3% escalator, 24,000-study minimum; forecast USD 1,798,158, committed USD 1,261,068, cash USD 1,813,158 over 3 years; minimum miss costs the hospital USD 333,810 and a waiver costs us the same [Calc]. Gates G1, G2, G6 cleared by counsel on <date>; confidence 60% that volume reaches the minimum; reopen on the CY2028 OPPS final rule.`
2. **Buyer map** with vetoes and next steps.
3. **Net-price table:** list, purchasing-organisation fee, net, floor, headroom.
4. **Pilot term sheet:** fee, unit cap, criteria, credit USD, conversion price, dates.
5. **Price schedule and three-year value table** (forecast, committed, cash).
6. **Minimum and true-up clause table;** waiver cost.
7. **Shared-savings spec** (baseline, attribution, cap, floor, threshold, guardrails, measurer) if used.
8. **Reimbursement-stage note** and reopener trigger.
9. **Guardrail matrix** and gate log (G1-G9 status, counsel, date).
10. **Not checked:** commercial rates, local wage index and copay effects on OPPS payment, purchasing-organisation contract terms, state all-payer laws, AMA code rules `[unverified]`. Status `proposed`.

## Red flags

- A free pilot, free platform, free device or free interface offered ahead of a paid-read commitment.
- A pilot with no end date, no paid component, or a conversion price "to be agreed".
- A fee, credit or escalator linked to the buyer's collections, a code amount or positive findings.
- Shared savings measured by the party paid on them, or with no control cohort.
- A kicker with no noise threshold, no cap, or no guardrail metric.
- A minimum waived by email or verbal credit; any side letter.
- Commission on forecast contract value rather than committed value.
- Purchasing-organisation fee above 3% with no specified amount in the written agreement.
- A reimbursement figure copied from a vendor deck or a prior-year table.
- Reliance on a value-based safe harbor that excludes device manufacturers or conditions on no minimum purchase.

## Common mistakes

- Quoting three-year forecast value as if it were committed.
- Setting the escalator once and forgetting that a CMS final rule can cut the buyer's payment by more than the escalator adds.
- Treating the pilot credit as a free-form concession; it is a fixed, disclosed price reduction.
- Letting the baseline drift: no control cohort means secular improvement is paid as vendor impact.
- Treating "assistive" Category III economics as permanent; CMS calls the SaMS payment policy interim.
- Reading a payable code as proof of coverage in every setting.
- Applying a consumer-style discount ladder to a hospital with a purchasing organisation already taking a fee.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Before any quote | Steps 1-13, gate log | CFO; counsel signs |
| Monthly in pilot | Criteria, cost per study at p90, units vs cap | FP&A; deal desk |
| Quarterly | Volume vs minimum, realised vs list, commit shortfall risk | CFO; account owner |
| November | Re-anchor OPPS and PFS final rules; reopener review | FP&A; CFO |
| Annually | True-up, FMV file refresh, escalator invoice, measurer's savings report | CFO; counterparty finance |

## Sources

- Claims log: `resources/pricing-research/_claims.jsonl` (rows 9, 10, 14, 53, 56, 60, 63, 65, 72) and `verification/pricing-depth-results.jsonl` (verbatim quotes, 2026-12-08).
- 42 CFR 1001.952(d), (ee)-(gg), (j); 42 CFR 403.902 (eCFR as of 2026-12-01, https://www.ecfr.gov/current/title-42/section-1001.952). 42 USC 1320a-7b(b) and 1395y(a)(1)(A) (GovInfo, USCODE-2024-title42).
- CY2027 OPPS/ASC final rule, 91 FR 70284 (New Technology APCs, Category III codes, SaMS); CY2026 PFS final rule, 90 FR 49266 (Category III pricing and conversion examples), both via GovInfo. CMS RVU26A/RVU27A and OPPS Addenda B as logged in `_claims.jsonl`.
- Not verified: AMA CPT Category III and Category I rules; state all-payer anti-kickback laws; any purchasing-organisation contract terms.

## Related

- `healthcare-pricing-and-reimbursement`: reimbursement anchor table, billing map, MSO-PC, Stark, §4958 and gates G1-G9. This skill adds contract structure and does not repeat those tests.
- `ai-and-usage-based-pricing`: cost stack, floors, rails and reads, fences.
- `willingness-to-pay-research`: price research before a hospital quote.
- `revenue-recognition-606`: minimums, credits, variable and outcome fees.
