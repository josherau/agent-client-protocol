---
name: owner-wealth-and-estate-planning
description: >-
  Flags what a CFO must see when a business owner's wealth meets transfer tax: the 2026 estate, gift and GST exemption
  (USD 15,000,000 after OBBBA), liquidity at death and buy-sell funding, succession, annual exclusion gifts, GRATs,
  sales to IDGTs, estate inclusion traps (§2036/§2038), valuation discounts and §2704, §2032A and §6166, private
  foundations, 529 plans and §530A Trump accounts, with a liquidity-at-death calculator and QSBS and exit coordination.
  Use when a user says "estate tax", "what happens to the business if I die", "buy-sell funding", "GRAT", "IDGT",
  "gift shares to my kids", "family limited partnership discount", "529", "Trump account", "foundation". Not for
  drafting trusts or wills (estate counsel), the individual's investment plan, or the sale itself (exit-readiness-program).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, exit-readiness-program, qsbs-1202-planning, ma-tax-structuring, lmm-valuation-and-normalization, insurance-program-review, distributions-and-payout-policy]
  feeds: [tax-planning-meeting, exit-readiness-program, owner-1040-integration, cash-flow-model-builder, tax-controversy-and-risk]
---

# Owner Wealth and Estate Planning

Produces a flag-and-size file for the owner's estate as it touches the business: the federal exemption position, a liquidity-at-death calculation with the funding gap in USD, a buy-sell and succession check, a screen of any gift, trust or entity structure for estate-inclusion traps, and the list of transfer techniques worth taking to estate counsel, each with the CFO numbers counsel needs. Audience: owner, spouse, estate counsel, CPA, insurance advisor. The governing principle: **the CFO sizes cash, timing and traps; estate counsel drafts and signs every instrument.** This skill never drafts a trust, a will or a buy-sell agreement. For the individual's own brief (net worth, beneficiaries, document inventory) call `claude-for-financial-advisors:estate-and-tax-brief`.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to owner wealth and estate planning. The skill is a tax and risk lens on the owner's balance sheet, so the bullets give the cash, exit and risk consequences. Lenses firing by default: tax, cash and capital, risk, value (exit), people (succession).

- **Size the nine-month cash call before any transfer technique.** Estate tax return and payment fall due 9 months after death (§6075(a)); at 40% above the exemption, a business that is most of the estate produces a bill many times the liquid assets. The first deliverable is the gap in USD, not a trust structure. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#liquidity-sizing-the-18--95-rule-and-armageddon-buffer); [FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash))
- **Count only cash that will exist on the day, and in whose name.** Life insurance owned by the owner is in the estate; proceeds an estate must use to pay its taxes are in the estate; a buy-sell with unfunded or untested funding is paper. Ask who owns each policy, who pays the premium, and whether the carrier will pay a contested claim. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#insurance-reality-check))
- **One value for the gift and for the exit.** The appraisal that supports a gift discount and the price in the LOI are read together by a buyer's diligence team and an IRS examiner. Sequence transfers well before a signed LOI, and have the same preparer reconcile the two values. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist))
- **Tax lens: estate tax saved versus basis step-up lost.** Stock gifted or sold to a grantor trust keeps carryover basis, while stock held at death takes a basis equal to fair market value; the 40% estate rate beats a 23.8% [Est] gain rate only when growth is large and a sale is unlikely. Run both numbers on every technique. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Transfers are one-way doors; commit on conditions.** A completed gift, a trust sale or a GRAT term cannot be undone if the exit falls through, the owner's health changes or the law moves. Use the exemption in stages tied to triggers (valuation date, health, signed LOI), and keep the owner's own liquidity whole. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Death, valuation and credit hit together.** The owner's death can trip key-person and change-of-control covenants, move customers and employees, and set the valuation date at the worst moment. Stress the liquidity gap at a business value 30% lower and with no bank support [Est]. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))

## When to use / when not

| Use | Route instead |
|---|---|
| Owner asks what the estate bill would be and how it would be paid | Individual net-worth and document brief → `claude-for-financial-advisors:estate-and-tax-brief` |
| Buy-sell agreement, key-person insurance, succession plan review | Policy and coverage adequacy → `insurance-program-review` |
| Owner considering gifts of shares, a GRAT, a sale to a trust, a family entity | Drafting any trust, will, FLP or buy-sell → estate counsel (this skill only prepares the numbers) |
| Business sale 12-24 months out, owner wants to move value to heirs first | The sale, CRT funding, gift sequencing → `exit-readiness-program`; deal tax → `ma-tax-structuring` |
| Founder holds QSBS and wants to gift or hold to death | Eligibility, cap and §1045 → `qsbs-1202-planning` |
| Appraisal for a gift, buy-sell price or §6166 value | Valuation method and normalization → `lmm-valuation-and-normalization` |
| Large giving, DAF, QCD, home sale | Individual items → `owner-1040-integration`; corporate floor → `year-end-tax-close` |
| IRS notice on a gift or estate return, or a promoter pitch | `tax-controversy-and-risk` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Owner and spouse: citizenship, domicile states, ages, health flag, marital status | Owner | Yes | STOP. Ask. Citizenship changes the marital deduction and the annual exclusion. |
| Balance sheet by asset class: business interests (with latest appraisal and date), securities, real estate, retirement accounts, other | Owner, CPA, `client-context-setup` | Yes | STOP for the calculator; list the classes missing. |
| Debts and personal guarantees of the owner (bank, SBA, leases) | Lender files, covenant tracker | Yes | Ask; guarantees are claims on the estate. |
| Life insurance schedule: carrier, face amount, owner, beneficiary, premium payer, purpose (personal, key person, buy-sell) | Policies, broker | Yes | Ask; "who owns it" is the first question. |
| Buy-sell or shareholder/operating agreement, with date and last price update | Counsel | Yes if co-owners | Ask; if none exists, say so in the file. |
| Prior gifts: Form 709 history, GST allocations, trusts already created, any prior §2036-type retained interests | Owner, CPA | Yes | Ask; adjusted taxable gifts reduce the exemption left. |
| Wills, trusts, powers of attorney, successor roles, named executor | Estate counsel | Yes | Ask; absent documents are a Red flag. |
| State of domicile and any state estate or inheritance tax estimate | Estate counsel | Yes | Mark "state tax: not estimated" and carry USD 0 only as a labeled placeholder. |
| Planned exit date and indicative value, if any | Owner | Yes | Ask; a planned sale reorders everything (see step 8). |

If `clients/<client>/CLIENT.md` is absent, ask these before starting:

1. Is the owner's death or disability the event that would force a sale, a buyout or a lender call today?
2. Who owns the shares or units (owner, spouse, trusts, family entity) and in what classes (voting or non-voting)?
3. Is there a funded buy-sell, and who would run the business for the first 9 months?
4. What does the owner want: control to a successor, equal treatment of children, a sale, philanthropy?
5. Who is the estate counsel and has anyone reviewed the documents in the last 3 years?

## Procedure

**Model routing:** Steps 2 and 3 (calculator and funding arithmetic) are mechanical: Haiku or script. Steps 1, 4-9 (position, trap screen, technique flags, coordination, counsel package) need judgment: top model.

1. **Position the estate against the exemption.** For 2026 the basic exclusion amount is USD 15,000,000 per person ("the basic exclusion amount is $15,000,000", §2010(c)(3)(A), set by OBBBA §70106) and the GST exemption equals it (§2631(c); Rev. Proc. 2025-32 §2.14). It is indexed for decedents dying after 2026 (§2010(c)(3)(B)). A surviving spouse can add the "deceased spousal unused exclusion amount", but only if the executor files an estate tax return that computes it and elects (§2010(c)(5)(A)); a late election is available up to the fifth anniversary of death for estates not otherwise required to file (Rev. Proc. 2022-32 §2). A return is required when the gross estate exceeds the exclusion (§6018(a)(1)), after reducing for adjusted taxable gifts (§6018(a)(3)). Gifts made under the higher exclusion are protected from later clawback (Reg. §20.2010-1(c)). Top rate 40% above the first USD 1,000,000 of the tentative tax base (§2001(c)). *Check:* a table of gross estate plus adjusted taxable gifts, exemption used, DSUE available or lost, for owner and spouse; state tax flagged as outside this file.
2. **Run the liquidity-at-death calculator** (Formulas, and `references/liquidity-calculator.md`). *Check:* the cash call at month 9, the sources in the estate, the sources outside the estate (and whether anyone is obliged to lend or buy), and the gap are each a USD figure; the 30%-lower-value stress is shown.
3. **Close the gap with the funding menu, cheapest first**, then record what each tool does to the business:
   - **Buy-sell funded by insurance.** For estate-tax valuation a buy-sell price is respected only if it is "a bona fide business arrangement", "not a device to transfer such property to members of the decedent's family for less than full and adequate consideration", and "comparable to similar arrangements entered into by persons in an arms' length transaction" (§2703(b)); otherwise the agreement is disregarded (§2703(a)). A redemption-funded agreement has its own trap: company-owned insurance proceeds can raise the value the estate is taxed on, and the Supreme Court addressed this in *Connelly v. United States*, 602 U.S. 257 (2024) [unverified at primary source: opinion not retrievable through the session proxy]; have counsel and the valuation firm confirm treatment before choosing redemption over cross-purchase.
   - **Insurance ownership.** Proceeds are in the estate if "receivable by the executor" or if the decedent held "incidents of ownership" (§2042(1)-(2)); proceeds payable to a trust under a legally binding obligation to pay estate taxes are included to that extent (Reg. §20.2042-1(b)(1)). A transfer of a policy within 3 years of death is pulled back (§2035(a)). An irrevocable trust owning the policy is counsel's design; the CFO's check is premium funding capacity and that the trust is not obliged to pay the estate's taxes.
   - **§303 redemption.** A corporation's redemption of estate stock is treated "as a distribution in full payment in exchange for the stock" up to the estate taxes plus funeral and administration expenses (§303(a)), if the stock exceeds 35% of the gross estate less §2053/§2054 deductions (§303(b)(2)(A)). It needs company cash or debt capacity; test covenants.
   - **§6166 deferral** (below) and **§6161** extension "for reasonable cause" (§6161(a)(2)).
   - **§2032A special-use valuation** where real property used in the business qualifies (below).
   *Check:* the gap after each tool is shown; the plan states who pays premiums, who holds the policy, and which tool the first dollar comes from.
4. **Test §6166 eligibility and the cost.** The executor may elect to pay in "2 or more (but not exceeding 10) equal installments" if the closely held business interest "exceeds 35 percent of the adjusted gross estate" (§6166(a)(1)); the first installment may be due up to 5 years after the tax due date (§6166(a)(3)). Adjusted gross estate is the gross estate less §2053/§2054 deductions (§6166(b)(6)). An interest qualifies if, for stock, 20% or more of voting stock is in the gross estate or the corporation had 45 or fewer shareholders (§6166(b)(1)(C)). Interest runs at 2% on the "2-percent portion" and at 45% of the underpayment rate on the rest (§6601(j)(1)); for 2026 decedents the dollar amount used for the 2-percent portion is USD 1,940,000 (Rev. Proc. 2025-32 §4.51). Deferral accelerates if dispositions and withdrawals reach 50% of the interest (§6166(g)(1)(A)), so a sale of the business after death ends it. *Check:* the 35% test and the deferrable tax in USD; the annual interest cost with the rate marked [Est]; an acceleration trigger written into the succession plan.
5. **Screen every existing and planned structure for estate inclusion** (see "Inclusion-trap screen"). *Check:* each trust, entity and policy has a one-line finding: included, excluded, or counsel to confirm.
6. **Flag the transfer techniques** (see "Transfer techniques to take to counsel"): annual exclusion gifts, GRAT, sale to an IDGT, discounted gifts of entity interests. For each, state the hurdle, the CFO inputs and the trade-offs. *Check:* every technique shows estate tax saved and basis step-up lost, both in USD.
7. **Flag philanthropy and family accounts** (see "Philanthropy and family accounts"): private foundation versus DAF, 529 plans, §530A accounts. *Check:* the cash and control consequences for the business are stated.
8. **Coordinate with QSBS and the exit.** Gifts and a sale both change the exit; see "Coordination with QSBS and the exit". *Check:* a dated sequence of gifts, appraisals, LOI and closing; no transfer sits in the window around a signed LOI without counsel's written view.
9. **Assemble the counsel package and stage outputs as `proposed`.** Nothing is signed, filed, funded or transferred by this skill. *Check:* the package lists the open questions for counsel by name.

### Inclusion-trap screen (§2035, §2036, §2038, §2042)

- **Retained enjoyment.** The gross estate includes property the decedent transferred but kept "the possession or enjoyment of, or the right to the income from" for life or an uncertain period (§2036(a)(1)), or the right alone or with others "to designate the persons who shall possess or enjoy" it (§2036(a)(2)), unless it was a bona fide sale for adequate and full consideration. Retained voting rights in a "controlled corporation" (20% or more of voting power during the 3 years before death) count as retained enjoyment (§2036(b)).
- **Powers.** Inclusion also applies where enjoyment was subject at death to change by the decedent's power "to alter, amend, revoke, or terminate" (§2038(a)(1), (b)).
- **Three-year rule.** A transfer or relinquished power within 3 years of death is pulled back if it would have been included under §2036, §2037, §2038 or §2042 (§2035(a)).
- **Family entities.** The classic §2036 fact patterns are family entities where the owner keeps using the assets or controls distributions: personal expenses paid from the entity, distributions that stop when the owner needs cash, late formation with no business purpose, and commingled accounts. *Estate of Powell*, 148 T.C. 392 (2017) [unverified at primary source: opinion not retrieved]. CFO test: could the entity pay the owner's bills? Does the owner hold enough cash outside it? Do the minutes and distributions match the agreement?
- **Example [Calc].** Parent transfers a USD 5,000,000 business interest to a trust and keeps the right to income for life: the interest is included at its date-of-death value (§2036(a)(1)), so if it has grown to USD 8,000,000 the estate tax at 40% is USD 3,200,000, the same as if no transfer had been made. The family took on trust costs and gained nothing. Fix the design before funding, not after.
- *Check:* no transferor keeps income, voting control of a 20%-voting-power corporation, a power to revoke or amend, or unrestricted use of the asset.

### Transfer techniques to take to counsel

Prepare the numbers; counsel drafts. Every technique below needs the gift tax return (Form 709, due April 15 after the year, §6075(b)(1)) and an appraisal the CFO has reconciled to the exit value.

- **Annual exclusion gifts (§2503(b)).** "The first $19,000 of gifts to any person (other than gifts of future interests in property)" are excluded for 2026 (Rev. Proc. 2025-32 §4.42(1)); a non-citizen spouse limit is USD 194,000 (§4.42(2)). Spouses may split gifts only if both consent for all gifts in the year (§2513(a)(1)-(2)). Gifts in trust qualify only if the beneficiary has a present interest (Crummey-type withdrawal rights are counsel's drafting; *Crummey v. Commissioner*, 397 F.2d 82 (9th Cir. 1968) [unverified at primary source: opinion not retrieved]). Gifts of closely held shares with transfer restrictions may be future interests; counsel confirms. Direct payments of tuition or medical expenses are not gifts (§2503(e)(1)). Example [Calc]: two spouses, 3 children and 2 grandchildren, split gifts: 5 × USD 19,000 × 2 = USD 190,000 per year out of the estate; at a 40% marginal estate rate, USD 76,000 of future estate tax avoided per year if the estate would otherwise exceed the exemption.
- **GRAT (§2702).** A retained interest that is not a qualified interest is valued at zero (§2702(a)(2)(A)); a qualified interest includes "the right to receive fixed amounts payable not less frequently than annually" (§2702(b)(1)), valued under §7520 (§2702(a)(2)(B)), at 120% of the federal midterm rate (§7520(a)(2)). The annuity may rise at most 120% a year (Reg. §25.2702-3(b)(1)(ii)(A)), a note in satisfaction of an annuity "does not constitute payment" (§25.2702-3(b)(1)(i)), and payment is due within 105 days after the anniversary (§25.2702-3(b)(4)). The grantor must outlive the term or the assets return to the estate (§2036(a)(1)). It wins only if the asset beats the §7520 hurdle. CFO flag: the company must have the cash or the stock to pay the annuity each year without breaching covenants. Worked example [Calc, rates [Est]]: USD 6,000,000 of company stock in a 2-year zeroed-out GRAT at an assumed 5% hurdle gives an annuity of USD 3,226,829 a year; if the stock grows 12% a year USD 685,522 remains for the children and about USD 274,209 of estate tax at 40% is saved; if it grows only 4% the remainder is USD 0 and the family is back where it started less fees. A valuation discount on the funded interest raises the leverage but also the audit risk (below).
- **Sale to an intentionally defective grantor trust (IDGT).** Trust items are "included in computing the taxable income and credits of the grantor" (§671); common triggers are a power to reacquire corpus by substituting equivalent value in a nonfiduciary capacity (§675(4)(C)) or income to the grantor's spouse (§677(a)). The grantor paying the trust's income tax is not a gift (Rev. Rul. 2004-64); the note should bear at least the applicable federal rate (§1274(d); §7872). No statute blesses the sale-for-note structure; its income-tax treatment rests on rulings and practice (Rev. Rul. 85-13 [unverified at primary source: ruling not retrievable]). Assets in the trust do not get a basis step-up at death unless included in the estate (Rev. Rul. 2023-2). S corporation stock may be held by a trust "all of which is treated ... as owned by an individual" who is a US citizen or resident (§1361(c)(2)(A)(i)); voting and non-voting common stock are one class (§1361(c)(4)). Worked example [Calc, rates [Est]]: USD 10,000,000 of company stock (pro rata value), a 25% combined discount [Est] and a USD 7,500,000 note at an assumed 4.5% AFR (interest USD 337,500 a year), plus a seed gift of USD 750,000 (about 10%, a convention, not a rule). If the stock grows 8% a year for 9 years to USD 19,990,046, the trust repays USD 7,500,000 and keeps about USD 12,490,046 (before the seed gift and net of note interest paid from distributions) outside the estate: estate tax saved about USD 4,996,018 at 40%. Basis step-up lost if heirs later sell: about 23.8% [Est] × USD 12,490,046 = USD 2,972,631 of gain tax, so the technique pays when a sale is unlikely or growth is large. CFO flag: distributions to the trust must cover the note interest and the grantor's tax on trust income; test the company's distribution capacity against covenants. If growth is below the AFR, the technique loses. Do not sell an existing installment note to the trust (a disposition under §453B; see `ma-tax-structuring`).
- **Valuation discounts and §2704.** If the transferor and family control an entity, "any applicable restriction shall be disregarded in determining the value of the transferred interest" (§2704(b)(1)); a lapse of a voting or liquidation right is a taxable transfer (§2704(a)(1)). Commercially reasonable restrictions from an unrelated lender and those imposed by law are excepted (§2704(b)(3)). Restrictions and buy-sell options are separately disregarded unless they meet §2703(b). The 2016 proposed regulations that would have narrowed discounts were withdrawn on 20 October 2017 (82 FR 48779). Discount percentages are appraisal output, not a rule; require a qualified appraisal that supports the exit-value story. Example [Calc]: USD 10,000,000 of entity assets and a 30% combined discount [Est] value a gifted non-controlling interest at USD 7,000,000: USD 3,000,000 less transfer value, USD 1,200,000 of tax shifted at 40%, subject to the §2036 test above and valuation penalties.
- **Basis and income-tax trade-off on every technique.** Property included in the estate takes fair market value at death (§1014(a)(1)); property that is not included does not (Rev. Rul. 2023-2). Prefer to keep low-basis, high-growth assets that will be held to death inside the estate if the exemption covers them, and move high-basis or fast-growth assets out.

### Special-use valuation and §6166 for operating businesses

- **§2032A.** The executor may value qualified real property at its use value if 50% or more of the adjusted value of the gross estate is real or personal property used in a qualified use and passing to qualified heirs, and 25% or more is real property meeting the same tests (§2032A(b)(1)(A)-(B)). Qualified use is farming or "use in a trade or business other than the trade or business of farming" (§2032A(b)(2)). The aggregate reduction cannot exceed USD 1,460,000 for 2026 decedents (Rev. Proc. 2025-32 §4.41; statutory base USD 750,000 indexed, §2032A(a)(2)-(3)). If the heir disposes of the property or stops the qualified use "within 10 years after the decedent's death" an additional estate tax applies (§2032A(c)(1)); a recapture agreement is required (§2032A(d)(2)). The cap makes it a modest tool for an estate of tens of millions; at 40% a USD 1,460,000 reduction saves at most USD 584,000 of tax. Counsel decides whether to elect.
- **§6166.** See step 4. The election and the 35% test are measured on the estate, so a pre-death gift of business interests can break the test; run it before lifetime transfers.

### Philanthropy and family accounts

- **Private foundation (§§4940-4945).** Net investment income is taxed at "1.39 percent" (§4940(a)); self-dealing carries "10 percent of the amount involved" per year on the self-dealer (§4941(a)(1)) and 5% on managers (§4941(a)(2)); undistributed income carries 30% (§4942(a)); the minimum investment return is "5 percent of the excess" of non-exempt-use assets over acquisition debt (§4942(e)(1)); excess business holdings carry 10% of value (§4943(a)(1)); jeopardizing investments 10% (§4944(a)(1)); taxable expenditures 20% (§4945(a)(1)). Permitted holdings in a business corporation are 20% of voting stock, reduced by the holdings of disqualified persons (§4943(c)(2)(A)), or 35% in some cases (§4943(c)(2)(B)), so the family cannot park a controlling stake in a foundation. A gift of appreciated property other than qualified appreciated stock to a private foundation is deducted at basis, not value: the deduction is reduced by the long-term gain "to or for the use of a private foundation" (§170(e)(1)(B)(ii)); "qualified appreciated stock" needs market quotations on an established market (§170(e)(5)(A)-(B)), so closely held stock does not qualify. Payout example [Calc]: a USD 5,000,000 foundation must distribute at least 5% × USD 5,000,000 = USD 250,000 a year; excise tax on USD 200,000 of net investment income is USD 2,780. A DAF is the lighter alternative for most owners; see `owner-1040-integration`.
- **529 plans (§529).** A contribution is "a completed gift ... not a future interest" (§529(c)(2)(A)); a donor may elect to spread contributions above the annual exclusion "ratably over the 5-year period" (§529(c)(2)(B)): 5 × USD 19,000 = USD 95,000 per donor per beneficiary in 2026. A donor who dies within the period has the later years' share included in the estate (§529(c)(4)(C)); otherwise no amount is in the donor's estate by reason of the interest (§529(c)(4)(A)). Elementary and secondary expenses count as qualified expenses (§529(c)(7)) and the cap on such distributions is "not more than $20,000" a year per beneficiary (§529(e)(3)(A), after OBBBA §70413). Non-qualified earnings draw the additional tax of §530(d)(4) (§529(c)(6)). Example [Calc]: grandparents contribute USD 95,000 in 2026 with the 5-year election: USD 95,000 leaves the estate immediately, USD 38,000 of potential tax at 40%.
- **§530A Trump accounts (enacted by OBBBA §70204, in the Code).** §530A applies to taxable years beginning after 31 December 2025. A Trump account is treated like a traditional IRA (§530A(a)) for a beneficiary under 18; contributions are capped at USD 5,000 a year (§530A(c)(2)(A)), indexed after 2027, with "exempt contributions" limited to rollovers, qualified general contributions and the USD 1,000 pilot deposit under §6434 (§530A(c)(2)(B)); no §219 deduction (§530A(c)(1)); "no distribution shall be allowed before the first day of the calendar year in which the account beneficiary attains age 18" (§530A(d)(1)); no contribution is accepted before the date 12 months after enactment (§530A(b)(1)(C)(i)(I)), meaning 4 July 2026. Investments are limited to low-cost index funds (§530A(b)(3)). An employer may exclude up to USD 2,500 per employee a year contributed under a written program (§128(b)(1), (c)); because employer contributions are not among the exempt categories in §530A(c)(2)(B), they count toward the USD 5,000 limit. The pilot deposit applies to a qualifying child born after 31 December 2024 and before 1 January 2029 (§6434(c)(1)). Benefit design belongs in `headcount-cost-modeling`.

### Coordination with QSBS and the exit

- **Gifts and QSBS stacking.** On a gift or a transfer at death the transferee is treated as acquiring the stock in the same manner and as holding it for the transferor's continuous holding period (§1202(h)(1)-(2)). A gift to a non-grantor trust or a family member gives that taxpayer its own exclusion cap (see `qsbs-1202-planning`). A GRAT or IDGT is a grantor trust: its items are the grantor's (§671), so the trust does not add a new cap. The CFO choice is the cap versus the control and cash given up.
- **Death versus sale.** Stock included in the estate takes fair market value basis (§1014(a)(1)), so the QSBS exclusion matters only for gain after death; for an older founder compare the exclusion on an early sale with a step-up and a deferred sale.
- **Installment notes.** Gifting or selling a seller note is a disposition: "gain or loss shall result" (§453B(a)); see the section added to `ma-tax-structuring`.
- **CRT and pre-sale gifts.** Charitable remainder trusts and sequencing of gifts before a sale are in `exit-readiness-program`; do not gift shares after a binding agreement to sell them.
- **Timing.** Appraise and transfer before the process starts, document non-tax purpose, and keep the transfer dates ahead of the LOI window; a transfer close to a signed deal invites step-transaction and valuation challenge (Reg. §1.701-2 and the section on substance in `exit-readiness-program`).

### Escalate to estate counsel before proceeding

- Any trust, will, buy-sell, shareholder agreement or family entity to be drafted, amended or funded.
- Any retained interest, power or use of an asset the owner has transferred (inclusion risk).
- Any sale of a business interest to a trust, any note, and any appraisal used for gift or buy-sell purposes.
- Elections: portability, GST allocation, §6166, §2032A, §303.
- Owner incapacity or a change in citizenship, domicile or marital status.
- Possible state estate or inheritance tax, which this skill does not compute.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Gross estate plus adjusted taxable gifts < 70% of USD 15,000,000 per person [H] | Documentation only: wills, portability, buy-sell funding and liquidity. No transfer technique. |
| Between 70% and 100% of the exemption [H] | Watch: model growth and an exit at the indicative price; the exit can push the estate over. Annual exclusion gifts. |
| Above the exemption | Full file: calculator, funding menu, techniques, inclusion screen. |
| Liquid sources inside the estate < 100% of the month-9 cash call | A funding tool is required; a gap above 25% of the business value [H] needs the owner's decision before year-end. |
| Business interest > 35% of adjusted gross estate | §6166 and §303 candidates; test acceleration and covenants. |
| Buy-sell price older than 24 months [H] or never re-appraised | Reprice; confirm funding; counsel confirms §2703 position. |
| Owner keeps income, voting or use of a transferred asset | Inclusion risk (§2036); do not proceed until counsel clears. |
| Asset expected to grow faster than the §7520 rate and the owner is healthy | GRAT candidate. Otherwise skip. |
| Growth rate on the asset ≤ AFR on the note | IDGT sale loses; skip. |
| Asset will be held to death and exemption covers it | Prefer step-up: do not gift low-basis assets. |
| Exit within 24 months | Complete any gift or trust sale before the process starts; no transfers inside the LOI window. |
| Foundation funded with closely held stock | Deduction at basis only (§170(e)(1)(B)(ii)); check §4943 limits; prefer a DAF or cash. |

## Formulas

**Liquidity-at-death calculator** (2026 decedent; full worksheet in `references/liquidity-calculator.md`):

- **Taxable estate** = gross estate − (§2053 debts and expenses + §2055 charitable + §2056 marital deductions).
- **Federal estate tax** = 40% × max(0, taxable estate + adjusted taxable gifts − basic exclusion amount − DSUE), valid above USD 1,000,000 of base because the tentative tax rate is 40% above that level and the credit is the tentative tax on the exclusion (§2001(c); §2010(c)). Ignores prior gift tax paid and state tax.
- **Month-9 cash call** = estate tax + debts payable + funeral and administration + state tax (input) + buy-sell price due (if any, from the entity or estate).
- **Sources in the estate** = cash and marketable securities × (1 − haircut) + insurance proceeds the estate receives (§2042) + business distributions available.
- **Gap** = month-9 cash call − sources in the estate − sources outside the estate that someone is legally obliged to supply.
- **§6166 test** = business interest ÷ (gross estate − §2053/§2054 deductions) > 35%; deferrable tax = estate tax × business interest ÷ adjusted gross estate (§6166(a)(2), before the §6166(b)(5) detail).
- **§303 capacity** = estate taxes + funeral and administration expenses (§303(a)); company must hold the cash or debt capacity.
- **2-percent portion (2026)** = 40% × USD 1,940,000 = USD 776,000 of tax, interest at 2%; the rest at 45% of the underpayment rate (§6601(j)).

**Worked example** (USD, 2026 decedent, single owner, no prior gifts) [Calc]:

| Item | Value |
|---|---|
| Business interest (100% of an S corporation, appraised) | USD 40,000,000 |
| Marketable securities and cash | USD 5,000,000 |
| Residence and other real estate | USD 3,000,000 |
| Life insurance owned by the owner (included, §2042(2)) | USD 2,000,000 |
| **Gross estate** | **USD 50,000,000** |
| Less debts USD 1,000,000 and funeral and administration USD 1,000,000 | USD 2,000,000 |
| **Taxable estate** | **USD 48,000,000** |
| Federal estate tax = 40% × (USD 48,000,000 − USD 15,000,000) | **USD 13,200,000** |
| **Month-9 cash call** (tax USD 13,200,000 + debts USD 1,000,000 + administration USD 1,000,000; state tax: not estimated) | **USD 15,200,000** |
| Sources in the estate: securities USD 5,000,000 + owned policy USD 2,000,000 | USD 7,000,000 |
| **Gap** | **USD 8,200,000** |
| Same estate with a second USD 10,000,000 policy owned by an irrevocable trust | Counts only if the trustee is free to lend or buy assets; if obliged to pay estate taxes it is included (Reg. §20.2042-1(b)(1)) |
| §6166 test: USD 40,000,000 ÷ USD 48,000,000 | 83.3% > 35%: eligible |
| Deferrable tax: USD 13,200,000 × 83.3% | USD 11,000,000, in 10 equal installments of USD 1,100,000 after a deferral of up to 5 years |
| Cash call after §6166 (USD 2,200,000 tax + USD 2,000,000 debts and expenses) | USD 4,200,000, below the USD 7,000,000 sources: gap closed |
| Annual interest while deferred (rate [Est] 7% underpayment rate): 2% × USD 776,000 + 45% × 7% × USD 10,224,000 | USD 15,520 + USD 322,056 = about USD 337,576 |
| §303 redemption ceiling | Taxes USD 13,200,000 + funeral and administration USD 1,000,000 = USD 14,200,000 |
| Acceleration risk | A sale of the business after death that disposes of 50% or more ends the deferral (§6166(g)(1)(A)) |
| Stress: business value falls 30% to USD 28,000,000 | Gross estate USD 38,000,000, tax USD 8,400,000; §6166 test 28 ÷ 36 = 77.8% still eligible; re-run the gap |

## Deliverable

1. **Verdict first:** `Owner A: gross estate USD 50,000,000 vs exemption USD 15,000,000; federal estate tax about USD 13,200,000 due month 9; liquid sources USD 7,000,000; gap USD 8,200,000; §6166 eligible (83.3%); first action: fund or restructure the buy-sell and appoint the 9-month operator.` (format; fill from data)
2. **Exemption and portability table** for owner and spouse (step 1).
3. **Liquidity-at-death worksheet** with the base case and the 30%-lower stress (`references/liquidity-calculator.md`).
4. **Funding and succession check:** buy-sell status, insurance schedule by owner and payer, the 9-month operator, covenant and change-of-control notes.
5. **Inclusion-trap findings** by structure, and **technique flags** with the estate tax saved and basis step-up lost for each.
6. **Counsel package** with open questions, all outputs labeled `proposed`.
7. **Not checked:** state estate and inheritance tax, the individual's investments, legal sufficiency of any document, the December 2026 §7520 and AFR rates (read from the monthly IRS revenue ruling).

## Red flags

- Owner is the business's only decision-maker, with no successor named and no buy-sell.
- Buy-sell price set years ago and never updated, or insurance owned by the person it insures.
- Funded policies lapse for non-payment, or premiums are paid by the entity with no accounting for the effect on its value.
- A family entity or trust where the owner pays personal expenses or controls distributions.
- A gift or trust sale inside the window before a signed LOI, or an appraisal that differs from the LOI by a wide margin.
- Promoter pitch for a "zero tax" estate structure: route to `tax-strategy-lens` and `tax-controversy-and-risk`.
- No portability election filed after a spouse's death (the exemption of the first spouse to die is lost unless elected).
- Foundation holding a large stake in the family company.

## Common mistakes

- Treating the exemption as a reason to do nothing: the business can outgrow USD 15,000,000 and a sale can push the estate over it.
- Planning the trust before sizing the cash gap.
- Assuming insurance owned by the owner or payable to the estate is outside the taxable estate.
- Gifting low-basis, hold-to-death assets and giving up the step-up.
- Using a discount percentage from a blog instead of an appraisal that supports the exit value.
- Forgetting that annuity payments and note interest must be paid in cash by a business that may be restricted by covenants.
- Running the calculator on the owner's net worth instead of the cash that exists on day 270.
- Copying atlas examples without the assumptions: every rate here marked [Est] is a placeholder.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Annually in Q4 | Update balance sheet, appraisal, insurance schedule; re-run calculator; annual exclusion gifts by 31 December | CFO prepares; owner approves; counsel reviews |
| On a change in business value of 20% or more [H], a marriage, birth, death or move | Re-run steps 1-3 | CFO |
| Every 24 months [H] | Review buy-sell price, funding and successor | CFO with counsel |
| On a signed LOI or sale process | Freeze transfers; coordinate with `exit-readiness-program` | CFO; counsel |
| On any IRS notice about gifts or an estate return | Route to `tax-controversy-and-risk` | CFO; counsel |

## Sources

- IRC §§2001(c), 2010(c)(2)-(5), 2631(c), 6018(a), 6075, 2035, 2036, 2038, 2042, 2032A, 6166, 6601(j), 6161(a)(2), 303, 2503(b) and (e), 2513, 2702, 2703, 2704, 7520, 671, 675, 677, 1014, 1202(h), 1274(d), 7872, 453B, 4940-4945, 170(e), 529, 530A, 128, 6434, 1361(c). Local text: Office of the Law Revision Counsel, release point 119-154.
- P.L. 119-21 (OBBBA) §70106 (exemption), §70204 (Trump accounts), §70413 (529). Rev. Proc. 2025-32 §§2.14, 4.41, 4.42, 4.51. Rev. Proc. 2022-32 §2. Rev. Rul. 2004-64; Rev. Rul. 2023-2. Treas. Reg. §§20.2010-1(c), 20.2042-1(b)(1), 25.2702-3(b). 82 FR 48779 (withdrawal of the 2016 §2704 proposed regulations).
- Unverified at primary source (cited for counsel to confirm): *Connelly v. United States*, 602 U.S. 257 (2024); *Estate of Powell*, 148 T.C. 392 (2017); *Crummey v. Commissioner*, 397 F.2d 82 (9th Cir. 1968); Rev. Rul. 85-13.
- Atlas entries 72-75, 77-79, 83, 85, 86 (`resources/tax-strategy-atlas/building-blocks-capital-exit-wealth.md`); figures: `references/estate-figures-2026.md`. Verify current as of 2026-12-08.
