---
name: fractional-cfo-liability-shield
description: >-
  Protects a fractional or outsourced CFO personally: screens trust fund recovery penalty exposure (IRC 6672 responsible
  person and willfulness), signature authority and bank-account access, officer title vs consultant role, engagement-letter
  liability terms, D&O and professional liability cover, management representation letters, the independence screen when the
  same firm does attest work, FBAR signature-authority filing, and the exit protocol when a client stops remitting payroll
  taxes. Use for "am I personally liable", "trust fund penalty", "should I sign the rep letter", "client stopped paying
  payroll taxes", "get me on the D&O policy", "limit my liability". Not for scoping or pricing the engagement
  (fractional-engagement-os), payroll deposit mechanics (payroll-tax-compliance), or an IRS exam (tax-controversy-and-risk).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, fractional-engagement-os, payroll-tax-compliance, tax-controversy-and-risk, internal-controls-design, insurance-program-review, payment-fraud-controls]
  feeds: [fractional-engagement-os, turnaround-cfo-playbook, payroll-tax-compliance, deliverable-tieout-review, board-pack-builder]
---

# Fractional CFO Liability Shield

Produces a personal-exposure screen for a fractional or outsourced CFO on one client: who can be assessed the trust fund recovery penalty and for how much, what authority and access the practitioner actually holds, which contract and insurance protections exist, and what to do, in order and in writing, when a client stops remitting payroll taxes. Audience: the practitioner (decision), the client owner (engagement letter, access changes) and the practitioner's own counsel and insurance broker. This is a risk-management screen, not legal advice; counsel confirms every position before it is relied on.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the practitioner's own exposure. Lenses firing by default: tax (the penalty is personal and joint and several), risk and controls (authority is the exposure), people (who is the responsible person), stakeholders (the client, the lender, the IRS). No pricing bullet: fees are set in `fractional-engagement-os`.

- **Exposure follows authority, not title.** The IRS tests status, duty and authority over which creditors are paid; a "consultant" label does not protect a person who decides which bills are paid. Count the practitioner's real powers (signing, releasing payments, approving payroll, filing returns) before relying on the SOW wording. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#rules-of-engagement-in-a-sponsor-owned-finance-role))
- **The one-way door is the first payment you approve after you know.** Willfulness attaches to continuing to pay other creditors once payroll taxes are known unpaid. Treat knowledge as the trigger date and size the exposure from that date; a decision made before knowing is a different fact pattern. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line))
- **Tax lens: the penalty is 100% of the trust fund tax, personally, and the client's insolvency is the trigger.** Contract indemnities and liability caps are paid by the same client that cannot pay payroll taxes. Size the exposure in USD against 12 months of fees, not against the cap. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#delegation-of-authority-doa-and-board-decision-hygiene))
- **Insurance is a named-person question.** A D&O or professional policy responds only if the practitioner is an insured person or the firm is the named insured and the claim is not excluded; get the answer in writing before the first dollar moves, not after the notice arrives. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#rules-of-engagement-in-a-sponsor-owned-finance-role))
- **Sign what you can stand behind, and say what you did.** A management representation letter or a lender certificate is a statement of the practitioner's knowledge; the co-signer test applies. Narrow the sign-off to what was reviewed and list what was not. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#forecast-co-signer-test))
- **Resign authority early and in writing; the exit is cheaper than the defense.** Escalation, a documented demand and removal from bank access cost hours; a Form 4180 interview and an assessment cost months and USD five or six figures. Pre-write the exit trigger into the SOW. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line))

## When to use / when not

| Use | Route instead |
|---|---|
| Taking a new client; reviewing access, title and signing rights before day 1 | Scope, price and capacity → `fractional-engagement-os` (this skill adds the liability terms to its SOW) |
| Client missed or may miss payroll tax deposits | Deposit schedule, 941 tie-out, provider checks → `payroll-tax-compliance`; cash triage → `turnaround-cfo-playbook` |
| IRS letter, Form 4180 request, TFRP proposed assessment | Representation, appeals, penalty relief → `tax-controversy-and-risk` and the client's tax counsel |
| Asked to sign a representation letter or lender compliance certificate | Number tie-out behind the signature → `deliverable-tieout-review`, `lender-reporting-package` |
| Practitioner or firm also does audit, review or compilation work | Independence analysis stays with the CPA firm's quality-control lead; this skill only flags it |
| Foreign bank account signing rights | Full FBAR and Form 8938 screen → `international-tax-compliance-basics` |
| Policy wording, limits, retention | Program design and broker brief → `insurance-program-review` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Practitioner's actual powers: bank signer, online-banking roles, payroll approver, who files 941s, officer title, board seat | Bank portals, payroll provider admin list, org chart, resolutions | Yes | STOP the screen; pull the user-role export from each bank and the payroll provider. Do not rely on the SOW. |
| Engagement letter or SOW, with indemnity, liability cap, exclusions | Signed contract | Yes | Review `fractional-engagement-os` template; mark current terms "not in force". |
| Insurance: D&O, E&O/professional, cyber, crime; insured-person definition; retentions; tax and penalty exclusions | Client and practitioner policies, broker | Yes | Ask the broker for a written confirmation of cover for the named practitioner. |
| Payroll tax status: last 4 quarters of 941 filed and deposited, any IRS notices | `payroll-tax-compliance` tie-out, IRS transcripts | Yes | Request transcripts via the client's Form 8821 or 2848; until then, status is "unknown", not "current". |
| Wages and withholding by quarter (gross wages, federal income tax withheld, employee FICA) | Payroll registers, 941 | If a shortfall exists | Compute from the register; label `[Est]` if from a summary. |
| Foreign financial accounts where the practitioner has signature authority | Client treasury list | If any | Treat as none only after treasury confirms in writing. |
| Whether the same firm provides audit, review or compilation | Firm engagement list | Yes | Ask; default to "independence not cleared". |

## Procedure

**Model routing:** Role and access inventory, exposure arithmetic and policy-term extraction are mechanical (script or Haiku into a worksheet). The responsible-person assessment, willfulness judgment, rep-letter wording and exit decision are judgment (top model), and counsel confirms them.

1. **Inventory authority.** List every power the practitioner holds: bank signer or approver, wire release, payroll approval, tax-return signing, officer title, board seat, e-file PIN, EFTPS access, power of attorney (Form 2848/8821). One row per account or system, with who granted it and when. *Check:* each row has a grant date; any power not needed for the SOW is flagged "remove".
2. **Classify the role for the responsible-person test.** The statute reaches "any person required to collect, truthfully account for, and pay over any tax" who willfully fails to do so, and "person" includes an officer or employee under a duty to perform the act. The IRS tests status, duty and authority, including who signs checks, hires and fires, controls payroll and disbursements and decides which creditors are paid. Score each factor Yes/No for the practitioner. *Check:* 3 or more Yes on creditor-priority, signing and payroll/return control = treat as a potential responsible person. [Data] IRC §6672(a), §6671(b); IRM 5.7.3.4.1.
3. **Remove avoidable authority.** Convert signing rights to approval-only where possible (client's employee releases, practitioner reviews); no sole signer, no sole online-banking admin, no custody of payroll tax deposit funds. Keep a documented dual-control for payroll tax payments. Mere check-signing is not by itself responsibility under IRS guidance, but it is evidence, and delegating authority away does not by itself avoid responsibility. *Check:* after changes, the practitioner cannot move USD 1 without a second person.
4. **Write the engagement letter terms** (route the clause bank to `references/liability-clauses.md`): scope excludes attest, assurance and legal advice; no officer title and no signing authority; reliance limits (deliverables are for the client's management only); client indemnification and the practitioner's limitation of liability (for example fees paid in the prior 12 months [Est]); duty to pay payroll taxes first and a covenant to provide 941 and deposit proof quarterly; right to suspend or terminate for non-remittance; named insurance requirement. *Check:* every clause present; a lawyer reads the indemnity and the cap.
5. **Get named on cover.** Ask the client's broker in writing: is the practitioner (or the firm) an "insured person" under the D&O policy; does the policy exclude taxes, fines and penalties, or sublimit defense costs for them; does cover continue after resignation (extended reporting). Confirm the practitioner's own professional liability policy covers the services and any officer-like role. *Check:* written broker confirmation attached, or "not covered" stated in the risk log. [Est] policy wording varies; read the exclusions and the definition of insured person.
6. **Control representation letters and certificates.** A management representation letter is signed by management, not by the practitioner as adviser; if the practitioner signs as an officer, the personal statement of knowledge is the exposure. Sign only what was reviewed, with a "to the best of my knowledge, based on [listed procedures]" qualifier, and attach the not-checked list. Auditor requirements for representation letters sit in AU-C 580 [unverified at primary source: AICPA professional standards are paywalled; verify current text with the CPA firm]. *Check:* no certificate states a fact the practitioner has not tied out.
7. **Independence screen.** If the same firm or practitioner also performs audit, review or compilation work for the client, the advisory role may impair independence under AICPA rules [unverified at primary source: AICPA Code of Professional Conduct ET 1.200 is paywalled]. Document the nonattest-services safeguards (management makes all decisions, client has the skills to oversee) or decline one of the roles. *Check:* the screen is dated and signed by the firm's independence lead, or the attest engagement is stated "not provided".
8. **FBAR check.** An individual with signature or other authority over a client's foreign financial account may have a filing obligation: the regulation defines signature authority as the ability to control the disposition of money in the account by direct communication, and the reporting threshold is accounts exceeding USD 10,000. The listed exceptions cover bank, listed-company and certain registered-company officers and employees, not a private-company consultant. Route the full test to `international-tax-compliance-basics`. *Check:* either "no signature authority over foreign accounts" confirmed by treasury, or authority removed, or FinCEN 114 added to the practitioner's own calendar (due June 30 for the prior year). [Data] 31 CFR 1010.350(f), 1010.306(c).
9. **Quarterly proof of remittance.** Each quarter, obtain: filed 941 (or transcript), EFTPS deposit confirmations, payroll provider tax-impound reconciliation. Compare withholding per register to deposits. *Check:* deposits >= withholding + employee FICA for every payroll date, or the gap is escalated within 2 business days.
10. **Exit protocol if remittance stops** (the Decision rules table sets the clock): (a) write to the owner and board the same day, with the USD gap, the periods and the personal-liability warning; (b) demand the deposit within 3 business days and confirm what funds exist; (c) stop approving or releasing any payment to other creditors that is not necessary to remit the trust fund tax first; (d) do not "borrow" the tax from the next payroll; (e) retain counsel; (f) resign signing and approval authority in writing and remove bank and payroll access; (g) keep the file. *Check:* a dated letter, a bank-access removal confirmation and a calendar of the 60-day notice clock if the IRS writes.
11. **Respond correctly if the IRS asks.** A trust fund recovery interview uses Form 4180 and is a record of a personal interview; the person may ask to consult an authorized representative and the IRS suspends the interview to permit that. Do not complete the interview without counsel. *Check:* counsel engaged before any interview; the practitioner's account of authority is consistent with the access inventory. [Data] IRM 5.7.4.2.4; IRM 5.7.4.2.3.

## Exposure map

| Exposure | Who is reached | Amount | Protection |
|---|---|---|---|
| Trust fund recovery penalty §6672 | Each responsible person who acts willfully | 100% of the unpaid withheld income tax plus employee FICA, jointly and severally; interest added | Authority removal, dual control, written escalation, resignation |
| Employer share of FICA (§3111) | The company, not the withholding penalty | USD 0 personal under §6672 | None needed beyond company payment; counsel confirms |
| Criminal §7202 | Person who willfully fails to collect or pay over | Felony; statutory fine of up to USD 10,000 and 5 years, with other fine rules not checked | Counsel; do not act willfully |
| Contract claim by client or lender | The practitioner or firm | Per liability cap and policy | Engagement letter, E&O |
| FBAR | The individual with signature authority | Filing obligation; penalties not computed here | Remove authority or file |
| Independence breach | The CPA firm | Regulatory and engagement consequences | Screen, safeguards |
| State trust fund and responsible-person rules | Varies by state | Varies | Counsel by state. [unverified at primary source: no 50-state survey was performed; most states have a responsible-person penalty analogous to §6672] |

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Practitioner is a bank signer or can release payroll or tax payments alone | Remove sole authority within 5 business days, or decline the engagement |
| Practitioner holds an officer title (CFO, treasurer, secretary) | Treat as potential responsible person; require D&O insured-person confirmation in writing before accepting; consider a "consultant" title only if the real powers match |
| 941 deposit missed or any payroll tax unpaid at a payroll date | Written notice to owner within 1 business day; demand cure within 3 business days; stop non-essential disbursements |
| Gap not cured in 5 business days | Retain counsel; resign signing and approval authority; evaluate termination under the SOW |
| Client asks practitioner to prioritize other creditors over payroll tax | Refuse in writing; this is the willfulness fact pattern |
| IRS letter proposing a trust fund assessment | Calendar the 60-day pre-assessment window under §6672(b); engage counsel; protest within the window; no interview without counsel |
| Unpaid trust fund exposure > 12 months of fees | Escalate to the practitioner's own counsel and insurer immediately |
| D&O silent or excludes the practitioner | Require the client to add the practitioner as an insured person (or buy run-off cover) before continuing, or reprice for the uninsured risk |
| Rep letter or certificate asks for a fact not tied out | Qualify, list what was not checked, or do not sign |
| Same firm does audit or review | Independence lead signs the screen; otherwise drop the advisory scope or the attest scope |
| Signature authority over a foreign account | Remove, or add FinCEN 114 to the calendar; route `international-tax-compliance-basics` |

## Formulas

- **Trust fund tax for a quarter** = federal income tax withheld + employee FICA (6.2% Social Security + 1.45% Medicare, up to the Social Security wage base) + any Additional Medicare withheld.
- **Employee FICA** = wages x 7.65% for wages under the Social Security wage base (USD 184,500 for 2026 [unverified at primary source: Federal Register notice 2025-19763 not reachable through the sandbox proxy]). [Data] IRC §3101(a) 6.2% and (b)(1) 1.45%.
- **Employer FICA** = wages x 7.65%, borne by the company; not a §6672 amount.
- **Personal exposure per responsible person** = unpaid trust fund tax (full amount, shared jointly and severally) + interest on the penalty (§6671(a) treats penalties as tax for assessment and collection).
- **Exposure ratio** = personal exposure / (monthly fee x 12).

**Worked example** (client with USD 600,000 of wages over Q3 and Q4 2026, withholding unpaid for both quarters; assumptions stated) [Calc]:

| Item | Calculation | Result |
|---|---|---|
| Gross wages, 2 quarters | given | USD 600,000 |
| Assumption: 20 employees, each under the Social Security cap, none paid more than the Additional Medicare threshold | 600,000 / 20 | USD 30,000 average per employee per 2 quarters [Est] |
| Employee Social Security | 600,000 x 6.2% | USD 37,200 |
| Employee Medicare | 600,000 x 1.45% | USD 8,700 |
| Employee FICA withheld | 37,200 + 8,700 (= 600,000 x 7.65%) | USD 45,900 |
| Federal income tax withheld; assumed average 12% of wages | 600,000 x 12% | USD 72,000 [Est] |
| **Trust fund tax unpaid** | 45,900 + 72,000 | **USD 117,900** |
| Employer FICA (company only) | 600,000 x 7.65% | USD 45,900, outside §6672 |
| Total payroll tax unpaid by the company | 117,900 + 45,900 | USD 163,800 |
| Interest on penalty, illustrative 1 year at an assumed 7% simple | 117,900 x 7% | USD 8,253 [Est] (the rate is set under §6621 and changes quarterly) |
| Personal exposure per responsible person | 117,900 + 8,253 | **USD 126,153 each, jointly and severally** |
| Practitioner fee USD 9,000 per month | 9,000 x 12 | USD 108,000 per year |
| Exposure ratio | 126,153 / 108,000 | 1.17x annual fees |

Reading: two unpaid quarters on an annualized payroll of USD 1.2M (600,000 x 2) create a personal exposure larger than a full year of a USD 9,000-per-month retainer. If a second responsible person is also assessed, each remains liable for the full USD 117,900; the person who pays can recover the excess over their proportionate share from the others under §6672(d), in a separate proceeding. Timing matters: if the practitioner had removed authority at the first miss (Q3 trust fund tax = 117,900 / 2 = USD 58,950 [Est], assuming even quarters), the Q4 exposure is a different fact pattern; counsel decides.

## Deliverable

1. **Verdict line:** `Potential responsible person: yes (signs payroll approvals, decides creditor order). Unpaid trust fund tax USD 117,900 (2 quarters, USD 600,000 wages); personal exposure about USD 126,153, 1.17x annual fees. Remove sole approval authority and send the written demand by [date].`
2. Authority inventory table (system, role, grant date, action: keep/remove).
3. Contract and cover checklist: indemnity, cap, exclusions, D&O insured-person status, E&O, tail.
4. Remittance-proof log: quarter, withheld, deposited, gap, date confirmed.
5. Exit letter drafts (owner/board demand; resignation of authority; access removal request) from `references/liability-clauses.md`, labeled `draft for counsel`.
6. **Not checked:** state responsible-person rules, policy wording not read, IRS account status not pulled, independence rules, attest standards.

House style applies. Every USD figure carries period and basis; assumptions are `[Est]`.

## Failure modes

| Failure | What happens | Prevention |
|---|---|---|
| Relying on the "consultant" label | Authority in fact makes the practitioner a potential responsible person | Authority inventory; remove sole powers |
| Believing the contract cap protects against the IRS | A private-party cap does not reduce a statutory liability to the United States; confirm with counsel [unverified at primary source: no authority fetched] | Size exposure against fees, not the cap |
| Borrowing from payroll tax to pay vendors | The classic willfulness fact; exposure grows each payroll | Pay trust fund tax first; written refusal |
| Learning of the miss and continuing to approve payments | Knowledge plus continued payments to others is the willfulness pattern | Same-day escalation and payment freeze |
| Assuming the payroll provider files and remits | The IRS looks past the provider to people with authority; provider errors still surface as notices | Quarterly proof of remittance |
| Signing a rep letter without tie-out | A false statement attributed to the practitioner | Qualified sign-off and not-checked list |
| Accepting an officer title for convenience | Officer status plus duty creates the person under §6671(b) | Decline title or confirm D&O first |
| Uninsured tail | Claim arrives after resignation; claims-made policy expired | Ask for extended reporting period at exit |
| Discussing facts with the IRS without counsel | Statements on Form 4180 become evidence | Counsel first |

## Red flags

- The practitioner is sole bank signer or sole payroll approver.
- The owner proposes "catching up" payroll taxes after a big receipt while paying other creditors now.
- No 941 or deposit confirmation seen for the latest quarter.
- Officer title on the website or LinkedIn but not in the SOW.
- The D&O broker will not confirm the practitioner is an insured person.
- Same firm quoting both audit and CFO advisory.
- Rep letter or lender certificate drafted by the client for the practitioner's signature.
- Foreign account in the entity map with the practitioner on the signer card.

## Common mistakes

- Assuming only the owner is the responsible person.
- Treating employer FICA as part of the personal penalty; the penalty reaches the trust fund amount.
- Looking only at the engagement-letter cap and not at the insured-person definition.
- Resigning by email to the owner alone, with no bank-access removal and no board notice.
- Waiting for the IRS letter before escalating; the cure window is at the payroll date.
- Keeping online-banking admin because it is convenient.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Before accepting a client | Authority inventory, cover check, SOW terms | Practitioner; counsel reviews the SOW |
| Each payroll date | Deposit confirmation | Client controller; practitioner reviews |
| Quarterly | Remittance-proof log; access review; cover confirmation | Practitioner |
| Annually | Insurance renewal confirmation; FBAR calendar; re-sign SOW terms | Practitioner and broker |
| On any missed deposit | Exit protocol, same day | Practitioner; counsel engaged within 5 business days |

## Sources

- IRC §6672 (penalty), §6671(a)-(b) (assessment and person definition), §7501(a) (special fund in trust), §7202 (willful failure), §3101, §3111, §3102(a), §3402(a), §3403, §6601: US Code via uscode.house.gov, release point 119-154.
- IRM 5.7.3 (responsibility and willfulness) and IRM 5.7.4.2.4 (Form 4180): https://www.irs.gov/irm/part5/irm_05-007-003r and .../irm_05-007-004r.
- 31 CFR 1010.350(f) and 1010.306(c) (FBAR): eCFR, as of 2026-12-01.
- AU-C 580 and AICPA ET 1.200: [unverified at primary source: paywalled]; verify with the CPA firm's quality-control lead.
- Reference clause bank and exit letters: `references/liability-clauses.md`. Verification log: `verification/liability-forecast-results.jsonl`.

## Related

- `fractional-engagement-os`: scope, price, SOW and capacity; its SOW inherits the clauses here.
- `payroll-tax-compliance`: deposit schedules and 941 tie-out.
- `tax-controversy-and-risk`: penalty relief and IRS correspondence.
- `insurance-program-review`: D&O and professional liability program design.
- `turnaround-cfo-playbook`: cash triage when payroll tax is unpaid.
