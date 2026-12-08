---
name: s-corp-owner-compensation
description: >-
  Sets and documents defensible reasonable compensation for S-corp shareholder-employees (IRS Fact Sheet 2008-25
  factors, Watson, JD & Associates), then runs the surrounding mechanics: basis and AAA tracking (Form 7203),
  pro rata distribution planning, >2% shareholder fringe, and the accountable plan. Use when a user says
  "reasonable compensation", "how much salary should the owner take", "S-corp distributions", "owner W-2",
  "payroll tax savings S-corp", "shareholder basis", "accountable plan", or "IRS recharacterize distributions".
  Not for choosing the entity (entity-selection-conversion), retirement plan design (retirement-plan-tax-design),
  or multi-state payroll (payroll-tax-compliance).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, qbi-199a-planning, retirement-plan-tax-design, payroll-tax-compliance]
  feeds: [tax-planning-meeting, distributions-and-payout-policy, year-end-tax-close, tax-controversy-and-risk]
---

# S-Corp Owner Compensation

Produces a written reasonable-compensation file for each shareholder-employee: role decomposition, market evidence, a selected range, the savings arithmetic, and board minutes. Also produces the shareholder basis roll-forward and distribution plan. Audience: owner, CPA, and the IRS examiner or state auditor who may read it. The governing principle: **no statutory formula exists; the file is the defense.**

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to owner pay in an S corporation. The skill is the tax lens, so the bullets give the cash, exit and risk consequences. Lenses firing by default: tax, cash, people (the owner is approver and beneficiary), value (exit), risk.

- **Distributions are capped by cash and basis, not by what salary leaves.** The savings case assumes the distribution can be paid; test it against usable cash at the 13-week low point and against stock basis before approving any distribution above the salary plan, and include the owner's tax distribution first. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#owner-distributions-that-outrun-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash))
- **Show the net saving after what a lower salary costs.** Each USD moved from wages to distributions cuts payroll tax but also the plan limit, the QBI wage base and the owner's own benefit record and borrowing income; present the saving net of those, using `retirement-plan-tax-design` and `qbi-199a-planning`, not payroll tax alone. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **The owner approves and benefits, so evidence replaces judgment.** Nobody checks the owner's pay, so the check is the file: role decomposition, market range, minutes dated before the year's payroll, and a CPA's sign-off on the position. A figure the owner chose first and justified afterwards fails that. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-lines-for-ethical-grey-zones); [FW](../../resources/secret-cfo/FRAMEWORKS.md#founder-pay-versus-runway-signal-test))
- **A low salary does not raise the sale price.** A buyer's QoE adds market compensation back as a cost, so tax saved by underpaying the owner is not capitalized in the multiple, and a thin compensation file becomes a diligence finding with an indemnity request. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#refusing-fraudulent-addbacks))
- **Size reclassification across every open year.** The exposure is back employment tax and penalties on each year the owner was underpaid, so the reasonable worst case is the sum over open years, not one year; re-run the exam-risk rating whenever profit rises sharply or an owner's W-2 drops. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case); [FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing))

## When to use / when not

| Use | Route instead |
|---|---|
| Setting or resetting owner W-2 before year-end (payroll must run by 12/31) | Entity choice → `entity-selection-conversion` |
| Examination or notice on officer comp | Notice response, audit defense → `tax-controversy-and-risk` |
| Distribution capacity vs basis, tax distributions | Lender restricted-payment tests → `covenant-compliance-tracker`; payout policy → `distributions-and-payout-policy` |
| Owner health insurance, accountable plan | Plan contribution maximization → `retirement-plan-tax-design` |
| Wage level to unlock §199A | `qbi-199a-planning` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Owner roles and time split (CEO, sales, operations, technical, finance) | Owner interview, job descriptions | Yes | STOP. Ask for % of time by role. |
| Current W-2 wages and YTD distributions by shareholder | Gusto/QBO payroll, GL | Yes | STOP. |
| S-corp net income before owner comp, 3 years | P&L | Yes | STOP and list the years. |
| Market data: BLS OEWS percentiles for each role and metro, salary surveys, RCReports/ERI | BLS, vendor | Yes | Pull BLS OEWS; mark vendor data "not obtained". |
| Shareholder basis: stock basis, debt basis, prior Form 7203, AAA | CPA, prior returns | Yes for distributions | STOP for the distribution plan. |
| Shareholder agreement and distribution history (pro rata?) | Counsel | Yes | Ask. |
| Benefit details: health insurance, HSA, retirement deferrals, expense reimbursements | Payroll, AP | Yes | Ask. |

If `clients/<client>/CLIENT.md` is absent, ask these before starting, then offer to create it:

1. Is the entity an S-corp today (IRS acceptance letter on file)?
2. Who are the shareholders, their ownership %, and which of them perform services?
3. What W-2 and distributions did each shareholder take in the last 3 years?
4. Which states and payroll provider?
5. Who is the CPA and is there board or shareholder minutes practice?

## Procedure

**Model routing:** Steps 2, 5, 6 (BLS pull, basis roll-forward, savings arithmetic) are mechanical: Haiku or script. Steps 1, 3, 4, 7 (role decomposition, range selection, exam-risk rating, memo) need judgment: top model.

1. **Decompose the roles.** For each shareholder-employee list duties (CEO, sales, operations, technical, finance) with % of time, hours, years of experience, licenses. Apply the nine factors in IRS Fact Sheet FS-2008-25: training and experience; duties and responsibilities; time and effort devoted; dividend history; payments to non-shareholder employees; timing and manner of paying bonuses; what comparable businesses pay for similar services; compensation agreements; the use of a formula to determine compensation. *Check:* every factor has a one-line finding; the % of time sums to 100%.
2. **Gather market evidence per role.** BLS OEWS (SOC code, metro, 25th/50th/75th percentile), a salary survey, and a vendor study if available. Wage = Σ (role % × market wage for that role). *Check:* each comparable cites source, year, SOC code, percentile; vendor data is dated.
3. **Select the range (25th-75th percentile of the role-weighted market wage).** Position inside the range using: profitability (if profit is below the market wage, the low end is defensible, but pay below the value of services is not), owner hours, whether non-owner employees earn more, and prior pay history. *Check:* a number and the reason for its position are written down; floor = what the business would pay a non-owner to do the same job.
4. **Rate exam risk:** Low (comp within range, minutes, payroll through regular schedule), Medium (low end of range with high profit), High (below 25th percentile, USD 0 W-2, or W-2 equal to SS wage base while profit is multiples). Authority basis (case and ruling citations below are not verified at primary source; irs.gov revenue ruling text and court opinion databases could not be retrieved, so confirm each before it goes into a client file): *Rev. Rul. 74-44* (distributions to officer-shareholders recharacterized as wages) [unverified at primary source: ruling text not retrieved]; *Spicer Accounting, Inc. v. United States*, 918 F.2d 90 (9th Cir. 1990) [unverified at primary source: ca8.uscourts.gov and court opinion databases were not reachable]; *JD & Associates, Ltd. v. United States*, No. 3:04-cv-59 (D.N.D. 2004) (distributions recharacterized; the court weighed the Fact Sheet-type factors; owner paid about 35% of income) [unverified at primary source: ca8.uscourts.gov and court opinion databases were not reachable]; *David E. Watson, P.C. v. United States*, 668 F.3d 1008 (8th Cir. 2012), cert. denied (USD 24,000 salary vs USD 91,044 supported by the government's expert; the court said the issue is whether the pay was reasonable, not a minimum) [unverified at primary source: ca8.uscourts.gov and court opinion databases were not reachable]. *Check:* the risk rating cites at least one of these and states the authority level (a position at the low end of a documented range is "more likely than not").
5. **Compute the savings and the cost** (Formulas). Include: employer + employee FICA saved on each USD 1 shifted to distributions; lost §199A (wage limit above threshold, see `qbi-199a-planning`); lower retirement contribution capacity (plan comp base); lower SS credits. *Check:* net benefit shown after these three offsets; if net < USD 1,000 per year, recommend the higher wage for simplicity.
6. **Roll forward basis (Form 7203) and plan distributions.** Basis order: increases (income, contributions), then decreases (distributions, then nondeductible expenses, then losses; §1367(a)); losses reduce stock basis first, then debt basis, and a net increase restores debt basis first (§1367(b)(2)). Distributions in excess of stock basis are treated as gain from the sale or exchange of property (IRC §1368(b)(2)). Distributions must be pro rata by shares; disproportionate distributions risk a second class of stock (Treas. Reg. §1.1361-1(l)(2)); timing differences are tolerable if the governing provisions give identical rights. *Check:* ending basis ≥ 0 for every shareholder after planned distributions; a tax-distribution schedule matches ownership %.
7. **Set the fringe and accountable-plan mechanics.**
   - Health insurance for >2% shareholders: include in W-2 Box 1 (not Box 3/5; IRS FS-2008-25; Notice 2008-1), deduct on the 1040 under §162(l); counted as W-2 wages for §199A (§3401(a) wages in Box 1; Reg. §1.199A-2(b)(2)(i)), while the §162(l) deduction reduces QBI (Reg. §1.199A-3(b)(1)(vi)); HSA contributions for a >2% shareholder-employee are treated as guaranteed payments and are not excludable under §106(d), so they cannot be pre-tax payroll (Notice 2005-8, Q&A-3).
   - Accountable plan (Treas. Reg. §1.62-2): business connection, substantiation, return of excess. The regulation's safe harbors are an advance within 30 days of the expense, substantiation within 60 days, and return of excess within 120 days (§1.62-2(g)(2)(i)); they are safe harbors, not mandatory deadlines. Written plan adopted by resolution. Without it, reimbursements are wages. Mileage at the IRS rate (72.5 cents per mile for 2026, Notice 2026-10). Home-office: corporate lease/rent paid to the owner is taxable to the owner; reimbursed home use under an accountable plan is limited.
   - Unreimbursed employee business expenses are not deductible by the employee (the miscellaneous itemized deduction suspension was made permanent by OBBBA §70110, IRC §67(g)-(h)).
   *Check:* plan document and resolution exist; one sample reimbursement traced to its substantiation.
8. **Document and calendar.** Minutes record the analysis; payroll runs on a regular schedule (not a year-end true-up lump if avoidable); annual review in Q4. *Check:* board minutes dated before the first affected pay date; Form 1125-E (officer compensation; required when total receipts are USD 500,000 or more, per the Form 1120-S and Form 1125-E instructions) matches W-2.

### Augusta Rule: renting the owner's home to the company (IRC §280A(g))

Added 2026-12-08 from the tax strategy atlas (entry 9, Ops "Augusta Rule"; quotes verified in `resources/tax-strategy-atlas/_work/claims-1.jsonl`). Spotted by `tax-strategy-lens`; executed here because it sits beside owner pay and the accountable plan.

- **Rule.** If a dwelling unit used as a residence is "actually rented for less than 15 days during the taxable year," the rental income "shall not be included in the gross income" of the owner (§280A(g)(2)) and no rental deduction is allowed to the owner (§280A(g)(1)). The company deducts fair market rent as a §162(a)(3) rental payment. No dollar cap; the 15th rental day (to anyone, not only the company) loses the exclusion for the whole year.
- **Worked example [Calc].** 12 days of board and planning meetings at a documented comparable venue rate of USD 1,500/day: the S corp deducts USD 18,000, the owner excludes USD 18,000; at a 37% pass-through rate the saving is USD 6,660, with no payroll tax because it is rent, not wages.
- **Substantiation file (before the first meeting).** Written rental agreement with the company; agendas, attendee lists and minutes per day; calendar of dates and hours; three local comparable-venue quotes for the same use; invoice and payment from the company's own account; a log showing fewer than 15 rental days across all renters.
- **Tier.** PLANNING; AGGRESSIVE if the rent is not supported by comparables or the meetings lack business substance. Read *Sinopoli v. Commissioner*, T.C. Memo. 2023-105, before relying on an S corporation Augusta position [unverified at primary source: opinion text not reached, so the holding is not characterized here].
- **Interactions.** No double dip with a home-office deduction or accountable-plan reimbursement for the same space and days (step 7); the rent reduces the S corp's ordinary income and therefore QBI (`qbi-199a-planning`); exam risk is correlated with the reasonable-comp position, so rate them together (step 4).
- *Check:* days ≤ 14 for the year across all renters; rent per day ≤ the median comparable quote; minutes exist for every day billed.

### Escalate to CPA or counsel before proceeding

- Any open year where the owner W-2 was USD 0 or below the 25th percentile: amended 941s, Form 8919 and penalty exposure need counsel [unverified at primary source: Form 8919 instructions not retrieved]; do not self-correct by a year-end bonus alone.
- Stock basis cannot be reconstructed (no Forms 7203 or prior K-1 basis schedules): a CPA must rebuild it before any distribution above USD 0 is approved.
- Non-pro-rata distributions in prior years or shareholder loans with no notes: counsel reviews second-class-of-stock risk (Rev. Proc. 2022-19 §3.02: disproportionate distributions alone do not violate the one-class-of-stock requirement if the governing provisions are identical; §3.06 corrects non-identical provisions).
- IRS or state employment-tax inquiry: route to `tax-controversy-and-risk`; stop all changes to the compensation file.
- Owner is also an employee of a related entity (holdco, management company): compensation is split by services; align with `intercompany-transfer-pricing`.
- Staged outputs: the minutes, accountable plan and basis schedule are labeled `proposed`; nothing is signed, filed or paid by this skill.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| W-2 < 25th percentile of the role-weighted market wage | Raise to range, or document an unusual factor. High exam risk. |
| W-2 = USD 0 with distributions | Not defensible if the owner performs more than minor services. Fix in the current year; consider amended 941s with counsel for open years. |
| Profit > 3x market wage and W-2 ≤ SS wage base (USD 184,500) | Medium-high risk; pay at median or above for the owner's hours. |
| Business profit < market wage | Pay may be reduced but not below the value of services actually rendered. |
| QBI limited by W-2 (above threshold) | Compute the break-even wage (`qbi-199a-planning`); raise only if net positive. |
| Owner is part-time or semi-retired | Document hours; comp may be scaled to actual services. |
| Distributions > stock + debt basis | Stop; the excess is capital gain; convert to loan or increase basis first. |
| Non-pro-rata distributions | Correct with catch-up distribution; counsel review. |

## Formulas

- **Role-weighted market wage** = Σ (time % by role × OEWS percentile wage for the role).
- **FICA saved per USD 1 moved from wages to distributions** = 15.3% under the SS wage base (USD 184,500 for 2026, 90 FR 49047); 2.9% above (plus 0.9% additional Medicare on wages over USD 200,000 single / USD 250,000 MFJ, employee side, §3101(b)(2)).
- **Net benefit** = FICA saved × 1 − (lost QBI deduction × owner rate) − (lost retirement contribution × owner rate recovery) + employer-FICA deduction effect.
- **Recharacterization exposure** = (reasonable wage − paid wage) × (15.3% to wage base, 2.9% above) + failure-to-deposit/accuracy penalties + interest.
- **Ending basis** = beginning + income items + contributions − nondeductible expenses − distributions − losses (distributions before losses; floor 0).

**Worked example** (USD, 2026) [Calc]:

| Item | Value |
|---|---|
| Watson-type exposure: wages paid USD 24,000; reasonable USD 91,044 | Shortfall USD 67,044 |
| Employment tax on shortfall (both halves, below SS base) | 67,044 × 15.3% = **USD 10,258** per year, before penalties and interest |
| Client: profit before owner comp USD 500,000; wage USD 120,000 vs USD 180,000 | FICA both halves USD 18,360 vs USD 27,540 |
| FICA saved by the lower wage | USD 9,180 |
| Offsets at 37% (est.): lost 401(k)/profit-sharing capacity and §199A effects | see `retirement-plan-tax-design`, `qbi-199a-planning`; net can be near zero |
| Recommended position | Document the USD 180,000 median-based figure; the extra USD 9,180 of FICA buys exam safety |

## Deliverable

1. **Verdict first:** `Owner A reasonable compensation: USD 180,000 W-2 (role-weighted median USD 176,400; range USD 142,000-211,000). FICA vs USD 120,000 position: USD 9,180/yr. Exam risk: Low.` (format; fill from data)
2. **Compensation memo** (2 pages): role table, market data table with source/year/percentile, nine-factor table, selected figure and reason, risk rating with authority.
3. **Board/shareholder minutes** (draft, `proposed`).
4. **Basis and AAA roll-forward** (Form 7203 support) and distribution plan by shareholder.
5. **Accountable plan** (draft) and fringe schedule.
6. **Not checked:** state unemployment and SDI treatment; debt basis if loans not documented.

## Red flags

- USD 0 W-2 with large distributions; officer on Form 1125-E at USD 0.
- W-2 pinned at the SS wage base while profits are USD 1M+.
- No minutes, no market data, no role analysis.
- Owner loans to the corporation with no note; repayments characterized as distributions.
- Distributions non-pro rata, or exceeding basis.
- Owner's health insurance paid by the corporation but omitted from W-2.
- Year-end catch-up bonus to cure a low-wage year (looks reactive).

## Common mistakes

- Using a "60/40" or "one-third" rule. Courts weigh facts (Watson; JD & Associates), not ratios.
- Using a single salary-survey number with no role decomposition.
- Ignoring that W-2 sets the base for retirement contributions and the §199A wage limit.
- Treating reimbursements as tax-free with no written accountable plan.
- Letting distributions float without a basis check.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Annually in Q4, before payroll cut-off | Refresh market data; reset comp | CFO prepares; owner approves; CPA reviews |
| Quarterly | Basis check before distributions | Controller |
| On role change, new owner, or profit step-change | Re-run | CFO |
| On IRS or state inquiry | File to `tax-controversy-and-risk` | CFO; counsel |

## Sources

- IRS, "Wage Compensation for S Corporation Officers," Fact Sheet FS-2008-25 (nine factors; also states there are no specific guidelines for reasonable compensation); IRS page "S Corporation Employees, Shareholders and Corporate Officers" (irs.gov); Notice 2008-1; Notice 2005-8 Q&A-3; Notice 2026-10 (mileage).
- *David E. Watson, P.C. v. United States*, 668 F.3d 1008 (8th Cir. 2012); *JD & Associates, Ltd. v. United States* (D.N.D. 2004); *Spicer Accounting, Inc. v. United States*, 918 F.2d 90 (9th Cir. 1990); Rev. Rul. 74-44 [unverified at primary source: the case reports and the revenue ruling could not be retrieved; confirm each citation before use].
- IRC §§1368, 1366, 1367, 3121, 162(l), 67(g)-(h); Treas. Reg. §§1.62-2(g)(2)(i), 1.1361-1(l). Rates: `references/rates-2026.md`.
- For tax years beginning in 2027, use references/rates-2027.md.
- Research corpus: `research/02-tax.md` §2.12. Verify current as of 2026-12-07.
