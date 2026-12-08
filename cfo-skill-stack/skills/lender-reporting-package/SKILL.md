---
name: lender-reporting-package
description: >-
  Assembles the recurring lender package (cover memo, financial statements, agings, covenant workbook and compliance
  certificate, borrowing base certificate, 13-week forecast, debt schedule, annual deliverables) on the credit
  agreement's reporting calendar, with cross-document consistency checks and a monthly refinance-trigger scan. Use when
  a user says "lender package", "bank reporting", "monthly lender report", "lender call", "reporting covenant",
  "delivery deadline", "lender update", "refinance trigger", or "send the bank the numbers". Not for computing covenants
  (covenant-compliance-tracker), the borrowing base itself (abl-borrowing-base), the cash model
  (cash-flow-model-builder), new facilities (debt-financing-selector), or investor updates (investor-update-writer).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, covenant-compliance-tracker, abl-borrowing-base, cash-flow-model-builder, close:close, fpa-analyst, deliverable-tieout-review]
  feeds: [board-pack-builder, debt-financing-selector, turnaround-cfo-playbook, interest-rate-hedging]
---

# Lender Reporting Package

Produces the lender-facing package on the date the credit agreement requires it, with every number tying across documents, and a one-page cover memo that tells the lender what happened before they find out. Audience: relationship manager and credit officer, SBA servicing officer, mezzanine or private-credit monitor, and the Responsible Officer who certifies. A missed or inconsistent package is itself a reporting default under most agreements, and a surprise first discovered by the lender is the main way a good relationship ends.

This skill is an assembler and a calendar owner. It consumes `covenant-compliance-tracker` outputs (covenant workbook, dashboard, certificate draft), `abl-borrowing-base` outputs (BBC, availability forecast) and the 13-week forecast from `cash-flow-model-builder`. It does not recompute them. If an input is stale, it stops.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to lender reporting. Lenses firing by default: stakeholders and communication, cash and capital (covenant headroom), risk. No tax or pricing bullet: this skill assembles and calendars, it makes no commercial decision.

- **Credit officers want the downside; give it unprompted.** The cover memo shows how bad bad looks (the covenant cushion in the weakest test month, liquidity under the downside case) before the officer asks; a lender who finds the number first stops trusting the rest. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#seven-lessons-on-managing-banks); [FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))
- **Bad news goes by phone, before the package.** Cushion in Watch or worse, or a late close, means the lender hears from the CFO first, with the plan, not from a certificate; negotiate the amendment before the workout team is in the room. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line); [FW](../../resources/secret-cfo/FRAMEWORKS.md#seven-lessons-on-managing-banks))
- **Fact apart from judgment.** Certificate EBITDA uses only the agreement's definition; management adjustments are labelled as such and never blended into the covenant line, because an unsupportable add-back damages credibility on every other number. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#refusing-fraudulent-addbacks); [FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda))
- **Usable liquidity, not reported cash.** Show availability net of borrowing-base ineligibles, restricted and trapped cash, and the 13-week low point, because the lender tests the same figure; a late-quarter collections push that inflates cash on the test date should be disclosed as timing. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check))
- **Same numbers to the lender, board and owner at the same time.** Run one tie-out across the package, the board pack and investor update so no audience holds a different version; the Responsible Officer, not the preparer, signs. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#the-8-rs-of-reporting-and-the-three-page-board-pack))
- **Start the refinancing well before maturity.** The trigger scan is a decision clock: begin the process while leverage and cushion are still healthy, since a lender's terms get worse as maturity nears. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#refinancing-analysis-springing-maturity-oid-cash-floor))

## When to use / when not

| Use | Route instead |
|---|---|
| Monthly, quarterly or annual lender deliverables | Covenant calculation or certificate math → `covenant-compliance-tracker` |
| Building the reporting calendar from a new credit agreement | BBC math and eligibility → `abl-borrowing-base` |
| Cover memo and lender call prep | 13-week cash model build → `cash-flow-model-builder` |
| Monthly refinancing-trigger scan | Picking the new facility → `debt-financing-selector` |
| Event notices (default, litigation, acquisition) | Distress negotiation, forbearance → `turnaround-cfo-playbook` |
| Equity investor reporting | → `investor-update-writer` |
| Board version of the same numbers | → `board-pack-builder` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Credit agreement reporting covenant (Article "Financial Statements and Other Information"): every deliverable, deadline, form, officer signature, accounting basis | Data room, lender | Yes | STOP. Build nothing from a generic list. |
| Closed month financials (P&L, BS, CF) with prior month, YTD, PY, budget | `close:close`, accounting system | Yes | STOP; state which close step is open and the date it will finish. |
| Covenant workbook and compliance certificate draft, current period | `covenant-compliance-tracker` | Yes for quarterly/annual | STOP; do not copy last quarter's. |
| BBC, collateral reports | `abl-borrowing-base` | Yes for ABL | STOP; BBC is certified separately. |
| 13-week forecast, 12-month rolling forecast, annual budget | `cash-flow-model-builder`, `fpa-analyst` | Yes when required by agreement or when availability/cushion below Watch | Mark "Not produced" and state the contractual trigger. |
| Debt schedule, swap/cap schedule, sources and uses vs plan | Treasury file, `interest-rate-hedging` | Yes | STOP. |
| AR/AP aging, inventory report, backlog, top-10 customers | ERP, CRM | Per agreement | Mark missing; tie to GL. |
| Annual items: insurance certificates, tax returns, guarantor personal financial statements, CPA-reviewed/audited statements | Client, CPA | Per agreement | Calendar the date and owner; do not draft substitutes. |
| Prior packages and lender correspondence | Shared drive | Optional | Note consistency with prior packages not checked. |

## Procedure

**Model routing:** steps 1, 3, 5 and 7 (calendar build, document assembly, tie-out scripts, tracker updates) are mechanical: Haiku subagent or script. Steps 2, 4, 6 and 8 (cover-memo narrative, variance explanation, trigger interpretation, lender-call strategy) need judgment and stay with the top model.

1. **Build the reporting map** from the agreement (once, then on every amendment). For each deliverable: section, content, form, deadline (days after period end), signer, accounting basis (GAAP vs tax; frozen GAAP), consequence of lateness (grace period, default interest, Event of Default). Include event-driven notices: default, litigation over the threshold, material contract, management change, acquisitions, liens, insurance lapse. *Check:* each row cites a section; deadlines converted to calendar dates for the next 12 months with holidays handled per the agreement's "Business Day" definition.
2. **Set the internal calendar to beat the contract.** Default cadence for a monthly package: BD10 close complete; BD15 package draft; BD18 CFO/CEO review; BD20 delivery, and in all cases ≥5 calendar days before the contractual deadline. Quarterly certificates: draft ≥5 days before lender deadline (matches `covenant-compliance-tracker`). *Check:* internal date < contractual date − 5 days for every item; any item where this is impossible is flagged "Process red" ≥10 days out.
3. **Assemble the package** (below), pulling each section from its owner skill. Standard contents `[Est]`, always overridden by the agreement:
   - Cover memo (1 page).
   - Financial statements: income statement, balance sheet, cash flow (indirect) with prior month, YTD, PY and budget; consolidated and by entity if multi-entity.
   - AR aging, AP aging (stretch >60 days), inventory report, backlog and bookings, top-10 customers.
   - Covenant workbook and compliance certificate (quarterly/annual).
   - BBC and collateral reports (ABL).
   - 13-week cash forecast (when availability or cushion is below Watch, or when required); 12-month rolling forecast quarterly; annual budget 30-45 days before fiscal year.
   - Debt schedule, amortization, swap/cap schedule, acquisition sources and uses vs plan.
   - Annual: reviewed or audited statements (90-120 days after year end), tax returns (within 30 days of filing), guarantor personal financial statements, insurance certificates.
   *Check:* a package index lists every document, its period, its owner, its source file, and a checkbox against the agreement row.
4. **Write the cover memo** (one page, conclusion first): headline metrics vs budget and PY; covenant status with the binding test and EBITDA cushion; liquidity (cash, availability, 13-week low point); key events and variances with price/volume/mix/timing split; outlook for next quarter; specific asks (waiver, consent, accordion, amendment). *Check:* every number in the memo is traceable to a table in the package; no adjectives in place of figures.
5. **Run the consistency tie-out** (script) before anything leaves. Required matches:
   - Covenant EBITDA bridge starts at the same net income as the P&L.
   - Debt balances in covenant workbook = debt schedule = balance sheet = lender statement (differences itemized).
   - Cash and availability in the cover memo = BBC = 13-week opening balance.
   - AR in aging = AR in balance sheet = AR in BBC gross.
   - Basis and period labels identical across all documents; accounting policies unchanged vs prior package (or change disclosed).
   *Check:* a tie-out table with each pair, the two values, and the difference; any difference >USD 1 is explained, never plugged. Then run `deliverable-tieout-review`.
6. **Refinance-trigger scan** (monthly, same triggers as `covenant-compliance-tracker`): maturity <12-18 months (begin the process 9-12 months before maturity; ASC 470-10-45 current classification at 12 months [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]); EBITDA cushion <15% for 2 quarters; total leverage ≥0.5x below the closing level for 2 quarters (re-pricing); pricing-grid step-down thresholds met but not applied; market spread tightening >50 bps vs current margin; incumbent lender on watch list; business events (acquisition, major capex, change of control, SBA loan eligible for conventional takeout). Compute payback = one-time costs ÷ annual savings ÷ 12. If any fires, route to `debt-financing-selector`. *Check:* the trigger table is in the package file (internal, not sent) with each trigger's value and date.
7. **Submit and log.** Staged for the Responsible Officer: nothing is sent, certified or signed by this skill. After the officer sends, record delivered date, method, recipient and lender acknowledgment in the tracker. *Check:* delivered date ≤ contractual date; acknowledgment received or chased within 2 business days.
8. **Lender call** (quarterly, 30-45 minutes): agenda = results vs forecast, covenant status and forward cushion, liquidity, pipeline and capex, risks, asks. Send the agenda 2 business days before; send a 5-line follow-up within 24 hours. *Check:* open items from the last call each have a status.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Covenant cushion ≥15% and availability headroom Green | Standard package; no 13-week forecast unless required |
| Any cushion 8-15% (Watch) | Add 13-week forecast and mitigation plan to the cover memo; informal call before delivery |
| Any cushion <8% or forecast breach within 2 test dates (Alert) | Engage lender 60-90 days before the test date with amendment proposal, 4-quarter plan and 13-week forecast; brief the board |
| Actual breach | Notice per agreement (often 5 business days from knowledge); package carries the default description and remedy; auditor notified before waiver is signed |
| Delivery date ≤10 days away and close not finished | Process red; escalate to CFO/CEO; request an extension in writing before the deadline, not after |
| Package basis differs from agreement (tax vs GAAP; frozen GAAP) | Do not send; fix basis |
| Add-back not in the agreement's definition or lacking support | Excluded from certificate EBITDA; shown as "management adjusted" only if labeled |
| Quarterly review of lender relationship | Fire the refinance triggers in step 6 |
| Refinance payback | Proceed if one-time costs ÷ monthly savings <18 months |
| Annual statements | Audited/reviewed within 90-120 days per agreement; start auditor scheduling 90 days before year end (`audit-readiness`) |

## Formulas

- **Internal due date** = contractual due date − 5 calendar days (floor), adjusted back to the prior Business Day.
- **Days late** = delivered date − contractual date (business days per the agreement).
- **Covenant cushion** and **availability headroom**: definitions and ladder from `covenant-compliance-tracker` and `abl-borrowing-base`; Watch <15%, Alert <8%.
- **Tie-out difference** = value in document A − value in document B, shown with source cell; tolerance USD 1.
- **Refinance payback (months)** = (prepayment penalty + swap breakage + new fees + legal) ÷ (annual interest savings ÷ 12).
- **Annual interest savings** = balance × spread reduction (bps ÷ 10,000).

**Worked example: refinance-trigger check, Q3 FY26** [Calc]:

| Item | Value |
|---|---|
| Term loan balance | USD 6.0M, maturity 2028-03-31 (15 months from 2026-12-31) |
| Market spread tightening available | 75 bps, then 150 bps for a different lender |
| Annual savings at 75 bps / 150 bps | USD 45,000 / USD 90,000 |
| One-time costs: prepayment 1% = USD 60,000; new fees USD 40,000; legal USD 25,000 | USD 125,000 |
| Payback at 75 bps | 125,000 ÷ (45,000 ÷ 12) = **33.3 months** → do not refinance on price alone |
| Payback at 150 bps | 125,000 ÷ (90,000 ÷ 12) = **16.7 months** → proceed (<18) |
| Maturity trigger | 15 months to maturity is inside the 12-18 month window → fires regardless of price; start the process now |

So the maturity trigger, not the spread, drives the action: route to `debt-financing-selector` with the 15-month clock and the covenant cushion.

## Deliverable

1. **One-line verdict first:**
   > `Q3 FY26 package complete and tied; delivery 2026-11-10, 9 days before the 2026-11-19 deadline. Covenants in compliance; binding test total leverage, USD 0.80M / 20.0% EBITDA cushion. Refinance trigger fired: maturity in 15 months; payback only 16.7 months at 150 bps savings.`
2. **Reporting map and 12-month calendar:** deliverable | agreement § | deadline | internal date | owner | status (not started / drafted / reviewed / delivered / acknowledged).
3. **The package** (index plus documents) in the lender's form, labeled `proposed` until the Responsible Officer sends.
4. **Cover memo** (1 page).
5. **Tie-out table** and the `deliverable-tieout-review` result.
6. **Refinance-trigger table** (internal) with next action.
7. **Lender-call agenda and follow-up** draft.
8. **Delivery log** (delivered date, method, acknowledgment).
9. **Not checked:** an explicit list (e.g. "Guarantor personal statements not yet received").

House style applies: currency, units, period on every figure; [Data]/[Calc]/[Est]; conclusion first; no plugs.

## Red flags

- The lender learns of a miss, a covenant squeeze or a customer loss from the package rather than from the CFO.
- Late or amended statements; restated prior-period numbers without a bridge.
- Different basis between certificate and agreement (GAAP vs tax; new ASC adoption not frozen).
- Unexplained add-backs, or add-backs that grow quarter over quarter.
- Unreconciled intercompany balances in consolidated statements.
- Debt in the package not matching the lender's statement.
- Cash balance in the cover memo different from the BBC or 13-week opening cash.
- A package delivered the day of the deadline for three consecutive periods.
- Reporting on a different fiscal period than the agreement.
- Negative cushion trend three months running with no 13-week forecast attached.

## Common mistakes

- Treating the package as a PDF export of the board deck; lenders read the covenant bridge and the debt schedule first.
- Re-deriving covenants here instead of consuming the tracker's tested workbook.
- Sending a draft number then "updating it later"; amended packages trigger lender questions.
- Omitting the swap/cap schedule or acquisition sources and uses.
- Letting the Responsible Officer sign a certificate they have not read; the signer certifies.
- No internal buffer: a close slip of two days turns into a late delivery.
- Ignoring pricing-grid step-downs that the lender must apply automatically; confirm each quarter.
- Missing event notices (litigation, change of management) because the calendar only had periodic items.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| BD10 / BD15 / BD18 / BD20 monthly | Close, draft, review, deliver | Controller prepares; CFO reviews; CEO or Responsible Officer sends |
| Quarterly, ≥5 days before deadline | Certificate, covenant workbook, 12-month forecast, lender call | CFO; Responsible Officer signs per agreement |
| Annual | Audited/reviewed statements, tax returns, insurance, guarantor statements, budget | CFO with CPA; owners for guarantor statements |
| Monthly | Refinance-trigger scan | CFO |
| On any event | Notice per agreement | Responsible Officer with counsel |
| On amendment | Rebuild reporting map | CFO |

## Sources

- Credit agreement reporting covenants and compliance-certificate exhibit (controls). LSTA model credit agreement conventions for notices and deemed delivery.
- ASC 470-10-45 (classification of debt, current vs non-current); ASC 205-40 (going concern) via `covenant-compliance-tracker`. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
- SBA SOP 50 10 8 / 8.1 servicing and reporting expectations for 7(a) borrowers; verify current SOP [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, blocked by the egress proxy].
- Research: `research/04-treasury-capital-risk.md` §2.8; `research/06-strategic-cfo-holdco.md` §2.9 (reporting calendar, covenant conventions). Package contents and cadence are practitioner convention `[Est]`.
- Templates: `references/package-templates.md`.
