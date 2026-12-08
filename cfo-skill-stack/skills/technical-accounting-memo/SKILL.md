---
name: technical-accounting-memo
description: >-
  Writes auditor-ready position memos for non-routine US GAAP transactions at private companies, with one reference
  per topic: ASC 842 leases, ASC 718 stock comp and 409A, ASC 805/350 business combinations and goodwill, ASC 326
  CECL, ASC 810 consolidation/VIE/common control, ASC 470 debt modification and covenants, and ASC 350-40 software.
  Applies the private-company alternatives. Use when a user says "technical memo", "accounting position paper",
  "how do we account for", "ASC 842 memo", "409A and 718", "goodwill election", "10% test", "VIE", "capitalize
  software", or an auditor asks for support. Not for ASC 606 (revenue-recognition-606), ASC 740
  (income-tax-provision), or PPA valuation work (purchase-price-allocation).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, accounting-foundation-setup, revenue-recognition-606, close:je]
  feeds: [audit-readiness, audit-close-out, purchase-price-allocation, covenant-compliance-tracker, income-tax-provision, equity-incentive-design]
---

# Technical Accounting Memo

Converts a transaction into a memo an auditor can sign off without re-deriving the answer: question, answer first with USD impact, facts tied to contract language, ASC paragraph analysis, alternatives rejected, draft entries and disclosure. Audience: auditor, controller, lender, buyer's QoE team.

The stack's rule: **conclusion without a paragraph-level cite, or facts not tied to a contract section, is not a memo.** And a memo written after the entry was booked, with different logic, is the red flag auditors remember.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to technical accounting memos. No tax or pricing bullet: this skill documents accounting conclusions, not commercial terms.

- **Choose memos by who reads the result.** Beyond ASC complexity, write one where the conclusion could move covenant EBITDA, a valuation input, an earnout calculation or a lender's reading of leverage; a routine-looking item that changes any of those is non-routine for this skill. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accountant-in-chief-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#audit-relationship-rule))
- **Ask who benefits from each reading.** Draft the aggressive and the conservative conclusions first with their USD effect, then name who gains from each (a bonus, a covenant, an earnout, a sale price); the reviewer should not be the sponsor of the transaction. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#refusing-fraudulent-addbacks); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Record the effective date of every election.** A policy election or change applies from the start of a fiscal year, not mid-year, and creates catch-up or transition effects that must be labeled as policy in the next flux and board pack so they are not read as performance. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accounting-policy-changes-not-mid-year); [FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check))
- **Show the life-of-contract profile and the covenant effect.** The unit-of-account and classification choice sets the shape of expense or revenue for years, such as front-loaded interest, remeasurement through earnings or back-loaded amortization; show the year-by-year profile and the effect at each covenant test date. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method); [FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Use the pre-clear as the pre-mortem.** Ask the auditor what would change their view, record the answer, and set the re-test trigger (contract amendment, rate change, term change) in the log with a named owner, not just the annual re-read. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case); [FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules))

## When to use / when not

| Use | Route instead |
|---|---|
| Any topic in the reference table below | Revenue contracts → `revenue-recognition-606` |
| Memo trigger (see rule below) | Book tax provision → `income-tax-provision` |
| Election decision to record in the policy manual | Policy manual and election register → `accounting-foundation-setup` |
| Pre-clearing with the auditor before booking | PPA valuation, opening balance sheet → `purchase-price-allocation` |
| Covenant breach classification | Covenant calculations → `covenant-compliance-tracker` |
| Posting the entry | `close:je` |

| Topic | Reference file | Typical trigger |
|---|---|---|
| Leases | `references/asc-842.md` | New lease, modification, sale-leaseback, embedded lease, common-control lease |
| Stock comp / 409A | `references/asc-718-409a.md` | Option grants, profits interests, phantom/SARs, modification |
| Business combinations, goodwill | `references/asc-805-350.md` | Acquisition, earnout, goodwill election or impairment trigger |
| Credit losses | `references/asc-326.md` | AR allowance method, ASU 2025-05 election, notes receivable |
| Consolidation | `references/asc-810.md` | Affiliate real-estate LLC, holdco scope, VIE, common control |
| Debt | `references/asc-470.md` | Refinancing, amendment, covenant breach, convertible/SAFE |
| Software | `references/asc-350-40.md` | Capitalized development, ERP/SaaS implementation, ASU 2025-06 |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Source documents (contract, agreement, board minutes, term sheet) with section numbers | Data room, e-sign | Yes | STOP. Never reconstruct facts from conversation memory. |
| Entity facts: PBE/non-PBE, entity type, framework, FYE | `client-context-setup` | Yes | Ask; PBE status drives every private-company alternative. |
| Existing election register and policy manual | `accounting-foundation-setup` | Yes | Ask which elections were made; if none, treat as not elected and flag. |
| Materiality (planning, performance, clearly trivial) | `close-process-design`, auditor | Yes for the memo-trigger test | Use 0.5-1% revenue as [Est] and say so. |
| Prior auditor memos and management letters | Prior audit file | Optional | Note consistency with prior positions could not be checked. |
| Quantitative data for the topic (rates, schedules, valuations) | Per reference file | Yes | STOP and list the missing items for that topic. |

## Procedure

**Model routing:** document extraction, schedule arithmetic (PV, amortization, 10% test, roll-forwards) and memo-log upkeep are mechanical (Haiku subagent or script). Unit of account, alternatives, judgments, conclusions and the executive summary are judgment: top model.

1. **Decide whether a memo is required.** Write one when any holds: non-routine transaction (new contract type, acquisition, refinancing, equity issuance, lease > 5% of total assets, sale-leaseback, restructuring); dollar effect ≥ 0.5 × planning materiality or ≥ 5% of pre-tax income; a judgment where reasonable people differ (principal/agent, constraint, VIE, modification vs extinguishment, business vs asset); a new or changed policy election; the auditor asks [H]. *Check:* the trigger that fired is stated in the header.
2. **State the question and the unit of account** in one sentence each. *Check:* a reader can answer yes/no or choose among named alternatives.
3. **Gather facts with citations.** Every fact carries a document, section, date, party, amount. *Check:* no fact without a cite; conflicts between documents listed.
4. **Run the PBE gate and list the private-company alternatives** from the topic reference. Each alternative is recorded as elected / not elected / n.a. with the election date and where it applies (all like transactions, or by class). *Check:* elections are consistent with `accounting-foundation-setup` register; a new election is routed there as a policy change (ASC 250 preferability if it changes applied principle) [unverified at primary source: ASC codification login-only; fasb.org unreachable].
5. **Walk the ASC decision tree in order.** Do not jump to the answer. Each step ends with a one-line "therefore". Cite ASC subtopic and paragraph, and the ASU when recent. *Check:* each "therefore" has a paragraph cite.
6. **Quantify.** USD impact by line item and period (P&L, balance sheet, cash flow classification, tax effect), plus sensitivity ±10% on the key input. *Check:* the numbers recompute from the stated inputs; `deliverable-tieout-review` on anything over materiality.
7. **Record alternatives considered and why rejected**, including the aggressive and the conservative reading. *Check:* at least one rejected alternative with its USD effect.
8. **Draft entries and disclosure** (label `proposed`). *Check:* entries balance; disclosure cites the ASC disclosure paragraph and notes non-PBE omissions.
9. **Controls and re-test.** Name the control that will repeat the treatment (route to `internal-controls-design` RCM ID if one exists) and the date assumptions are re-tested. *Check:* owner and date present.
10. **Pre-clear with the auditor before booking** when the item is ≥ planning materiality or involves an election. Record date and name. *Check:* pre-clear status in the header: yes/no/date.
11. **Log the memo:** ID, topic, ASC, period, conclusion, approver, annual re-read date. *Check:* a row exists in the memo log.
12. **Approvals:** preparer, reviewer (controller/CFO), CEO acknowledgement for conclusions ≥ materiality. Do not sign for anyone. *Check:* status = draft until the reviewer names are filled by humans.

## Memo template (fixed headings)

1. Header: entity, period, author, reviewer, date, memo ID, status (draft / pre-cleared / final), trigger.
2. Issue (one sentence).
3. Executive conclusion (answer first, with USD by line item and period).
4. Background and facts (document refs).
5. Relevant guidance (ASC paragraphs; ASU; PCC alternative status).
6. Analysis (stepwise, "therefore" lines).
7. Alternatives considered and rejected.
8. Judgments and estimates (inputs, sources, ±10% sensitivity).
9. Draft journal entries and disclosure language.
10. Controls (RCM ID).
11. Open items and assumptions to re-test (owner, date).
12. Approvals (preparer, reviewer, CEO; auditor concurrence date).

Topic-specific templates and decision trees live in the reference files. Length: 2-6 pages.

## Decision rules & thresholds

| Condition | Rule | Authority |
|---|---|---|
| Debt PV change ≥ 10% | Extinguishment | ASC 470-50-40-10 [unverified at primary source: ASC login-only; fasb.org unreachable] |
| Lease term ≤ 12 months, no reasonably certain purchase option | Short-term election available by class | ASC 842-20-25-2 [unverified at primary source: ASC login-only; fasb.org unreachable] |
| Substantially all FV of gross assets in one asset or group | Asset acquisition, not a business | ASC 805-10-55-5A [unverified at primary source: ASC login-only; fasb.org unreachable] |
| Goodwill amortization elected | Up to 10 years; test only on triggering event | ASC 350-20 (ASU 2014-02, 2021-03) |
| 409A appraisal > 12 months old or material event since | Not safe harbor | Treas. Reg. §1.409A-1(b)(5)(iv)(B)(1), (2)(i) |
| Capitalized engineering cost > 60% of engineering payroll | Audit flag [H] | ASC 350-40 |
| Allowance > 5% of gross B2B AR or flat for years | Review method [H] | ASC 326-20 |
| Auditor-drafted statements, management lacks SKE | Independence and deficiency issue | AICPA ET 1.295 [unverified at primary source: AICPA host unreachable] |

## Formulas

- **10% test:** |PV(new cash flows incl. fees paid to lender, at original effective rate) − PV(remaining old cash flows)| ÷ PV(old) ≥ 10%.
- **Lease liability** = Σ payment_t ÷ (1 + r)^t, r per class election (risk-free for non-PBE if elected, else incremental borrowing rate); ROU = liability + prepaid + initial direct costs − incentives.
- **Goodwill** = consideration + NCI + prior interest − net identifiable assets at fair value.
- **Expected credit loss** = Σ (balance in bucket × loss rate); roll-forward beginning + provision − write-offs + recoveries = ending.
- **Stock comp expense** = grant-date fair value × shares expected to vest ÷ requisite service period (per period).

**Worked example** (USD) [Calc]. Refinancing: USD 1,000,000 bullet note at 6.0%, interest annual, 3 years remaining. Original effective rate 6.0%. New terms: 5-year bullet, 5.0% coupon, fee of USD 20,000 paid to the lender, legal fees USD 8,000 to third parties.

| Item | USD |
|---|---|
| PV of old remaining cash flows at 6.0% | 1,000,000 |
| PV of new cash flows at 6.0% (interest 50,000 × 4.2124 + 1,000,000 ÷ 1.06^5) | 957,876 |
| Plus fee paid to lender | 20,000 |
| PV new incl. fee | **977,876** |
| Change | −22,124 = **−2.2%** |

Less than 10%: **modification**. No gain or loss. Lender fee USD 20,000 is capitalized as a debt discount and amortized into a new effective rate prospectively; third-party legal USD 8,000 is expensed as incurred (470-50-40-17 and 40-18). For the PV change to reach −10% with the same fee and term, the coupon would have to fall to about 3.15% (solve 1,000,000 × c × 4.2124 + 747,258 + 20,000 = 900,000). A 5.0% coupon is not close. Re-test on every later amendment and aggregate with amendments in the same period before concluding.

## Deliverable

1. **Verdict first:** `Memo AM-2026-014: refinancing is a modification (PV change −2.2% vs 10% threshold); USD 20,000 lender fee deferred, USD 8,000 legal expensed; no gain/loss; no balance-sheet reclassification.`
2. Memo (docx, 2-6 pages) on the 12-heading template; draft entries and disclosure marked `proposed`.
3. Calculation workbook (formulas, not hardcodes) and source-document index.
4. Memo-log row; policy-manual change request if an election is new.
5. **Not checked:** facts not evidenced, ASC paragraphs not re-read against the Codification, auditor concurrence pending.

## Red flags

- Conclusion without paragraph cite; facts not tied to contract language; no dollar impact.
- Memo written after booking with different logic; unreviewed memo; auditor first sees it at fieldwork.
- Election applied to one transaction and not the next like transaction.
- Alternative section missing, or only the favorable alternative described.
- Related-party leases or loans with no written terms; earnout classified without documentation.
- Valuation older than 12 months used for grants after a term sheet.

## Common mistakes

- Treating non-PBE status as an exemption from the recognition model rather than from selected disclosures and with elective alternatives.
- Choosing an election per transaction when the standard requires it to be applied to all like transactions or classes.
- Skipping the unit-of-account step (lease vs non-lease components, goodwill reporting unit).
- Pre-clearing after the entry is booked.
- Using memo prose from a prior client; facts, elections and PBE status are entity-specific.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Event-driven | Memo per trigger rule | Controller prepares; CFO reviews; auditor pre-clears |
| Quarterly | Memo log reviewed; assumptions re-tested | Controller |
| Annual (Q4) | Re-read every standing memo; refresh with ASU tracker | CFO |

## Sources

- FASB ASC 842, 718, 805, 350, 326, 810, 470, 205-40, 855, 250; ASUs as cited in each reference file. ASC paragraph cites and ASU effective dates in this skill: [unverified at primary source: ASC login-only; fasb.org ASU PDFs unreachable (HTTP 403) on 2026-12-08]. Verify against the Codification before issuing a memo.
- AICPA Valuation of Privately-Held-Company Equity Securities Issued as Compensation; AICPA/ASA business combination valuation practice aid [unverified at primary source: AICPA host unreachable].
- Treas. Reg. §1.409A-1(b)(5)(iv)(B) (verified 2026-12-08 at eCFR).
- Research: `research/01-accounting-audit-controls.md` §2.2, 2.4-2.5, 2.7-2.11.
