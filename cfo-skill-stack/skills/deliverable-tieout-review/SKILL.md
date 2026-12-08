---
name: deliverable-tieout-review
description: >-
  Independently re-derives every number in a finance deliverable from source (trial balance, ledger, model, bank,
  contracts), ties figures across documents (deck vs workbook vs memo vs certificate), diffs against the prior version,
  and returns a PASS/FAIL verdict with a findings ledger and an explicit "Not checked" list. Use before anything goes to a
  board, lender, investor, auditor, buyer, or IRS/CPA — "tie this out", "check the numbers", "QC the board deck",
  "review before I send", "does this foot", "second pair of eyes". Not for building the deliverable itself, for spreadsheet
  formula debugging (use financial-analysis:audit-xls or debug-model), or for close-level flux (use advisory:flux).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup]
  feeds: [board-pack-builder, investor-update-writer, lender-reporting-package, covenant-compliance-tracker, quality-of-earnings, audit-close-out, tax-planning-meeting]
---

# Deliverable Tie-Out Review

The last gate before a number leaves the building. The reviewer does not trust the preparer: it **re-derives each figure from source**, and a figure it cannot re-derive is a finding. Output is a verdict the CFO can act on in 30 seconds, plus a ledger that shows exactly what was checked and what was not.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the final tie-out gate. Lenses firing by default: risk and controls, stakeholders and communication. No tax or pricing bullet: this skill verifies other skills' numbers and creates none.

- **Independence is the control.** The reviewer must not be the preparer or share its context: a check run by the author of the deck tests what the author already believes. Name the reviewer in the verdict, and treat any figure marked checked without a re-derivation path as unchecked. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#ai-review-burden-and-human-on-the-loop); [FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules))
- **Re-derive the decision figures first.** The numbers that drive a covenant status, a price, a distribution or a board vote get a full re-derivation to source; decorative figures are sampled. Spend time where a wrong figure would change what a reader does. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target); [FW](../../resources/secret-cfo/FRAMEWORKS.md#speed-read-of-an-account-set-four-steps))
- **Test the labels as hard as the numbers.** A "timing" or "one-off" tag on a variance is a claim the ledger can test: check it against the prior periods, since a one-off that appears again is run-rate, and a MISLABELED "EBITDA" for "Adjusted EBITDA" misleads as much as a wrong total. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#drill-for-the-oil-rule-of-three-and-variance-classification))
- **Same numbers, same version, for every audience.** The board pack, the lender certificate and the investor update must agree on revenue, EBITDA and cash for the same period; when a number moved between versions, list the sentences it made untrue and confirm every recipient gets the corrected version together. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#shareholder-types-and-communication-principles); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line))
- **Forecast and estimate figures are tested against their model.** A forecast cannot be re-derived from the ledger, so tie it to the model run that produced it, label it estimate not fact, and check that the downside case is shown alongside the base. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor); [FW](../../resources/secret-cfo/FRAMEWORKS.md#forecast-reliability-gate))

## When to use / when not

| Use | Route instead |
|---|---|
| Board deck, investor update, lender package, compliance certificate, QoE report, CIM financials, tax planning memo, audit PBC schedules | Formula errors / circular refs inside a model → `financial-analysis:audit-xls`, `financial-analysis:debug-model` |
| Two documents that must agree (deck ↔ workbook ↔ memo) | Period-over-period variance explanation → `advisory:flux`, `finance:variance-analysis` |
| Re-issue after numbers moved | Slide-level IB polish → `financial-analysis:ib-check-deck` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Deliverable(s) under review | User | Yes | STOP |
| Source of truth for the period: closed TB/GL export, model, bank statements, contracts as applicable | Ledger, `close:deliver` output, model file | Yes | Review only internal consistency. The verdict is capped at `CONDITIONAL` and the reason is stated. |
| Prior version of the deliverable | Prior send | Optional | Skip step 6; list it in Not checked. |
| Client context (`clients/<client>/CLIENT.md`): FYE, entity list, materiality, rounding convention | `client-context-setup` | Optional | Use the materiality defaults below. |

## Procedure

**Model routing:** Steps 1–2 (inventory, figure extraction) and the arithmetic in step 4 are mechanical. Use a Haiku subagent or a script that writes `tieout_ledger.csv` to disk. Steps 3, 5, 6, 7 and the verdict stay with the top model.

1. **Inventory.** List every file: type, stated as-of date, period covered, modified time. Any file modified after the ledger close timestamp is a candidate for "current". Flag mismatched as-of dates across files.
2. **Extract every quoted figure** into `tieout_ledger.csv` with columns `id, file, location (slide/page/cell/paragraph), metric, period, value, units, scale`.
   - Normalize periods to `YYYY-MM`, `YYYY-Qn`, `YYYY-YTDmm`.
   - Map metric aliases once and record the mapping ("Adj. EBITDA" = "Adjusted EBITDA" = "Covenant EBITDA"? **No**. These are different defined terms unless proven equal).
   - Include figures in prose, footnotes, chart labels and file names.
3. **Re-derive each figure from source.** Record `source, derivation, re-derived value, difference`. Derivation must be reproducible, e.g. "TB acct 4000–4999 sum, 2026-10, sign-flipped". A figure that cannot be derived is `UNSUPPORTED`.
4. **Internal arithmetic** in each document:
   - Subtotals foot.
   - Percentages use the stated numerator and denominator.
   - Variance sign and direction words agree ("up" means positive).
   - Bridges start at the opening figure and sum to the closing figure.
   - Scale is consistent (K vs M).
   - Period labels are true (a "YTD" is not 11 months labeled 12).
   - Balance sheet balances. Cash flow ties to the cash change. Retained earnings roll forward.
5. **Cross-document tie.** Each metric/period must agree across files within rounding tolerance equal to the displayed precision:
   - USD 1 in a workbook;
   - USD 500 in a deck shown in USD K;
   - USD 50K in a deck shown in USD 0.1M.
6. **Diff vs prior version.** List every figure that moved. Flag any sentence the move made untrue. Flag figures that *should* have moved and did not (a stale chart, YTD not rolled).
7. **Report-against-itself checks:**
   - Prose figures match the tables.
   - Every chart's data matches its table.
   - No `TBD`, `XX`, `[draft]`, comments or tracked changes remain.
   - No internal notes or other clients' names appear in an external document.
   - Entity name and period are consistent in headers, footers and file name.
   - Every figure carries currency/units/period per house style.
   - Estimates are labeled `[Est]`.
8. **Classify findings and issue the verdict.**

## Decision rules & thresholds

| Finding class | Definition | Blocks PASS? |
|---|---|---|
| `WRONG` | Re-derived value differs beyond tolerance | Yes |
| `UNSUPPORTED` | Cannot be derived from any provided source | Yes |
| `INCONSISTENT` | Same metric/period differs across documents or within a document | Yes |
| `STALE` | Figure is from a superseded period or version | Yes |
| `MISLABELED` | Correct number with wrong period, entity, units, or a defined term misused (e.g. "EBITDA" for "Adjusted EBITDA") | Yes, if a reader would be misled |
| `PRESENTATION` | Rounding display, formatting, label typos | No |

Verdict:
- **PASS**: zero blocking findings and a source was provided for every figure.
- **CONDITIONAL**: no source of truth was provided, or blocking findings are each below the materiality threshold and are disclosed.
- **FAIL**: anything else.

Materiality default, used if `CLIENT.md` sets none: any `WRONG` or `INCONSISTENT` ≥ the lesser of 0.5% of revenue or 5% of EBITDA for the period is material. Every finding is still reported regardless of size. Materiality only governs the CONDITIONAL vs FAIL line. *Practitioner convention [Est]; auditors' planning materiality is typically 0.5–1% of revenue or ~5% of pre-tax income.*

## Formulas

- Tolerance = 0.5 × smallest displayed unit (e.g. a deck in USD K with no decimals → USD 500)
- Bridge check: Opening + Σ(bridge bars) − Closing = 0 within tolerance
- % check: |stated % − (numerator ÷ denominator)| ≤ 0.05 percentage points at one decimal

## Deliverable

```
VERDICT: FAIL — 3 blocking (2 WRONG, 1 INCONSISTENT), 4 presentation. Checked 142 of 147 figures.
Largest issue: Adj. EBITDA Q3 FY26 shown USD 2.41M on slide 4 vs USD 2.14M re-derived from TB (transposition; −USD 0.27M).
```

Then:
1. **Blocking findings table**: ID | class | file:location | quoted | re-derived | difference (USD, %) | source | derivation | proposed fix.
2. **Presentation findings** (short list).
3. **Ties clean**: counts by document pair.
4. **Movements since prior version**, with any sentences invalidated.
5. **Not checked**: named one by one, with the reason (e.g. "Slide 9 pipeline USD 6.2M — CRM export not provided").
6. **Assumptions** (alias mappings, tolerance used).

The reviewer **proposes** fixes. It does not edit the deliverable unless asked, and labels any edit `completed` in the change log.

## Red flags

- The same defined term carries two values (covenant EBITDA in the certificate ≠ "EBITDA" in the board deck with no bridge).
- Round numbers in a re-derivable metric (USD 2,000,000.00 exactly). Ask for the source.
- A chart whose underlying data was pasted as values from an older model version.
- YTD columns where the months do not equal the elapsed fiscal months.
- Percentages that sum to 100% only because of a plug line ("Other").
- A cash flow statement that ties only because of an unexplained "other operating" line greater than 5% of operating cash flow.

## Common mistakes

- "Verifying" by checking that the deck matches the workbook, when both are wrong. Always go back to source.
- Ignoring prose. Most errors that reach boards live in the narrative, not the tables.
- Not listing what was skipped. A silent gap reads as a clean check.

## Cadence & ownership

Runs on every external deliverable, every time, including re-sends. Preparer ≠ reviewer. If the same agent built the deliverable, the review runs in a fresh subagent context with only the deliverable and the sources. CFO signs off on the verdict.

## Sources

- Pattern derived from F3-Insights `review-numbers` / `report-tieout` and Lukehle `closeloop` tie-out skills (research `00` §5.1). Re-implemented; no code copied.
- AICPA AU-C 320 (materiality in planning and performing an audit) for materiality conventions.
