---
name: tax-controversy-and-risk
description: >-
  Screens tax strategies against IRS listed and reportable transactions (micro-captives, syndicated conservation
  easements, ERC claims), triages IRS and state notices (CP2000, CP504, LT11, IDRs, 30-day and 90-day letters),
  runs audit defense with deadlines and a response protocol, and prepares penalty relief (first-time abatement,
  the 2026 Automatic Exemption from Penalty, reasonable cause, Rev. Proc. 84-35). Use when a user says "IRS notice",
  "audit", "penalty abatement", "first time abate", "is this strategy legit", "listed transaction", "ERC claim",
  "Form 8886", "innocent spouse". Not for the calendar (tax-compliance-calendar), income tax provision (income-tax-provision)
  or planning design (tax-planning-meeting).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, tax-compliance-calendar, year-end-tax-close, income-tax-provision]
  feeds: [tax-planning-meeting, ma-tax-structuring, audit-readiness, quality-of-earnings, board-pack-builder]
---

# Tax Controversy and Risk

Produces two deliverables: (1) a **risk gate** that screens any promoted or proposed strategy before the company acts, and (2) a **controversy file** for any notice or exam: classification, deadline, owner, response plan, penalty relief path and dollar exposure. Audience: CFO, CPA or tax counsel, the board (for material positions) and an acquirer (open tax exposure and indemnities).

Governing principle: **deadlines are treated as jurisdictional; positions are documented before they are taken.** A missed 90-day Tax Court window, an unfiled Form 8886 or an unsupported return position cannot be repaired by effort later. Every position gets a stated confidence level (substantial authority, reasonable basis, more likely than not, should) and a named authority. This skill stages responses; it does not sign, file or send. Representation requires Form 2848 signed by the taxpayer.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to tax exams and risk screening. The skill is the tax lens, so the bullets give the cash, risk and communication consequences. Lenses firing by default: tax, risk and controls, stakeholders, cash.

- **Price a strategy at its worst case, not its pitch.** Compare the claimed saving with tax, the accuracy penalty, interest, advisor cost and disclosure cost, weighted by the chance the position fails; ask whether any promoter indemnity or insurance would actually pay and who stands behind it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case); [FW](../../resources/secret-cfo/FRAMEWORKS.md#insurance-reality-check))
- **Frame concede, appeal or settle as a decision with a clock.** List the options including do nothing, the expected cost of each and the jurisdictional date that ends the choice; the person who took the position should not alone decide to defend it, and agreeing to an assessment is one-way. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda); [doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Put the exposure in the cash and covenant view.** Interest and penalty accrue until resolution, so carry the reasonable worst case and the likely payment month in the 13-week and check the credit agreement for tax-claim notice and basket terms. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast); [FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))
- **Tell the lender, auditor and board before they find it.** An open exam is a reserve question for the auditor and may be a notice item for the lender; use one set of facts, give it to each at the same time, and open with the exposure range and the next date. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line); [FW](../../resources/secret-cfo/FRAMEWORKS.md#seven-lessons-on-managing-banks))
- **Re-rate position strength when the authority moves.** A court ruling, a new listed transaction or a change in IRS practice can drop a position from should to less than substantial authority; set the re-rate as a trigger on the register so a settled view does not outlive its support. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor); [FW](../../resources/secret-cfo/FRAMEWORKS.md#forecast-co-signer-test))

## When to use / when not

| Use | Route instead |
|---|---|
| A vendor, adviser or promoter proposes a deduction strategy | Designing legitimate planning → `tax-planning-meeting`, `qsbs-1202-planning`, `retirement-plan-tax-design` |
| IRS or state notice, IDR, exam letter | Filing dates and extensions → `tax-compliance-calendar` |
| Late return penalties, FTD, FTP | Quarterly ASC 740 uncertain positions → `income-tax-provision` |
| Prior ERC claim review | Payroll tax reconciliation → `payroll-tax-compliance` |
| Diligence findings on tax exposure | Deal structuring → `ma-tax-structuring` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| The notice or letter (all pages), date on the letter, envelope date if available | Client, IRS online account | Yes | STOP. Never respond from a description. |
| Form 2848 (power of attorney) and Form 8821 as needed | Client signature | Yes before contact | STOP. Prepare the form; do not contact the IRS without it. |
| The return(s) and workpapers for the period | CPA | Yes | STOP. |
| For strategies: engagement letter, promoter materials, opinion, fee terms, flow of funds | Client, adviser | Yes | STOP and say what is needed. |
| Payment history and penalty history for the prior 3 years | IRS transcripts (account, wage and income) | Yes for penalty relief | Request transcripts via Form 8821/e-Services. |
| Prior ERC filings and 941-X copies | Payroll provider, CPA | Yes for ERC review | List as missing. |

## Procedure

**Model routing:** Steps 1, 5 and 8 (transcripts, deadline math, document indexing) are mechanical: Haiku/script. Steps 2 to 4, 6 and 7 need judgment and stay with the top model; a licensed practitioner reviews anything sent to the IRS.

1. **Triage the notice.** Identify the type, date, response-by date, tax period and amount. Common types: CP2000 and CP2501 (underreporter proposals; reply by the date stated on the notice), CP14/CP501/CP503/CP504 (balance due; CP504 and LT11/Letter 1058 are intent to levy; Collection Due Process request within 30 days, §6330(a)(3)(B), (a)(2)), CP3219A or Letter 531 (**statutory notice of deficiency: 90 days to petition Tax Court; 150 days if addressed outside the US; jurisdictional, §6213(a)** [unverified at primary source: whether the §6213(a) deadline is jurisdictional is a case-law question on which courts of appeals differ; opinions not reachable]), 4564 (information document request), 30-day letter (Appeals protest), Letter 5071C (identity verification) [unverified at primary source: irs.gov page for Letter 5071C not reachable]. Calendar the deadline the day the notice is received, with T-14 and T-3 alerts. *Check:* the deadline is derived from the letter's stated date and the rule, and appears on the calendar.
2. **Authorize and protect.** Obtain Form 2848 signed; request transcripts; if time is short, write for an extension before the deadline (extensions are not automatic). Never let the client speak to the IRS without preparation. *Check:* POA on file; contact log opened.
3. **Risk gate for any strategy** (run before the strategy is implemented). Ask all of these; any "yes" to 2, 3, 4 or 5 escalates to tax counsel before action:
   1. Is the transaction on the IRS listed-transaction or transaction-of-interest list (`references/rates-2026.md` §2) or a "substantially similar" arrangement?
   2. Is the promoter paid a contingent fee or a percentage of the deduction?
   3. Does the deduction exceed the cash invested by more than 2 to 1?
   4. Is a tax opinion supplied by the promoter's own counsel?
   5. Is confidentiality or a non-disclosure condition required?
   Then: identify whether Form 8886 (reportable transaction disclosure) is required; penalty for failure (§6707A) is 75% of the tax decrease, minimum USD 5,000 (individual) / USD 10,000 (other), maximum USD 10,000 / USD 50,000 for reportable, and USD 100,000 / USD 200,000 for listed transactions; §6662A accuracy penalty 20% (30% if undisclosed); statute of limitations stays open until one year after disclosure (§6501(c)(10)). *Check:* a gate memo with answers, authority, confidence level and decision.
4. **Strategy-specific screens** (status as of 2026-12-08; TD 10029 verified in the Federal Register; court and IRS-page status [unverified at primary source: court dockets and irs.gov penalty and listed-transaction pages not reachable]):
   - **Micro-captive insurance:** final regulations TD 10029 (Federal Register doc. 2025-00393, published and effective Jan 14, 2025) designate certain micro-captive arrangements as listed transactions and others as transactions of interest. In 2026 a Texas federal court partially vacated the *listed* designation and upheld the *transaction of interest* rule (Bloomberg Tax, Apr 16, 2026; a July 2026 report on a related case conflicts on the listed-transaction holding) [unverified at primary source: court opinions not reachable; secondary reports only]: read the opinion and the IRS response before relying on either. Disclosure under the transaction-of-interest rule remains in force. Avoid unless there is real risk distribution, arm's-length premiums and actuarial support; do not sell as tax planning. Material advisers file Form 8918.
   - **Syndicated conservation easements:** listed under Notice 2017-10; SECURE 2.0 §605 (IRC §170(h)(7)) disallows deductions exceeding 2.5 times the partners' relevant basis for contributions after Dec 29, 2022; court challenges to the notice were mixed [unverified at primary source: court opinions not reachable]. Treat as high risk: 40% gross valuation penalty (§6662(h)) and §6662A.
   - **ERC claims:** the filing window closed Apr 15, 2025; OBBBA §70605(d) allows no ERC credit or refund after 7/4/2025 unless the claim was filed on or before Jan 31, 2024, and §70605(e) keeps assessment open until 6 years after the latest of the return filing dates for the quarter; the IRS closed most remaining claims by Dec 31, 2025 per GAO (Feb 2026) [unverified at primary source: GAO report not fetched]; the ERC Withdrawal Program remains described by the National Taxpayer Advocate as ongoing for unpaid/uncashed claims (Feb 2026) [unverified at primary source: TAS site not fetched]. For clients with a claim: eligibility review (government order, gross receipts decline, supply chain), compare to the promoter's study, and decide to withdraw, repay or defend. Denials (Letter 105C) allow 2 years from the notice of disallowance to sue (§6532(a)(1)) or appeal administratively. *Check:* each claim has an eligibility conclusion and amount at risk.
   - Others on the watch list (verify the IRS Dirty Dozen for 2026) [unverified at primary source: irs.gov Dirty Dozen page not fetched]: monetized installment sales, abusive deferred compensation/419 plans, charitable trust and basis schemes, §1202 stacking through sham gifts.
5. **Compute the exposure.** Tax + accuracy penalty (§6662 20%; 40% gross valuation/undisclosed reportable) + failure to file/pay (§6651) + interest (federal short-term rate plus 3 percentage points, set quarterly, §6621(a)(2); compounded daily, §6622) over the open period. Statute: 3 years from filing (§6501(a)); 6 years if >25% of gross income omitted (§6501(e)); unlimited for fraud, no return, or undisclosed listed transactions. *Check:* exposure by year and penalty type with the formulas shown.
6. **Penalty relief path** (in order):
   1. **Automatic Exemption from Penalty (AEP)** [new, 2026]: the IRS announced in July 2026 that first-time penalty abatement is being replaced by automatic relief applied in original-return processing when the taxpayer has a clean 3-year history (12 consecutive quarters for quarterly returns); fully replaces FTA for original returns with due dates on or after Jan 1, 2027; limited to certain penalty and return types. During transition, request relief if a notice arrives and you believe you qualify. Verify scope at irs.gov (penalty relief page).
   2. **First-time abatement (FTA)** (IRM 20.1.1.3.3.2.1) [unverified at primary source: IRM page not retrievable] where still available: no penalties (or penalties abated for reasons other than FTA) in the prior 3 years for the same return type, all required returns filed or on valid extension, tax paid or in a payment arrangement and current; covers FTF, FTP and FTD for one period; request by phone, letter or Form 843. Verify current IRM text.
   3. **Reasonable cause** (Reg. §301.6651-1(c)): ordinary business care and prudence: death, serious illness, disaster, inability to obtain records, IRS error; reliance on a professional is limited (*Boyle*: filing deadline is nondelegable) [unverified at primary source: opinion not fetched]. Document facts and timeline.
   4. **Rev. Proc. 84-35** (small partnerships, 10 or fewer partners, all natural persons or estates, all returns timely, all partners reported) for §6698 late-filing penalties [unverified at primary source: Rev. Proc. 84-35 text not retrievable from irs.gov]. Interest is not abated except for IRS delay (§6404(e)) or tied to abated penalties.
   *Check:* the request is filed inside the window and cites the criteria met with evidence.
7. **Audit defense protocol.** Respond only to the question asked; Bates-number documents; summary schedules tie to the GL; practitioner reviews all before issue; ask for the contact log; consider Fast Track Settlement; Appeals by written protest (formal protest above USD 25,000; small case request at or below). Statute extension (Form 872): negotiate scope. BBA partnership audits: partnership representative; imputed underpayment at highest rate (37%); push-out election under §6226(a)(1) within 45 days of the FPA; modification; election out for partnerships furnishing 100 or fewer statements (§6221(b)(1)(B)); imputed underpayment at the highest §1 or §11 rate (§6225(b)(1)(B)). *Check:* a response log: request, date received, due, owner, status.
8. **Log and report.** Maintain a controversy register (notice, period, deadline, owner, USD exposure, status) for the board and provision (ASC 740-10 uncertain tax positions). Update registered agent and Form 8822-B within 60 days of a change of responsible party so notices are not missed. *Check:* register reviewed monthly.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Statutory notice of deficiency | Calendar day 90 (150 if abroad); petition Tax Court before it; no extension possible |
| CP2000 | Respond within 30 days with agree/disagree and support; request extension in writing if needed |
| Levy notice (CP504, LT11, Letter 1058) | CDP hearing request within 30 days of Letter 1058/LT11; arrange payment alternatives |
| Strategy fails any gate item 2 to 5 | Stop; escalate to counsel; no action before opinion |
| Listed transaction participated in | File Form 8886 with the return and with OTSA copy; late filing penalty applies |
| Clean 3-year compliance history and penalty on a return type | AEP/FTA first, then reasonable cause |
| Appeal amount at or below USD 25,000 | Small case request; above: formal written protest |
| Uncertain tax position | Record unrecognized benefit if not more likely than not (ASC 740-10-25-6 [unverified at primary source: ASC text is login-only; amending ASU PDF unreachable (fasb.org HTTP 403)]) |

## Formulas

- **FTF** = 5% x unpaid tax per month (4.5% when FTP also applies), max 25%; **FTP** = 0.5% x unpaid tax per month, max 25% (§6651).
- **Accuracy penalty** = 20% x underpayment (§6662); **§6662A** = 20% (30% undisclosed) x reportable transaction understatement.
- **Interest** = tax x federal short-term rate + 3 points, compounded daily (rate changes quarterly; verify).
- **Total exposure** = tax + penalties + interest.

**Worked example** [Calc]: S-corp owner's return filed 3 months late, balance due USD 40,000.

| Item | Amount |
|---|---|
| FTF 4.5% x 3 months x 40,000 | USD 5,400 |
| FTP 0.5% x 3 months x 40,000 | USD 600 |
| Combined penalties (5% x 3 = 15%) | **USD 6,000** |
| If AEP/FTA applies | USD 0 (interest on the tax remains) |
| Strategy risk: micro-captive deduction USD 300,000 disallowed at 37% | Tax USD 111,000; accuracy 20% = USD 22,200 (40% = USD 44,400 if gross valuation); §6662A 20% on understatement USD 111,000 = USD 22,200 (30% undisclosed = USD 33,300) (penalties do not stack beyond the highest of the applicable accuracy penalties, §6662A(e)(1)-(2)); interest additional |
| Non-disclosure failure: §6707A on USD 111,000 decrease (75% = USD 83,250) | If only a transaction of interest/reportable: capped at USD 10,000 (individual) or USD 50,000 (other). If listed: USD 83,250 (caps USD 100,000 / USD 200,000) |

## Economic substance memo and the strict-liability penalty (IRC §§7701(o), 6662(b)(6) and (i), 6664(c)(2))

Added 2026-12-08 from the tax strategy atlas (entry 87); quotes verified and logged in `verification/wealth-results.jsonl`. `tax-strategy-lens` gates every planning position on this test.

- **The two-prong test.** A transaction has economic substance "only if" it "changes in a meaningful way (apart from Federal income tax effects) the taxpayer's economic position" and the taxpayer has a "substantial purpose (apart from Federal income tax effects) for entering into such transaction" (§7701(o)(1)). Profit potential counts only if the present value of the pre-tax profit is substantial against the tax benefits, and "Fees and other transaction expenses shall be taken into account as expenses in determining pre-tax profit" (§7701(o)(2)(B)). The test applies only where the doctrine is already relevant (§7701(o)(5)(C)), and a "transaction" includes a series of transactions (§7701(o)(5)(D)).
- **Penalty.** Any disallowance "by reason of a transaction lacking economic substance" or failing a similar rule of law is a penalty trigger (§6662(b)(6)): 20% of the underpayment, rising to 40% for a nondisclosed noneconomic substance transaction, where the relevant facts are "not adequately disclosed in the return nor in a statement attached to the return" (§6662(i)(1)-(2)). "In no event shall any amendment or supplement to a return of tax be taken into account" (§6662(i)(3)), so an amended return after IRS contact does not cure. There is no reasonable-cause defense: "Paragraph (1) shall not apply to any portion of an underpayment which is attributable to one or more transactions described in section 6662(b)(6)" (§6664(c)(2)).
- **Worked example [Calc].** USD 500,000 of tax disallowed: disclosed = USD 100,000 penalty (20%); nondisclosed = USD 200,000 (40%); interest runs from the original due date either way; advice of counsel is no defense.
- **Memo template (prepare before closing, not after).** (1) The pre-tax economic change in the taxpayer's position; (2) the non-tax business purpose, with dated board or manager minutes; (3) a pre-tax profit model net of fees and foreign taxes; (4) the non-tax alternatives considered; (5) engagement letter and fee schedule; (6) disclosure decision: if the position is still close, disclose on Form 8275 or the return to keep the rate at 20% [unverified at primary source: Form 8275 instructions not fetched]. The strict-liability rate also reaches "any similar rule of law" such as substance over form, so the 40% exposure is not limited to §7701(o). Representative authorities (Gregory v. Helvering, 293 U.S. 465 (1935); Frank Lyon Co. v. United States, 435 U.S. 561 (1978); Southgate Master Fund v. United States, 659 F.3d 466 (5th Cir. 2011)) [unverified at primary source: opinions not fetched].
- **Tier.** Doctrine, not a strategy. PLANNING only where non-tax purpose is documented; AVOID where the only return is the tax benefit. Interacts with reportable transactions (§§6011, 6707A, 6662A) in the sections above and supervisory penalty approval (§6751(b)) [unverified at primary source: not quoted].
- *Check:* every structured position has the memo before the closing date; the disclosure decision is written down; the preparer has not signed a return taking a position the memo cannot support.

## Deliverable

1. **Verdict line:** `CP2000 for TY2024: proposed deficiency USD 18,400 plus USD 3,680 accuracy penalty; response due Jan 5, 2027. Recommend partial agreement (USD 6,100) and dispute USD 12,300 with 1099-K reconciliation. AEP/FTA not available (penalty in 2023).`
2. **Controversy register** row and **response plan** (documents, owner, date).
3. **Strategy gate memo** (for any strategy) with decision.
4. **Penalty relief request draft** (letter/Form 843 text), labeled `proposed`.
5. **Exposure table** by year with penalty types.
6. **Not checked:** state notices, foreign reporting, transcripts not yet received.

## Red flags

- Responding to an IRS letter without Form 2848 and transcripts.
- Missing the 90-day Tax Court window or the CDP 30-day window.
- A deduction larger than twice the cash invested; contingent-fee promoters; confidentiality demands.
- Prior ERC claims paid on a promoter's study without eligibility support.
- Letters going to a former registered agent or an old address.
- Late-filed Form 8886; participation in a micro-captive without a disclosure analysis.
- Answering an IDR with verbal assertions and unsupported schedules.

## Common mistakes

- Assuming a vacated or enjoined rule means no disclosure duty: confirm the current status of each notice or regulation before dropping a filing.
- Requesting FTA when the 3-year history is not clean, and thereby losing the one-time shot on a smaller penalty.
- Treating reliance on the CPA as automatic reasonable cause for a late filing (*Boyle*).
- Paying a penalty and then seeking a refund when abatement should have come first.
- Forgetting state analogues (most states have penalty abatement and voluntary disclosure programs).

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| On any notice (same day) | Triage, calendar, POA | Controller; CFO notified |
| Weekly during an exam | Status log, IDR queue | CFO, CPA |
| Monthly | Controversy register review | CFO |
| Before any strategy | Risk gate memo | CFO; counsel if escalated |
| Quarterly | UTP reserve and disclosure review | Controller with `income-tax-provision` |

## Sources

- IRC §6213, §6501, §6651, §6656, §6662, §6662A, §6698, §6707A, §6226, §6404(e); Reg. §301.6651-1(c); IRM 20.1.1.3.3.2.1; Rev. Proc. 84-35; *United States v. Boyle*, 469 U.S. 241 (1985); Notice 2017-10; TD 10029 (micro-captive, Federal Register doc. 2025-00393, Jan 14, 2025); IRC §§6330, 6532, 6621, 6622, 170(h)(7); OBBBA §70605. [unverified at primary source: IRM 20.1.1.3.3.2.1, Rev. Proc. 84-35 and Boyle, 469 U.S. 241, not retrievable from the IRS or court sites]
- Micro-captive: TD 10029, Federal Register doc. 2025-00393 (Jan 14, 2025), verified. The April and July 2026 court reports (Bloomberg Tax; captive.com) are secondary and not evidence [unverified at primary source: court opinions not reachable].
- AEP: IR-2026-83 (Jul 8, 2026), https://www.irs.gov/newsroom/irs-simplifies-penalty-relief-introduces-automatic-process-for-eligible-taxpayers, verified: applies to eligible original returns from tax year 2025 and 2026 quarterly returns; replaces First Time Abate for original due dates on or after Jan. 1, 2027; qualifies with a 3-prior-year (12 consecutive quarters) history; covers failure to file, failure to pay and failure to deposit. ERC: GAO-26-107456 and TAS items [unverified at primary source: not fetched].
- Research `02-tax.md` §2.20 to §2.21; `references/rates-2026.md`.
