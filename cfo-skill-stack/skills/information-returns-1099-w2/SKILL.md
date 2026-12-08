---
name: information-returns-1099-w2
description: >-
  Runs the federal information-return cycle for payments made in 2026: a decision tree for Forms 1099-NEC, 1099-MISC,
  1099-INT, 1099-DIV, 1099-K and 1042-S with the post-OBBBA USD 2,000 threshold, W-9 and TIN collection, backup
  withholding (Section 3406, 24%, Form 945), W-2/W-3 and the SSA deadline, the 10-return e-file mandate, Section 6721
  and 6722 penalties for returns due in 2027, corrections and the Section 6721(c)(3) de minimis safe harbor. Use when a
  user says "who gets a 1099", "1099 threshold", "W-9", "backup withholding", "B notice", "W-2 deadline", "1099 penalty",
  "corrected 1099". Not for payroll deposits or 941 (payroll-tax-compliance), the year-end package (year-end-tax-close), foreign withholding depth (international-tax-compliance-basics) or sales tax (sales-use-tax-compliance).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, payroll-tax-compliance, tax-compliance-calendar, small-business:tax-prep, close:categorize]
  feeds: [year-end-tax-close, tax-compliance-calendar, tax-controversy-and-risk, payroll-tax-compliance, deliverable-tieout-review]
---

# Information Returns: 1099 and W-2

Produces the 2026 information-return file: a payee population classified to the right form and box, a W-9/TIN status for every payee, a backup-withholding ledger, W-2/W-3 totals tied to payroll, a filing and furnishing calendar, and a quantified penalty exposure. Audience: the controller (who files), the CFO (who approves), the CPA, and a buyer or lender's diligence team (missing W-9s and unfiled 1099s are routine diligence findings). All parameters are in `references/parameters-2026.md`; the form-by-form box guide is in `references/form-decision-guide.md`.

Governing principle: **the filer, not the payee, carries the penalty.** The filing obligation is determined by what was paid in the calendar year, to whom, for what, and by what method, so the file is built from the payment ledger (cash paid in 2026) and a TIN record collected before the first payment. Late TIN collection turns into 24% backup withholding, which the filer owes whether or not it withheld.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to information-return compliance. No tax or pricing bullet: this skill files forms for existing payments and sets no tax position or commercial term.

- **The payment ledger is the control, so fix intake.** Collect W-9s before the first payment through a vendor-onboarding gate in AP, not in January; late collection converts into backup withholding the filer owes whether or not it was withheld. The lean control is a payment block until a TIN is on file. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules); [FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response))
- **Backup withholding is a cash and liability item.** An unwithheld amount is the filer's own cash cost; keep a ledger of amounts that should have been withheld and surface it at year-end, not at the notice. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash))
- **Spend effort on the population that could draw penalties.** Weight review toward payee classification errors and missing TINs on large or growing vendors; tiny corrections below the tolerance are bin items unless a vendor pattern signals a control gap. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target))
- **Missing forms are a diligence finding.** Buyers and lenders read unfiled returns and missing W-9s as a signal of weak controls; fix the vendor master before a transaction process starts and keep the exposure estimate in the data room list. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging); [FW](../../resources/secret-cfo/FRAMEWORKS.md#inherited-finance-function-first-look-diagnostics))
- **A named owner and a date for each filing.** One preparer and one approver per form type, with the filing calendar tied to payroll and AP close; a shared inbox for corrections without an owner is how a deadline passes. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-control-environment))
- **Reclassification is a second-order effect.** Treating a worker as an employee after years of 1099 reporting changes payroll tax and benefits cost; route to `payroll-tax-compliance` before correcting prior-year forms. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))

## When to use / when not

| Use | Route instead |
|---|---|
| Decide whether a payee gets a 1099, which form and box | Payroll deposits, 941/940, worker classification → `payroll-tax-compliance` |
| W-9 collection, TIN matching, B notices, backup withholding | Full year-end package → `year-end-tax-close` |
| W-2/W-3 totals and the Feb 1, 2027 deadline | Foreign payee withholding (Forms 1042, W-8 depth) → `international-tax-compliance-basics` |
| Penalty exposure, corrections, e-file mandate | Notices and abatement → `tax-controversy-and-risk` |
| Sales tax exemption certificates | → `sales-use-tax-compliance` |
| Whole-year deadline calendar | → `tax-compliance-calendar` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| 2026 vendor payment ledger by payee, with payment date, method (ACH, check, card, platform), amount, GL account | QBO/NetSuite/Xero, Ramp, Mercury, bank | Yes | STOP. The population cannot be built. |
| Vendor master with legal name, entity type, TIN, W-9 date, address | AP system, Ramp, Bill.com | Yes | Request W-9 before next payment; mark TIN "missing", never "none". |
| Payment method detail: which payments were by credit/debit card or a payment platform | Card statements, platform reports | Yes | Treat as reportable until the method is shown. |
| Payroll registers, 941s, W-2 data (Box 1, 3, 5, 12, 14) | `payroll-tax-compliance` | Yes for W-2 | STOP for W-2 reconciliation. |
| IRS CP2100/CP2100A notices (name/TIN mismatch) received in the last 3 calendar years | Mail, IRS online account | Yes | Ask; absence of notices is not confirmed by silence. |
| Backup withholding deposits and Form 945 history | EFTPS, bank | If any | List as "not reviewed". |
| Payments to foreign persons (vendors, royalties, services performed abroad) | AP, contracts | Yes | Flag every non-U.S. payee for the foreign-person path. |
| Prior 3-year average gross receipts | Financials | Yes for penalty tier | Use the higher tier (more than USD 5,000,000). |

## Procedure

**Model routing:** Steps 1, 2 and 7 (ledger pulls, W-9/TIN matching, penalty arithmetic) are mechanical: Haiku subagent or script writing to disk. Steps 3 to 6 and 8 need judgment (payee classification, backup-withholding triggers, corrections) and stay with the top model. Nothing is filed, transmitted or withheld without CFO approval; every output is labeled `proposed`.

1. **Build the payee population from cash paid in 2026.** Pull every payment by payee; exclude payroll (W-2 population) and payments by credit card or payment platform, which the processor reports on Form 1099-K and which are **not** reportable on Form 1099-MISC or 1099-NEC (1099-MISC/NEC instructions, "Form 1099-K"). Aggregate by payee and by form type. *Check:* the population total plus excluded categories equals total 2026 cash disbursements to vendors; every exclusion has a reason code.
2. **Apply the threshold and form tree** (details in `references/form-decision-guide.md`). For payments made after 2025, the §6041(a) threshold is **USD 2,000** per calendar year, indexed for calendar years after 2026 (§6041(a), (h); OBBBA §70433); §6041A (nonemployee compensation) uses the same dollar amount, and the same threshold governs backup withholding on those payments (§3406(b)(6)).

   | Payment | Form and box | 2026 threshold | Source |
   |---|---|---|---|
   | Services by a non-corporate payee (individual, partnership, LLC taxed as either), including parts and materials | 1099-NEC box 1a | USD 2,000 | §6041A(a); 1099-MISC/NEC instr. |
   | Attorney fees (including to a law firm that is a corporation) | 1099-NEC box 1a | USD 2,000 | 1099-MISC/NEC instr. |
   | Gross proceeds paid to an attorney (settlements) not in NEC box 1a | 1099-MISC box 10 | USD 600 | §6045(f); instr. |
   | Rents (office, equipment, machine) | 1099-MISC box 1 | USD 2,000 | instr. |
   | Royalties | 1099-MISC box 2 | USD 10 | instr. |
   | Other income, prizes, awards | 1099-MISC box 3 | USD 2,000 | instr. |
   | Interest paid by a trade or business (not a bank) | 1099-INT | USD 2,000 | 1099-INT instr. |
   | Bank or financial-institution interest | 1099-INT box 1 | USD 10 | 1099-INT instr. |
   | Dividends and other distributions on stock | 1099-DIV | USD 10 | 1099-DIV instr. |
   | Payment cards and payment-platform settlements | 1099-K (by the processor) | Card: none for you; TPSO: more than USD 20,000 and more than 200 transactions | §6050W(e) |
   | U.S.-source FDAP income to foreign persons | 1042-S (and Form 1042) | Any amount subject to reporting | 1042-S instr. |

   Payments to **corporations** are generally not reportable on 1099-MISC/NEC, with listed exceptions: attorney fees and gross proceeds, medical and health care payments, fish purchases for resale, and substitute payments (instructions, "Reportable payments to corporations"). *Check:* each payee has a form, box, threshold test and amount; each exclusion cites the rule.
3. **Collect and validate TINs.** Obtain a **Form W-9** (U.S. persons) or the applicable **Form W-8** (foreign persons) before the first payment; make the initial solicitation when the account is opened, and an annual solicitation where a TIN is missing (Reg. §301.6724-1(e)). Name/TIN match through the IRS TIN Matching program before filing. *Check:* 100% of reportable payees have a signed W-9 and a TIN that passed matching, or are on the backup-withholding list with the trigger date.
4. **Backup withholding (§3406).** Withhold at **24%** on a reportable payment if the payee fails to furnish a TIN, the IRS notifies you the TIN is incorrect, or (for interest and dividends) there is notified payee underreporting or a certification failure (§3406(a)(1)). The rate is the fourth lowest §1(c) rate; it remains 24% because P.L. 119-21 made the individual rates permanent (Form 945 instructions, 2026). After an IRS CP2100 notice (the "first B notice"): send the payee the B notice within 15 business days of receiving the IRS notice, and begin withholding after the close of the 30th business day after the date you receive the IRS notice, until the payee returns a certified W-9 (Reg. §31.3406(d)-5(d), (e)). If you receive 2 notices within 3 calendar years for the same account, the payee must instead supply a validation of the name/TIN combination from the Social Security Administration (or the IRS) (Reg. §31.3406(d)-5(a), (g)). Deposit withholding using the Form 941 deposit rules, and file **Form 945** annually: for 2026, by Feb 1, 2027, or Feb 10, 2027 if all deposits were made on time (Form 945 instructions, "When To File"). *Check:* a backup-withholding ledger by payee: trigger, date started, amount withheld, deposit date, Form 945 total; USD 0 exposure for unwithheld payments after the trigger date.
5. **W-2 and W-3.** File Forms W-2 and W-3 with the SSA by **Feb 1, 2027** (Jan 31, 2027 is a Sunday) and furnish W-2 to employees by the same date. Extensions of time to file W-2 with the SSA are not automatic (one 30-day extension on Form 8809), and an extension does not move the employee furnishing date (W-2/W-3 instructions). W-2 is required for each employee paid at least USD 2,000 of wages in 2026 with no federal income, social security or Medicare tax withheld, and for every employee with tax withheld (the threshold rose from USD 600 for wages paid after 2025). New OBBBA reporting: Box 12 code TP (cash tips) and code TT (qualified overtime compensation), and Box 14b (Treasury Tipped Occupation Code). Tie: W-2 Box 1/3/5 totals to payroll registers and the four 941s (`payroll-tax-compliance`). *Check:* W-3 totals = sum of W-2s = 941 totals within USD 0 for tax and USD 50 for rounding.
6. **Deadlines, 2026 returns (filed 2027)** [Calc, with §7503 weekend roll]:

   | Form | Furnish to payee | File with IRS/SSA | Source |
   |---|---|---|---|
   | W-2, W-3 | **Feb 1, 2027** | **Feb 1, 2027** | W-2/W-3 instr. |
   | 1099-NEC | **Feb 1, 2027** | **Feb 1, 2027** | §6071(c); §7503 |
   | 1099-MISC | **Feb 1, 2027** | Paper **Mar 1, 2027** (Feb 28 is Sunday); electronic **Mar 31, 2027** | 1099-MISC/NEC instr.; §6071(b); §7503 |
   | 1099-INT, 1099-DIV | **Feb 1, 2027** | Electronic **Mar 31, 2027**; paper Mar 1, 2027 [unverified at primary source: Pub. 1099 paper date not retrieved] | §6049(c); §6042(c); §6071(b) |
   | 1042-S | **Mar 15, 2027** | **Mar 15, 2027** | 1042-S instr. |

   *Check:* each form has a furnish date, a filing date and an owner; the calendar syncs to `tax-compliance-calendar`.
7. **E-file mandate and penalties.** A filer with **10 or more** information returns in the calendar year must e-file them; W-2s and all Form 1099 types count together, and corrected returns do not count (Reg. §301.6011-2(b), (c)(1), (c)(4)(i)). Penalties apply separately to the IRS copy (§6721) and the payee statement (§6722). Amounts for returns due in 2027 (Rev. Proc. 2025-32 §4.57, §4.58):

   | Scenario | Per return | Calendar-year cap, gross receipts above USD 5,000,000 | Cap, USD 5,000,000 or less |
   |---|---|---|---|
   | Corrected within 30 days after the due date | USD 60 | USD 698,500 | USD 244,500 |
   | Corrected after day 30 and on or before Aug 1 | USD 130 | USD 2,095,500 | USD 698,500 |
   | Later, or never | USD 340 | USD 4,191,500 | USD 1,397,000 |
   | Intentional disregard | Greater of USD 690 or 10% of the amount | No limit | No limit |

   The outer date is **Aug 1, 2027**: §6721(b)(2) and §6722(b)(2) say "August 1 of the calendar year in which the required filing date occurs"; Rev. Proc. 2025-32 prints "August 1, 2026" in these tables, which is inconsistent with the statute (use the statute). *Check:* exposure computed per form type for the gross-receipts tier.
8. **Corrections and the safe harbor.** Correct a Form 1099 on a corrected return; correct W-2 and W-3 with Forms W-2c and W-3c "as soon as possible after you discover an error" (W-2/W-3 instructions). **No correction is required** if an incorrect dollar amount is off by no more than **USD 100**, and an incorrect withholding amount by no more than **USD 25**; the return is treated as filed correctly (§6721(c)(3)(A)). The safe harbor does not apply to a payee who elects to have the error corrected (§6721(c)(3)(B)). Separate rule: de minimis failures to include required information corrected by Aug 1 are treated as correct, limited to the greater of 10 or 0.5% of returns (§6721(c)(1)-(2)). *Check:* a corrections log with original, corrected value, difference, and whether the safe harbor applied.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Payee has no W-9 and payments reach USD 2,000 | Backup withhold 24% on the payment that causes the threshold to be met and later payments until a W-9 is received; file the 1099 |
| Payee paid by credit card or platform | Not on 1099-MISC/NEC; confirm the processor issues 1099-K |
| Payee is a corporation (not an exception listed) | No 1099-NEC or 1099-MISC; keep the W-9 |
| Payee is an attorney or law firm | 1099-NEC box 1a for fees at USD 2,000; MISC box 10 for gross proceeds at USD 600 |
| IRS CP2100 name/TIN notice | Send B notice within 15 business days; withhold after the 30th business day |
| 10 or more returns of all covered types in the year | Must e-file; plan IRIS or approved software |
| Return error in an amount of USD 100 or less (USD 25 for withholding) | No correction required (§6721(c)(3)) |
| Return filed more than 30 days late but by Aug 1 | USD 130 per return tier, not USD 340 |
| Foreign payee | W-8 and the 1042-S path; no 1099 for FDAP income to a foreign person |

## Formulas

- **Backup withholding** = 24% × reportable payment (after the trigger) [Calc].
- **Penalty per form type** = number of returns × per-return amount by tier, capped at the calendar-year maximum; §6721 and §6722 are computed separately and summed.
- **Return count for the e-file test** = W-2 + all 1099 + 1042-S originals in the calendar year (corrected excluded).

**Worked example 1** [Calc]: 6 Forms 1099-NEC and 4 Forms W-2 = 10 returns, so all must be e-filed (Reg. §301.6011-2(c)(1)). A vendor refuses a W-9 and is paid USD 5,000: withholding = 24% × 5,000 = **USD 1,200**, deposited and reported on Form 945; the vendor receives USD 3,800.

**Worked example 2** [Calc]: Gross receipts USD 3,000,000 (the tier at or below USD 5,000,000). The company files 120 Forms 1099-NEC and furnishes the statements after Aug 1, 2027 (all numbers below in the lower tier): 120 × 340 (§6721) + 120 × 340 (§6722) = **USD 81,600**. Corrected on Mar 2, 2027 (within 30 days after Feb 1): 120 × 60 × 2 = USD 14,400. Corrected between Mar 3 and Aug 1: 120 × 130 × 2 = USD 31,200.

## Deliverable

1. **Verdict line:** `1099/W-2, TY2026: 137 payees reviewed, 84 reportable at the USD 2,000 threshold, 9 missing W-9s (USD 61,400 paid; backup withholding exposure USD 14,736 at 24%), 6 payees paid by card excluded; penalty exposure if the 84 returns go unfiled: USD 28,560 (§6721 only, 84 x USD 340).`
2. **Payee register:** payee, TIN status, W-9 date, form, box, amount, method, exclusion reason.
3. **Backup-withholding ledger** and Form 945 reconciliation.
4. **W-2/W-3 tie-out** to 941 and GL.
5. **Filing calendar** with furnish and file dates by form; e-file determination.
6. **Penalty exposure table** by form and tier.
7. **Corrections log** (safe harbor applied or not).
8. **Not checked** list (state filing, 2026 form versions, payee classification facts).

## Red flags

- A vendor over USD 2,000 with no W-9 or a W-9 dated after the payments.
- Payments to an LLC with no tax classification on the W-9 (box 3).
- CP2100 notices in the file with no B notice sent.
- Payroll W-2 wages that exceed the sum of 941 wages by more than rounding.
- Contractor payments at or above USD 2,000 in the ledger but no 1099 filed in prior years.
- Card and platform payments inside the 1099 population (double reporting) or cash payments inside the card exclusion.
- A filer that e-files W-2s but paper-files 1099s while meeting the 10-return count.
- Foreign payees on a domestic 1099 run.

## Common mistakes

- Using the old USD 600 threshold for 2026 payments (it applies to payments made through 2025); still use USD 600 for attorney gross proceeds (MISC box 10), USD 10 for royalties.
- Treating the Form W-9 as optional once the payee says "I am a corporation".
- Reporting by invoice date rather than payment date.
- Forgetting that backup withholding is owed by the payor if not withheld.
- Mixing up the Aug 1 correction dates: the date is Aug 1 of the year in which the return is due (2027), not Aug 1, 2026.
- Correcting every immaterial error: the USD 100/USD 25 safe harbor applies unless the payee asks for the correction.
- Assuming the 10-return test counts per form type; it counts all covered returns together.
- Skipping the annual TIN solicitation when a TIN is missing.

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Before first payment | W-9/W-8 and TIN match | AP lead |
| Monthly | Backup-withholding deposit check | Controller |
| Nov | W-9 gap sweep for vendors paid above USD 1,500 | AP lead |
| Jan 5-15 | Payee register tie to GL and 941/W-3 | Controller |
| Feb 1, 2027 | W-2, W-3, 1099-NEC furnished and filed; Form 945 | Controller; CFO approves |
| Mar 1 and Mar 31, 2027 | 1099-MISC/INT/DIV paper and electronic dates | Controller |
| Mar 15, 2027 | 1042-S | Controller; CPA |

## Sources

- IRC §§3406(a)(1), (b)(6), 6041(a), (h), 6041A, 6042(c), 6049(c), 6050W(e), 6071(b)-(c), 6721, 6722, 7503; Reg. §§31.3406(d)-5, 301.6011-2, 301.6724-1(e). US Code release point 119-154; eCFR as of 2026-12-01.
- P.L. 119-21 §§70433 (threshold), 70432 (§6050W(e) restoration), 70201 (cash tips boxes).
- Rev. Proc. 2025-32 §§4.57, 4.58 (penalties for returns due in 2027).
- IRS instructions: Forms 1099-MISC and 1099-NEC (Rev. 12-2026); 1099-INT/OID and 1099-DIV (Rev. 12-2026); 1099-K (Rev. 12-2026); W-2 and W-3 (2026); Form 945 (2026); Form 1042-S; Form W-9 (Rev. 3-2024).
- Reg. §1.6041-2(a)(1) still prints "$600 or more" for the employee wage reporting test; the statute (§6041(a)) and the 2026 W-2/W-3 instructions use USD 2,000 for wages with no tax withheld. Follow the statute and the instructions.
- `references/parameters-2026.md`; `references/form-decision-guide.md`.
