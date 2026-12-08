---
name: business-return-prep-package
description: >-
  Builds the tax-year 2026 return prep package for Form 1120, 1120-S and 1065 entities: due date and extension plan
  (Form 7004), trial-balance-to-return mapping, K-1 production and review (basis, at-risk, passive and Section 199A
  statements), K-2/K-3 applicability and the domestic filing exception, centralized-audit election-out check,
  corporate estimated tax and Form 2220, late-filing penalty exposure (Sections 6651, 6698, 6699) and the CPA
  handoff checklist. Use when a user says "prep the 1120-S", "1065 package", "K-1s", "extension", "K-2 K-3",
  "late filing penalty", "estimated tax penalty", "what does the CPA need". Not for the book-to-tax bridge (year-end-tax-close), the
  deadline calendar (tax-compliance-calendar), 1099/W-2 (information-returns-1099-w2) or owner 1040 effects (owner-1040-integration).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, year-end-tax-close, tax-compliance-calendar, entity-selection-conversion, close:close, small-business:tax-prep]
  feeds: [owner-1040-integration, tax-compliance-calendar, income-tax-provision, tax-controversy-and-risk, ptet-salt-planning, qbi-199a-planning, deliverable-tieout-review]
---

# Business Return Prep Package

Produces the package that lets the outside CPA prepare and file the 2026 Form 1120, 1120-S or 1065 without a second data request: a dated filing and extension plan, a trial-balance-to-return map that ties to the closed books, K-1 data and flags for every owner, the K-2/K-3 and election-out determinations, the corporate estimated-tax position, a quantified late-filing exposure, and a review checklist. Audience: the CPA (who signs and files), the CFO (who approves positions and extensions) and the owners (who receive K-1s). Runs after `year-end-tax-close` has produced the book-to-tax bridge.

Governing principle: **a return is a tie-out, not a data entry task.** Every return line traces to a closed ledger balance or a documented book-to-tax adjustment; every K-1 ties to the capital and basis records; every extension is decided on a date and paid on the return due date, because the extension moves the filing date, not the payment date. Parameters and statute pinpoints are in `references/parameters-2026.md`; the mapping and K-1 checklists are in `references/mapping-and-k1-checklists.md`.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to return preparation. Lenses firing by default: tax (this skill is the tax lens, so bullets state the cash and control consequence of each filing choice), cash, risk, people.

- **An extension moves the filing, not the cash.** Decide the extension on the date the ledger will be final, but state the entity-level payment (C corporation) or the owners' estimate (pass-through) by the original due date; a late K-1 estimate makes owners underpay their own 1040 installments. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#what-about-cashflow-wac-question-and-cashflow-culture-drivers); [FW](../../resources/secret-cfo/FRAMEWORKS.md#owner-distributions-that-outrun-cash))
- **K-1 income is a cash call on the entity.** Owners owe tax on income the entity keeps; before K-1s are issued, compare each owner's tax on K-1 income with the planned distributions, and flag the shortfall to `distributions-and-payout-policy` while there is still time to fund it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#owner-distributions-that-outrun-cash))
- **Size late-filing risk as a chain.** A late partnership or S corporation return delays every owner's 1040, state PTET filings and any lender covenant that requires returns; quantify exposure per owner per month and rank entities by it before deciding which gets the staff week. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing))
- **Every position has a named approver; the default is the extension.** Flags on basis, at-risk and K-2/K-3 each carry the person who approves the position, and a flag unresolved at the extension decision date moves to the extended filing, not to a guess on the original. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules); [FW](../../resources/secret-cfo/FRAMEWORKS.md#delegation-of-authority-doa-and-board-decision-hygiene))
- **The return is where elections become one-way.** List each election and deadline the return carries before the CPA starts, and get the owner or entity decision on each before filing, while a late election or an amended return can still be avoided; unresolved entity-type or election questions route to `entity-selection-conversion`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))

## When to use / when not

| Use | Route instead |
|---|---|
| Plan and prepare the 2026 1120 / 1120-S / 1065 package | Book-to-tax bridge, M-1/M-3, §163(j), tax adjusting entries → `year-end-tax-close` |
| Decide the extension, compute late-filing exposure | Full dated calendar for all entities and states → `tax-compliance-calendar` |
| Produce and review K-1s, K-2/K-3 decision | How K-1 items hit the owner's 1040 → `owner-1040-integration` |
| Corporate estimated tax and Form 2220 | Tax provision and ETR → `income-tax-provision` |
| §199A statements on K-1s | QBI optimization → `qbi-199a-planning` |
| PTET election and payments | → `ptet-salt-planning` |
| Notice, penalty abatement, reasonable cause letter | → `tax-controversy-and-risk` |
| 1099, W-2, W-9 | → `information-returns-1099-w2` |
| Entity choice or S election | → `entity-selection-conversion` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Closed 2026 trial balance (post-close, with account numbers) and GL detail | QBO / NetSuite / Xero | Yes | STOP. Prep starts from a closed ledger. |
| Year-end tax close package: tax adjusting entries, M-1/M-3 bridge, depreciation register | `year-end-tax-close` | Yes | STOP for the return map; list as "bridge not available". |
| Entity facts: form type, EIN, state of formation, tax year-end, S election date (Form 2553 acceptance letter), prior-year return | CPA, IRS letters | Yes | Ask; never infer the election status. |
| Owner register: name, TIN, type (individual, trust, entity, nonresident), ownership % by day, capital contributions and distributions, special allocations | Cap table, operating agreement, Carta | Yes for pass-throughs | STOP for K-1s. Missing TIN is missing, not zero. |
| Prior-year K-1s, ending tax-basis capital (partnership) and stock and debt basis (S corp) | CPA, owner records | Yes for basis review | List basis as "not reviewed"; do not carry forward book capital. |
| Prior-year taxable income by year (3 years) and prior-year tax | Filed returns | Yes for estimated tax | Treat as large-corporation exposure until proven otherwise. |
| Foreign activity: foreign partners or shareholders, foreign income or taxes, foreign subsidiaries or accounts | Owner questionnaire, AP, bank | Yes | Ask; blank means unknown, not "none". |
| 2026 estimated tax payments made (date, amount, entity) | Bank, EFTPS | Yes for 1120 | Treat as not paid. |

## Procedure

**Model routing:** Steps 2, 3 and 7 (due-date computation, trial-balance mapping, penalty arithmetic) are mechanical: Haiku subagent or script writing to disk. Steps 1, 4, 5, 6 and 8 need judgment (elections, K-1 flags, exception tests, positions) and stay with the top model. Nothing is filed, elected or paid without CFO approval; every output is labeled `proposed`.

1. **Confirm the return type and tax year.** C corporation = Form 1120; S corporation = Form 1120-S (only if the election is effective); partnership or multi-member LLC taxed as a partnership = Form 1065. *Check:* election letter on file; entity classification matches `client-context-setup`.
2. **Compute the filing and extension dates** (calendar-year 2026 returns) [Calc]:

   | Return | Due date (statute) | Extended due date | Basis |
   |---|---|---|---|
   | 1065 | **Mar 15, 2027 (Mon)**: 15th day of the 3rd month | **Sep 15, 2027 (Wed)** | §6072(b); Reg. §1.6081-2(a) |
   | 1120-S | **Mar 15, 2027 (Mon)** | **Sep 15, 2027 (Wed)** | §6072(b); §6081(b); Reg. §1.6081-3(a) |
   | 1120 | **Apr 15, 2027 (Thu)**: 15th day of the 4th month | **Oct 15, 2027 (Fri)** (6 months; was 5 months for years beginning before 2026) | §6072(a); §6081(b) |

   A due date on a Saturday, Sunday or legal holiday moves to the next business day (§7503), including the extended date. File **Form 7004** on or before the return due date; the extension is automatic if the form is complete and filed on time. **Form 7004 does not extend the time to pay**: the corporation must remit the estimated unpaid tax by the original due date (Form 7004 instructions, "Payment of Tax"; Reg. §1.6081-3(b)). *Check:* every entity has a status of `file on time` or `7004 proposed, decision date <due date minus 30 days>`; the balance-due estimate is attached to the 1120 extension.
3. **Map the trial balance to the return.** Start from the closed trial balance; add the tax adjusting entries from `year-end-tax-close`; map each account to a return line group using the template in `references/mapping-and-k1-checklists.md` (gross receipts and COGS with Form 1125-A, officer compensation with Form 1125-E, deductions, Schedule L balance sheet, M-2 or AAA). Tax-basis income per the map must equal book net income plus the documented M-1/M-3 adjustments. *Check:* unmapped balance = USD 0.00; Schedule L total assets = balance sheet total assets; any difference is listed with date, amount and next step, never plugged.
4. **Produce and review the K-1 set** (1065 and 1120-S).
   - **Timing.** The partnership furnishes each partner a K-1 on or before the day the return was required to be filed (§6031(b)); the S corporation furnishes each shareholder a copy on or before the day the return was filed (§6037(b)). The Form 1065 instructions measure the partnership date as "on or before the due date (including extensions)". *Check:* K-1 delivery date logged per owner.
   - **Capital and basis data.** Partnership K-1 Item L must report capital on the **tax-basis method**; Item L is not required if the partnership answers "Yes" to Schedule B question 4 (all four small-partnership conditions). The partner's adjusted basis is a different number (it includes liabilities); the K-1 capital account cannot be used to figure outside basis (Schedule K-1 (1065) instructions). S-corporation shareholders compute stock and debt basis on **Form 7203**, required if they claim a loss, receive a non-dividend distribution, dispose of stock or receive a loan repayment (Form 7203 instructions).
   - **Loss limitation flags.** Order of limits on every loss K-1: (1) basis (§704(d) partnership; §1366(d) S corporation), (2) at-risk (§465, Form 6198), (3) passive (§469, Form 8582), then §461(l) at the owner level (see `owner-1040-integration`). Flag every K-1 with a current-year loss, a prior suspended loss, a distribution above basis, or debt-financed distributions. *Check:* each flagged owner has a basis worksheet or a "basis not available" note; the CPA never receives a loss K-1 without the flag.
   - **§199A statement.** Partnership: K-1 Box 20 code Z; S corporation: K-1 Box 17 code V. The entity supplies QBI, W-2 wages, UBIA of qualified property, SSTB status and qualified REIT dividends and PTP income per trade or business (K-1 instructions). Route optimization to `qbi-199a-planning`. *Check:* SSTB determination documented per trade or business.
   - **Self-employment earnings.** Partnership Box 14 code A for general partners and for limited partners only to the extent of guaranteed payments for services (§1402(a)(13)); S corporation K-1 income carries no SE tax (route owner pay to `s-corp-owner-compensation`).
5. **K-2/K-3 determination** (per entity, per year; 2025 instructions are the latest published). Schedules K-2 and K-3 are required if the entity has items relevant to its owners' international tax or withholding obligations. Test the exceptions in this order:
   - **Domestic filing exception** (1065): all four criteria met: (1) no foreign activity, or only passive-category foreign income with not more than USD 300 of creditable foreign tax shown on a payee statement; (2) all direct partners are U.S. citizens or resident individuals, domestic decedents' estates or domestic grantor trusts (and similar listed owners); (3) the partnership notifies partners, no later than K-1 delivery, that they will not receive a K-3 unless they request it; (4) no partner requests a K-3 by the "1-month date" (1 month before the partnership files). A request after that date still requires issuing the K-3 within 1 month of the request. The 1120-S has the parallel exception.
   - **Small entity exception:** 1065 Schedule B question 4 "Yes" (receipts < USD 250,000, assets < USD 1,000,000, K-1s filed and furnished on time, no Schedule M-3); 1120-S Schedule B question 11 "Yes" (receipts < USD 250,000 and assets < USD 250,000), with the same partner notification.
   - *Check:* the file holds the owner questionnaire, the four-criterion worksheet, the notification text, and the log of K-3 requests with dates.
6. **Centralized partnership audit regime** (1065). Eligible partnerships furnishing **100 or fewer** K-1s whose partners are all individuals, C corporations, foreign entities treated as C corporations, S corporations or estates of deceased partners may elect out, on a **timely filed return** including extensions (§6221(b)(1); Reg. §301.6221(b)-1). A partnership with a partnership or trust owner cannot elect out; designate the partnership representative. *Check:* election-out status recorded with the eligibility test; the owner list includes the S-corporation shareholder count for any S-corporation partner (statements count toward the 100).
7. **Estimated tax (C corporations; S corporations for the §1374/§1375 taxes) and Form 2220.**
   - Four installments of 25% of the required annual payment, due Apr 15, Jun 15, Sep 15 and Dec 15 (calendar-year) (§6655(c), (d)(1)(A)). The required annual payment is the lesser of 100% of current-year tax or 100% of prior-year tax (§6655(d)(1)(B)). **Large corporations** (taxable income of USD 1,000,000 or more in any of the 3 preceding years) may use prior-year tax only for the first installment, and the shortfall is recaptured in the second installment (§6655(d)(2), (g)(2)). No addition to tax if the tax shown is under USD 500 (§6655(f)). The annualized income and adjusted seasonal installment methods are in §6655(e).
   - The penalty is computed on Form 2220; the corporation need not file it unless Part I line 3 is USD 500 or more and it uses the annualized or seasonal method or is a large corporation using prior-year tax for installment 1 (Form 2220 instructions, "Who Must File").
   - *Check:* 2026 payments by date versus installments due; the Dec 15, 2026 installment is a live action item as of this skill's date.
8. **Penalty exposure and handoff.** Compute late-filing exposure (see Formulas), then assemble the package from `references/mapping-and-k1-checklists.md` and send it to the CPA with the open-items list. *Check:* the CPA confirms receipt; the CFO clears CPA questions within 3 business days; the e-file signature authorization is `proposed` until signed by the officer or partner.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Closed ledger not final by Feb 15, 2027 (pass-through) | Propose Form 7004 by Mar 15; pay no tax at the entity level for 1065 or 1120-S, but give owners an estimate for their own 1040 payments (see `owner-1040-integration`) |
| C-corp provision or return not final by Apr 15, 2027 | File Form 7004 and **pay the estimated balance by Apr 15, 2027** |
| Partnership or S corporation files after the due date, no reasonable cause | Penalty per owner per month (fraction counts), max 12 months (§6698(a); §6699(a)) |
| Partnership has 10 or fewer partners, all natural persons or estates | Reasonable-cause relief under Rev. Proc. 84-35 if every partner reported their share on a timely return [unverified at primary source: Rev. Proc. 84-35 text not retrievable; its continued application is confirmed in IRS Chief Counsel PMTA 2020-01, which may not be cited as precedent] |
| Entity has 10 or more returns of any covered type in the calendar year | E-file is mandatory (Reg. §301.6011-5 for 1120, §301.6037-2 for 1120-S, §301.6011-3 for 1065) |
| Partnership has more than 100 partners during the year | E-file Form 1065 regardless of the 10-return count (Reg. §301.6011-3(a)(1)(ii)) |
| Any K-1 with a loss, suspended loss or distribution above basis | Basis worksheet before issuing; flag at-risk and passive |
| Any foreign partner, foreign income or foreign tax | Run the K-2/K-3 test; do not assume the exception |
| C-corp prior-year taxable income at or above USD 1,000,000 in any of the 3 prior years | Large corporation: prior-year safe harbor for installment 1 only |
| Estimated payments below required installment | Compute Form 2220 before filing; propose annualized method if income is back-loaded |

## Formulas

- **Late-filing penalty, partnership** = USD 260 × number of persons who were partners during any part of the year × months late (each month or fraction counts; maximum 12) for returns required to be filed in 2027 (§6698(b); Rev. Proc. 2025-32 §4.55). **S corporation** = USD 260 × shareholders during any part of the year × months late (§6699(b); §4.56).
- **Late-filing addition to tax, C corporation** = 5% of the tax required to be shown per month or fraction, up to 25%; when the return is filed more than 60 days after its due date (with extensions) the addition is not less than the lesser of USD 535 or 100% of the tax, for returns due in 2027 (§6651(a)(1); Rev. Proc. 2025-32 §4.52). Failure-to-pay is 0.5% per month, up to 25% (§6651(a)(2)).
- **Required installment** = 25% × required annual payment; large-corporation installment 2 = 25% × current-year tax + (25% × current-year tax − installment 1 paid on the prior-year basis).

**Worked example 1** [Calc]: 5-partner 1065 for 2026, no extension, filed Jun 20, 2027 (due Mar 15, 2027). Months late = 3 full months + a fraction = 4. Penalty = USD 260 × 5 × 4 = **USD 5,200**; the cap is USD 260 × 5 × 12 = USD 15,600. With a timely Form 7004 the return is due Sep 15, 2027 and the exposure is USD 0.

**Worked example 2** [Calc]: C corporation, 2026 tax estimated at USD 300,000, 2025 taxable income USD 1,200,000 and 2025 tax USD 252,000 (21%), so it is a large corporation. Required annual payment = USD 300,000; installment 1 (Apr 15, 2026) may use the prior year: 25% × 252,000 = USD 63,000. Installment 2 (Jun 15, 2026) = 25% × 300,000 + (75,000 − 63,000) = **USD 87,000**; installments 3 and 4 = USD 75,000 each; total USD 300,000. A corporation that was not large would owe 25% × 252,000 = USD 63,000 four times (USD 252,000), the lesser of the two bases.

## Deliverable

1. **Verdict line:** `1120-S, 2026: extension to Sep 15, 2027 proposed (ledger not final); 4 of 4 K-1s drafted, 2 flagged (basis, at-risk); K-2/K-3 domestic filing exception met; exposure if filed after Mar 15, 2027 with no extension: USD 1,040 per month (USD 260 x 4 shareholders), max USD 12,480.`
2. **Filing and extension plan:** table by entity: due date, extended date, 7004 decision date, payment due, status `proposed`.
3. **Trial-balance-to-return map:** account → return line group → amount; unmapped = 0; tie to Schedule L.
4. **K-1 register:** owner, TIN status, ownership % by day, K-1 amounts, basis, at-risk, passive, §199A, SE, flags, delivery date.
5. **K-2/K-3 and election-out memo:** criteria results with evidence.
6. **Estimated tax schedule and Form 2220 position** (C corporation).
7. **Penalty exposure table** and **CPA handoff checklist** (from `references/mapping-and-k1-checklists.md`).
8. **Not checked** list (states, 2026 form versions, items awaiting owner data).

## Red flags

- Tax-basis capital on the K-1 equals book capital to the dollar, or Item L is blank with no Schedule B question 4 support.
- A partner or shareholder with distributions above the prior-year ending basis and no gain computed.
- S-corp K-1 losses issued with no Form 7203 and no debt-basis support.
- A foreign owner, foreign bank account or foreign subsidiary and no K-2/K-3 determination.
- Extension filed but no payment for a C corporation with a balance due.
- Estimated payments made on the prior-year basis for all four installments by a corporation with USD 1,000,000 or more of taxable income in a testing year.
- S election effective date not supported by the IRS acceptance letter.
- Return total assets or retained earnings that do not tie to the closed balance sheet.
- K-1 delivery after the extended due date.

## Common mistakes

- Treating the Form 7004 as an extension of time to pay.
- Using 5 months for a 2026 C-corporation extension; it is 6 months for years beginning after 2025 (§6081(b)).
- Counting late-filing months from the extended date but forgetting that any fraction of a month counts as a full month.
- Counting only current partners for the §6698 penalty; every person who was a partner during any part of the year counts.
- Using the K-1 capital account as outside basis.
- Assuming the K-2/K-3 domestic filing exception without sending the notification with the K-1.
- Electing out of the centralized audit regime on an untimely return, or with an ineligible partner.
- Waiting for the CPA to ask for the owner register.
- Carrying 2025 Schedule B or K-2/K-3 answers forward without refreshing the owner questionnaire.

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Dec 15, 2026 | 4th corporate estimated installment | Controller; CFO approves |
| Jan 2027 | Owner questionnaire (foreign activity, TIN, basis updates) | Controller |
| Feb 15, 2027 | Package to CPA (pass-throughs) | Controller; CFO signs off |
| Mar 1, 2027 | Extension decision for 1065 and 1120-S | CFO |
| Mar 15, 2027 | 1065 / 1120-S filed or Form 7004 filed | CPA files; CFO approves |
| Apr 15, 2027 | 1120 filed or Form 7004 filed; balance due paid | CPA; CFO |
| Sep 15, 2027 / Oct 15, 2027 | Extended deadlines | CPA |

## Sources

- IRC §§6031(b), 6037(b), 6072(a)-(b), 6081(a)-(b), 6221(b), 6651(a), 6655(c)-(g), 6698, 6699, 7503; §§465, 469, 704(d), 1366(d), 1402(a)(13); Reg. §§1.6081-2, 1.6081-3, 301.6011-3, 301.6011-5, 301.6037-2, 301.6221(b)-1. US Code release point 119-154 (2026-12-02); eCFR as of 2026-12-01.
- Rev. Proc. 2025-32 §§4.52, 4.55, 4.56 (USD 535; USD 260; USD 260 for returns required to be filed in 2027).
- IRS instructions: Form 7004 (Rev. 12-2025); Form 2220 (2025); Form 1065 and Schedule K-1 (1065) (2025); Form 1120-S and Schedule K-1 (1120-S) (2025); Instructions for Schedules K-2 and K-3 (Form 1065) and (Form 1120-S) (2025); Form 7203 (Rev. 12-2022). 2026 versions were not published at 2026-12-08: re-verify line references when released.
- IRS Chief Counsel PMTA 2020-01 (Rev. Proc. 84-35 continues to apply); non-precedential.
- P.L. 119-21 (OBBBA) text.
- `references/parameters-2026.md`; `references/mapping-and-k1-checklists.md`.
