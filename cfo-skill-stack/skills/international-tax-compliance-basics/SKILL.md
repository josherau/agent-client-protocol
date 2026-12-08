---
name: international-tax-compliance-basics
description: >-
  Builds the information-return and withholding control set for a US company with foreign subsidiaries, foreign owners
  or foreign payees: a form-trigger matrix (Forms 5471, 5472, 8865, 8858, 926), a penalty exposure estimate for late
  or missing forms, FBAR (FinCEN 114) and Form 8938 screening, outbound withholding (sections 1441, 1442, 1471; Forms
  W-8, 1042, 1042-S), section 1446(f) on foreign partners, and a short note on the post-OBBBA GILTI and FDII rules (now
  NCTI and FDDEI), plus an IC-DISC screen for pass-through exporters. Use when a user says "foreign subsidiary", "Form 5472", "5471", "FBAR", "foreign bank account",
  "pay a foreign contractor", "W-8BEN", "1042-S", "withholding on royalties", "GILTI", "FDII", "IC-DISC", "export sales". Not for transfer pricing
  (intercompany-transfer-pricing), state nexus, or full international structuring (ma-tax-structuring).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, tax-compliance-calendar, intercompany-transfer-pricing, entity-governance-calendar, payroll-tax-compliance]
  feeds: [tax-compliance-calendar, year-end-tax-close, ma-tax-structuring, tax-controversy-and-risk, quality-of-earnings, exit-readiness-program]
---

# International Tax Compliance Basics

Produces, per entity group: (1) a form-trigger matrix showing which international information returns apply, who files, and the due date; (2) a foreign-account screen for FBAR and Form 8938; (3) an outbound-payment withholding decision log (payee, payment type, source, treaty claim, documentation, rate, deposit and reporting); and (4) a penalty exposure estimate if anything is late. Audience: the CFO (exposure), the controller (the data), and the outside CPA, who signs the returns. This skill is a compliance screen, not structuring advice.

Governing principle: **international information returns carry flat penalties that do not depend on any tax being owed, and the assessment period stays open until the form is filed.** A zero-tax foreign subsidiary can cost USD 10,000 a year per form; a foreign-owned US entity can cost USD 25,000 per form. Withholding is the opposite: the payer is liable for tax it failed to withhold. Every figure below was read at the code, regulation or form instruction and is cited; anything not read is tagged [unverified at primary source: reason].

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to international filings. The skill is the tax lens, so the bullets give the cash and value consequence of missed forms; no pricing bullet.

- **Penalty exposure is cash that owes no tax.** The flat per-form penalties accrue even when no tax is due, so size the exposure from the form inventory first (entities times years) and rank the cure by penalty size and statute-of-limitations effect, not by tax at stake. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition); [FW](../../resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging))
- **An open statute is a deal and financing liability.** A year whose forms were never filed stays open, so a buyer or lender prices the exposure or asks for an escrow; put it in the diligence schedule before they find it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging); [FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda))
- **Withholding is the payer's cash.** An undocumented foreign payee costs the payer the statutory withholding whether or not it was taken, so the W-8 collection gate before first payment is the cheapest control; treat a foreign contractor onboarding like a vendor-master change. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response); [FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules))
- **Materiality is the form, not the dollars.** A zero-income foreign subsidiary can carry a filing obligation larger than its income; use a trigger matrix per entity and owner rather than judging by size, and escalate any ownership change that creates a new category. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target))
- **Second-order: a restructuring creates new filings.** Adding a foreign entity, moving IP or accepting a foreign investor changes the trigger matrix; route the structure question to `ma-tax-structuring` or `entity-selection-conversion` before the transfer. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition); [FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **One named owner per form and per payee class.** Without an owner, the form is found at the next audit or sale; assign the filer, the approver and the due date in the compliance calendar. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid))

## When to use / when not

| Use | Route instead |
|---|---|
| US company owns 10% or more of a foreign corporation, foreign partnership or foreign disregarded entity | Pricing the intercompany flows → `intercompany-transfer-pricing` (it scopes Forms 5471 and 5472 out) |
| US entity at least 25% foreign-owned, including a single-member LLC owned by a foreign person | Choice of entity, check-the-box planning, repatriation → `ma-tax-structuring` |
| Foreign bank, brokerage or other financial accounts, or signature authority over them | Individual-only items (personal expatriation, gift and estate) → `claude-for-financial-advisors:estate-and-tax-brief` |
| Payments to non-US vendors, contractors, licensors, lenders, or sales of partnership interests by foreign persons | Domestic 1099 reporting and backup withholding → `payroll-tax-compliance` |
| Notice or penalty letter on any form above | Abatement, reasonable cause → `tax-controversy-and-risk` |
| Calendar roll-in of the dates below | `tax-compliance-calendar` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Legal-entity chart with ownership percentages (vote and value), country, tax classification (corporation, partnership, disregarded), and any check-the-box elections | Client context, entity-governance-calendar | Yes | STOP. Every trigger turns on ownership and classification. |
| Owners of the US entities, including indirect and constructive owners, with their country of residence | Cap table, shareholder agreements | Yes for 5472 | Ask. Treat any unidentified holder as possibly foreign until cleared. |
| List of foreign financial accounts with maximum value in the year, in USD | Treasury, bank portals | Yes for FBAR | Ask treasury. Do not estimate; the test is the aggregate value at any time in the year. |
| Vendor and customer master with country, tax ID, W-8 or W-9 on file, payment type | AP and AR subledgers | Yes for withholding | List payees with no form and treat as non-exempt until documented. |
| Transfers of cash or property to foreign corporations in the year | Treasury, legal | Yes for Form 926 | Ask legal. |
| Prior-year forms filed, and any late-filing history | Prior returns | No | Assume nothing was filed; test the open years. |

Intake (ask these first):
1. Which foreign entities do we own, and at what percentage by vote and by value?
2. Does any foreign person own 25% or more of any US entity we file for, directly or through others?
3. Which foreign bank, brokerage or custody accounts do we or our officers control, and what was the highest balance in USD?
4. Which non-US payees did we pay, for what, and do we hold a signed W-8 or W-9 for each?
5. Did we move cash or property into a foreign corporation this year?

## Procedure

Model routing: classification, trigger testing and exposure arithmetic are rule-bound, so use a fast model with the Formulas section; use the strongest model only for treaty-position drafts, reasonable-cause narratives and any conflict between a statute and its regulation. All outputs are drafts for the CPA; nothing is filed or paid without human approval.

1. **Build the ownership map.** For each foreign entity list the US owners and percentages by vote and value; for each US entity list foreign owners. Classify each foreign entity as corporation, partnership or disregarded entity (DE). A foreign eligible entity defaults to a partnership if it has two or more members and at least one lacks limited liability, an association if all members have limited liability, and disregarded if it has a single owner without limited liability (Reg. §301.7701-3(b)(2)(i)). *Check:* every entity has a classification and the ownership percentages sum to 100% by vote and by value.
2. **Test the Form 5471 triggers.** Form 5471 is filed by Category 1 to 5 filers. Category 5 is a US shareholder of a controlled foreign corporation (CFC). A US shareholder owns, directly, indirectly or constructively, 10% or more of the vote or value of a CFC, and a CFC is a foreign corporation more than 50% owned by US shareholders by vote or value on any day of the year (Form 5471 instructions, Category 5). Category 4 covers a US person who controls a foreign corporation (more than 50% of vote or value) during the year. *Check:* each foreign corporation is tagged with its categories or marked "no filing" with the reason.
3. **Test Forms 8865 and 8858.** Form 8865 is the foreign-partnership analogue (Categories 1 to 4); Form 8858 covers a foreign disregarded entity (FDE) or foreign branch (FB); a Category 1 filer is a US person that is directly a tax owner of an FDE or operates an FB (Form 8858 instructions, Rev. 12-2024), and further categories pick up indirect owners and certain Form 5471 and Form 8865 filers. *Check:* each foreign partnership and each foreign DE is on a form or has a documented exemption.
4. **Test Form 5472 (the foreign-owned US entity).** A reporting corporation is a domestic corporation that is 25% foreign-owned, or a foreign corporation engaged in a US trade or business; Reg. §1.6038A-1(c)(2)-(3). A domestic DE wholly owned by a foreign person is treated as a domestic corporation for this purpose (Reg. §1.6038A-1(c)(1)). Form 5472 is filed with the reporting corporation's income tax return by its due date including extensions (Reg. §1.6038A-2(d)). For a DE treated as a corporation under Reg. §301.7701-2(c)(2)(vi), the regulation leaves time and manner to the Commissioner, and the Form 5472 instructions require a pro forma Form 1120 with the 5472 attached by the Form 1120 due date including extensions; Form 7004 extends it. *Check:* each US entity has the foreign-owner test result recorded, and each reportable transaction with a related party is listed.
5. **Test Form 926 (transfers to foreign corporations).** A US transferor reports a transfer of property to a foreign corporation in a section 351 or 361 exchange. A cash-only transfer is reportable only if the transferor holds at least 10% of the foreign corporation after the transfer, or if cash transferred in the 12 months ending on the transfer date exceeds USD 100,000 (Reg. §1.6038B-1(b)(3); Form 926 instructions). *Check:* each foreign capital contribution is tested against both limbs.
6. **Screen FBAR (FinCEN 114).** A US person with a financial interest in, or signature or other authority over, foreign financial accounts files if the aggregate value exceeds USD 10,000 at any time in the year (31 USC 5314; 31 CFR 1010.350(a) for who files; 31 CFR 1010.306(c) and FinCEN's FBAR page for the USD 10,000 threshold). The aggregate test counts all accounts together. *Check:* the account list shows each account's highest USD balance in the year and the aggregate, and flags the company, subsidiaries and officers with authority separately.
7. **Screen Form 8938.** Individuals with specified foreign financial assets above the threshold attach Form 8938 to the return (IRC §6038D); the threshold for an unmarried domestic individual is USD 50,000 at year end or USD 75,000 at any time (Reg. §1.6038D-2(a)). This is an individual-return item; flag it to the owners and route to the CPA. *Check:* each US-resident officer with a foreign account is told, in writing, that Form 8938 may apply.
8. **Classify each outbound payment.** For each non-US payee decide: (a) US-source fixed or determinable annual or periodic (FDAP) income, which is subject to 30% withholding at source (§1441(a) for non-corporate payees, §1442(a) for foreign corporations); (b) foreign-source, which is not (§862(a)(3): compensation for services performed outside the US is foreign-source); or (c) effectively connected income, which is reported by the payee on its own return and documented by a W-8ECI. *Check:* each payment line has a source determination and a payment-type label (services where performed, royalty where used, interest by payer, rent by property location).
9. **Collect the right form from every foreign payee before the first payment.** A US person gets a Form W-9; a foreign person gets the matching Form W-8 (BEN, BEN-E, ECI, EXP or IMY). A W-8 certificate stays valid until the last day of the third calendar year after the year it was signed (Reg. §1.1441-1(e)(4)(ii)(A)); log the expiry date at collection. *Check:* no payee shows "form not on file" in the withholding register.
10. **Withhold, deposit and report.** Withhold the statutory 30% unless a treaty rate or exemption is documented on the W-8. Report on Form 1042-S per payee and file Form 1042 as the annual return; both are due March 15 of the following year (Reg. §1.1461-1(b)-(c)). Form 8809 gives an automatic 30-day extension for Forms 1042-S. A filer with 10 or more information returns of all types must e-file (Reg. §301.6011-2(c)(1) and Form 1042-S instructions). *Check:* the Form 1042-S total ties to the withholding general ledger account, payee by payee.
11. **Test section 1446(f) on any transfer of a partnership interest by a foreign person.** The buyer must withhold 10% of the amount realized unless an exception applies (§1446(f)(1); Reg. §1.1446(f)-2(a)). A Form W-9 from the seller serves as a certification of non-foreign status (Reg. §1.1446(f)-2(b)(2)). Separately, a partnership with foreign partners withholds on effectively connected income at the highest §1 or §11(b) rate (§1446(b)(2)). *Check:* every sale of a partnership interest in the deal log carries a seller certification.
12. **Estimate penalty exposure** with the Formulas section for every missing or late form, then recommend the cure path (late filing with a reasonable-cause statement, or a delinquent-submission procedure agreed with the CPA). *Check:* exposure is shown per form, per entity, per year, in USD, with the statutory source of each cell.
13. **Hand off.** Roll due dates into `tax-compliance-calendar`; roll open exposure into `tax-controversy-and-risk` and the diligence schedule for `quality-of-earnings`. *Check:* the calendar shows each form with owner and date.

## Decision rules & thresholds

Every figure is in US dollars per the stated period. "Statute" means the Internal Revenue Code text or Title 31 text; "inflation table" means the annual 31 CFR 1010.821 adjustment.

| Rule | Value | Source |
|---|---|---|
| Form 5471 failure (§6038): initial penalty | USD 10,000 per annual accounting period per foreign corporation | §6038(b)(1) |
| Form 5471 continuation | USD 10,000 per 30-day period after 90 days from IRS notice, capped at USD 50,000 | §6038(b)(2) |
| Foreign tax credit reduction for §6038 failure | 10%, plus 5% per 3 months after 90 days from notice | §6038(c) |
| Form 8865, Form 8858 | Same §6038 penalty family; read the form's own penalty paragraph | Form 8865 and 8858 instructions |
| Form 5472 failure (§6038A): initial penalty | USD 25,000 per form per year | §6038A(d)(1) |
| Form 5472 continuation | USD 25,000 per 30-day period after 90 days from notice, no cap | §6038A(d)(2) |
| §6038A penalty amount before 2018 | USD 10,000 (raised to USD 25,000 by P.L. 115-97 §14401(b)(2)) | Statute and the Act |
| Form 926 failure (§6038B) | 10% of the fair market value of the property transferred, capped at USD 100,000 unless intentional disregard | §6038B(c) |
| Forms 5471 acquisition and disposition failures (§6046, §6046A) | USD 10,000 per failure, continuation up to USD 50,000 | §6679(a) |
| Form 8938 failure (§6038D) | USD 10,000, continuation up to USD 50,000 | §6038D(d) |
| Open assessment period | Stays open until 3 years after the required information is furnished | §6501(c)(8) |
| FBAR filing threshold | Aggregate value above USD 10,000 at any time in the year | 31 CFR 1010.306(c); FinCEN FBAR page |
| FBAR non-willful penalty, statute | USD 10,000 | 31 USC 5321(a)(5)(B)(i) |
| FBAR non-willful penalty, after inflation adjustment | USD 16,536 for penalties assessed on or after Jan 17, 2025 | 31 CFR 1010.821 |
| FBAR willful penalty, statute | Greater of USD 100,000 or 50% of the account balance | 31 USC 5321(a)(5)(C) |
| FBAR willful penalty, after inflation adjustment | USD 165,353 for penalties assessed on or after Jan 17, 2025 | 31 CFR 1010.821 |
| FBAR due date | April 15, with a maximum 6-month extension to October 15 (statute) | P.L. 114-41 §2006(b)(11) |
| Statutory withholding rate on FDAP to foreign persons | 30% | §1441(a); §1442(a) |
| FATCA withholding (not documented) | 30% | §1471(a) |
| §1446(f) transfer withholding | 10% of the amount realized | §1446(f)(1) |
| Form 1042 and 1042-S due date | March 15 of the following year | Reg. §1.1461-1(b)-(c) |
| W-8 validity | Until the last day of the third calendar year after signing | Reg. §1.1441-1(e)(4)(ii)(A) |

Conflict to flag: the eCFR text of 31 CFR 1010.306(c) as printed on 2026-12-01 still reads "June 30" and the older ">$10,000" wording. The later statute, P.L. 114-41 §2006(b)(11), sets April 15 with an automatic extension to October 15. Calendar the statutory date and tell the CPA to confirm against FinCEN's current instructions, which this skill did not read. [unverified at primary source: FinCEN's FBAR filing instructions and due-date page not retrieved]

Case law on whether the non-willful penalty is per report or per account (Bittner v. United States) was not retrievable from a primary source and is omitted. [unverified at primary source: opinion text not reachable]

## Formulas

- **Form 5471 exposure per entity-year.** `USD 10,000 + continuation`, where continuation = `USD 10,000 x number of full 30-day periods after day 90 from the IRS notice`, capped so the continuation does not exceed USD 50,000. Example: a CFC, notice received, form still unfiled 240 days after notice. Days past day 90 = 150, which is 5 full 30-day periods, so continuation = 5 x 10,000 = USD 50,000, at the cap. Total = 10,000 + 50,000 = USD 60,000 [Calc].
- **Form 5472 exposure per form-year.** `USD 25,000 + USD 25,000 x full 30-day periods after day 90 from notice`; no cap. Example: the same 240-day delay gives 25,000 + 5 x 25,000 = USD 150,000 [Calc]. Two related-party forms for two years each is four forms. The Form 5472 instructions apply the penalty to each related party for which a failure occurs, so count per related party and per year.
- **Form 926 exposure.** `min(10% x fair market value, USD 100,000)` absent intentional disregard. Example: a USD 600,000 equipment contribution gives 10% = USD 60,000, below the USD 100,000 cap, so USD 60,000 [Calc].
- **FBAR trigger.** `aggregate = sum of the USD value of every account`; file if `aggregate > USD 10,000` at any time in the year. Using each account's highest balance as a conservative measure [unverified at primary source: FinCEN's valuation instructions not read], three accounts with highs of USD 4,000, USD 3,500 and USD 3,400 total USD 10,900, so filing is required even though no single account exceeds the threshold [Calc].
- **Outbound withholding.** `withholding = gross US-source FDAP x applicable rate`. Example: a USD 80,000 US-source royalty to a foreign corporation with no treaty claim and no W-8 gives 80,000 x 30% = USD 24,000 withheld; the payee receives USD 56,000 [Calc].
- **§1446(f) buyer withholding.** `10% x amount realized`. Example: USD 2,000,000 sale of a partnership interest by a foreign seller with no exception gives USD 200,000 [Calc].
- **NCTI effective rate (post-OBBBA).** §250(a)(1) allows a deduction of 40% of net CFC tested income plus the §78 amount for tax years beginning after Dec 31, 2025, so at the 21% corporate rate the residual rate on NCTI, before foreign tax credits, is `21% x (1 - 40%) = 12.6%` [Calc]. The §960(d)(1) deemed-paid credit percentage is 90%. See the note below.

## Post-OBBBA note: GILTI and FDII are now NCTI and FDDEI

P.L. 119-21 (OBBBA) §70321 and §70323 renamed global intangible low-taxed income as net CFC tested income (NCTI) and foreign-derived intangible income as foreign-derived deduction eligible income (FDDEI). For tax years beginning after Dec 31, 2025, §250(a)(1) provides a deduction of 33.34% of FDDEI and 40% of NCTI plus the §78 amount. The §960(d)(1) deemed-paid credit rises to 90%. The BEAT rate in §59A(b)(1)(A) is 10.5%, and a taxpayer is an applicable taxpayer only if average annual gross receipts are at least USD 500,000,000 (§59A(e)(1)(B)). Reference code: §951A(b)(1) defines NCTI. Quantitative modelling of these regimes is out of scope; route a multinational with material CFC income to `ma-tax-structuring` and the CPA. A client still working from 2025 GILTI memos has stale rates.

## IC-DISC for pass-through exporters (IRC §§991-997)

Added 2026-12-08 from the tax strategy atlas (entry 69, Capital "Interest-charge DISC"; quotes verified in `resources/tax-strategy-atlas/_work/claims-2.jsonl`). Spotted by `tax-strategy-lens` when a pass-through or closely held company has export sales.

- **What it does.** A related-supplier company pays a deductible commission to an interest-charge DISC, a domestic corporation that "shall not be subject to the taxes imposed by this subtitle" (§991); the DISC pays the commission out to its shareholders as a dividend. For an S corporation, partnership or sole proprietor this converts ordinary income into dividend income. A C corporation uses the §250 FDDEI deduction instead (note above).
- **Qualification.** "95 percent or more" of the DISC's gross receipts must be qualified export receipts, and qualified export assets at least 95% of asset basis (§992(a)(1)(A)-(B)); one class of stock with par or stated value "at least $2,500" (§992(a)(1)(C)); an election. Taxable income attributable to qualified export receipts above USD 10,000,000 is deemed distributed (§995(b)(1)(E)); shareholders pay interest on deferred tax at the base-period T-bill rate (§995(f)(1)).
- **Commission pricing.** "The '4 percent' gross receipts method, the '50-50' combined taxable income method, and the section 482 method" (Reg. §1.994-1(a)); compute all three and use the highest that the facts support.
- **Worked example [Est].** S corporation exporter, USD 20,000,000 qualified export sales, USD 4,000,000 combined taxable income. 50-50 commission = USD 2,000,000, deductible at 37% (USD 740,000 ordinary tax saved), taxed as a dividend at 20% + 3.8% (USD 476,000) when distributed: net about USD 264,000 a year. The estimate assumes qualified-dividend rates apply to the DISC dividend; confirm against §1(h)(11) before quoting it to a client.
- **Screen.** Worth an engagement when export receipts exceed about USD 2,000,000 and export net income about USD 500,000 [Est, atlas literature map]; set-up needs a separate corporation, its own bank account, a commission agreement, Form 4876-A election and an annual Form 1120-IC-DISC [unverified at primary source: forms not fetched].
- **Substantiation file.** Commission agreement; qualified export receipts schedule (ship-to, destination, foreign use); annual DISC return and election; board minutes; DISC bank statements showing commissions actually paid on time.
- **Tier.** CORE for the statute; PLANNING for commission pricing and "export property" status. A paper DISC with no bank account or late commission payments is the common exam failure.
- **Interactions.** The commission reduces the operating company's QBI (`qbi-199a-planning`); state conformity varies (`state-income-tax-nexus`); DISC shares can be part of exit structuring (`ma-tax-structuring`).
- *Check:* 95% receipts and assets tests computed with source data; commission computed under all three methods; cash moved to the DISC account within the year's deadline set by the CPA.

## Foreign dividends deduction (IRC §245A)

Added 2026-12-08 from the tax strategy atlas (entry 68); quotes verified and logged in `verification/wealth-results.jsonl`. The earlier atlas pointer to this skill had no matching section until now.

- **What it does.** A domestic C corporation that is a U.S. shareholder of a specified 10-percent owned foreign corporation takes a deduction "equal to the foreign-source portion of such dividend" (§245A(a)). Tax on the dividend falls from 21% to zero when the deduction applies.
- **Holding period.** The shares must be held more than 365 days in a 731-day period: §246(c)(5)(A) applies the §246(c) holding rules to §245A "by substituting "365 days" for "45 days" each place it appears".
- **Worked example [Calc].** Domestic parent receives a USD 2,000,000 dividend from a 100%-owned foreign subsidiary, foreign-source, holding period met: deduction USD 2,000,000, U.S. tax USD 0 versus USD 420,000 at 21%.
- **Limits.** No foreign tax credit on a dividend that qualifies for the deduction (§245A(d)) [unverified at primary source: not quoted]; hybrid dividends are excluded (§245A(e)) [unverified at primary source: not quoted]; extraordinary disposition rules in Reg. §1.245A-5 [unverified at primary source: not fetched]. The earnings are usually taxed first under NCTI (§951A, above); §964(e) recharacterizes gain on a sale of the stock as a dividend.
- **Filing.** Form 1120 Schedule C. Substantiation file: subsidiary earnings and dividend ledger, ownership chart, holding-period evidence.
- **Tier.** CORE. Individuals and pass-through owners do not qualify; a pass-through owner of a foreign subsidiary should look at the §962 election and `entity-selection-conversion`.
- *Check:* ownership and holding period traced to dates; dividend sourced as foreign; NCTI computed first so earnings are not double counted.

## Deliverable

1. **Form-trigger matrix** (entity, form, filer category, owner, due date, status). 2. **Foreign-account register** (account, institution, country, maximum USD value, FBAR and Form 8938 flags). 3. **Withholding register** (payee, payment type, source, form on file, expiry, rate, withheld, deposited, 1042-S filed). 4. **Exposure table** (form, entity, year, formula, USD) and a cure recommendation. 5. **One-paragraph CFO summary** stating the largest single exposure, the cure path and the owner. Everything is a draft; no filing or payment occurs without sign-off from the CFO and the CPA.

## Red flags

- A foreign subsidiary or foreign DE appears on the org chart with no Form 5471, 8858 or 8865 in the prior-year return.
- A US LLC with a foreign member has no Form 5472, because it was assumed to be a pass-through with nothing to file.
- Payments to foreign contractors coded to the same expense account as domestic 1099 payments.
- A W-8 older than three full calendar years, or a W-9 collected from a payee with a foreign address.
- A royalty, interest or software-licence payment abroad with no source analysis.
- The same bank signatory appears on foreign accounts across several entities, and nobody has summed the maximum balances.
- A buyer or seller of a partnership interest has no §1446(f) certification in the closing set.
- Calendar rows still show the FBAR due on June 30.
- The CFO or a board member holds a foreign account and has not been told about Form 8938 and the FBAR.

## Common mistakes

- Treating zero tax due as no filing: the forms carry penalties regardless of tax.
- Counting only a US company's direct holdings and missing indirect and constructive ownership for the 10% and 50% tests.
- Testing the FBAR per account instead of in the aggregate.
- Treating Form 5472 as a corporation-only item; a foreign-owned domestic DE is treated as a domestic corporation for it.
- Applying the pre-2018 USD 10,000 §6038A amount; it is USD 25,000 now.
- Withholding at 30% on services performed entirely outside the US; the compensation is foreign-source under §862(a)(3), so test source before withholding.
- Accepting a W-8 without checking the signature, the country and the expiry.
- Describing GILTI or FDII rates from 2025 sources for 2026 years.
- Assuming a form can be filed late with no cost: the assessment period for the whole return can stay open (§6501(c)(8)).

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| At each new foreign entity, owner change or capital transfer | Re-run the ownership map and trigger tests; Form 926 check | Controller; CPA reviews |
| Before each new foreign payee's first payment | W-8 or W-9 collected and validated | AP lead |
| Monthly | Withholding GL and deposit tie-out | AP lead; Controller |
| March 15 | Form 1042 and 1042-S | Controller; CPA signs |
| With the income tax return, including extensions | Forms 5471, 5472, 8865, 8858 | CPA; CFO approves |
| April 15 (extension to October 15) | FBAR (FinCEN 114) | Treasury; CPA files |
| Q4 | Foreign-account register refresh; W-8 expiry review; NCTI and FDDEI update to the CPA | CFO |

## Sources

- IRC §6038(b), (c); §6038A(d); §6038B(c); §6038D; §6046; §6679(a); §6501(c)(8); §862(a)(3); §1441(a); §1442(a); §1446(b)(2), (f)(1); §1471(a); §250(a)(1); §951A(b)(1); §960(d)(1); §59A(b)(1)(A), (e)(1)(B). P.L. 115-97 §14401(b)(2). P.L. 119-21 §§70312, 70321, 70323, 70331.
- 31 USC 5314; 31 USC 5321(a)(5); 31 CFR 1010.350(a); 31 CFR 1010.306(c); 31 CFR 1010.821; P.L. 114-41 §2006(b)(11).
- Reg. §§1.6038A-1(c), 1.6038A-2(d), 1.6038B-1(b)(3), 1.6038D-2(a), 1.1441-1(e)(4)(ii)(A), 1.1446(f)-2, 1.1461-1(b)-(c), 301.6011-2(c)(1), 301.7701-3(b)(2).
- Instructions: Forms 5471, 5472, 8865, 8858, 926, 8938, 1042, 1042-S and W-8BEN-E.
- `references/rates-2026.md`; `references/form-trigger-matrix.md`; `references/withholding-decision-tree.md`.
