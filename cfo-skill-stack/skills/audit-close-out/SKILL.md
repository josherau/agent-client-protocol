---
name: audit-close-out
description: >-
  Runs the client side of audit fieldwork through report release: fieldwork tracker and request SLAs, confirmations,
  the summary of unadjusted differences (SUD) and the book-or-pass decision on proposed adjustments (AU-C 450),
  rollover and iron-curtain evaluation, the management representation letter (AU-C 580), and the response to the
  auditor's AU-C 265 control-deficiency letter. Use when a user says "audit fieldwork", "passed adjustments", "SUD",
  "should we book the audit adjustment", "management rep letter", "management letter response", "significant
  deficiency", "material weakness", or "auditor wants us to sign". Not for pre-audit readiness (audit-readiness),
  designing controls (internal-controls-design), or posting entries (close:je).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, audit-readiness, close-process-design, technical-accounting-memo, income-tax-provision]
  feeds: [internal-controls-design, covenant-compliance-tracker, board-pack-builder, lender-reporting-package, deliverable-tieout-review]
---

# Audit Close-Out

Turns the audit from a request stream into a managed project and ends it with a clean record: every proposed adjustment decided and documented, a representation letter management can truthfully sign, and a deficiency-letter response with owners and dates. Audience: CFO, CEO, audit committee or board, auditor, lender.

Principle: **management owns the financial statements, so management decides each adjustment on its own analysis. It never defaults to "whatever the auditor proposes" and never signs a representation it has not validated.** Relying on the auditor to find material adjustments is itself an indicator of a material weakness under AU-C 265. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the audit close-out. No tax or pricing bullet: this skill settles adjustments and representations, not commercial terms.

- **Test each passed item against what a reader decides on.** Aggregate passed misstatements are measured against performance materiality, but also against covenant headroom, bonus thresholds and any valuation metric; an item the auditor calls small can still flip a covenant test or a payout, which is the qualitative trigger to book it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method); [FW](../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target))
- **Label every adjustment timing, policy or performance.** A cutoff entry reverses next year; a policy entry changes comparability; a performance entry changes the run-rate. The same proposed adjustment two years running is a control finding, not a one-off. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-control-environment))
- **Someone without a stake decides book or pass.** The person whose bonus or covenant depends on an item should not be the one who rules it immaterial; record who decided, on what analysis, and have the CFO, not the auditor, own the conclusion. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#audit-relationship-rule); [FW](../../resources/secret-cfo/FRAMEWORKS.md#three-lines-for-ethical-grey-zones))
- **Pre-mortem the representation letter before signing.** The signed letter is a one-way door: for each representation (related parties, side agreements, subsequent events, completeness of liabilities) name who in the business could know it is false and ask them in writing. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#balance-sheet-fraud-scan); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **Tell the lender and the audit committee before the report.** Adjustments flow into covenant EBITDA, tax provision and the board pack; send the AJE register and any deficiency classification to the chair and the lender's contact before the report date, with an extension request if the date will slip. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line); [FW](../../resources/secret-cfo/FRAMEWORKS.md#seven-lessons-on-managing-banks))

## When to use / when not

| Use | Route instead |
|---|---|
| Fieldwork is open or about to start | Readiness score, PBC list, auditor selection → `audit-readiness` |
| Auditor sent proposed adjustments; SUD decision | Controls design to fix root causes → `internal-controls-design` |
| Management rep letter draft | Posting AJEs → `close:je`, `close:adjust` |
| AU-C 265 letter received; response plan | Covenant impact of adjustments → `covenant-compliance-tracker` [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
| Board / audit-committee report on the audit | Board pack → `board-pack-builder` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Auditor's proposed adjustments (AJE/PAJE list), SUD draft | Auditor portal | Yes | STOP the book-or-pass step; request the list with account, amount, type (factual, judgmental, projected). |
| Planning, performance and clearly-trivial materiality | Auditor (ask the range), `close-process-design` | Yes | Use 0.5-1% revenue as [Est] and label; ask the auditor to confirm the clearly-trivial level. |
| Prior-year SUD and prior-year uncorrected items | Prior audit file | Yes | State "prior-year effects not evaluated". |
| Covenant calculations and cushions | `covenant-compliance-tracker` | Yes if debt | List covenant sensitivity as not checked. |
| Draft statements, disclosure checklist | Controller | Yes for rep letter | STOP the rep letter; statements must be final. |
| Auditor's draft rep letter (about 2 weeks before report) | Auditor | Yes | STOP; do not draft generic boilerplate. |
| Evidence for each representation (minutes, legal list, related-party list, subsequent-events log) | Records | Yes | List each unsupported representation as an open item. |
| AU-C 265 letter | Auditor | When issued | n/a [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |

## Procedure

**Model routing:** tracker upkeep, SUD arithmetic, aggregation, rollover/iron-curtain computations and rep-letter evidence matching are mechanical (script/Haiku). Qualitative materiality, the book-or-pass call, deficiency classification and what management can truthfully represent are top model.

1. **Kickoff.** Scope, risk list (revenue and management override are presumed fraud risks, AU-C 240), timeline, a single point of contact, secure portal, read-only ERP access if requested, daily 15-minute status meeting, and ask for the planning-materiality range. *Check:* kickoff notes list significant risks and the auditor's expected adjustments areas. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
2. **Request handling.** SLA 24 hours for simple requests, 72 hours for complex; push back on duplicate or unfocused requests with a one-page answer or walkthrough call; each delivered schedule has a GL tie-out of USD 0. *Check:* tracker shows no item older than SLA without a reason.
3. **Confirmations.** Bank, AR (positive), AP/vendor, legal, debt: authorizations signed, exceptions resolved within 5 days. Inventory observation: count instructions, auditor test counts, reconcile differences above 1% of tested value to the count sheets [H]. *Check:* exceptions log with disposition.
4. **Estimates package** (AU-C 540 and 143-type requests): management's method, data, assumptions, sensitivity and prior-year back-test for every significant estimate (allowance, inventory reserve, accruals, impairment, stock comp, taxes). *Check:* each estimate has a back-test row. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
5. **Fraud and JE inquiries (AU-C 240).** Prepare responses on management override, known or suspected fraud, whistleblower reports; have the JE listing with criteria the auditor is likely to use: unusual accounts, period-end, round amounts, top-side, specific users, weekends. *Check:* responses dated and consistent with the fraud assessment in `internal-controls-design`. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
6. **Daily issue log.** Any potential adjustment escalated within 24 hours with a materiality view. *Check:* each issue has owner, amount, type, status.
7. **Classify each proposed misstatement:** factual (no doubt), judgmental (differences in estimates or policy), projected (extrapolation of sample errors). Only items above the clearly-trivial threshold (3-5% of planning materiality) are accumulated by the auditor (AU-C 450). *Check:* every item has account, amount, direction (income overstated or understated), type, and root cause tag (cutoff, accrual, estimate, classification, recording, policy). [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
8. **Decide book or pass per item and in aggregate.** Rules [H, with AU-C 450 and SAB 99 factors as the frame]: book all factual misstatements at or above clearly trivial unless immaterial and disproportionately costly; pass only if (a) aggregate uncorrected misstatements are below 50% of performance materiality, (b) no qualitative trigger (changes a loss to income or reverses a trend, hides a covenant breach or affects a covenant cushion materially, affects management compensation, involves related parties, concealed illegal act), (c) not covenant-sensitive. Evaluate on both rollover (current-year income statement effect including reversal of prior-year items) and iron-curtain (cumulative balance-sheet effect) bases (SAB 108 dual approach, applied by analogy); pass only if both are immaterial. *Check:* the decision table in the worked example is complete for every item. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment; sec.gov SAB text not reachable from this environment]
9. **Book the AJEs** as proposed entries in an "audit adjustments" tag/period; update the TB; then recompute dependents: tax provision (`income-tax-provision`), covenants (`covenant-compliance-tracker`), rev-rec waterfall (`revenue-recognition-606`), disclosures. Label `proposed`; `close:je` posts after approval. *Check:* post-adjustment TB ties to the draft statements.
10. **Auditor-prepared statements and independence.** The auditor may draft statements only if management has designated an individual with skill, knowledge and experience (SKE) who oversees, accepts responsibility and approves (AICPA ET 1.295 [unverified at primary source: AICPA Code of Professional Conduct (aicpa-cima.com) not reachable from this environment]). A lack of SKE appears in letters as a deficiency. If no controller exists, use a different CPA firm for drafting. *Check:* SKE designee named in the engagement letter.
11. **Management representation letter (AU-C 580)** (`references/sud-rep-letter-and-deficiency.md`). Auditor's draft arrives about 2 weeks before the report; management builds each representation from evidence, resolves exceptions, discusses any wording change with the auditor and counsel, and signs only when statements are final. Dated the date of the auditor's report, covers all periods reported on, signed by those with overall responsibility (typically CEO and CFO). Refusing a required representation is a scope limitation (disclaimer or withdrawal risk). *Check:* every line has an evidence cite or an open item; the SUD is attached. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
12. **Subsequent events.** Evaluate through the date statements are available to be issued (ASC 855-10-25-1A for non-SEC filers) and update through the report date. *Check:* log of events reviewed since year-end (legal, debt, customers, covenants, PPP-type items). [unverified at primary source: fasb.org not reachable from this environment]
13. **AU-C 265 letter response.** Classify each reported deficiency: control deficiency; significant deficiency (merits attention of those charged with governance); material weakness (reasonable possibility a material misstatement will not be prevented, or detected and corrected on a timely basis). Indicators of material weakness include a material misstatement identified by the auditor that the entity's controls would not have caught, restatement, fraud by senior management, ineffective oversight. Response within 30 days: owner, action, date, evidence of closure, board reporting. *Check:* each item maps to an RCM ID and a remediation date, which feeds `internal-controls-design`. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
14. **Report timeline.** Fieldwork complete → draft statements → partner review → management review → rep letter → report, typically 2-4 weeks after fieldwork. If the report will miss a lender deadline, request the extension before the deadline. *Check:* lender deadline minus report date ≥ 5 BD, or extension requested.
15. **Close-out package.** Final AJE/SUD register, rep letter, deficiency response, lessons-learned log with root-cause tags and a KPI trend (AJE count and dollars). *Check:* the register shows year-over-year repeats.

## Decision rules & thresholds

| Condition | Rule | Authority |
|---|---|---|
| Factual misstatement ≥ clearly trivial (3-5% of planning materiality) | Book | AU-C 450 / [H] [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
| Aggregate uncorrected ≥ 50% of performance materiality | Book enough items to get below, starting with factual | [H] |
| Qualitative trigger present (trend, covenant, compensation, related party, illegal act) | Book even if small | SAB 99 factors by analogy [unverified at primary source: sec.gov SAB text not reachable from this environment] |
| Same PAJE two years in a row | Book; cumulative effect rising | [H] |
| Auditor proposes > 5 material AJEs | Control environment issue; expect MW discussion | AU-C 265 indicator [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
| Rep letter item cannot be supported | Do not sign; resolve or disclose | AU-C 580 [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment] |
| Report would miss lender deadline | Extension request before the deadline | credit agreement |
| Auditor first-year audit adjustments > 2% pre-tax income net | Control problem flag | [H] |
| Management lacks SKE for auditor-drafted statements | Independence and deficiency issue | ET 1.295 [unverified at primary source: AICPA Code of Professional Conduct (aicpa-cima.com) not reachable from this environment] |

## Formulas

- Clearly trivial = 3-5% × planning materiality; performance materiality = 50-75% × planning.
- Pass-threshold = 50% × performance materiality.
- Rollover misstatement (income) = current-year originating misstatements + reversal effect of prior-year uncorrected items.
- Iron-curtain misstatement = cumulative balance-sheet misstatement at year-end.
- Covenant sensitivity (screen) = passed income effect ÷ covenant EBITDA cushion in USD; ≥ 25% flags [H].

**Worked example** (USD, planning materiality 150,000; performance 75,000; clearly trivial 7,500; pass threshold 37,500) [Calc]. All amounts are income overstated (expense understated or revenue overstated).

| # | Item | Type | Amount | Decision |
|---|---|---|---|---|
| 1 | Revenue shipped 1/3 recorded 12/31 (cutoff) | Factual | 40,000 | **Book** |
| 2 | Bonus accrual understated | Factual | 18,000 | **Book** |
| 3 | Inventory reserve vs auditor range | Judgmental | 25,000 | **Book** (needed to get below threshold) |
| 4 | AR sample error extrapolated | Projected | 20,000 | **Pass**, disclose on SUD |
| 5 | Balance-sheet classification | Factual | 6,000 | Below clearly trivial, not accumulated |
| 6 | Prior-year unrecorded accrual (PY expense understated 30,000, now expensed in CY) | PY carry | −30,000 | Reverses in CY |

Aggregate before booking items 1-3: 40,000 + 18,000 + 25,000 + 20,000 = 103,000 > 37,500. Book 1+2 = 58,000: remaining 45,000 still above 37,500. Book 3: remaining 20,000 < 37,500 → pass item 4. Booked total **USD 83,000**; passed **USD 20,000**. Rollover (CY income statement) = +20,000 originating − 30,000 reversal = −10,000 (net understated); iron curtain (year-end balance sheet) = 20,000; both below performance materiality 75,000. Covenant screen: leverage cushion USD 800,000 [from `covenant-compliance-tracker`]: 20,000 ÷ 800,000 = 2.5%, below 25%, not sensitive. Item 3 chosen because it is the judgmental item that moves aggregate under the threshold; if the covenant cushion were USD 60,000 (3.3x), the 20,000 would be 33% of cushion: book item 4 as well. Booked entries are proposed; the SUD lists item 4 with the reason.

**Qualitative factors checklist** (any yes means book, or document why not; SAB 99 factors by analogy): [unverified at primary source: sec.gov SAB text not reachable from this environment]

| # | Factor | Evidence to check |
|---|---|---|
| 1 | Masks a change in earnings or other trend | Prior 4 quarters, budget |
| 2 | Changes a loss into income or the reverse | Pre- and post-adjustment results |
| 3 | Affects a covenant, borrowing base or compliance certificate | `covenant-compliance-tracker` |
| 4 | Affects management compensation or bonus targets | Bonus plan |
| 5 | Involves a related party or concealment | Related-party list |
| 6 | Involves an illegal act or contract violation | Legal letters |
| 7 | Affects a segment or key metric buyers or investors price on | Investor reporting, QoE |
| 8 | Same misstatement repeats from the prior year | Prior SUD |

## Deliverable

1. **Verdict first:** `Audit adjustments: booked USD 83,000 (3 items), passed USD 20,000 (1 projected item, 26.7% of performance materiality), rollover USD 10,000 net understated, iron curtain USD 20,000; all below materiality; no qualitative trigger; covenant screen 2.5%.`
2. AJE/SUD register: item, account, amount, type, root cause, book/pass decision with reason, entry status (proposed or posted), approver.
3. Fieldwork tracker and issue log at close.
4. Management rep letter: evidence matrix with each line cited and open items; draft only, signature by CEO and CFO.
5. AU-C 265 response plan: deficiency, classification, owner, action, date, RCM ID. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
6. Board / audit-committee report: adjustments trend, deficiency status, next-year fixes.
7. **Not checked:** auditor's final clearly-trivial figure, unconfirmed legal matters, representations without evidence, covenant impact of items not yet proposed.

## Red flags

- More than 5 material AJEs; the same PAJE every year; PAJEs accumulating toward materiality.
- Auditors drafting statements and disclosures with no management review.
- Rep letter signed on boilerplate; legal-letter items unlisted; unlisted side agreements.
- Delays because only one person knows the GL; sudden auditor change mid-year (opinion shopping).
- Covenants measured on pre-audit numbers; waiver dated after year-end for one quarter only.

## Common mistakes

- Treating the SUD as the auditor's list rather than management's decision record.
- Evaluating only the income statement effect and missing the balance-sheet carryover.
- Passing an item because it is small while a covenant cushion is thinner than the item.
- Signing the rep letter before the final statements exist or before the subsequent-events review is complete.
- Answering the deficiency letter with promises and no dates.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Kickoff to fieldwork end | Daily tracker and issue log | Controller |
| Weekly | Status to CFO and CEO | CFO |
| Before report | SUD decisions, rep letter, subsequent events | CFO; CEO signs rep letter |
| Within 30 days of the 265 letter | Deficiency response | CFO; board/audit committee acknowledges |
| Quarterly after audit | Remediation follow-up | Controller |

## Sources

- AICPA AU-C 450 (evaluation of misstatements), 580 (written representations), 265 (communicating deficiencies), 240 (fraud), 260 (communication with those charged with governance), 540/SAS 143 (estimates), 510; AICPA ET 1.295 (nonattest services): verify current paragraph cites as of 2026-12-07. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
- SEC Staff Accounting Bulletins 99 and 108 (materiality, rollover and iron-curtain): applied by analogy for a private company. [unverified at primary source: sec.gov SAB text not reachable from this environment]
- ASC 855-10-25-1A (subsequent events). [unverified at primary source: fasb.org not reachable from this environment]
- Research: `research/01-accounting-audit-controls.md` §2.18; `research/00-ecosystem.md` close structures.
