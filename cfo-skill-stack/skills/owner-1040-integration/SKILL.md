---
name: owner-1040-integration
description: >-
  Connects the business return to each owner's Form 1040 for tax year 2026: K-1 to Schedule E, self-employment tax
  versus S-corporation wages, Section 1411 net investment income tax, Form 8995 versus 8995-A, Section 461(l) excess
  business loss (USD 256,000 single, USD 512,000 joint), basis, at-risk and passive ordering, Section 6654 estimated tax
  safe harbors (90%, 100%, 110%) with annualized installments and the Jan 15, 2027 payment, owner basis records, PTET credit routing and
  year-end cash timing. Use when a user says "how does my K-1 hit my 1040", "owner estimated tax", "SE tax on K-1", "NIIT",
  "excess business loss", "basis", "do I owe on Jan 15". Not for owner pay levels (s-corp-owner-compensation), QBI optimization (qbi-199a-planning) or PTET elections (ptet-salt-planning).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, business-return-prep-package, year-end-tax-close, s-corp-owner-compensation, qbi-199a-planning, ptet-salt-planning]
  feeds: [year-end-tax-close, distributions-and-payout-policy, tax-compliance-calendar, retirement-plan-tax-design, qsbs-1202-planning, tax-controversy-and-risk]
---

# Owner 1040 Integration

Produces, for each owner of a partnership or S corporation, a one-page bridge from the K-1 to the 2026 Form 1040: income and loss by character after the basis, at-risk, passive and excess-business-loss limits, the self-employment tax and net investment income tax, the §199A deduction form, the §6654 estimated-tax position with the Jan 15, 2027 decision, an updated basis record, and the year-end cash timing actions still open on Dec 31, 2026. Audience: the owner, the CFO, the outside CPA and the estate or wealth advisor. Runs after `business-return-prep-package` has produced K-1 data (or a projection of it before the K-1s exist).

Governing principle: **the owner pays tax on the allocated income, not on the cash distributed**, and the 1040 result depends on limits applied in a fixed order. Tax paid late through estimated-tax shortfalls is a planning choice, not a surprise, when the K-1 projection is built in December. Parameters are in `references/parameters-2026.md`; the basis roll-forward template and 1040 bridge are in `references/basis-and-bridge-templates.md`.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to owner-level tax. The skill is the tax lens, so the bullets give the cash consequence of each owner-return limit; no pricing bullet.

- **The owner's tax bill is a cash call on the business.** Income allocated and not distributed still creates tax due, so size the owner's estimated payments from the K-1 forecast and put them in the 13-week and the distribution policy before the date arrives; a distribution smaller than the tax on the allocated income is effectively a loan from the owner. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#owner-distributions-that-outrun-cash); [doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Limits turn a loss into timing, not cash.** Basis, at-risk, passive and excess-business-loss limits suspend deductions the owner may expect to use now; show the carryforward and the year it is expected to release so the owner does not plan a refund that the limits defer. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker))
- **Compare election outcomes at the owner's after-tax level.** Pass-through entity tax, the deduction form chosen and the wage level each move the owner's result differently than the entity's; show the owner-level number for each option before the entity chooses. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Distribution above basis is a one-way surprise.** Gain from a distribution beyond basis arrives as a tax event the owner did not plan; update a basis tracker at each year-end and before any large distribution, and pause or restructure it as a loan if basis is short. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#owner-distributions-that-outrun-cash))
- **Information flow has an owner and a date.** The K-1 arrives late and the owner's preparer needs estimates early; name who gives the owner a projected K-1 each quarter, so safe-harbor payments rest on the best estimate, not last year by default. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#fiercely-private-owners-one-frank-go))
- **Revisit when the facts move.** A large asset sale, an entity conversion or a swing in income reopens the estimate and the election choices; set that trigger in the calendar rather than waiting for year-end. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor))

## When to use / when not

| Use | Route instead |
|---|---|
| Bridge a K-1 (or a projected K-1) to the owner's 1040 | Owner pay level and reasonable compensation → `s-corp-owner-compensation` |
| SE tax, NIIT, §461(l), §199A form choice | §199A planning and W-2 wage/UBIA optimization → `qbi-199a-planning` |
| Owner estimated tax and the Jan 15, 2027 decision | PTET election and state credit mechanics → `ptet-salt-planning` |
| Owner basis record and distribution timing | K-1 production and K-2/K-3 → `business-return-prep-package` |
| Year-end cash timing for the owner | Entity-level timing levers → `year-end-tax-close` |
| Retirement plan contributions | → `retirement-plan-tax-design` |
| Distributions policy and cash returns to owners | → `distributions-and-payout-policy` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Owner list with filing status, state of residence, estimated 2026 non-business income and prior-year AGI and tax | Owner, CPA, 2025 Form 1040 | Yes | STOP for the estimated-tax and NIIT computations. |
| K-1 data or the entity's 2026 projected income by character (ordinary, rental, interest, dividends, capital gain, §1231, credits) | `business-return-prep-package`, entity P&L | Yes | Use the entity YTD run-rate labeled `[Est]`. Never use zero. |
| Prior-year ending basis: partnership outside basis and tax-basis capital; S-corp stock and debt basis | Owner basis file, Form 7203, CPA | Yes | Basis "not available"; no loss or distribution above zero basis is assumed allowed. |
| Owner W-2 wages from an S corporation and withholding to date | Payroll register | If S-corp | Ask. |
| 2026 estimated payments made (dates and amounts) and withholding | Bank, IRS online account | Yes | Treat as not paid. |
| Passive and at-risk history: Form 8582 carryovers, Form 6198 carryovers, §461(l) NOL carryover | Prior returns | If any losses | List as "not reviewed". |
| State PTET election and payments | `ptet-salt-planning` | If applicable | Ask. |

## Procedure

**Model routing:** Steps 1, 2 and 6 (K-1 mapping, safe-harbor arithmetic, basis roll-forward) are mechanical: Haiku subagent or script writing to disk. Steps 3 to 5 and 7 need judgment (limit ordering, filing-form choice, timing) and stay with the top model. Nothing is paid, elected or signed without owner approval; every output is labeled `proposed`.

1. **Map each K-1 to the 1040.** Partnership and S-corporation income or loss goes to **Schedule E, Part II**; the partner's or shareholder's own K-1 instructions say where each other item (interest, dividends, capital gain, credits) is reported (Schedule E instructions, Part II). *Check:* each K-1 box maps to a 1040 line; totals equal the K-1 in USD; the entity's own return figures tie to the K-1 sum.
2. **Apply the loss limits in order.** (1) Basis: partnership losses are allowed only to the extent of the partner's adjusted basis (§704(d)); S-corporation losses to stock basis plus loan basis (§1366(d)(1)); (2) at-risk (§465, Form 6198); (3) passive activity (§469, Form 8582); (4) excess business loss (§461(l), Form 461), applied **after** §469 (§461(l)(6)). The Form 7203 instructions state the sequence for S-corporation shareholders. Suspended amounts carry forward by limit; the §461(l) disallowed amount becomes a net operating loss carryover (§461(l)(2)). *Check:* for each owner, a four-column worksheet (basis, at-risk, passive, §461(l)) shows allowed and carried amounts; no loss deducted beyond basis.
3. **Self-employment tax and S-corporation wages.**
   - **Partnership.** General partners: net earnings from self-employment include the distributive share of ordinary business income (Schedule K-1 Box 14, code A); a **limited partner's** distributive share is excluded except guaranteed payments for services (§1402(a)(13)). SE earnings are 92.35% of net earnings (the deduction in §1402(a)(12) is half the combined 15.3% rate) [Calc]. Schedule SE is required when net earnings reach USD 400 (Schedule SE instructions).
   - **S corporation.** The shareholder's K-1 share is not SE income and carries no SE tax (Schedule K-1 (1120-S) instructions); the owner's payroll taxes arise on W-2 wages instead. The wage level is set under reasonable compensation: route to `s-corp-owner-compensation`.
   - **Rates.** Social Security 12.4% up to the 2026 wage base of **USD 184,500** (Federal Register doc. 2025-19763), Medicare 2.9% without a cap, plus **0.9% Additional Medicare** on SE income above USD 200,000 (single), USD 250,000 (joint), USD 125,000 (separate) (§1401(a), (b)(1)-(2)). The SE deduction is half of the §1401 taxes other than the 0.9% (§164(f)).
   - *Check:* SE tax by partner reconciled to Schedule SE; wage base applied after W-2 wages from any employer.
4. **Net investment income tax (§1411).** 3.8% of the lesser of net investment income or the excess of modified AGI over the threshold: **USD 250,000** joint, **USD 125,000** separate, **USD 200,000** other (§1411(a)(1), (b); the thresholds are not indexed). Income from a trade or business is net investment income only if the business is a passive activity for the taxpayer or a trade of financial instruments or commodities (§1411(c)(2)). So an owner who materially participates reports active K-1 ordinary income outside NII; a passive owner's K-1 income, and gain on sale of a passive interest, is inside. Form 8960 computes it. *Check:* passive versus nonpassive status documented per K-1 (participation hours, §469 regs); NIIT shown separately from SE tax; no double count (NIIT and SE tax do not apply to the same item).
5. **QBI form choice (§199A).** The deduction is the lesser of the combined QBI amount or 20% of taxable income less net capital gain (§199A(a)); a minimum deduction of USD 400 applies for active QBI of at least USD 1,000 (§199A(i)). For 2026: threshold **USD 201,750** (single) and **USD 403,500** (joint); the phase-in range is **USD 75,000** (single) and **USD 150,000** (joint), up to USD 276,750 and USD 553,500 (Rev. Proc. 2025-32 §4.26). Use **Form 8995** when taxable income before the QBI deduction is at or below the threshold and the taxpayer is not a patron of an agricultural cooperative; otherwise Form 8995-A (Form 8995 instructions; thresholds restated for 2026). K-1 data: 1065 Box 20 code Z; 1120-S Box 17 code V. Route optimization to `qbi-199a-planning`. *Check:* form choice by owner with the taxable-income test and the SSTB status.
6. **Estimated tax for the owner (§6654).** Required annual payment is the lesser of **90% of 2026 tax** or **100% of 2025 tax**, increased to **110% of 2025 tax** if 2025 AGI exceeded USD 150,000 (USD 75,000 if married filing separately) (§6654(d)(1)(B)-(C)). No addition to tax if the tax after withholding and credits is under **USD 1,000** (§6654(e)(1)). Installments are 25% each, due Apr 15, 2026, Jun 15, 2026, Sep 15, 2026 and **Jan 15, 2027**; the Jan 15, 2027 payment is not required if the 2026 return is filed by **Feb 1, 2027** with the full balance paid (§6654(h); Form 1040-ES (2026) shows Feb 1, 2027 because Jan 31 is a Sunday). Withholding is treated as paid in equal parts on each due date unless the taxpayer proves the actual dates (§6654(g)(1)), so late-year W-2 withholding repairs earlier shortfalls. The **annualized income installment** method (Form 2210, Schedule AI) lowers installments when K-1 income is back-loaded (§6654(d)(2)). *Check:* installment-by-installment shortfall table for 2026 with the Jan 15, 2027 payment decision, labeled `proposed`.
7. **Owner basis record, year-end timing and PTET routing.**
   - Maintain the basis roll-forward in `references/basis-and-bridge-templates.md`: partnership basis increases by distributive income and decreases (not below zero) by distributions and losses (§705(a)); S-corporation stock basis increases by income items and decreases by non-includible distributions, nondeductible expenses and losses (§1367(a)). The K-1 capital account is not outside basis (Schedule K-1 (1065) instructions). Form 7203 is required for S-corporation shareholders claiming a loss, receiving a non-dividend distribution, disposing of stock or receiving a loan repayment.
   - **Distributions above basis are taxable**: partnership money in excess of outside basis is gain (§731(a)(1)); an S-corporation distribution above stock basis is gain from the sale or exchange of property (§1368(b)(2)). Before approving any Dec 2026 distribution, check basis.
   - **PTET credit:** an entity-level state tax paid by a partnership or S corporation is deductible by the entity in computing non-separately stated income (Notice 2020-75 §3.01), so K-1 income is reduced; the owner claims the state credit on the state return. Route election, payment timing and state credit rules to `ptet-salt-planning`.
   - **Year-end timing levers (owner level).** Increase Q4 W-2 withholding rather than a Jan payment when the shortfall is in early installments (§6654(g)(1)); fund retirement contributions (`retirement-plan-tax-design`); defer or accelerate K-1 items only through entity decisions in `year-end-tax-close`.
   *Check:* basis roll-forward ending balances for each owner; no distribution scheduled in excess of beginning-of-year basis plus current income without a gain computation.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Owner is a general partner with ordinary trade or business income | SE tax at 15.3% up to USD 184,500, 2.9% above, 0.9% above USD 200,000 (single) |
| Owner is an S-corp shareholder | No SE tax on K-1; payroll tax on W-2; wage level per `s-corp-owner-compensation` |
| K-1 shows a loss and basis is unknown | Loss is not deducted; basis worksheet first |
| MAGI above USD 200,000 single / USD 250,000 joint with passive K-1 income | Compute NIIT on the lesser amount |
| Taxable income before QBI at or below USD 201,750 single / USD 403,500 joint | Form 8995 |
| Total business losses exceed business income by more than USD 256,000 single / USD 512,000 joint | Excess business loss: disallowed amount becomes NOL carryover |
| 2025 AGI above USD 150,000 | Safe harbor is 110% of 2025 tax, not 100% |
| Tax after withholding under USD 1,000 | No §6654 addition |
| Owner can file and pay in full by Feb 1, 2027 | Jan 15, 2027 payment is optional |
| Distribution greater than basis | Gain recognized; pause or restructure as a loan |

## Formulas

- **SE tax** = 12.4% × min(SE earnings, 184,500 − W-2 wages) + 2.9% × SE earnings, where SE earnings = 92.35% × net earnings; Additional Medicare = 0.9% × max(0, SE earnings + wages − 200,000 single); deduction = 50% × (SE tax excluding the 0.9%).
- **NIIT** = 3.8% × min(NII, MAGI − threshold).
- **EBL** = max(0, business deductions − business gross income − USD 256,000 single or USD 512,000 joint).
- **Required annual payment** = min(90% × 2026 tax, 100% or 110% × 2025 tax); installment = 25% each.

**Worked example 1: SE tax** [Calc]. Single general partner, net earnings from self-employment USD 300,000 (Box 14 code A), no wages. SE earnings = 0.9235 × 300,000 = USD 277,050. Social Security = 12.4% × 184,500 = USD 22,878.00. Medicare = 2.9% × 277,050 = USD 8,034.45. SE tax = **USD 30,912.45**. Additional Medicare = 0.9% × (277,050 − 200,000) = USD 693.45. Deduction = 50% × 30,912.45 = USD 15,456.23.

**Worked example 2: NIIT** [Calc]. Single owner, MAGI USD 400,000, passive K-1 income and interest (NII) USD 60,000. Lesser of 60,000 or (400,000 − 200,000) = 60,000. NIIT = 3.8% × 60,000 = **USD 2,280**. If NII were USD 250,000: lesser = USD 200,000, NIIT = USD 7,600.

**Worked example 3: estimated tax** [Calc]. 2025 tax USD 90,000 on AGI USD 320,000, 2026 tax estimated USD 120,000. 90% × 120,000 = 108,000; 110% × 90,000 = 99,000. Required annual payment = **USD 99,000**; installments USD 24,750 on Apr 15, Jun 15, Sep 15, 2026 and Jan 15, 2027. Paid USD 40,000 by Sep 15, 2026 against USD 74,250 due (3 × 24,750): the installment shortfall is USD 34,250 and the addition to tax runs from each due date until paid. Total shortfall to the safe harbor at Jan 15, 2027 = 99,000 − 40,000 = USD 59,000. Paying it on Jan 15, 2027 (or filing by Feb 1, 2027 with full payment) stops accrual and removes the 4th-installment addition only; the earlier installments keep their addition to tax (§6654(h)).

**Worked example 4: §461(l)** [Calc]. Single, business deductions USD 450,000, business gross income USD 100,000, threshold USD 256,000. EBL = 450,000 − (100,000 + 256,000) = USD 94,000 disallowed and carried as an NOL; allowed net business loss = USD 256,000.

## Home sale, sole-proprietor home office and the giving plan (IRC §§121, 280A, 4966, 170, 408(d)(8))

Added 2026-12-08 from the tax strategy atlas (entries 50, 8, 82, 84); quotes verified and logged in `verification/wealth-results.jsonl`. The S corporation home-office route stays in `s-corp-owner-compensation` (accountable plan).

- **Home sale exclusion (§121).** The residence must be owned and used as a principal residence "for periods aggregating 2 years or more" in the 5 years before the sale (§121(a)). "The amount of gain excluded from gross income under subsection (a) with respect to any sale or exchange shall not exceed $250,000" (§121(b)(1)); the limit is USD 500,000 on a qualifying joint return (§121(b)(2)(A)), once every 2 years (§121(b)(3)). The exclusion "shall not apply to so much of the gain from the sale of any property as does not exceed the portion of the depreciation adjustments" after May 6, 1997 (§121(d)(6)), so home-office depreciation is recaptured at 25% as unrecaptured §1250 gain (§1(h)(1)(E)). Worked example [Calc]: married couple, USD 700,000 gain after 6 years: USD 500,000 excluded (USD 119,000 of tax avoided at 23.8%), USD 200,000 taxable at 23.8% = USD 47,600. Substantiation: closing statement, basis and improvement records, residence evidence, depreciation history. Tier CORE; a residence held in a single-member LLC or grantor trust still qualifies.
- **Sole-proprietor home office (§280A(c)).** The space must be "exclusively used on a regular basis" as the principal place of business, a client meeting place or a separate structure (§280A(c)(1)); the deduction is limited to the business's income from that use: "shall not exceed the excess of— (A) the gross income derived from such use for the taxable year" over related deductions (§280A(c)(5)). Simplified method: "The area you use to figure your deduction is limited to 300 square feet" at a "maximum $5 per square foot" (IRS Pub. 587 (2025)), a USD 1,500 ceiling. Worked example [Calc]: 200 sq ft used exclusively: simplified USD 1,000 (USD 370 saved at 37%); actual method on a 2,000 sq ft home with USD 30,000 of annual costs: 10% = USD 3,000 (USD 1,110 saved at 37%, plus self-employment tax effect). W-2 employees have no deduction after OBBBA made the miscellaneous itemized disallowance permanent. Exclusive use is the audit issue: a guest bed in the room defeats it. Tier CORE. Depreciation claimed feeds the §121 recapture above.
- **Donor-advised funds and bunching (§§4966, 170).** A donor-advised fund sponsor pays "a tax equal to 20 percent of the amount thereof" on a taxable distribution (§4966(a)(1)); the donor cannot receive benefits from grants. Appreciated property given to a public charity or fund is limited to "30 percent of the taxpayer's contribution base" (§170(b)(1)(C)(i)), and after OBBBA charitable gifts are deductible only above a floor: contributions are "allowed only to the extent that the aggregate of such contributions exceeds 0.5 percent of the taxpayer's contribution base" (§170(b)(1)(I)). 2026 joint standard deduction is USD 32,200 (Rev. Proc. 2025-32 §4.14). Worked example [Calc, 24% rate Est]: MFJ, AGI USD 250,000, other itemized USD 12,000, annual giving USD 15,000: without bunching, itemized USD 27,000 is below the standard deduction every year. Giving three years (USD 45,000) to a fund in year 1: deductible USD 45,000 less the USD 1,250 floor = USD 43,750; itemized USD 55,750 versus USD 32,200 standard: extra deduction USD 23,550 and about USD 5,652 of tax saved over the three years. Corporate gifts follow the corporate §170 floor in `year-end-tax-close`; private foundations in `owner-wealth-and-estate-planning`. Tier CORE.
- **Qualified charitable distributions (§408(d)(8)).** An IRA owner age 70½ or older can send up to the annual limit directly from the IRA to charity, excluded from income and counted toward required minimum distributions. The payment must be "made directly by the trustee to an organization described in section 170(b)(1)(A)" (§408(d)(8)(B)(i)); it cannot go to a donor-advised fund. For 2026 the limit "is increased from $108,000 to $111,000" (Notice 2025-67). Worked example [Calc, 24% rate Est]: age 73, USD 60,000 RMD, USD 20,000 of giving: a USD 20,000 QCD excludes USD 20,000 from income and saves USD 4,800, with no need to itemize. A check handed to the donor is not a QCD. No §170 deduction for the QCD amount; it also lowers income-based Medicare premiums. Tier CORE.
- *Check:* residence and depreciation history on file before a sale; Form 8829 or simplified-method worksheet supports the home office; giving plan states bunching year, fund sponsor and QCD amounts against the RMD.

## Deliverable

1. **Verdict line:** `Owner A, 2026: K-1 ordinary income USD 300,000 produces SE tax USD 30,912 plus 0.9% Additional Medicare USD 693 and NIIT USD 0 (active owner); safe-harbor payment USD 99,000, USD 59,000 short; Jan 15, 2027 decision: pay USD 59,000 or file and pay in full by Feb 1, 2027.`
2. **1040 bridge** per owner: K-1 to schedule and line, limits applied, amounts by limit.
3. **SE / NIIT / QBI computation sheet.**
4. **Estimated-tax table:** installments due, paid, shortfall, annualized alternative, Jan 15, 2027 payment `proposed`.
5. **Basis roll-forward** and distribution check.
6. **PTET routing note** to `ptet-salt-planning`.
7. **Year-end action list** with approver and date.
8. **Not checked** list (state residency issues, AMT, 2026 form versions).

## Red flags

- A K-1 loss deducted with no basis worksheet; or ending basis below zero.
- Distributions larger than beginning basis plus current-year income.
- An S corporation owner with distributions and no W-2 wages.
- SE tax computed on S-corp K-1 income or omitted for a general partner.
- Passive K-1 income with MAGI above the NIIT threshold and no Form 8960 in the CPA package.
- 110% safe harbor ignored for a prior-year AGI above USD 150,000.
- §461(l) carryover not tracked as an NOL.
- PTET paid by the entity with no corresponding state credit claim by the owner.
- Estimated payments made on the owner's behalf by the entity booked as expense rather than a distribution.

## Common mistakes

- Assuming the 100% prior-year safe harbor applies to high-income owners.
- Treating "I materially participate" as sufficient for NIIT or §469 without hours or facts.
- Counting the K-1 capital account as basis.
- Believing the Jan 15 payment is required when the return can be filed and paid by Feb 1, 2027.
- Applying §461(l) before §469; the statute applies it after (§461(l)(6)).
- Forgetting the Additional Medicare tax is not deductible and has a separate threshold.
- Using the 2025 §199A threshold (USD 197,300 single) for 2026.
- Treating guaranteed payments to a limited partner for services as excluded from SE tax.

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Dec 8-20, 2026 | Owner projection and basis check; Q4 withholding decision | Controller; CFO |
| Dec 31, 2026 | Last day for 2026 distributions, contributions and retirement funding decisions | Owner; CFO approves |
| Jan 15, 2027 | Fourth estimated installment (or file and pay by Feb 1, 2027) | Owner; CPA |
| Feb 15, 2027 | K-1 data to owners and CPA | Controller |
| Mar to Apr 2027 | 1040 bridge update with actual K-1; extension decision | CPA; CFO |
| Annually | Basis roll-forward | Controller |

## Sources

- IRC §§164(f), 199A(a), (e), (i), 461(l), 465, 469, 704(d), 705(a), 731(a), 1366(d), 1367(a), 1368(b), 1401, 1402(a), 1411, 6654(d)-(h); Notice 2020-75 §3.01. US Code release point 119-154 (2026-12-02).
- Rev. Proc. 2025-32 §§4.26, 4.31; P.L. 119-21 §70601 (permanent §461(l)).
- SSA 2026 contribution and benefit base USD 184,500: Federal Register doc. 2025-19763.
- IRS instructions: Schedule E (Form 1040) 2025; Schedule SE 2025; Form 8960; Form 8995 and 8995-A (2025); Form 7203 (Rev. 12-2022); Form 8582 (2026); Form 1040-ES (2026); Form 2210 (2025); Schedule K-1 (1065) and (1120-S) (2025).
- 2026 versions of several instructions were unpublished at 2026-12-08: re-verify.
- `references/parameters-2026.md`; `references/basis-and-bridge-templates.md`.
