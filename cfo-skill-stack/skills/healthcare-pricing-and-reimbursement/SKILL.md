---
name: healthcare-pricing-and-reimbursement
description: >-
  Prices healthcare services, AI diagnostic reads and devices against verified reimbursement and inside the legal
  guardrails. Anchors price to CY2026 and CY2027 Medicare PFS national amounts and OPPS status for AI codes (with the
  calculation), weights by payer mix, maps who bills global, professional and technical components, structures MSO-PC
  pricing, and runs AKS and safe-harbor, FMV and commercial-reasonableness, Stark, Florida fee-splitting, beneficiary
  inducement and IRC 4958 tests, with counsel sign-off gates. Use when a user says "price our AI read for hospitals",
  "what does Medicare pay for this code", "equipment for a read contract", "free pilot for a clinic", "MSO fee",
  "per positive finding", "related-party nonprofit price". Not for the generic rate-card build
  (ai-and-usage-based-pricing), revenue recognition (revenue-recognition-606) or contract drafting
  (commercial-legal:review).
metadata:
  as_of: 2026-12-08
  jurisdiction: US (federal) and Florida
  depends_on: [cfo-operating-doctrine, ai-and-usage-based-pricing, value-pricing-and-packaging, discount-governance-deal-desk, revenue-recognition-606, client-context-setup]
  feeds: [ai-and-usage-based-pricing, discount-governance-deal-desk, business-case-evaluator, board-pack-builder, commercial-legal:review]
---

# Healthcare Pricing and Reimbursement

Produces a reimbursement-anchored, guardrail-tested price for a healthcare service, AI read or device. The output includes: the reimbursement anchor table (code, setting, CY2026 and CY2027 amounts, calculation, cite); the payer-mix-weighted ceiling; the billing map (who bills global, professional and technical); the deal structure (MSO-PC split, equipment, pilots); the guardrail test for each element; the red-flag result; and the list of counsel sign-off gates with their status. Audience: the CEO and CFO setting the price, healthcare regulatory counsel who must sign off, and the board of any nonprofit counterparty.

Governing rules: **reimbursement is a value reference, never a price formula**, and **every price element is fixed in advance, at fair market value, in one signed writing, and does not vary with federal-programme referrals or findings.** This is a pricing-design input, not legal advice. Every legal or reimbursement figure below comes from a VERIFIED row in `resources/pricing-research/_claims.jsonl` ("row N" = line N of that file). Items marked `[U]` are unverified at a primary source and must not be relied on.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to regulated healthcare pricing. Lenses firing by default: risk and controls (legal line, FMV file), value/pricing, stakeholders (counsel, nonprofit board), cash and capital (reimbursement change each January).

- **Law is a line, not a range.** Under the doctrine's three lines (law, professional code, ethics), a price that fails a statute is refused, not negotiated. Commercial upside never buys a "reasonable" AKS position. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-lines-for-ethical-grey-zones))
- **Price below value and above cost, inside the rules.** The reimbursement ceiling and the downstream value are references for the value line. The FMV file is the floor of defensibility. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium))
- **Reimbursement moves every January.** CY2027 cuts the PFS non-qualifying conversion factor by 2.31% (row 53). A multi-year contract priced off a CY2026 code amount drifts. Re-anchor each year and write a repricing date, not an automatic link to the code amount. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#inflation-pass-through-mechanisms))
- **Second-order effects.** A free pilot, a free device or a discount to one hospital becomes the reference price for the next one, and it is also evidence in an AKS file. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Incentives.** A per-positive-finding fee pays the seller to find positives. Run the perverse-metric test on every outcome term. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Stakeholders.** Counsel signs before the price leaves the building. A nonprofit counterparty's board approves before the first payment, not after (row 30). ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line))

## When to use / when not

| Use | Route instead |
|---|---|
| Any price where the buyer (or a reader) bills Medicare, Medicaid or another federal programme | Generic cost stack, architecture, WTP → `ai-and-usage-based-pricing` (run first or alongside) |
| AI read sold to hospitals, clinics or physician groups | Revenue timing of commits, credits, outcomes → `revenue-recognition-606` |
| Equipment placed with a read or service contract | Contract language → `commercial-legal:review` |
| MSO-PC structures, physician reader pay | Commission design for reps → `sales-comp-margin-design` |
| Pilots, free trials or discounts for providers | Approval matrix for concessions → `discount-governance-deal-desk` |
| Nonprofit buyer or seller with a related party | Entity choice for MSO/PC → `entity-selection-conversion` |

Related: [`healthcare-entity-structuring`](../healthcare-entity-structuring/SKILL.md) for the MSO/PC entity map, reader employment and classification, billing and enrollment, and the structure risk tier.

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Service, CPT/HCPCS codes, setting (office, hospital outpatient, inpatient) | Product, buyer billing team | Yes | STOP. No code, no anchor. |
| Billing entity for each component (buyer, reading clinician, PC, us) | Contract draft, buyer | Yes | STOP. Map it in Step 2 before any price. |
| Payer mix by volume (Medicare, Medicaid by state, commercial, self-pay) | Buyer data | Yes for the ceiling | Show the government-only anchor; list commercial as missing. |
| Commercial contracted rates per code | Buyer | Optional | Do not use aggregator or "percent of Medicare" guesses. |
| Cost stack and floor per unit and per site | `ai-and-usage-based-pricing` | Yes | STOP. |
| Every financial relationship among us, buyers, readers and referral sources (ownership, compensation, board seats, family) | Legal, cap table (Carta), CRM | Yes | STOP. Assume a relationship exists until cleared. |
| Equipment, software or staff supplied to the buyer, and its FMV | Product, valuation | If any | Treat as remuneration until valued. |
| Nonprofit status and disqualified persons of each counterparty | Counterparty, Form 990 | If any | Run Step 9 as if related. |
| Data rights requested (model training, benchmarking) | Contract draft, BAA | If any | Gate G8. |

## Procedure

**Model routing:** Steps 3 and 4 (RVU × CF arithmetic, payer-mix weighting) are mechanical: script or Haiku, using `references/rates-2026.md`. Steps 1, 2 and 5-12 (billing map, structure, legal tests, gates) need the top model, and their conclusions go to counsel.

1. **Frame the decision and the counterparties.** Write the options, including "sell only to non-federal-billing buyers" and "do not offer a pilot". List every party: buyer, billing entity, reading clinician, PC, MSO, referral sources, nonprofit boards. *Check:* a one-page party map shows each money flow and each referral flow.
2. **Map who bills what.** For an ECG, CMS describes 93000 as the global service "with interpretation and report" and 93010 as "interpretation and report only" (row 45). 93005 is the tracing-only (technical) component. Office setting: one entity bills 93000, or the equipment owner bills 93005 and the reading physician bills 93010. Hospital outpatient: under OPPS, 93005 is status Q1 (APC 5733, USD 65.60 CY2027), while 93000 and 93010 are status M, not billable to the MAC under OPPS (row 69); the physician bills the professional read under the PFS. The AI add-on 0764T/0765T is billed by the hospital under OPPS (rows 63-66). Our price is a cost to whoever bills. *Check:* each component has one named billing entity and one named payer of our fee.
3. **Anchor to reimbursement, with the calculation shown.** National PFS amount = total RVU × conversion factor (all GPCIs 1.0). CF: CY2026 non-qualifying APM USD 33.4009 (row 38); CY2027 USD 32.6286 (row 51). Qualifying APM CFs are USD 33.5675 (CY2026, row 38) and USD 32.9548 (CY2027, row 52). See the anchor table in Formulas and the full table with OPPS and Florida Medicaid in `references/rates-2026.md`. The direction of travel: CY2027 PFS amounts fall (93000 −4.4%, 93010 −2.3%, 92229 −7.2%) while OPPS SaMS-designated AI codes rise (0764T +10.7%, 92229 +25.3%) `[Calc]`. CMS calls the SaMS policy "an interim first step" (row 72) and has not adopted a general PFS payment policy for SaaS/AI; it solicited comment instead (row 42). *Check:* each amount shows RVU × CF, the CF year and the row cite; any amount not in `_claims.jsonl` is tagged `[U]`.
4. **Weight by payer mix.** Ceiling per unit = Σ (payer share × that payer's amount for the code and setting). Florida Medicaid 2026: 93000 USD 11.95, 93005 USD 5.34, 93010 USD 6.49, 92229 USD 36.37, with no 0764T/0765T line (row 82), about 76-78% of CY2026 Medicare national `[Calc]`. Commercial: only the buyer's contracted rates. If they are missing, report the government-only weighted anchor and name the gap. *Check:* the weights sum to 100%, or the uncovered share is named as missing (not zero).
5. **Set price against the anchor, not as a share of it.** Use the anchor and the downstream value (Step 10) as ceiling references. Set a fixed fee per completed unit or per site, in advance. A fee that is a percentage of the buyer's federal collections varies with federal business generated, and fails the "set in advance, not volume/value" tests of the safe harbors (rows 7, 9) and the Stark FMV exception's bar on percentage formulas for rentals (row 20). A buyer can rationally pay more than it collects for a code: an arrangement "may be commercially reasonable even if it does not result in profit" (row 22). Record the operating-budget reason (staff time, turnaround, avoided outsourcing). *Check:* no price term references a code amount, collections, or the buyer's federal volume.
6. **Structure the entities: MSO-PC and the rails/reads split.** In Florida, practising medicine without a licence is a third-degree felony (Fla. Stat. 458.327(1)(a), row 78). Delegating professional duties to an unqualified person is a discipline ground (458.331(1)(w), row 80). A general CPOM prohibition and the case law were not verified `[U]` (row 81). Pricing design: the MSO or platform (rails) charges a flat or per-unit FMV administrative and technology fee. The PC or reading clinician prices and bills the professional read. Clinical judgement stays with the licensee. Fla. Stat. 458.331(1)(i) makes "any split-fee arrangement in any form whatsoever ... for patients referred" a discipline ground, while not preventing a fee for professional consultation (rows 74-75). A percentage-of-collections MSO fee is therefore a counsel gate (G4). *Check:* two price schedules (MSO, PC) with no cross-subsidy, and a counsel note on the MSO fee formula.
7. **Test every element against the guardrails.** Use the table in Decision rules and the cites and quotes in `references/legal-guardrails.md`. For each element (platform, reads, equipment, pilot, discount, data rights, outcome term), record: rule, safe harbor or exception relied on, FMV evidence, pass/fail, gate. *Check:* no element is untested; every "pass" names the safe harbor and the evidence.
8. **Equipment-for-service deals.** Equipment placed with a multi-year read contract is remuneration unless it is separately priced. To fit the equipment-rental safe harbor, the arrangement must be: a signed writing covering all equipment; a term of at least one year; aggregate rental set in advance at FMV and not determined by referral volume or value; and no more than reasonably necessary (row 7). FMV excludes value from proximity or convenience to referral sources (row 8). Under Stark, per-unit-of-service rental charges reflecting lessor-referred patients and percentage-of-revenue formulas are barred (row 20). Design: equipment rent at FMV on its own invoice; reads at FMV on the rate card; both in one master agreement; no "equipment free if you commit N reads". Patterns are in `references/deal-structures.md`. *Check:* the equipment has an independent FMV and its own invoice line.
9. **Free and discounted service traps.** The statutory discount exception needs the reduction to be "properly disclosed and appropriately reflected in the costs claimed or charges made" (row 4). The regulatory discount safe harbor excludes supplying one good or service free or cheap to induce purchase of a different one, unless both are reimbursed by the same federal programme on the same methodology and the reduction is fully disclosed (row 11). It also excludes a reduction for one payer but not Medicare/Medicaid (row 12). So "free platform, pay per read" fails unless the platform carries an FMV fee. Pilots: time-limited, written, applied by objective criteria not tied to referrals, with a paid component (no safe harbor covers free trials, `[U]`: gate G1). Patient-facing offers: remuneration to a beneficiary likely to influence their choice of provider is a CMP (row 23). *Check:* every zero or below-floor element has a written rationale and a gate status.
10. **Value-based contracting with hospitals.** Downstream value per AI read = flag rate × confirmation/conversion rate × the hospital's contribution per downstream episode. Use it only to show that a fixed FMV fee sits below value. **Never price per positive finding:** a fee that rises with findings that drive downstream hospital services pays for "arranging for or recommending" federally payable services (row 3). It is not set in advance independent of referral volume or value (rows 7, 9). It rewards over-calling, and tainted claims become false claims (row 6). If an outcome element is wanted, use the outcomes-based payment safe harbor: legitimate outcome measures selected on clinical evidence, methodology set in advance, FMV, and not tied to referral volume (row 10). Value-based enterprise safe harbors exist (row 14), but a vendor that only sells reads is unlikely to fit without counsel structuring (gate G6). *Check:* the price is per completed read or per site, whatever the result; any outcome term cites row 10 and carries counsel sign-off.
11. **Related parties and nonprofits.** Where a party has a financial tie, map Stark: it bars referrals for designated health services where a financial relationship exists (row 15). ECG is not named in the statutory DHS list, but outpatient hospital services are (rows 16-17), and whether specific codes are on the CMS code list is `[U]` (row 18). For a nonprofit counterparty with a disqualified person on our side, IRC 4958 taxes an excess benefit at 25% (disqualified person) and 10% (knowing manager), rising to 200% if not corrected (rows 25-27). The rebuttable presumption needs three things: advance approval by a conflict-free body, reliance on comparability data, and concurrent documentation (row 28), prepared before the later of the next meeting or 60 days (row 30). For non-fixed payments it arises only once the amount or a fixed formula is set (row 31). A 501(c)(3) must serve a public, not private, interest (row 32). *Check:* board minutes, 3+ comparables and a fixed formula exist before the first invoice. For the full nonprofit file (Form 990 Schedule L, UBIT on royalties from a controlled for-profit, the §4958 register, the rebuttable-presumption procedure and spin-out arm's-length documents), use `nonprofit-finance-and-compliance`; do not quote a related-party price until its §4958 gate is clear.
12. **Build the FMV file and clear the gates.** The FMV file holds: the cost build (from `ai-and-usage-based-pricing`), comparable market quotes, the reimbursement anchor table, the commercial-reasonableness memo, and, for any above- or below-market element, an independent valuation. Stark defines FMV as "the value in an arm's-length transaction, consistent with the general market value" (row 21). Then clear gates G1-G9 (Decision rules) with written counsel sign-off. *Check:* the gate log shows each gate as cleared, not applicable (with reason), or blocking. Nothing is quoted while a gate blocks.

## Decision rules & thresholds

**Guardrail test per price element (cites are `_claims.jsonl` rows)**

| Element | Rule | Passes when | Fails when |
|---|---|---|---|
| Platform/rails fee | AKS (rows 1-3); discount safe harbor (rows 11-13) | FMV fee, own line, fixed in advance | Free or below-FMV to induce paid reads |
| Per-read fee | Personal services safe harbor (row 9) | Methodology set in advance, FMV, signed, ≥ 1 year | Varies with buyer's federal volume or findings |
| Equipment | Equipment rental safe harbor (rows 7-8); Stark rental bar (row 20) | Separate FMV rent, ≥ 1 year, set in advance | Free with read commit; per-click rent for lessor referrals |
| Volume tiers | Discount exception (row 4) | Tiers on units of our service bought, disclosed | Tiers on referrals or federal billings |
| Outcome term | Outcomes-based safe harbor (row 10) | Clinical-evidence measures, set in advance, FMV | Per positive finding |
| Patient offer | Beneficiary inducement CMP (row 23) | No link to choosing the billing provider | Free reads advertised to beneficiaries by the billing clinic |
| MSO fee (Florida) | 458.331(1)(i), 456.054, 817.505 (rows 74-77) | Flat or unit FMV fee for admin/platform services | Split of fees for referred patients |
| Related-party nonprofit | IRC 4958 presumption (rows 25-31) | Advance conflict-free approval, comparables, minutes | Conflicted approval, after-the-fact minutes |
| Data rights | HIPAA sale of PHI (row 34) | Priced separately; authorisation or exclusion confirmed | Discount in exchange for PHI use |

**Counsel sign-off gates (a "yes" on any trigger blocks the quote until counsel signs)**

| Gate | Trigger |
|---|---|
| G1 | Any element free or below FMV (platform, reads, equipment, pilot, staff) |
| G2 | Any price term that references federal volume, collections, code amounts or findings |
| G3 | Equipment, software or staff placed with a service contract |
| G4 | MSO-PC fee formula in Florida (any percentage) or any physician reader pay |
| G5 | Any ownership or compensation tie among us, buyers, readers or referral sources (AKS, Stark, Fla. Stat. 456.053 `[U]`) |
| G6 | Any outcome-based, value-based or risk-sharing term |
| G7 | Any patient-facing offer, copay waiver or direct-to-consumer screening |
| G8 | Data rights for model training or benchmarking; subprocessors without a BAA (rows 34-35) |
| G9 | Nonprofit counterparty with a disqualified person or insider on our side |

Penalties that set the materiality (all statutory face amounts): AKS felony up to USD 100,000 and 10 years (row 1); CMP USD 100,000 per act plus up to 3x remuneration (row 24); no specific intent required (row 5); AKS-tainted claims are false claims (row 6); Florida patient brokering, third-degree felony and USD 50,000 fine (row 77). Inflation-adjusted amounts were not checked `[U]`.

## Formulas

- **PFS national amount** = (work RVU + PE RVU + MP RVU) × CF, at GPCI 1.0. **Locality amount** = Σ (RVU × locality GPCI) × CF (GPCIs not in the verified set `[U]`).
- **Payer-mix ceiling** = Σ (payer share × payer amount). **Government-only anchor** = Σ (gov share × amount) ÷ Σ gov share.
- **Downstream value per read** = flag rate × conversion rate × hospital contribution per downstream episode (value test only; never a price formula).
- **Commercial-reasonableness gap** = our fee per unit − billing entity's net collections per unit (may be negative; document the operating reason, row 22).
- **YoY anchor change** = (CY2027 − CY2026) ÷ CY2026.

**Anchor table** `[Data]` from rows 38, 51, 54-61 (CMS RVU26A/RVU27A); arithmetic `[Calc]`:

| Code | CY2026 RVU × CF | CY2026 USD | CY2027 RVU × CF | CY2027 USD | Change |
|---|---|---|---|---|---|
| 93000 global | 0.46 × 33.4009 | 15.36 | 0.45 × 32.6286 | 14.68 | −4.4% |
| 93005 technical | 0.21 × 33.4009 | 7.01 | 0.20 × 32.6286 | 6.53 | −6.8% |
| 93010 professional | 0.25 × 33.4009 | 8.35 | 0.25 × 32.6286 | 8.16 | −2.3% |
| 92229 autonomous AI (retina) | 1.40 × 33.4009 | 46.76 | 1.33 × 32.6286 | 43.40 | −7.2% |

OPPS AI anchors `[Data]`: 0764T/0765T CY2026 status S, APC 5734, USD 135.93 (rows 65-66); CY2027 status O1, APC 1503, USD 150.50 (rows 63-64), +10.7% `[Calc]`. 92229 OPPS CY2026 S, APC 5733, USD 60.27 (row 68); CY2027 O1, APC 1502, USD 75.50 (row 67). 0764T descriptor: "Assistive algorithmic electrocardiogram risk-based assessment for cardiac dysfunction ... related to concurrently performed electrocardiogram" (row 73). Assistive means the code is an add-on to a clinician read. The 92229 precedent is "point-of-care autonomous analysis and report" (row 44), a standalone service.

**Worked example** `[Calc]`. An AI diagnostic-read service sells ECG interpretation to a Florida physician group that bills 93010. Hypothetical payer mix: 50% Medicare, 20% Florida Medicaid, 30% commercial (rates not supplied). Government-only anchor for 93010, CY2026 = (0.50 × 8.35 + 0.20 × 6.49) ÷ 0.70 = **USD 7.82** per read. The commercial 30% is missing, so the full blend is not computed. A professional read priced at USD 14.50 per read (the generic rate card) sits about USD 6.68 above the government anchor. The group can pay it only for an operating reason (avoided reader cost, turnaround), and that reason must be documented (row 22). Hospital channel: the same AI, sold as an add-on where the hospital bills 0764T, anchors to USD 150.50 OPPS (CY2027, national unadjusted). That supports a per-site or per-read fee far above the professional anchor, provided it is fixed, at FMV and not per finding. Conclusion: two price books (professional read, hospital AI add-on), both fixed per unit or per site, gates G1, G2 and G6 checked.

## Deliverable

1. **Verdict first:** `Price the hospital AI add-on at a fixed USD X per completed read (FMV file attached); anchor 0764T OPPS USD 150.50 CY2027 [Data, row 63]; professional-read book USD Y against a government anchor of USD 7.82 [Calc]; gates G1, G2 and G6 cleared by counsel on <date>; revisit at the CY2028 PFS/OPPS final rules.`
2. **Billing map:** component | code | setting | billing entity | payer of our fee.
3. **Anchor table:** code | setting | CY2026 | CY2027 | calculation | row cite | tag.
4. **Payer-mix ceiling** with missing shares named.
5. **Structure:** MSO/PC schedules, equipment invoice, pilot terms, master agreement outline.
6. **Guardrail matrix:** element | rule | safe harbor | evidence | pass/fail | gate.
7. **Gate log:** G1-G9 status, counsel name, date.
8. **FMV file index** and, for nonprofits, the 4958 approval packet.
9. **Not checked:** commercial rates, locality GPCIs, AMA CPT book text, FDA 510(k)/De Novo listings (rows 85-86 UNVERIFIABLE), Florida CPOM case law (row 81), Form 990 Schedule L detail (row 33). Status `proposed`.

## Red flags

- Price expressed as a percentage of the buyer's Medicare or Medicaid collections, or linked to the code amount.
- A fee per positive finding, per referral or per downstream procedure.
- A free platform, device, interface or staff with a paid-read commitment.
- A free pilot with no end date, no paid component or no conversion price.
- Different prices for buyers who can refer to us or our affiliates.
- Equipment rent per click, where the lessor refers.
- Side letters, verbal credits or rebates without a fixed written formula.
- A Florida MSO fee as a percentage of PC collections.
- A nonprofit approving a related-party price after payment starts, without comparables.
- A discount for data or model-training rights.
- Reimbursement figures taken from aggregators, vendor press releases or prior-year tables.

## Common mistakes

- Treating "assistive" 0764T economics as if they were "autonomous" 92229 economics.
- Using a CY2026 amount in a CY2027 contract; the PFS CF fell 2.31% (row 53).
- Assuming OPPS SaMS payment is permanent; CMS calls it interim (row 72).
- Assuming Stark never applies to ECG: outpatient hospital services are DHS (rows 16-17).
- Reading "commercially reasonable" as "profitable for the buyer" (row 22 says otherwise).
- Assuming the vendor's price must sit below the reimbursement, rather than documenting why it is FMV.
- Relying on the rebuttable presumption for an open-ended success fee (row 31).

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Before any quote | Steps 1-12, gate log | CFO; healthcare regulatory counsel signs |
| November (final rules) | Re-anchor PFS, OPPS and Medicaid tables; reprice next-year books | FP&A; CFO |
| Each new deal type (equipment, pilot, outcome) | Guardrail matrix and gates | Deal desk; counsel |
| Annually | FMV file refresh, comparables, nonprofit approvals | CFO; counterparty board |

## Sources

- Claims log: `resources/pricing-research/_claims.jsonl` (VERIFIED rows cited by number; 2026-12-08). Narrative: `healthcare-ai-pricing-and-reimbursement.md`, `healthcare-pricing-legal-guardrails.md`.
- CMS PFS Relative Value Files RVU26A and RVU27A, https://www.cms.gov/medicare/payment/fee-schedules/physician/pfs-relative-value-files/rvu26a (and /rvu27a). CY2026 PFS final rule 90 FR 49266; CY2027 PFS final rule 91 FR 70992.
- CMS OPPS Addendum B CY2026 (CMS-1834-FC) and CY2027 (CMS-1850-FC, 91 FR 70284), https://www.cms.gov/medicare/payment/prospective-payment-systems/hospital-outpatient/regulations-notices/cms-1850-fc.
- AHCA 2026 Practitioner Fee Schedule (Rule 59G-4.002), https://ahca.myflorida.com/medicaid/rules/rule-59g-4.002-provider-reimbursement-schedules-and-billing-codes.html.
- 42 USC 1320a-7b(b), 1320a-7a(a), 1395nn; 42 CFR 1001.952, 411.351, 411.357; 26 USC 4958; 26 CFR 53.4958-6, 1.501(c)(3)-1; 45 CFR 164.502, 164.504 (OLRC release point 119-154; eCFR as of 2026-12-01).
- Florida Statutes 2026: 458.327, 458.331, 456.054, 817.505, 400.9935, https://www.flsenate.gov/Laws/Statutes/2026/458.331.
- Verify current as of 2026-12-08: reimbursement amounts reset each January; the SaMS policy is interim.

## Related

- `health-system-contracting-and-value-based-pricing`: the commercial contract for hospital, health-system and payer buyers (paid pilot and conversion credit, multi-year escalator and reopener, minimum commit and true-up, shared-savings design, reimbursement-stage repricing, value-based safe-harbor fit). It uses gates G1-G9 here and does not repeat them.
- `willingness-to-pay-research`: price research (value interviews, Van Westendorp, Gabor-Granger, win/loss) before a quote is built.
