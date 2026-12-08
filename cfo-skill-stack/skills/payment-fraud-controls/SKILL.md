---
name: payment-fraud-controls
description: >-
  Designs and tests the layered controls that stop business email compromise, vendor bank-change fraud, check and ACH
  fraud: vendor master change callbacks, payment-hold rules, positive pay and payee match, ACH debit blocks and
  filters, dual approval bands, bank-side limits, and the incident playbook, then aligns them with the crime policy
  social-engineering sublimit and its verification condition. Use for "BEC", "wire fraud", "vendor bank change",
  "positive pay", "ACH debit block", "dual approval", "payment controls", "social engineering coverage", "fake
  invoice", "payroll diversion". Not for AP early-pay or terms (ap-terms-and-early-pay), the whole-company controls
  matrix (internal-controls-design), or cyber insurance placement beyond the crime alignment (insurance-program-review).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, internal-controls-design, bank-counterparty-risk, insurance-program-review]
  feeds: [internal-controls-design, insurance-program-review, erm-risk-register, audit-readiness, board-pack-builder]
---

# Payment Fraud Controls

Produces a Payment Control Matrix scored 0–3 per control, a bank configuration checklist, a vendor-bank-change SOP, an incident runbook, and a **control-to-coverage map** showing that each loss path the controls leave open is either insured at an adequate limit or accepted in writing. Audience: CFO/CEO, bank relationship manager, insurance broker, auditor (ICFR, fraud risk under AICPA AU-C 240 [unverified at primary source: aicpa.org not reachable from this environment]), and the cyber/crime carrier, whose verification conditions can void a claim.

Governing principle: **design controls and the crime policy together.** A callback control that is not performed as written can void social-engineering coverage; a sublimit far below the largest payment the controls expose is an unfunded loss.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to payment fraud. Lenses firing by default: risk and controls, people. No tax or pricing bullet: this skill sets controls and coverage, not commercial terms.

- **The approver owns the error just under the limit.** Set each dual-approval band expecting a fraudster or a pressured employee to size requests beneath it; add a payment-run review of new vendors, changed bank details and near-limit payments by someone who is not a releaser. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response))
- **Attack the vendor master first.** The loss path is a changed bank detail, not a clever wire; weight effort toward callback to a known number, a payment hold after a change and a log of who verified, and spend less on controls for payments that already have a system block. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response); [FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules))
- **Deterministic first, human second.** Prefer system-enforced settings (ACH debit block, positive pay, bank-side limits) over a procedure someone must remember; a control scored 3 holds when the preparer is on holiday. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules))
- **A control performed differently from its written form can void cover.** Test the SOP against what staff do, and test the crime policy's verification condition against both; the gap between the two is where the uninsured loss sits. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#insurance-reality-check))
- **Size the loss path together.** A compromised mailbox, a rushed payment run and a single releaser coincide in real cases; stress the matrix on the combined scenario and on the largest release, not on average payments. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing))
- **The incident runbook has a cash step.** On a fraud event, stop outbound payments, then restore with an extra sign-off and a rebuilt trusted-vendor list; check that the 13-week and the cash floor survive the hold, since stopping payments is itself a supplier and payroll risk. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response); [FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast))

## When to use / when not

| Use | Route instead |
|---|---|
| Stand up or audit vendor-change, wire, ACH, check controls | Whole-company COSO matrix, SoD, delegation of authority → `internal-controls-design` |
| After a near-miss or a fraudulent wire | AP terms, early-pay discounts → `ap-terms-and-early-pay` |
| Renewal: is the crime/cyber sublimit adequate? | Full coverage program, limits, renewal → `insurance-program-review` |
| Bank configuration (positive pay, debit blocks, limits) | Bank health, FDIC exposure → `bank-counterparty-risk` |
| Pay run mechanics | `small-business:pay-the-bills`, `close:reconcile` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Payment methods and annual volume by type (checks, ACH credit, ACH debit, wire, card, virtual card), largest single payment per type | Bank reports, AP system (Ramp, Bill, QBO, NetSuite) | Yes | STOP and list. |
| Bank treasury-services profile: positive pay, ACH filter, user entitlements, per-user and daily limits, callback settings | Bank portal, relationship manager | Yes | STOP for the configuration checklist; deliver SOP only and mark "bank config not tested". |
| Vendor master export with change history (field-level audit log) | AP system | Yes | STOP for the change-control test; if no audit log exists, that is finding #1. |
| Current crime and cyber policies (declarations, social engineering/funds-transfer-fraud endorsements, verification conditions, retention, limit) | Broker | Yes for the alignment | STOP for the coverage map; report controls only. |
| Org chart of AP, treasury, approvers | `client-context-setup` | Yes | Ask. |
| Prior fraud losses, attempted fraud log | CFO | Optional | Note not provided. |

## Procedure

**Model routing:** Steps 1, 2 and 7 (data pulls, change-log sampling, report specs, duplicate-payment test, matrix assembly) are mechanical: Haiku or a script. Steps 3 to 6 and 8 to 10 need judgment: top model.

1. **Baseline the exposure.** Rank payment types by (annual USD) and by (largest single release). Count vendors, active bank-detail changes in the last 12 months, payments to vendors changed in the last 90 days, users with release rights. *Check:* a table by payment type with annual USD, count, largest payment, and who can release.
2. **Test the vendor master** (this is the primary BEC defense). Sample 25 bank-detail changes (or all if fewer) from the audit log. For each: was there a documented callback to a pre-existing number? Were creator, approver and payer different people? Was there a hold? Report the exception rate. Also run: duplicate TIN, vendor address = employee address, vendors with no activity >18–24 months still active, PO-box or residential addresses on large vendors. *Check:* exception count/sample size reported; any change with no callback evidence is a finding with USD of payments since the change.
3. **Set the vendor change standard** (SOP in `references/control-matrix-and-runbook.md`):
   - Any new vendor or any change of bank, remit-to, or contact: verify by **callback to a phone number already on file** (never the one in the request), by someone other than the requester, recorded (name, time, number, outcome). A request that can only be verified by email is rejected.
   - Signed change form; for large vendors, a bank letter. New bank details trigger a **24–72 hour hold** on payment, and a micro-deposit ("pennies") test where the platform supports it. First payment above USD 10K to changed details needs CFO approval. Notify the old contact that a change was processed.
   - Vendor creation and edit rights limited to 2 named people; no one who edits vendors can release payments; monthly review of the change report by someone outside AP.
   *Check:* SOP states each bullet as a system setting or a documented step with an evidence artifact.
4. **Set payment release controls (dual approval bands)** [Est]; calibrate to revenue and typical payment size, and record the rationale:

| Revenue | One approver | Two approvers | Two incl. CFO/owner |
|---|---|---|---|
| USD 10–30M | < USD 10K | USD 10K–100K | > USD 100K |
| USD 30–100M | < USD 25K | USD 25K–250K | > USD 250K |

   Any new beneficiary, international wire, or first payment after a bank-detail change needs two approvers regardless of amount. Batch creation and release by different users. Locked wire templates; no free-form wires by the same user who approves. Out-of-hours wires blocked. Bank-side daily limits per user and per account set at or below the largest legitimate day. *Check:* bank entitlement report shows no single user holds create + release, and limits match the policy.
5. **Positive pay.** Check issue file uploaded daily; payee positive pay for checks above USD 1K; exceptions decided by the bank cutoff (often 10–11 am local) the same day; reverse positive pay if payee match is unavailable. Move vendors off paper to ACH or virtual card where possible, since checks are the most-targeted method (AFP 2026: 58% of organizations [unverified at primary source: AFP host not reachable]). *Check:* last 30 days of exceptions with decision timestamps; check stock locked and counted.
6. **ACH debit and credit controls.** Block ACH debits on every account except one designated collection account with a debit filter (allow-list by Company ID/ODFI and max amount). Corporate (CCD/CTX) unauthorized debits must be returned within **2 banking days** (Nacha rule, return code R29) [unverified at primary source: Nacha Operating Rules not reachable], so reconcile and review the debit report daily. Disable ACH origination for users without a need. Nacha's risk-based fraud-monitoring rules phase in during 2026 (largest originators first; others later in 2026); confirm applicability to the client's ODFI relationship, [verify current on nacha.org] [unverified at primary source: nacha.org not reachable]. *Check:* bank confirmation that the debit block or filter is active per account, dated.
7. **Payment-run review** before every release: report of new vendors, bank changes in the last 30 days, payments above threshold, same vendor paid twice, one-time vendors, amounts just under approval limits, round dollars, weekend/holiday dates; weekly duplicate test on (vendor, invoice number, amount, date) with fuzzy match. *Check:* signed run report retained; duplicates recovered logged.
8. **Access and email hygiene.** Hardware or app MFA for all banking users; dedicated browser profile or device for banking; IP allow-listing if offered; same-day removal of leavers; quarterly entitlement review; alerts on new payee, limit change, new user. Domain SPF/DKIM/DMARC at p=quarantine or reject; external-sender banner; detection of mailbox auto-forwarding rules; no wire or bank instructions accepted by email, SMS or chat, including from executives. Payroll: direct-deposit changes verified through the HR portal with identity check and callback, first deposit after change delayed one cycle. *Check:* DMARC policy lookup output; entitlement review dated.
9. **Align the crime policy (the design pairing).**
   - Pull the social-engineering, computer-fraud and funds-transfer-fraud wording. Record: limit, retention, whether it is a sublimit inside the crime limit, whether cyber policy covers "voluntary transfer" (many exclude), and the **verification condition** (typically callback to a number on file before paying on changed instructions).
   - Reconcile the SOP to the condition word for word. If the SOP is weaker than the policy condition, either strengthen the SOP or negotiate the condition. A control the company does not perform equals coverage not available.
   - Size the sublimit: coverage ratio = sublimit ÷ largest plausible loss. Largest plausible loss = max(largest single release under bank-side limits for a compromised approver pair, largest payment to any vendor in a 90-day window after a bank change). Buy up when the ratio is below 50% (`insurance-program-review` decision rule). Benchmarks: IC3 2025 BEC average about USD 123.0K per complaint [Calc: USD 3,046,598,558 ÷ 24,768; IC3 2025 report p. 26]; many policies carry only USD 100K–250K sublimits ([Est], research §2.18).
   - Add: employee theft limit ≥ 3 months of average cash [Est]; confirm named insureds cover every entity that pays.
   *Check:* a one-page crosswalk: control | policy condition satisfied (Y/N) | residual exposure USD | insured? | action.
10. **Incident playbook and test.** Written runbook (hours 0–1, 1–24, 24–72, after). Tabletop once a year with Finance, IT, bank contact, broker. Measure: time to bank recall request, time to carrier notice. *Check:* dated tabletop record.
11. **Score and report.** Each control scored 0 (absent), 1 (documented, not enforced), 2 (enforced by process), 3 (enforced by system setting and tested). Metrics: % payments above threshold with dual approval (target 100%); % bank changes verified by callback with evidence (100%); duplicate recoveries; vendor changes per month; mean time to resolve positive-pay exceptions; days since last entitlement review. Never execute, approve or release payments; every change is `proposed` until the CFO approves.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Bank-detail change accepted by email only | Stop-ship: freeze payments to that vendor until callback done. Severity high. |
| Callback evidence missing on >0 of sampled changes | Finding; quantify USD paid since change; fix before next pay run. |
| Single user can create and release | Fix within 30 days; compensating control = bank-side limit and daily review until fixed. |
| ACH debit allowed on main operating account | Block now; add filter on collection account. |
| Check volume >50 per month and no positive pay | Implement within 60 days; target payee positive pay. |
| Coverage ratio (sublimit ÷ largest plausible loss) <50% | Buy up the social-engineering sublimit or cap releases at the sublimit. |
| Policy verification condition stronger than SOP | SOP changes before renewal; cite in the broker file. |
| Fraud loss event | Run playbook; notify carriers inside the notice window (commonly "as soon as practicable", some 30–60 days). |

Threat data (verification log in `references/verification-log.md`):

| Source | Figure | Status |
|---|---|---|
| FBI IC3 2025 Internet Crime Report | BEC USD 3,046,598,558 across 24,768 complaints (2024: USD 2,770,151,146, 21,442); Wire Transfer/ACH is 86% of BEC reported transaction types; total reported losses USD 20.877B (+26%); investment fraud USD 8,648,617,756 is #1 by loss, BEC #2 | Verified at the FBI PDF (ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf), pp. 4, 6, 10, 25-26 |
| AFP 2026 Payments Fraud and Control Survey (data year 2025; 465 treasury practitioners, fielded Jan 2026) | 76% of organizations experienced attempted or actual fraud; check fraud 58%; 74% experienced BEC (63% in 2024); 17% use AI in fraud controls | AFP press release and Truist key highlights; full report member-only [unverified at primary source: AFP host not reachable] |
| AFP 2026 split by method | ACH debits 30%, wires 25% (research file, Truist highlights) | Verify against the report [unverified at primary source: AFP host not reachable] |

### Secret CFO playbook additions
- **Incident order.** Formal response and board notice; stop all outbound payments; positive release with an extra sign-off layer and a rebuilt trusted-vendor list; define the blast radius; pursue recovery fast and check crime insurance. Recovery is likely within about 2 days and unlikely after about 10. Treat voice or video confirmation as spoofable: use dual authorisation. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response)

## Formulas

- **Coverage ratio** = social-engineering sublimit ÷ largest plausible single loss.
- **Largest plausible loss** = max(bank-side single-release cap for an approver pair, largest 90-day payment to a vendor with a recent bank change) − retention.
- **Exception rate** = changes without callback evidence ÷ changes sampled.
- **Exposure from a control gap** = payments since change to affected vendors (USD).
- **Expected annual loss (rough)** = attempts per year × P(bypass) × average loss; use only with the client's own attempt log; label [Est].

**Worked example** (USD, FY2026) [Calc]. Client: USD 40M revenue distributor; 612 active vendors; payment types: ACH credit USD 31.0M, checks USD 4.2M (310 checks), wires USD 2.6M. Sample of 25 vendor bank changes: 17 with documented callback, 6 callback to the number in the email, 2 no evidence ⇒ exception rate 8/25 = **32%**. Payments since those 8 changes: USD 1.37M ⇒ exposure from control gap **USD 1.37M**. Largest single release under current bank limits: wire cap USD 500K per approver pair. Largest 90-day payment to a vendor with a recent change: USD 480K. Largest plausible loss = max(500K, 480K) = USD 500K. Current crime policy: social engineering sublimit USD 100K, retention USD 25K ⇒ net recovery 100K − 25K = USD 75K; coverage ratio = 100 ÷ 500 = **20.0% (<50%)**. Options: (a) buy sublimit USD 500K; or (b) cap per-approver-pair wire release at USD 250K plus CFO-only above ⇒ largest plausible loss 250K ⇒ ratio 40% still <50%, so combine with a USD 250K+ sublimit. Recommended proposal: sublimit USD 500K and SOP rewritten to meet the policy's verification condition. Banding: revenue USD 30–100M ⇒ two approvers USD 25K–250K; CFO above USD 250K.

## Deliverable

1. **Verdict line:** `Vendor bank-change callback failed on 8 of 25 samples (32%), USD 1.37M paid to affected vendors; social-engineering sublimit covers 20% of the largest plausible loss (USD 100K vs USD 500K). Priority: freeze and re-verify 8 vendors; raise sublimit to USD 500K; enforce ACH debit block.`
2. **Payment Control Matrix** (`Payment-Control-Matrix.xlsx`): control | owner | frequency | system setting | test evidence | score 0–3 | gap | fix date.
3. **Bank configuration checklist** (positive pay, debit filter, limits, entitlements) with confirmation dates.
4. **Vendor bank-change SOP and form** (proposed).
5. **Control-to-coverage crosswalk** and recommended sublimit changes for the broker.
6. **Incident runbook** (1 page) and tabletop log.
7. **Findings** per STANDARDS record schema; **Not checked** list.

House style applies.

## Red flags

- Bank-detail change accepted by email, or callback made to a number in the same email.
- Same person creates vendors and releases payments, or shared approver credentials.
- Check stock unlocked; no daily positive-pay review; positive pay exceptions auto-approved.
- ACH debits permitted on the main operating account.
- Wires released outside business hours; free-form wires by approvers.
- Vendor emails from free domains or look-alike domains.
- Payments just below approval limits, round-dollar invoices, same vendor paid twice.
- Policy verification condition not met in practice; sublimit under 50% of largest plausible loss.
- Executives exempt from verification ("urgent CEO wire").

## Common mistakes

- Treating callback as a checkbox: the number must come from the vendor master history, not the request, and the caller must not be the requester.
- Relying on the bank's own callback for new beneficiaries; it verifies the instruction, not the vendor's authenticity.
- Buying cyber coverage and assuming it covers voluntary transfers; many forms exclude them. Check the crime policy.
- Forgetting ACH debit return windows: R29 on corporate debits is 2 banking days, so weekly reconciliation is too slow.
- Over-indexing on wires while checks (58%) and ACH debits remain the most-hit methods.
- Counting recoveries: wire recall success falls steeply after 72 hours; FBI Financial Fraud Kill Chain applies mainly to international wires above USD 50K reported within about 72 hours [verify current].

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Every pay run | Payment-run exception report | AP lead prepares; CFO/controller reviews |
| Daily | Positive pay exceptions; ACH debit report | Treasury / controller |
| Weekly | Duplicate-payment test | AP |
| Monthly | Vendor master change report | Reviewer outside AP |
| Quarterly | Entitlement review; phishing simulation; metrics to CFO | CFO / IT |
| Annual | Control test, tabletop, crime-policy crosswalk before renewal (T−120) | CFO, broker |

## Sources

- FBI IC3 Internet Crime Reports 2024 and 2025 (ic3.gov/AnnualReport/Reports); 2025 figures read directly from the FBI PDF on 2026-12-08.
- AFP 2026 Payments Fraud and Control Survey (financialprofessionals.org); Truist key highlights PDF.
- Nacha Operating Rules (nacha.org): return code R29 timing; 2026 fraud-monitoring rules. Verify current.
- UCC Article 4A (§4A-202(b), §4A-204(a) on security procedures and refunds); verify the applicable state version.
- AICPA AU-C 240; COSO Internal Control Integrated Framework 2013, principle 12. [unverified at primary source: aicpa.org not reachable from this environment]
- FBI IC3 Recovery Asset Team / Financial Fraud Kill Chain public service announcements.
- Research corpus: `research/04-treasury-capital-risk.md` §2.4, §2.18; `research/01-accounting-audit-controls.md` §2.22.
