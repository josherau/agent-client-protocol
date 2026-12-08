---
name: healthcare-entity-structuring
description: >-
  Structures a healthcare service business that uses physicians: MSO and friendly-PC model, management-fee fair market
  value (fixed fee vs percentage of collections), corporate practice of medicine by state, Stark (42 USC 1395nn, 42 CFR
  411.357(d) and (l)), Anti-Kickback (42 CFR 1001.952(d)), independent-contractor readers (state licensure where the
  patient is located, common-law control test), reassignment of Medicare benefits (42 CFR 424.80) and Medicare enrollment
  of the billing entity. Gives a risk-tier table (who employs readers x who bills x fee method) and a per-read FMV test
  against CPT 93010. Use when a user says "MSO", "friendly PC", "corporate practice of medicine", "pay physicians per
  read", "contractor radiologists or cardiologists", "who bills Medicare", "reassignment". Not for price setting
  (healthcare-pricing-and-reimbursement) or contract drafting (commercial-legal:review).
metadata:
  as_of: 2026-12-08
  jurisdiction: US (federal) and Florida
  depends_on: [cfo-operating-doctrine, healthcare-pricing-and-reimbursement, client-context-setup, entity-selection-conversion, payroll-tax-compliance, nonprofit-finance-and-compliance, revenue-recognition-606]
  feeds: [healthcare-pricing-and-reimbursement, ai-and-usage-based-pricing, equity-fundraising-playbook, board-pack-builder, commercial-legal:review, tax-controversy-and-risk]
---

# Healthcare Entity Structuring

Produces the structure file for a business that sells or runs clinical services with physicians: (1) the entity map (technology company or MSO, physician-owned professional corporation, any billing entity, and who employs or contracts each reader); (2) the billing and enrollment map (who bills which component, under whose Medicare enrollment, with what reassignment); (3) the fee design for each money flow (management fee, platform fee, per-read professional fee) with its fair-market-value (FMV) test; (4) the corporate-practice and licensure screen by state; (5) the worker-classification screen for contracted readers; (6) a risk tier per structure and the counsel gates that remain open. Audience: the CEO and CFO, healthcare regulatory counsel who must sign off, the board and investors.

Governing rules: **clinical judgement and the professional fee belong to a licensed physician entity, and every payment is a fixed, written, FMV price for a documented service that does not move with referrals, collections or findings.** This is a structuring input, not legal advice. Pricing against reimbursement, guardrail tests and the counsel gates **G1 to G9 are in [`healthcare-pricing-and-reimbursement`](../healthcare-pricing-and-reimbursement/SKILL.md) and are not repeated here**; this skill adds the entity, employment, billing and enrollment layer and refers to those gates by number. Legal quotes are in `references/legal-and-enrollment-sources.md`; every claim is logged in `verification/relparty-healthstruct-results.jsonl`. Items tagged `[unverified at primary source: ...]` must not be relied on.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to regulated clinical structures. Lenses firing by default: risk and controls (law is a line), tax (entity form, worker classification), stakeholders (counsel, medical board, investors), people and incentives (reader pay), cash and capital (who collects the cash).

- **Law is a line, not a range.** A structure that fails a statute is refused, not negotiated; commercial upside never buys a "reasonable" position. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-lines-for-ethical-grey-zones))
- **Incentives.** Pay that rises with positives, collections or referrals buys the behaviour the statutes prohibit. Run the perverse-metric test on every reader and MSO fee term. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Who collects the cash.** The billing entity holds the receivable, the payer relationship and the overpayment liability (jointly and severally with the reader under reassignment). Map the cash before the contract. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash))
- **One-way door.** An enrolled entity, a licence and a signed physician arrangement are slow to unwind and carry a one-year minimum term. Commit on conditions (counsel opinion, licensure confirmed, enrollment approved), not on a launch date. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#downside-case-test-for-large-strategic-bets))
- **Second-order effects.** A structure that looks fine at 10 readers can fail at 100: the spread retained by the billing entity, state-by-state licensure and the worker-classification risk all scale with volume. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Tax lens.** Employee versus contractor decides payroll tax, benefits and the entity's exposure on reclassification; the PC and MSO are separate taxpayers and the management fee is a deduction for one and income for the other. Rates only from a rates-2026 file. ([doctrine](../cfo-operating-doctrine/SKILL.md))

## When to use / when not

| Use | Route instead |
|---|---|
| Choosing the entity map for a tech company that uses physician readers or supervisors | What to charge, reimbursement anchors, safe-harbor tests of each price element, gates G1-G9 → `healthcare-pricing-and-reimbursement` |
| MSO fee design: fixed vs percentage of collections; FMV evidence | Generic rate card and cost stack → `ai-and-usage-based-pricing` |
| Employee vs independent-contractor readers; per-read professional pay | Payroll mechanics and filings → `payroll-tax-compliance` |
| Who bills Medicare; reassignment; enrollment | Contract drafting → `commercial-legal:review` |
| Corporate practice of medicine by state; licensure where the patient is | Entity choice and conversion for the PC or MSO → `entity-selection-conversion` |
| A nonprofit health system or physician group is a party | Form 990, §4958 file → `nonprofit-finance-and-compliance`; carve-out of a line → `spin-out-and-carve-out-finance` |
| Related-party price defence, concentration in one provider customer | → `related-party-and-concentration` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Services offered, CPT/HCPCS codes, settings, states where patients are located | Product, ops | Yes | STOP. No code and no state, no structure. |
| Current and proposed entity chart: owners, officers, medical director, licences | Cap table (Carta), counsel | Yes | STOP. |
| Who the readers are: employees or contractors, state licences held, hours, tools, other clients | HR, contracts | Yes | Treat as unclassified; run Step 5. |
| Who bills each component and under which enrollment (tax ID, PTAN) | Billing team, buyer | Yes | Map in Step 3 before any fee. |
| Every financial relationship among the company, physicians, buyers and referral sources | Legal, cap table, CRM | Yes | Assume one exists until cleared (gate G5 in the pricing skill). |
| Proposed fees: management fee, platform fee, per-read fee, with evidence | Contracts, quotes | Yes | STOP; build in Step 4. |
| Reader time per read and the hourly FMV evidence for the specialty | Time study, compensation survey | For per-read FMV | Use `[Est]` and mark the survey as unverified. |

## Procedure

**Model routing:** Step 4 arithmetic (RVU × conversion factor, time-based fee, spread) is mechanical: script or Haiku, using the CY2026 and CY2027 amounts in the rates file of [`healthcare-pricing-and-reimbursement`](../healthcare-pricing-and-reimbursement/references/rates-2026.md). Steps 1-3 and 5-9 (entity, classification, enrollment, tiering) need the top model, and their conclusions go to healthcare regulatory counsel.

1. **Frame the decision and who decides.** Options: friendly-PC and MSO; physicians as employees of the technology company; physician contractors billing in their own names; selling to providers who bill and own the reading; do nothing. Name the decider, the licensed physician who holds clinical control, and the deadline (launch, financing, enrollment cycle). *Check:* one page lists every party, each money flow and each patient-referral flow.
2. **Screen corporate practice of medicine (CPOM) by state.** Florida: practising medicine without a licence is a felony (Fla. Stat. 458.327(1)(a)); delegating professional responsibilities to an unqualified person is a ground for discipline (458.331(1)(w)); and 458.331(1)(i) makes "any split-fee arrangement in any form whatsoever" for referred patients a ground for discipline, while not barring a fee for professional consultation services (statute text at leg.state.fl.us). A general Florida CPOM prohibition and the case law were not found in chapter 458 `[unverified at primary source: no statute located; case law not reached]`. Other states vary from strict (the licensed professional entity must own and control the practice) to permissive; none was fetched `[unverified at primary source: state statutes and medical-board positions not reviewed]`. *Check:* a state table with columns state, strict/permissive (counsel), licence needed for readers, MSO fee limits, source; every unknown marked unverified.
3. **Map who bills what and under whose enrollment.** Medicare "does not pay amounts that are due a supplier under an assignment to any other person under reassignment, power of attorney, or any other direct arrangement" except as 42 CFR 424.80(b) allows. The exception that matters for a contractor model: "Medicare may pay an entity enrolled in the Medicare program if there is a contractual arrangement between the entity and the supplier under which the entity bills for the supplier's services." The entity and the supplier "are jointly and severally responsible for any Medicare overpayment to that entity" (§424.80(d)(1)). For a diagnostic test billed after reassignment, payment "may be subject to the limits specified in § 414.50" (§424.80(d)(3)). The billing entity must itself enroll (§424.510(a)(1)); the reassignment form route and processing are `[unverified at primary source: cms.gov enrollment page not reached]`. *Check:* each component (technical, professional, global) has one named billing entity, one enrollment, one reassignment (if any) and one payer of the reader.
4. **Design each fee and run its FMV test.** Management or platform fee (MSO to PC): fixed monthly or fixed per-unit amount, set in advance, FMV for documented administrative and technology services, written, at least 1 year, with the cost build and comparables on file. Per-read professional fee (to a physician): per-unit and time-based amounts qualify as "set in advance" if in writing before the services, and unit-based pay is deemed not to take referrals into account if it is FMV for services actually provided and does not vary with referrals of designated health services (42 CFR 411.354(d)(1)-(2)). Test three ways and write all three: (a) time-based: minutes per read × specialty hourly FMV; (b) Medicare professional anchor: work-plus-malpractice RVU × conversion factor as the value of the physician's own effort, with the full total RVU amount as the ceiling reference; (c) market quotes for comparable overreads. Reimbursement is a reference, not a formula (see the pricing skill). *Check:* the fee falls inside the band from (a) and (c) and at or below (b); no term references collections, findings or referrals.
5. **Classify the readers: employee or independent contractor.** Federal employment tax uses the common-law test: the relationship of employer and employee "exists when the person for whom services are performed has the right to control and direct the individual who performs the services, not only as to the result to be accomplished by the work but also as to the details and means" (Treas. Reg. §31.3121(d)-1(c)(2)). The IRS groups the evidence as behavioral control, financial control and type of relationship (irs.gov). The 20-factor list in Rev. Rul. 87-41 is `[unverified at primary source: irs.gov copy not retrievable]`. Facts that point to contractor: own licence and malpractice cover, own tools and place, paid per unit, free to work for others, no required hours. Facts that point to employee: fixed hours, required protocols set by the company, exclusivity, company-provided supervision of method. A turnaround service-level and a clinical-quality standard are results controls; a company that dictates how the physician reads is not. State law tests (ABC, wage-hour, board rules) differ and are not covered `[unverified at primary source: state tests not reviewed]`. *Check:* the contractor file shows the factors for and against, and a counsel or CPA sign-off before any reader is paid on a 1099.
6. **Check licensure where the patient is.** Florida allows an out-of-state professional to treat "a patient located in this state using telehealth" only if the professional registers with the board or department (Fla. Stat. 456.47(4)(a)); the registration has conditions (an active, unencumbered licence in another state, among others). Where the patient sits, not where the reader sits, drives the licence question; other states' rules `[unverified at primary source: not fetched]`. *Check:* a reader-by-state matrix of licences and registrations covers every state in the volume forecast.
7. **Run the fraud-and-abuse screens that depend on structure.** Anti-Kickback: the personal-services safe harbor needs a signed writing, a term of at least 1 year, and a compensation methodology "set in advance, is consistent with fair market value in arm's-length transactions" and not determined by volume or value of federal-programme business (42 CFR 1001.952(d)(1)). Stark applies only if a physician (or family member) has a financial relationship with an entity furnishing designated health services (DHS) and refers Medicare patients to it (42 USC 1395nn(a)(1)); the personal-service exception needs a writing, at least 1 year, and compensation set in advance that "does not exceed fair market value" (42 CFR 411.357(d)(1)); the FMV exception adds compensation "set in advance, consistent with fair market value" that is not determined by referrals (411.357(l)(3)). DHS include "Inpatient and outpatient hospital services" (42 USC 1395nn(h)(6)(K)); whether a given ECG code is on the CMS list is `[unverified at primary source: CMS code list not reached]`. Pricing-element tests and gates G1 to G9 are in the pricing skill. *Check:* each financial relationship is tagged DHS-relevant yes/no and, if yes, the exception relied on is named.
8. **Place every structure in the risk-tier table.** Use the decision table below; the tier is a prioritisation for counsel, not an opinion. *Check:* every structure in the plan has a tier, the condition that would move it down, and the open gates.
9. **Plan the cash, the tax and the exit.** Show the cash flow by entity (patient or payer to billing entity to reader and MSO), the spread retained and its documented cost, the entity-level tax of each party, the working-capital need (reimbursement lag), and what happens at a sale or financing (investor diligence, representations, change-of-ownership enrollment `[unverified at primary source: not reviewed]`). *Check:* the 13-week view shows when the billing entity is paid and when the readers are paid.

## Decision rules & thresholds

**Risk-tier table: who employs readers × who bills × fee method.** Tiers are heuristics for ordering counsel's work: **1** standard structure, document and file; **2** workable, state and fact specific, counsel confirms; **3** high, needs a written counsel analysis before launch; **4** do not proceed.

| # | Readers are | Billing entity | Fee method | Tier | Why and what moves it down |
|---|---|---|---|---|---|
| 1 | Employees of the PC | PC, under its own enrollment | PC pays salary; MSO charges a fixed monthly FMV fee | 1 | Friendly-PC standard; keep the fee tied to documented services |
| 2 | Employees of the PC | PC | MSO fee fixed per unit (per read or per site) at FMV | 1-2 | Per-unit is fine if set in advance and FMV (411.354(d)(2)); revisit if units track referrals |
| 3 | Employees of the PC | PC | MSO fee is a percentage of PC collections | 3 | Florida split-fee ground (458.331(1)(i)) and AKS "methodology set in advance, FMV, not volume or value"; replace with fixed fee |
| 4 | Contractors of the PC | PC | PC pays the reader a fixed per-read FMV fee | 2 | Classification file (Step 5); fee tested (Step 4) |
| 5 | Contractors of the PC | PC | PC pays the reader a share of collections | 3 | Split of fees; reader pay varies with business generated |
| 6 | Contractors of the technology company | Technology company, enrolled, under reassignment (424.80(b)(2)) | Fixed per-read FMV fee; company keeps the spread | 3 | CPOM in strict states; enrollment and licence; joint overpayment liability; spread must be FMV for documented services |
| 7 | Contractors of the technology company | The provider customer (hospital or clinic) bills; company sells the read or the platform | Fixed per-read fee to readers; fixed fee from the customer | 2 | Customer bills in its own name; AKS tests run on the price to the customer (pricing skill) |
| 8 | Employees of the technology company | Technology company | Salary | 3-4 | Strict-CPOM states bar a non-physician entity employing physicians to practise `[unverified at primary source: state law]`; Tier 4 where barred |
| 9 | Any | Any | Per positive finding, per referral or per downstream procedure | 4 | Rewards findings and recommending federally payable services; do not proceed |
| 10 | Physicians who also order, refer or own part of the company or the billing entity | Any | Any | 3-4 | Stark and AKS analysis first (gate G5 in the pricing skill); no launch until an exception is named |
| 11 | Contractors licensed in another state than the patient | Any | Any | 3 | Licence or registration where the patient is (456.47(4)(a) for Florida) before any read in that state |
| 12 | Employees or contractors | PC bills; technology company is paid a "billing and software fee" as a percentage of PC collections | Percentage of collections | 3 | Same as row 3; replace with a fixed FMV fee with a cost build |

**FMV evidence required before any physician or MSO payment**

| Evidence | Minimum | Source of truth |
|---|---|---|
| Written agreement | Signed, scope specified, covers all services, term at least 1 year | Contract file |
| Time or cost build | Minutes or hours per unit × rate, or cost-plus for MSO services | Time study, ledger |
| Market comparables | At least 3 quotes or surveys, or an independent valuation for any element above or below market | Valuation firm, surveys `[unverified at primary source: paid surveys]` |
| Commercial reasonableness | A memo; an arrangement "may be commercially reasonable even if it does not result in profit" | CFO, counsel |
| Reimbursement reference | The professional CPT amount for the same service, as a reference | Pricing skill rates file |

**Gates specific to structure (the pricing skill's G1-G9 continue to apply):**

| Gate | Trigger | Sign-off |
|---|---|---|
| S1 | Any physician is paid other than a fixed, written, FMV amount set in advance | Healthcare regulatory counsel |
| S2 | Billing entity is not the entity whose enrollment and licensed physician furnished the service, or any reassignment | Counsel and compliance officer |
| S3 | Readers practise in a state where the entity has no CPOM analysis or the reader holds no licence or registration | Counsel |
| S4 | Contractors classified without a documented control-test file | CPA or employment counsel |
| S5 | Any structure in tier 3 or 4 | Board |

## Formulas

- **PFS national amount** = total RVU × conversion factor (CF), GPCI 1.0. **Physician-effort reference** = (work RVU + malpractice RVU) × CF. **Practice-expense reference** = PE RVU × CF.
- **Time-based fee** = (seconds per read ÷ 3,600) × specialty hourly FMV.
- **Effective hourly rate** = fee per read × 3,600 ÷ seconds per read. **Spread** = amount billed per read − amount paid to the reader per read.
- **FMV band** = time-based fee at the low and high hourly FMV; the fee should sit inside it.

**Worked example** `[Est]` inputs, `[Calc]` outputs; the CPT figures are VERIFIED CMS values reused from `resources/pricing-research/_claims.jsonl` rows 54-56 (CY2026 conversion factor USD 33.4009). A technology company that runs an AI-assisted ECG reading service pays contracted, licensed physicians a per-read fee to review the AI draft and sign the professional interpretation. Volume 120,000 reads per year. Proposed fee: **USD 6.00 per read**, fixed in a one-year written agreement.

*Medicare anchor, CPT 93010 (ECG interpretation and report only), CY2026 national:* work 0.17 + practice expense 0.07 + malpractice 0.01 = 0.25 RVU × 33.4009 = **USD 8.35** (the verified national amount). Physician-effort reference = (0.17 + 0.01) × 33.4009 = 0.18 × 33.4009 = **USD 6.01**; practice-expense reference = 0.07 × 33.4009 = USD 2.34.

*Time-based test:* reader time 75 seconds per read `[Est]`. At hourly FMV of USD 300 `[Est]`: 75 ÷ 3,600 × 300 = **USD 6.25**. FMV band at USD 250 to USD 350 per hour: 5.21 to 7.29.

*Result:* USD 6.00 is inside the band (5.21 to 7.29), 96% of the time-based point (6.00 ÷ 6.25), within USD 0.01 of the physician-effort reference (6.00 vs 6.01), and 71.9% of the verified professional anchor (6.00 ÷ 8.35). Effective hourly rate = 6.00 × 3,600 ÷ 75 = USD 288. Annual: 120,000 × 6.00 = USD 720,000, for 120,000 × 75 ÷ 3,600 = 2,500 reader hours. The fee passes the screen if the time study and the hourly evidence hold.
Sensitivity: a USD 9.00 fee is above the top of the band (7.29) and above the USD 8.35 professional total; its implied hourly rate is 9.00 × 3,600 ÷ 75 = USD 432, 44% above USD 300, and would need a valuation to defend.

*Billing variant (row 6 of the table):* the technology company bills 93010 under reassignment and collects USD 8.35 per read; spread = 8.35 − 6.00 = **USD 2.35 per read (28.1%), or USD 282,000 per year** on 120,000 reads if all were billed at the national amount `[Est: mix of payers will differ]`. The spread is lawful only as a documented price for billing, platform and quality services whose own FMV is supported by a cost build; a retained share that rises with collections invites the split-fee and AKS questions. In the PC variant (row 4) the PC bills and keeps the receivable, the technology company charges a separate fixed FMV platform fee, and the same USD 6.00 per-read pay is made by the PC; the spread disappears from the technology company.

Conclusion: price the reader pay at USD 6.00 per read, fixed in advance and documented by three tests; prefer the PC-bills structure (tier 1-2) to the technology-company-bills structure (tier 3) until CPOM, enrollment and licensure are cleared; gates S1, S2, S3 and S4 open.

## Deliverable

1. **Verdict first:** `Structure: PC bills; readers contracted by the PC at a fixed USD 6.00 per read (FMV band USD 5.21 to 7.29; 71.9% of the CY2026 93010 national USD 8.35 [Data, row 56]); MSO charges a fixed FMV platform fee; tier 2; gates S1-S4 and pricing gates G4, G5 open; counsel signs by <date>; revisit at the CY2028 final rule or on any reassignment.`
2. **Entity and money-flow map:** parties, owners, who employs whom, who bills, who pays.
3. **Billing and enrollment map:** component | code | billing entity | enrollment | reassignment | payer of the reader.
4. **Fee table with FMV tests:** fee | method | evidence | band | result.
5. **State table:** CPOM view, licence needed, MSO fee limits, status verified or unverified.
6. **Classification file:** control factors for and against, sign-off.
7. **Risk-tier table** for every structure considered, with gate log (S1-S5 and G1-G9).
8. **Cash and tax view** by entity.
9. **Not checked:** other states' CPOM and licensure rules, Florida CPOM case law, Rev. Rul. 87-41, CMS reassignment and enrollment forms, CMS DHS code list for ECG, hourly FMV surveys, change-of-ownership rules. Status `proposed`.

## Red flags

- A management or reader fee defined as a percentage of collections, or any term that varies with findings, referrals or federal volume.
- The technology company bills Medicare for a physician's service with no reassignment, no enrollment or no licensed physician in control.
- Readers paid on a 1099 while the company sets hours, protocol, tools and exclusivity.
- Readers licensed where they sit but not where the patient sits.
- A physician who orders or refers to the entity also owns part of it or is paid per read.
- "Friendly PC" whose owner has no clinical control, no signing authority or is bound to sell shares to the MSO at a pre-set price without counsel review `[unverified at primary source: state law]`.
- Spread or fees with no cost build; an MSO fee that cannot be paid if the PC earns nothing that month.
- A single signed agreement missing, or a side letter for a rebate or credit.

## Common mistakes

- Treating Medicare's professional amount as the price. It is a reference for value; the FMV evidence is time, cost and market quotes.
- Using the full 93010 total (including practice expense) as the value of the reader's own work when the reader uses no practice premises or equipment.
- Assuming a per-unit fee is a "percentage" problem; per-unit pay set in advance and at FMV is recognised, while a share of collections is not.
- Assuming a contractor label settles classification; the right to control, not the contract title, decides.
- Reading the safe harbor as the only lawful path: an arrangement outside a safe harbor is analysed on its facts and intent `[unverified at primary source: OIG commentary not reached]`, so the file must be stronger, not absent.
- Re-using a CY2026 amount in a multi-year contract; re-anchor each January.
- Skipping the state table because the first state is Florida.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Before launch and before any new state or code | Steps 1-9, gates S1-S5 and G1-G9 | CFO; healthcare regulatory counsel signs |
| Annually | FMV file refresh (time study, quotes), classification review, licences | CFO; compliance officer |
| November (final rules) | Re-anchor CPT references; reset fees if FMV evidence moved | FP&A; counsel |
| On any change in owner, billing entity or reader pay | Re-run Steps 3-8 | CFO; counsel |
| Annually | Enrollment revalidation and reassignment review | Compliance officer |

## Sources

- Claims log: `verification/relparty-healthstruct-results.jsonl`; quotes and cites: `references/legal-and-enrollment-sources.md`; structure patterns: `references/structure-patterns.md`. Reimbursement rows: `resources/pricing-research/_claims.jsonl` (rows 54-56).
- 42 USC 1395nn, 42 USC 1320a-7b(b) (US Code 2024 edition via govinfo; OLRC release point 119-154 for title 26); 42 CFR 411.351, 411.354, 411.357, 424.80, 424.510, 1001.952 (eCFR as of 2026-12-01); Treas. Reg. §31.3121(d)-1(c)(2).
- Florida Statutes 456.47, 458.327, 458.331 (leg.state.fl.us, Online Sunshine).
- IRS, "Independent Contractor (Self-Employed) or Employee?" (irs.gov). Rev. Rul. 87-41 `[unverified at primary source: irs.gov copy not retrievable]`.
- Verify current as of 2026-12-08: reimbursement amounts reset each January; state law varies.
