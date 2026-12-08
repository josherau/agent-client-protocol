---
name: tax-compliance-calendar
description: >-
  Builds and maintains a dated, entity-by-entity US tax compliance calendar for tax year 2026 and the 2027 filing
  season: federal returns and extensions, C-corp and owner estimates, payroll quarterlies, W-2/1099 deadlines,
  state annual reports, franchise tax, PTET elections and sales tax returns, with weekend roll, owners, extension
  decision dates and a next-60-days view. Use when a user says "tax calendar", "what is due", "filing deadlines",
  "extension", "estimated payments", "1099 deadline", "do we still file BOI". Not for computing tax (use
  income-tax-provision), year-end close mechanics (year-end-tax-close), notices (tax-controversy-and-risk) or
  corporate governance filings (entity-governance-calendar).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, entity-governance-calendar, ptet-salt-planning, payroll-tax-compliance, sales-use-tax-compliance]
  feeds: [year-end-tax-close, cash-flow-model-builder, board-pack-builder, tax-controversy-and-risk]
---

# Tax Compliance Calendar

Produces one dated calendar per client (every entity, every jurisdiction, every owner-level dependency) with a named owner for each deadline, an extension decision date, and a cash view of payments due. Audience: the CFO, the outside CPA who files, and the CEO who signs. The calendar is the control: a missed date creates penalties under IRC §6651, §6656, §6698/§6699, §6721/§6722 and §6655 that no later skill can undo cheaply.

Governing rule: **a due date is computed, never remembered.** Start from the statutory rule (IRC §6072, §6081, §6655, §7503 weekend roll), apply it to the entity's fiscal year-end, then check the state rule. All 2026-specific values are in `references/rates-2026.md`.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the tax calendar. No pricing bullet: this skill sets dates and owners, not commercial terms. Lenses firing by default: cash, risk and controls, people (RACI), tax (as cash timing).

- **Put the tax cash peaks on the 13-week.** Extensions move filing, not payment, and December stacks PTET payments, corporate estimates, payroll deposits and year-end bonuses before the January owner estimate; show the first week cumulative tax payments exceed usable cash, and route the amounts to `cash-flow-model-builder`. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast); [FW](../../resources/secret-cfo/FRAMEWORKS.md#intra-month-cash-map-and-four-part-funding-need))
- **Rank rows by consequence, not by count.** A missed election date or appeal window can cost more than any penalty, and a late payroll deposit carries personal exposure; tier the calendar so the few rows where a miss is permanent or personal get early alerts and a second named checker. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **An outside preparer still needs an inside owner.** When the CPA files, the CFO funds and the owner signs, nobody holds the proof; name an internal person who retains the filing confirmation and payment evidence per row, and who confirms before the status flips to done. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#audit-relationship-rule); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid))
- **Update the calendar on events, not just in January.** A new state hire, entity, registration, acquisition or election adds rows and deadlines the day it happens; tie updates to those events in the hiring, M&A and legal-entity workflows, and re-check against `state-income-tax-nexus` and `ptet-salt-planning`. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#post-merger-integration-in-three-phases))
- **Test who sees the notice when someone is away.** Registered agent, responsible-party address and the shared mailbox are single points of failure; run a check each quarter that a mailed notice reaches a named person and a backup within two business days. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response); [FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-control-environment))

## When to use / when not

| Use | Route instead |
|---|---|
| New client, new entity, new state, or a fiscal-year change | Compute the tax itself or the quarterly provision → `income-tax-provision` |
| Annual roll-forward every December for the next 12 months | Year-end planning and package for the CPA → `year-end-tax-close` |
| "What is due in the next 60 days / will we need to extend?" | IRS notice or penalty relief → `tax-controversy-and-risk` |
| Estimated-payment amounts and safe harbor | State PTET election analysis → `ptet-salt-planning` |
| Check that US entities no longer file BOI | Delaware annual report, registered agent, good standing → `entity-governance-calendar` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Entity master: legal name, EIN, entity type, federal classification (C, S, partnership, disregarded), tax year-end, formation state | `client-context-setup` CLIENT.md, prior returns | Yes | STOP. List entities with missing fields. |
| States of formation, nexus, payroll, sales tax registrations | `state-income-tax-nexus`, `sales-use-tax-compliance`, `payroll-tax-compliance` outputs; Gusto/QBO payroll setup | Yes | STOP for state rows. Deliver federal rows only and mark state rows "Not produced". |
| Prior-year returns and extension history (Form 7004/4868 filed?) | CPA, e-file acknowledgments | Yes | Assume nothing. Mark extension status "Unknown" and schedule the extension decision as a task. |
| Prior 3 years taxable income (C-corp large-corporation test) | Prior returns | Yes for C-corps | STOP on the estimate row. |
| Elections in force: S election date, PTET by state, partnership representative, BBA election-out | Returns, state accounts | Yes | List as an open item. |
| Payroll depositor status (monthly/semiweekly) and filing frequency per state | IRS EFTPS, state accounts | Yes if payroll exists | Compute from the lookback period; confirm with the provider. |
| Fiscal-year-end other than Dec 31 | CLIENT.md | If applicable | Compute all dates from the FYE, not the calendar year. |

## Procedure

**Model routing:** Steps 1 and 5 (entity master assembly, ICS/CSV generation) are mechanical; use a Haiku subagent or script. Steps 2 to 4 and 6 need judgment (rule selection, extension decisions, state exceptions) and stay with the top model.

1. **Build the entity master.** One row per entity: EIN, type, federal tax year, state tax year (can differ), FYE, filing responsibility (who files: CPA, in-house), signer, owners with tax year. *Check:* every entity has a federal form assigned (1120, 1120-S, 1065, 1040 Schedule C/E/F for a disregarded entity) and a CPA or preparer named.
2. **Generate federal due dates from the rule, not a template.**
   - Calendar-year 1065 and 1120-S: 15th day of the 3rd month (IRC §6072(b)) = **Mar 15, 2027 (Mon)**; §6081(b) six-month extension for years beginning after 2025. Extended 6 months via Form 7004: **Sep 15, 2027**.
   - Calendar-year 1120: 15th day of the 4th month (§6072(a)) = **Apr 15, 2027 (Thu)**; extended 6 months: **Oct 15, 2027** (§6081(b); Reg. §1.6081-3(a)). June 30 FYE C-corps: due Oct 15 for years beginning after 2025 (Pub. L. 114-41 §2006(a)(3)(B)).
   - Fiscal-year pass-throughs: 15th day of the 3rd month after FYE. Fiscal-year C-corps: 15th day of the 4th month.
   - If a date falls on a weekend or legal holiday, roll to the next business day (§7503). 2027 examples: Jan 31 is a Sunday so W-2/1099-NEC fall due **Feb 1, 2027**; Jul 31 (Sat) rolls to Aug 2; Oct 31 (Sun) rolls to Nov 1.
   *Check:* print the weekday beside every date; no date lands on a weekend.
3. **Payments, not just filings.** Extensions extend filing, not payment (Form 7004 instructions; §6651(a)(2)).
   - C-corp estimates (IRC §6655): 15th day of months 4, 6, 9, 12. 2026 installments: Apr 15, Jun 15, Sep 15, Dec 15 (§6655(c)(2); as of Dec 7, 2026 the Dec 15 installment has not passed: status "due in 8 days"). 2027: Apr 15, Jun 15, Sep 15, Dec 15.
   - **Large corporation** (taxable income >= USD 1,000,000 in any of the 3 preceding years): prior-year safe harbor only for the first installment; the shortfall moves to installment 2 (§6655(d)(2), (g)(2); Reg. §1.6655-4). Others: lesser of 100% of current-year tax or 100% of prior-year tax.
   - Owners (§6654(d)(1)(B)-(C)): 90% of current-year tax or 100% of prior-year tax (110% if prior-year AGI > USD 150,000; USD 75,000 if MFS). Q4 2026 individual estimate due **Jan 15, 2027 (Fri)**.
   - PTET payments: state-specific deadlines, many fall in 2026 (Dec 31) to deduct in 2026 (route to `ptet-salt-planning`). *Check:* each PTET state has a deadline row and an election-made status.
   *Check:* a payments table reconciles to the 13-week forecast (route amounts to `cash-flow-model-builder`).
4. **Information returns and payroll.**
   - W-2/W-3 and 1099-NEC: **Feb 1, 2027** (§6071(c); Jan 31 is a Sunday, §7503). 1099-MISC: recipients Feb 1, IRS Mar 31, 2027 (e-file, §6071(b)). Reporting threshold for payments made after 2025: **USD 2,000** (§6041(a), (h); OBBBA §70433), indexed after 2026; keep W-9 collection at the old USD 600 level as a buffer for state rules and the 2027 indexation (see `references/rates-2026.md`).
   - e-file required when the aggregate of all information returns is >= 10 (§6011(e)(5)(A)(iii); Reg. §301.6011-2(c)).
   - Form 941: last day of the month after quarter end (Q4 2026: Feb 1, 2027; Form 941 may be filed Feb 10 if all deposits were timely, Reg. §31.6071(a)-1(a)(1)). Form 940: Feb 1, 2027 (Feb 10 if all FUTA deposited, Reg. §31.6071(a)-1(c)). Form 945: Feb 1, 2027.
   - Deposits: monthly depositor by the 15th of the next month; semiweekly Wed/Fri; next-day when accumulated liability >= USD 100,000 (§6302; Reg. §31.6302-1).
5. **State overlay.** For each state: income/franchise return and extension rule, annual report, franchise tax, PTET election and payment, nonresident composite/withholding, sales tax frequency (monthly returns typically the 20th), payroll withholding and SUI frequency, unclaimed property (Nov 1 or Mar 1 typical, verify). Delaware franchise tax and annual report: Mar 1 for corporations (8 Del. C. §502(a), §504(a)). Texas franchise: May 15 (rolls to May 17, 2027 because May 15 is a Saturday) [unverified at primary source: Texas statute site blocked]. *Check:* every state row cites the state DOR page and the date it was checked.
6. **Decide extensions on a date, not at the deadline.** Decision date = due date minus 30 days. Rule: file Form 7004 for **every** pass-through unless the K-1 package was complete by Mar 1 and all owners confirmed they will not extend; always extend a C-corp whose provision is not final by Mar 15. File the 7004 by the due date; an e-filed 7004 takes minutes and costs nothing. *Check:* each extension row carries the confirmation number.
7. **BOI / Corporate Transparency Act.** Remove BOI rows for US-formed companies. Verified at primary source 2026-12-08: FinCEN's interim final rule (Mar 26, 2025, 90 FR 13688) exempted domestic companies and US persons; the final rule (RIN 1506-AB67; FR Doc 2026-16576, 91 FR 52508, published and effective Aug 14, 2026) adopts it; only entities formed under foreign law and registered to do business in a US state remain reporting companies (about 28,000 in total, about 13,000 already reported as of Dec 31, 2025). Keep one calendar row: "foreign-formed entity check" at each new entity or new state registration. Keep a row for state-level beneficial ownership laws (for example the New York LLC Transparency Act): verify scope each quarter, because those laws are separate from the federal rule. *Check:* the rows removed are listed in the change log with the source.
8. **Output the calendar and the RACI.** Columns: date | weekday | entity | jurisdiction | form/payment | amount basis | preparer | reviewer | signer | status | source rule. Add a **Next-60-days** tab sorted by date with Red (<=10 days and open), Amber (11 to 30 days), Green (>30 days or done). Export CSV and ICS (reminders at T-30, T-10, T-3). Label the calendar `proposed` until the CPA confirms. *Check:* count of rows equals count of entity-jurisdiction-form combinations in the master; spot-check 5 dates by hand.

## Decision rules & thresholds

| Condition | Rule | Authority |
|---|---|---|
| Pass-through K-1 package not final by Mar 1 | File 7004 by Mar 15 | §6081(a); Reg. §1.6081-2(a) (1065), §1.6081-3(a) (1120-S); Form 7004 |
| C-corp provision not final by Mar 15 | Extend; pay estimated balance by Apr 15 | §6081(b); §6151 |
| Corporate taxable income >= USD 1,000,000 in any of last 3 years | "Large corporation": no prior-year safe harbor after installment 1 | §6655(d)(2), (g)(2) |
| Seasonal or lumpy income | Use annualized installment method, Form 2220 Schedule A | §6655(e) |
| Owner prior-year AGI > USD 150,000 | 110% prior-year safe harbor | §6654(d)(1)(C) |
| Aggregate information returns >= 10 | Must e-file all types | Reg. §301.6011-2 |
| Payee has no W-9 by first payment | Collect before pay; 24% backup withholding on reportable payments when the TIN is missing | §3406(a)(1) |
| Payroll lookback liability <= USD 50,000 | Monthly depositor | Reg. §31.6302-1(b)(2) |
| State requires entity-level PTET election by a date inside the tax year | Calendar the election as a hard date, ahead of the federal due date | State statute; see `ptet-salt-planning` |
| Entity added or state added | Re-run steps 1 to 5 within 10 business days | Internal |

## Formulas

- **Required annual payment (C-corp, non-large)** = min(100% x current-year tax, 100% x prior-year tax). **Large:** installment 1 may use 25% of prior-year tax; installments 2 to 4 recover the shortfall.
- **Late partnership/S-corp return penalty** = penalty per owner per month x number of owners x months late (max 12). Per-owner per-month amount is set annually under §6698/§6699; USD 260 per owner per month for returns required to be filed in 2027 (Rev. Proc. 2025-32 §§4.55, 4.56; §6698(b)(1), §6699(b)(1)); USD 255 for returns filed in 2026 (Rev. Proc. 2024-40).
- **Failure to file (corporate/individual)** = 5% of unpaid tax per month, max 25%; failure to pay 0.5% per month, max 25%; in a month where both apply FTF drops to 4.5% (§6651(a),(c)).
- **Failure to deposit** = 2% (1 to 5 days late), 5% (6 to 15), 10% (16+), 15% (if not deposited by the earlier of 10 days after the first §6303 delinquency notice or a §6861/§6862/§6331(a) demand) (§6656(b)(1)).
- **Information return penalty** tiers under §6721/§6722 are inflation-indexed each year; for returns required to be filed in 2027: USD 340 general, USD 60 if corrected within 30 days, USD 130 if corrected by Aug 1; intentional disregard the greater of USD 690 or 10% (Rev. Proc. 2025-32 §§4.57-4.58).

**Worked example** [Calc], large C-corp, calendar 2026: current-year tax USD 500,000; prior-year tax USD 300,000; taxable income was USD 1.4M in 2024, so "large".

| Installment | Rule | Amount |
|---|---|---|
| 1 (Apr 15, 2026) | Prior-year safe harbor 25% x 300,000 | USD 75,000 |
| 2 (Jun 15, 2026) | 25% x 500,000 + recapture (125,000 - 75,000) | USD 175,000 |
| 3 (Sep 15, 2026) | 25% x 500,000 | USD 125,000 |
| 4 (Dec 15, 2026) | 25% x 500,000 | USD 125,000 |
| Total | 75,000 + 175,000 + 125,000 + 125,000 | **USD 500,000** |

Late-filing example: a 6-partner partnership files Form 1065 late (filed May 17 vs Mar 15, 2027: 3 months or fraction, §6698(b)): 260 x 6 x 3 = **USD 4,680** [Calc]. Rev. Proc. 84-35 can eliminate it for small partnerships (<= 10 partners, all natural persons or estates, all reported income) on a first request; route to `tax-controversy-and-risk`.

## Deliverable

1. **Verdict line:** `Calendar built for 7 entities, 14 jurisdictions, tax year 2026. Next 60 days: 9 items, 2 Red (Form 941/W-2 on Feb 1, 2027; Dec 31 PTET payment for NJ). Cash due by Apr 15, 2027: USD 412,000 [Est].` [unverified at primary source: NJ Division of Taxation site returned HTTP 403 from the agent proxy; NJ PTET payment date not confirmed]
2. **Calendar workbook** (`Tax-Calendar-TY2026.xlsx`) with tabs: Master, Calendar, Next-60, Payments (cash by month), Elections, Change log. Plus `Tax-Calendar.ics`.
3. **Extension decision memo** (one page): per entity, due date, decision date, recommendation, reason.
4. **Open items:** entities or states with data missing; BOI/state transparency status; rates marked "verify".
5. All files labeled `proposed`; nothing is filed, paid or signed by this skill.

House style applies: currency, units and period on every figure; [Data]/[Calc]/[Est]; conclusion first.

## Red flags

- A partnership or S-corp with no extension and no K-1s by Mar 8.
- A new state with payroll or sales but no registration row.
- PTET election lapsed in a state with a pre-year-end election deadline.
- Dates computed once, then copied forward without the weekend roll or FYE change.
- Estimated payments made at the extended due date of a return rather than the quarterly dates.
- 1099 vendor W-9s missing for payees paid more than USD 600.
- A foreign-formed entity assumed to be exempt from BOI because "BOI is gone".
- Calendar owned by one person with no reviewer.

## Common mistakes

- Treating an extension as an extension to pay.
- Applying the 15th-of-the-3rd-month rule to a C-corp, or the 4th-month rule to a pass-through.
- Forgetting that state due dates can differ from federal (e.g., fiscal-year or composite filers) and that some states do not accept the federal extension automatically.
- Missing the Jan 15 owner Q4 estimate because it falls after the entity's year-end work.
- Dropping the USD 600 W-9 collection once the federal threshold moves to USD 2,000: several states keep their own thresholds (verify the state list).
- Removing every "ownership reporting" row, including state laws and the foreign-entity check.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Each December | Roll forward to next 12 months; update `references/rates-2026.md` values | Controller prepares; CFO approves |
| On any entity, state, or FYE change | Re-run steps 1 to 5 | Controller; CPA confirms |
| Monthly (BD3) | Refresh Next-60 view and cash table | Controller |
| T-30 before each return | Extension decision | CFO decides; CPA files |
| Quarterly | Verify state transparency laws and rate table | CFO |

## Sources

- IRC §6041, §6050W(e), §6072, §6081, §6151, §6302, §6651, §6654, §6655, §6656, §6698, §6699, §6721, §6722, §7503; Reg. §1.6655-4, §31.6302-1, §301.6011-2; P.L. 119-21 §§70432-70433; Rev. Proc. 2025-32 §§4.52, 4.55-4.58; Rev. Proc. 2024-40.
- FinCEN BOI final rule: 91 FR 52508 (Aug 14, 2026), FR Doc 2026-16576. Verified at primary source 2026-12-08.
- Research: `research/02-tax.md` §2.1. Verify every date against irs.gov and the state DOR page on the date of use.
