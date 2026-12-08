# Nonprofit-parent spin-out playbook (depth for the "additional gates" section of SKILL.md)

All names, amounts and volumes are hypothetical `[Est]`; USD; as of 2026-12-08. Every legal point carries its cite; anything not reached at a primary source is tagged inline. Counsel signs every legal conclusion. Log: `verification/spinout-nonprofit-results.jsonl`.

## Contents
1. Branch first: public charity or private foundation
2. Section 4958 in both directions
3. Supply contract from the nonprofit's side, and Forms 990 Schedules L, R, N
4. Encumbered IP and data
5. State corporate and charitable law
6. People
7. Contracts and regulatory
8. Founder and investor tax at formation
9. Closing checklist, T-90 to T+90 days
10. One-page board decision memo template
11. Worked example (script)

## 1. Branch first: public charity or private foundation

Ask for the IRS classification letter and the latest Form 990 Schedule A (or Form 990-PF) before anything else. The two branches have different taxes, and the same spin-out can be fine under one and prohibited under the other.

| Test | Public charity branch | Private foundation branch |
|---|---|---|
| Insider transactions | §4958 excess benefit tax: 25% on the disqualified person, 10% on a knowing manager, 200% if uncorrected. Applies to a §501(c)(3) organization other than a private foundation (§4958(e)(1)). | §4941 self-dealing: a sale, exchange or leasing of property, or furnishing of goods or services, between the foundation and a disqualified person is self-dealing (§4941(d)(1)(A), (C)). No fair-market-value safe harbor: a bargain sale is self-dealing "regardless of the amount paid" (Reg. §53.4941(d)-2(a)). |
| Equity in the spin-out | Board investment decision with FMV, exit plan, UBIT and private-benefit review | §4943: permitted holdings are 20% of the voting stock less the percentage held by all disqualified persons (§4943(c)(2)(A)); 35% where a third person has effective control (§4943(c)(2)(B)); 2% de minimis (§4943(c)(2)(C)); 5 years to dispose of excess holdings arriving by gift or bequest (§4943(c)(6)). Functionally related businesses and 95%-passive businesses are outside the definition (§4943(d)(3)). |
| Investment standard | Prudence and private benefit | §4944: 10% tax on an investment that jeopardizes the exempt purpose (§4944(a)(1)); program-related investments are carved out (§4944(c)) |
| Grants and spending | n/a | §4945: 20% tax on each taxable expenditure (§4945(a)(1)) |

Number to compute (private foundation): permitted holding = 20% − disqualified persons' combined %. Example: insiders hold 12% of the voting stock, so the foundation may hold 8%; at 58.3% it has excess business holdings of 50.3 points. A foundation parent normally cannot be the 58% holder at all: stop and restructure (licence plus royalty, or a program-related investment reviewed by counsel under §4944(c)).

Number to compute (public charity): the spin-out is a "35-percent controlled entity" if disqualified persons own more than 35% of its total combined voting power (corporation), profits interest (partnership) or beneficial interest (trust) (§4958(f)(3)(A)). Count family members (§4958(f)(1)(B), (f)(4)) and anyone with substantial influence in the last 5 years (§4958(f)(1)(A)). The nonprofit's own holding does not count toward the 35%.

## 2. Section 4958 in both directions

Direction 1, outbound: the IP, data licence and any asset moved to the spin-out. The excess benefit is FMV given up less consideration received. Direction 2, inbound: the ongoing supply contract where the nonprofit pays the spin-out. If the spin-out is a 35-percent controlled entity of insiders, every dollar paid above FMV is an economic benefit "to or for the use of" a disqualified person (§4958(c)(1)(A)). The Direction 2 exposure recurs for as long as the contract runs and is the one most often missed.

| Item | Rule | Cite |
|---|---|---|
| Taxes | 25% of the excess benefit on the disqualified person; 10% on a knowing organization manager (officer, director, trustee); 200% if not corrected in the taxable period | §4958(a)(1), (a)(2), (b); §4958(f)(2) |
| Manager cap | The 10% manager tax is capped at USD 20,000 per excess benefit transaction | §4958(d)(2) |
| Taxable period | Starts on the transaction date and ends at the earlier of the notice of deficiency or the assessment of the 25% tax | §4958(f)(5) |
| Correction | Undo the excess benefit and put the organization in a position no worse than dealing under the highest fiduciary standards: in practice repay the excess in cash with interest | §4958(f)(6); Reg. §53.4958-7(a) |
| Rebuttable presumption | Three conditions: approval in advance by an authorized body made up of members with no conflict; reliance on appropriate comparability data; concurrent documentation (prepared before the later of the next meeting or 60 days after the action) | Reg. §53.4958-6(a), (c)(3) |
| Presumption and non-fixed payments | No presumption for a payment whose amount is not fixed until later, until the amount or a fixed formula is set; a fixed formula may depend on an objective measure such as volume if no one exercises discretion, so draft the price as a fixed per-unit schedule | Reg. §53.4958-6(d); §53.4958-4(a)(3)(ii)(A) |
| Initial contract exception | Section 4958 does not apply to a fixed payment under a binding written contract with a person who was not a disqualified person immediately before signing, unless the person fails to perform substantially | Reg. §53.4958-4(a)(3)(i), (iii), (iv) |
| Exception is fragile | A contract the nonprofit can terminate without the other party's consent and without substantial penalty is treated as a new contract from the earliest effective termination date; an extension, renewal or more-than-incidental price change is a material change and a new contract | Reg. §53.4958-4(a)(3)(v) |

Planning consequence for deal structure. Two features pull in opposite directions: the termination right a CFO wants for the nonprofit (section 3) can forfeit the initial-contract exception, and the exception only helps if the spin-out was not a disqualified person immediately before signing. Do not engineer the signing sequence to fit the exception without counsel: the exception does not touch the private-benefit doctrine (Reg. §1.501(c)(3)-1(d)(1)(ii): the organization must serve "a public rather than a private interest"), and any price outside the FMV range remains a private-benefit and Schedule L problem. Default: price inside the FMV range, obtain the rebuttable presumption, and treat the exception as a backstop.

Rebuttable presumption file for the supply contract: (1) minutes showing the independent directors only, the recused names and that recused persons left the room; (2) per-unit price comparables (at least three arm's-length quotes or contracts for the same read, or a Medicare-anchored range from `healthcare-pricing-and-reimbursement`); (3) concurrent minutes approved within 60 days; (4) the basis for any figure outside the range recorded.

## 3. Supply contract from the nonprofit's side

| Term | CFO check | Number to compute |
|---|---|---|
| Per-unit price | Inside the FMV range with evidence (comparables, cost-plus build, Medicare anchor). Price in USD per read, not a percentage of the nonprofit's revenue. | Price ÷ FMV midpoint − 1; excess = (price − top of range) × volume |
| Volume | Minimum or take-or-pay volume is a commitment that creates the exposure even if clinical need falls; prefer no minimum or a minimum below forecast | Annual minimum × price = fixed obligation |
| Term and renewal | 3 years maximum then re-price against a fresh benchmark; no evergreen | Months to first re-pricing |
| Termination | Nonprofit termination for convenience on 90 days' notice (note the initial-contract trade-off in section 2), for cause and for loss of clearance or licence; transition assistance at no more than cost | Cost of switching vendor, USD |
| Most-favoured pricing | The nonprofit pays no more than the spin-out's lowest price to any comparable customer, with an annual certificate and audit right | Gap to the lowest comparable price, USD per unit |
| Conflict recusal | Any director or officer with spin-out equity or a role recuses from approval, renewal and every price change; the spin-out contract owner at the nonprofit is not conflicted | List of recused persons |
| Data and IP | Nonprofit keeps a licence to results and to its patients' data; escrow of model and source if the spin-out fails | Escrow cost, USD |
| Referral neutrality | Price cannot vary with referrals; no per-referral or per-positive-finding payment without counsel under the healthcare gates | n/a |

Form 990 reporting.
- Schedule L, Part IV (business transactions with interested persons): an interested person includes a 35% controlled entity of an officer, director or other listed person. Report if all payments in the tax year with that person exceeded USD 100,000, or a single transaction's payments exceeded the greater of USD 10,000 or 1% of the filing organization's total revenue (Instructions for Schedule L, Part IV). A supply contract of USD 6.0M a year clears the test by a wide margin.
- Schedule R: a related organization controlled by the filer. A stock corporation is controlled by a person owning more than 50% of its stock by voting power or value (Instructions for Schedule R, Definition of Control). Part V reports transactions between the filer and related organizations. At 58.3% the spin-out is a controlled subsidiary and appears in Schedule R Parts II to V as applicable.
- Schedule N, Part II: a transfer of more than 25% of the FMV of net assets in a year, or in a series of related dispositions, whether or not the organization received adequate consideration; sales or contributions to establish a corporation are named examples (Instructions for Form 990, Glossary, "Significant disposition of net assets"). Compute IP and data FMV ÷ beginning-of-year FMV of net assets. Example: USD 7.0M ÷ USD 40.0M = 17.5%, below 25%, but add every related transfer in the series (equity purchases, loans, equipment) before concluding.
- Confirm form-year specifics at irs.gov for the filing year; this playbook used the instructions available on 2026-12-08.

## 4. Encumbered IP and data

Build a provenance table: asset | who paid | funding instrument | restriction | consent needed | who gives it.

| Funding source | What can be wrong | Check |
|---|---|---|
| Donor-restricted gifts | Net assets with donor restrictions cannot be moved to a for-profit outside the restriction without donor consent or court approval [unverified at primary source: state UPMIFA/cy-pres text not fetched; ASC 958 not retrievable] | Gift agreements for every restricted fund that paid for development; consent or release letter |
| Foundation grants with IP clauses | Grant agreement may reserve a licence, a revenue share or consent to assign | Read every grant agreement; list reserved rights |
| Federal awards | Title to intangible property vests in the recipient but it must be used for the authorized purpose and not encumbered without agency approval (2 CFR 200.315(a)); the government keeps a royalty-free right to copyrighted works and to data for Federal purposes (200.315(b), (d)); patents follow 37 CFR part 401 (200.315(c)). Under Bayh-Dole a nonprofit's funding agreement prohibits assigning rights in a subject invention in the United States without agency approval, except to an invention-management organization (35 U.S.C. 202(c)(7)(A)); the Government gets a licence and march-in rights where action is needed to alleviate health or safety needs (35 U.S.C. 203(a)(2)); exclusive licensees must manufacture substantially in the United States (35 U.S.C. 204). | Award list with award number, dates, subject-invention disclosures, agency approval request before assignment |
| Employees and clinicians | Invention assignment gaps; clinician-authored annotations | Signed assignments for every contributor, including contractors and residents |

Data is usually worth more than code for an AI spin-out. Price it as its own asset.
- Patient or screening data is protected health information unless de-identified. A covered entity may treat data as de-identified only by expert determination or by removing the listed identifiers (45 CFR 164.514(b)(1), (b)(2)); remember dates, small geographic units and image metadata.
- A covered entity or business associate may not sell protected health information except under an authorization that states the disclosure will result in remuneration (45 CFR 164.502(a)(5)(ii)(A); 164.508(a)(4)). A data licence for fees is a sale unless the data are de-identified or an exception applies: counsel decides.
- Disclosures to a vendor that handles PHI for the nonprofit need a business associate agreement with satisfactory assurances (45 CFR 164.502(e)(1)(i)); re-paper every BAA on the spin-out's start date because the spin-out is both a vendor to the nonprofit and, if it holds PHI for its own purposes, a separate regulated party.
- State consumer-health-data and biometric statutes may apply to data outside HIPAA [flag: state-by-state; unverified at primary source: state statutes not fetched].
- Minors' data: the scope of the original consent and the authority of a parent or guardian to consent to secondary use vary by state [flag; unverified at primary source: state consent rules not fetched]. If consent did not cover commercial model training, the data cannot be moved: price a re-consent programme or exclude the cohort.
- Value the data licence separately: scope (field, term, exclusivity), de-identification cost, refresh rate, and the nonprofit's retained rights. Use a relief-from-royalty or cost-to-recreate method and show a range.

## 5. State corporate and charitable law

- Florida nonprofit corporation act, chapter 617 (text as shown at leg.state.fl.us on 2026-12-08; section 617.1202 shows a 2026 amendment in its history line, so confirm the effective date and current text with counsel):
  - Section 617.1201(1)(b): unless the articles or bylaws provide otherwise, the board may authorize a sale, lease, exchange or other disposition of less than substantially all property and assets without member vote.
  - Section 617.1202(1): a disposition of all or substantially all property by a corporation with voting members requires a board resolution and then member approval; 617.1202(4): if there are no voting members, a majority vote of the directors then in office may authorize it.
  - Whether a given carve-out is "substantially all" is a legal conclusion; compute IP, data and contracts as a share of total assets and revenue so counsel can decide.
- Attorney general notice or approval for charitable-asset transfers differs by state and by the charity's domicile and operations [flag: state-by-state; unverified at primary source: state attorney general rules not fetched]. Build a matrix of every state where the nonprofit is registered to solicit.
- Charitable-asset protection doctrine: assets raised for charitable purposes must stay devoted to them, which supports a documented FMV and a purpose-consistent use of the proceeds [flag; unverified at primary source: state case law and statutes not fetched].
- Amend the nonprofit's own bylaws-required approvals: supermajority, committee, and any member or sponsor consent.

## 6. People

| Item | Check | Number |
|---|---|---|
| Offer letters | Written offers on the spin-out's terms, signed before transfer; clinicians who stay at the nonprofit are not moved | Headcount moving |
| Accrued PTO | Transfer the liability with a cash true-up or pay out per state law and policy | Accrued PTO USD at the transfer date |
| Retirement plan | A 403(b) participant who separates from the nonprofit may roll the account to the spin-out's 401(k) because a 403(b) annuity contract and a qualified trust are both eligible retirement plans (§402(c)(8)(B)); loan, vesting and plan-to-plan transfer mechanics are plan-specific [unverified at primary source: plan documents and Reg. §1.403(b)-10 not fetched]; route to `retirement-plan-tax-design` | Account balances moving, USD |
| Dual-hatted officers | One signed time-allocation memo per shared individual: percentage of time by entity, who directs the work, who pays; bill each entity for its share only | Time % by entity; cost USD |
| Executive pay | Aggregate pay from related organizations for the nonprofit's excise-tax test (see `nonprofit-finance-and-compliance`, step 8) | Summed remuneration, USD |
| Non-solicit | Mutual non-solicit and no-hire for 12 months `[Est]`, carve-out for general advertising; check state law on enforceability [flag] | Months |
| Contractor clinicians | Classification, supervision and fee-splitting rules: route to `healthcare-entity-structuring` | Count and annual fees, USD |
| Insiders | Any director or officer taking a role or equity: disqualified-person screen under section 1 and recusal | Roles and % held |

## 7. Contracts and regulatory

| Item | Check | Number |
|---|---|---|
| Customer and hospital contracts | Read each for anti-assignment, change-of-control and exclusivity; obtain written consent or a novation | Revenue under contracts needing consent, USD and % of total |
| Payer enrolment | New entity needs its own enrolment and credentialing; billing under the nonprofit's number for the spin-out's services is a compliance problem: route to `healthcare-pricing-and-reimbursement` and `healthcare-entity-structuring` | Days of enrolment lag × monthly revenue = cash gap |
| FDA clearance holder | A premarket notification is required for a device introduced for the first time by a person required to register and for significant changes (21 CFR 807.81(a)(2), (a)(3)); the mechanics of transferring an existing clearance to a new owner, and the registration and listing updates, are set by FDA guidance and the registration rules [unverified at primary source: 21 CFR part 807 text retrieved contains no change-of-ownership provision; FDA guidance not fetched]; regulatory counsel confirms before the assignment closes | Months to re-clear if the transfer fails |
| Business associate agreements | Re-paper all BAAs (section 4) | Count of BAAs |
| Insurance and licences | Professional liability and cyber policies in the spin-out's name from day one | Premium, USD per year |

## 8. Founder and investor tax at formation

- **Entity form.** A nonprofit that holds an LLC or partnership interest includes its share of any unrelated trade or business income of the partnership, whether or not distributed (§512(c)(1)); a C corporation blocks that pass-through and keeps dividends and gain outside UBTI (§512(b)(1), (5)). Royalties, interest and rent paid by a controlled entity (more than 50% by vote or value) count as UBTI to the extent they reduce the payer's net unrelated income (§512(b)(13)(A), (D)). Default for this fact pattern: a C corporation.
- **§351 control test.** Property transferors must own at least 80% of the voting power and at least 80% of the shares of each other class immediately after the exchange (§351(a); §368(c); Reg. §1.351-1(a)(1)). Investors who contribute cash in the same plan are transferors of property; the exchange need not be simultaneous where the rights of the parties were previously defined (Reg. §1.351-1(a)(1)). Stock issued for services is not treated as issued for property (Reg. §1.351-1(a)(1)(i)), so founder stock counts against the 80%; unexercised options and warrants are not stock for this purpose, but stock issued on exercise for services will count. Number: transferors % = 1 − services-stock %; services stock above 20% of outstanding fails the test.
- **If §351 fails.** The exchange is taxable. For a nonprofit transferor, gain on a sale of property is generally excluded from UBTI (§512(b)(5)), so the cost often falls on the investors and the spin-out's basis. Counsel and the tax-form memo decide; do not accept a failed §351 by accident.
- **§83(b).** Founders' restricted stock issued for services: the election to include the fair market value over the amount paid in income at transfer must be made not later than 30 days after the transfer (§83(b)(1), (b)(2)). With the price set at FMV and cash paid equal to FMV, the inclusion is zero; with a price below FMV the difference is income.
- **§1202.** Stock issued to a taxpayer for property (other than stock) can be QSBS, and stock exchanged for property takes a basis no less than the property's FMV (§1202(c)(1)(B)(i); §1202(i)(1)). The excluded fields include "any trade or business involving the performance of services in the fields of health" (§1202(e)(3)(A)). An AI service that screens and interprets medical studies is at serious risk of being a health-services business; a software licence sold to others may not be. Run `qsbs-1202-planning` steps 1 to 4 on the facts before telling investors the exclusion is available, and do not put a QSBS representation in the term sheet without counsel. The nonprofit, as a tax-exempt holder, gains nothing from QSBS: the benefit is for founders and taxable investors.

## 9. Closing checklist, T-90 to T+90 days

Gates: B = nonprofit board (independent directors only for related-party items); C = counsel sign-off; A = appraiser delivered.

| Day | Step | Owner | Gate |
|---|---|---|---|
| T-90 | Classification letter and Schedule A pulled; branch decided (section 1) | Nonprofit CFO | C |
| T-90 | Perimeter schedule, provenance table (section 4), disqualified-person list and ownership map | CFO; general counsel | C |
| T-80 | Appoint independent appraiser for IP and, separately, the data licence; engage separate counsel for the nonprofit and for the spin-out | Board chair | B |
| T-75 | Federal award, grant and donor-restriction review; send agency approval and donor consent requests | Grants lead; development | C |
| T-70 | HIPAA analysis: de-identification vs authorization; BAA inventory; minors' consent analysis | Privacy officer; counsel | C |
| T-60 | Supply-contract term sheet and per-unit price comparables (section 3); healthcare gates | Nonprofit CFO; spin-out CFO | C |
| T-50 | Carve-out statements, TSA and stand-alone cost (SKILL.md steps 2 to 6) | Spin-out CFO | |
| T-45 | Tax-form memo: entity, §351 control test, UBIT, §83(b), §1202 | Tax counsel | C |
| T-40 | Valuation reports delivered; compare the recorded price to the range | Appraiser | A |
| T-35 | Conflict questionnaires; recusal list; confirm no insider sat on the price committee | Board secretary | B |
| T-30 | Independent directors read the decision memo (section 10) and the reports | Independent directors | B |
| T-21 | Board vote with recusals; minutes drafted the same day | Board chair; secretary | B, C |
| T-14 | Customer consents, payer enrolment filed, regulatory counsel confirms FDA path | Spin-out CEO; regulatory counsel | C |
| T-7 | Offer letters signed; PTO and plan transfer schedules agreed | HR | |
| T-0 | Close: assignment, licence, supply contract, TSA, stock issuance; funds received before IP assigned | CFOs; counsel | C |
| T+5 | §83(b) filings are mailed (deadline 30 days from stock issuance) with proof of mailing | Founders; counsel | |
| T+30 | Minutes approved within 60 days of the vote (presumption); file the §4958 packet | Board secretary | B |
| T+60 | First TSA invoices settled in cash; first supply invoices reviewed against the price schedule | Both CFOs | |
| T+90 | Tie-out of carve-out to parent; Schedule L, R and N flags into the next Form 990 workpapers; calendar the annual price re-test | Nonprofit CFO | |

## 10. One-page board decision memo template (independent directors)

```
To: Independent directors (no director with spin-out equity, role, or family tie)    Date:
From: CFO (not the spin-out's CFO)        Decision requested: approve / reject / defer

1. The decision, in one sentence (what moves, for what consideration, to whom).
2. Conflicts: names recused, nature of interest, confirmation they left the room.
3. Exempt-purpose rationale: how the transaction furthers the mission; alternative of doing nothing or licensing only.
4. Price evidence: appraiser, date, standard of value, FMV range for IP USD __-__; data licence USD __-__;
   consideration proposed USD __ (inside / outside range; if outside, reason).
5. Ownership: nonprofit __% at FMV vs __% at cost; control (>50%) yes/no; Schedule R consequence.
6. Supply contract: price USD __ per read vs FMV range USD __-__; volume __ per year; term; exit rights;
   most-favoured pricing; maximum excess-benefit exposure if the range is wrong (USD).
7. Disqualified-person screen: insiders' % of spin-out vote/profits: __% (35% test: yes/no).
8. Encumbrances cleared: donor consents, grant and federal-award approvals, data rights (HIPAA path).
9. Tax and filings: UBIT result; §351 control test result; Schedule L, R, N triggers; Schedule N % = __.
10. Risks and conditions to close; counsel opinions attached; what would change my recommendation.
Vote: for __ against __ abstain/recused __. Minutes to be approved by [date, within 60 days].
```

## 11. Worked example (script)

```python
# Hypothetical [Est]; USD millions unless stated
ip_lo, ip_mid, ip_hi, cost, cash = 6.0, 7.0, 8.0, 2.4, 5.0   # IP (4.5) + data licence (2.5) at the midpoint
pct = lambda ip: ip/(ip+cash)
print([round(pct(x)*100,1) for x in (ip_lo, ip_mid, ip_hi, cost)])   # 54.5 58.3 61.5 32.4
shift = lambda ip: ip - pct(cost)*(ip+cash)                          # value moved to other holders at cost pricing
print([round(shift(x),2) for x in (ip_lo, ip_mid, ip_hi)])           # 2.43 3.11 3.78
# supply contract
fmv_lo, fmv_hi, price, vol, yrs = 40, 50, 60, 100_000, 3             # USD per read
excess = (price - fmv_hi)*vol*yrs                                     # 3,000,000 (vs top of range)
tax25, tax200, mgr_uncapped = .25*excess, 2.0*excess, .10*excess      # 750,000; 6,000,000; 300,000
mgr_capped_one_txn = min(mgr_uncapped, 20_000)                        # 20,000
```
