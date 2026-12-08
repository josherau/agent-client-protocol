---
name: ptet-salt-planning
description: >-
  Decides whether to elect and fund a state pass-through entity tax (PTET) and quantifies the federal saving
  against the 2026 SALT cap (USD 40,400, phased down by 30% of MAGI over USD 505,000, floor USD 10,000, reverting
  to USD 10,000 in 2030). Builds the per-state election and payment calendar, owner credit mapping, and the QBI
  and state-credit interactions. Use when a user says "PTET", "pass-through entity tax", "SALT cap workaround",
  "SALT torpedo", "elective entity tax", "state tax election S-corp", or "PTE payment deadline". Not for nexus
  or apportionment (state-income-tax-nexus), the owner's total plan (tax-planning-meeting), or payroll
  withholding (payroll-tax-compliance).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, state-income-tax-nexus, qbi-199a-planning]
  feeds: [tax-planning-meeting, tax-compliance-calendar, year-end-tax-close, distributions-and-payout-policy]
---

# PTET and SALT Planning

Produces, per entity and owner, a go/no-go PTET decision with the federal saving in USD, the payment amount and date per state, and the owner credit allocation. Audience: owners, the CPA who files the entity and owner returns, and the CFO who must fund the payment from entity cash. The governing principle: **PTET saves federal tax only on state tax that would otherwise be non-deductible under the cap, and it is only real if the payment lands in the right year and the owner can use the credit.**

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to PTET. The skill is the tax lens, so the tax bullets are written as cash and value consequences. Lenses firing by default: cash, tax, people (owner alignment), risk.

- **The entity pays cash before any owner benefit appears.** The PTET installment leaves entity cash on the state's date, while the federal saving shows up later in the owner's estimates or return. Test the payment against usable entity cash at the 13-week low point, and reduce planned tax distributions so the owner is not funding the same tax twice. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#owner-distributions-that-outrun-cash))
- **The election binds every owner; the benefit does not.** A nonresident with no usable credit, or a resident in a no-credit state, bears the entity-level cost for no gain. Decide owner by owner, state who bears the cost in the operating agreement or an allocation memo, and expect the cost-bearing owner to object. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Treat the saving as statute-dependent, not run-rate.** The value follows the SALT cap schedule and each state's regime, both of which move (the cap reverts after 2029 and several states changed regimes). Carry the saving by year with an `[Est]` tag, never as a permanent margin improvement. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf); [FW](../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor))
- **Book it as tax, then check what a buyer or lender does with it.** PTET is entity tax expense, not a distribution; a lender's EBITDA or distribution definition and a buyer's net-debt and peg schedule may each treat an unpaid PTET balance differently, so agree the treatment before close or sale. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#ev-to-equity-bridge-and-working-capital-peg); [FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))
- **Pre-mortem the statute, not the arithmetic.** The likeliest failure is a state changing its credit or election rule after the owner has paid. Price the fallback (no election, owner estimates) alongside the base, re-read the DOR page on the payment date, and set that reading as the trigger to confirm or cancel. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#vulnerability-analysis-and-the-pre-approved-ripcord); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))

## When to use / when not

| Use | Route instead |
|---|---|
| Q4 decision: elect and pay PTET for 2026 | State filing obligation and apportionment → `state-income-tax-nexus` |
| New SALT-cap math for 2026 owner projections | Whole-plan orchestration → `tax-planning-meeting` |
| Cash planning for the payment | Distribution planning and tax distributions → `distributions-and-payout-policy` |
| Entity is a C-corp (no PTET) | Entity choice → `entity-selection-conversion` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Entity type per entity; states of activity and allocable income per state | CPA, apportionment workpaper | Yes | STOP. List entities and states without allocations. |
| Owner list: residence state, MAGI estimate, filing status, other SALT paid (property, withholding) | Owner, CPA | Yes | STOP for owner-level saving. |
| Each state's current PTET rules: election method and deadline, payment due dates, rate, base, credit mechanism, who may elect | State DOR website | Yes | **Verify current** per state; do not rely on memory. List the state and the missing rule. |
| Prior-year PTET election and payments | Prior returns | Yes | Ask. |
| Entity cash and distributions plan | Bank (Mercury), treasury | Yes | Ask. |
| Owner estimated payments in progress | Owner | Optional | Note. |

If `clients/<client>/CLIENT.md` is absent, ask these before starting, then offer to create it:

1. Which entities and entity types, and which states have income?
2. Who are the owners, where do they live, and approximate MAGI?
3. Was a PTET election or payment made in prior years?
4. Does a credit agreement restrict tax payments?
5. Who is the CPA and who releases payments?

## Procedure

**Model routing:** Steps 1, 2, 5 (SALT-cap arithmetic, state table fill-in, calendar) are mechanical: Haiku or script, with each state rule re-read from the DOR page. Steps 3, 4, 6, 7 (go/no-go, credit mismatch, QBI interaction, risk) need the top model.

1. **Compute the owner's SALT cap.** 2026 cap = USD 40,400 − 30% × (MAGI − USD 505,000), floored at USD 10,000 (half of each amount for MFS: USD 20,200 / 252,500 / 5,000) (§164(b)(7)(A)(ii), (B)). Floor reached at MAGI USD 606,333. For 2027-2029 the cap and the MAGI threshold are each 101% of the prior year's amount (§164(b)(7)(A)(iii), (B)(ii)(III); cap about USD 40,804, 41,212, 41,624; the statute has no rounding rule); USD 10,000 again from 2030 (§164(b)(7)(A)(iv)). *Check:* a cap by MAGI table; MAGI includes the PTET deduction effect (PTET reduces K-1 income at the entity level, lowering MAGI).
2. **Compute the baseline non-deductible SALT.** Owner's total state and local taxes (income taxes paid in 2026 including estimates and withholding, property tax) − cap = non-deductible amount. *Check:* if state tax + property tax ≤ cap, PTET adds no federal deduction (still check AGI-phaseout effects).
3. **Decide go/no-go.** PTET adds a federal deduction equal to the PTET paid by the entity: Notice 2020-75 §3.02(1)-(4) (which announced forthcoming proposed regulations; taxpayers may rely on it, §4) treats a Specified Income Tax Payment as deductible by the partnership or S corporation in computing non-separately stated income or loss, and not taken into account in the owner's SALT cap (§164(b)(2), (b)(6); §703(a)(2)(B); §1363(b)(2)). Saving = min(PTET paid, increase in total deductions not otherwise capped) × owner federal marginal rate. Include: PTET paid in place of owner's personal state tax on the same income (the owner's own state liability drops by a credit or exclusion). *Check:* the net saving formula matches the state's credit mechanism.
4. **Test the state mismatch.**
   - Resident state credit for taxes paid to other states: some states disallow credit for PTET paid to another state or require the owner's residence state to allow an exclusion.
   - Some states give a credit that creates a refund/carryforward; some exclude the income (CA: credit; NY: credit; NJ: credit; others: exclusion) [unverified at primary source: state DOR pages not retrieved].
   - Owners with no state liability in the PTET state (nonresident, low income) may waste the credit.
   - PTET base may exclude some income (guaranteed payments, certain investment income) or limit SSTB.
   *Check:* a state-by-state table showing PTET rate, credit/exclusion, and the owner's usable benefit (USD).
5. **Build the calendar.** Per state: election method (annual election on a timely filed return, prior-year election, or irrevocable by a date); installment payment dates; the **year in which the payment must be made to be deductible federally** (a payment made in 2026 is deductible in 2026: Notice 2020-75 §3.02(2) allows the deduction for the taxable year in which the payment is made; payments after 12/31 for the 2026 year therefore generally deduct in 2027 unless an accrual-method entity meets the all-events test and the §461(h)(3)(A) recurring-item exception, which requires payment within 8½ months after year-end; economic performance for taxes is otherwise payment); extension payments. *Check:* every payment is mapped to the tax year in which it is deductible; **verify current** against the state DOR.
6. **Model QBI and other interactions.** PTET is a deduction attributable to the business and reduces QBI (§199A(c)(1); Treas. Reg. §1.199A-3(b)(1)), cutting the §199A deduction by 20% × PTET, ≈ 7.4 percentage points of the 37% saving. Reduces K-1 income for other limits (§461(l), §179 taxable income limit). Compare: net federal saving = PTET × 37% − PTET × 20% × 37% (if QBI deduction not wage-limited) = PTET × 29.6% for a fully utilized QBI deduction. *Check:* the saving is shown before and after the QBI reduction.
7. **Fund and document.** Entity pays from operating cash; treat as an entity-level tax expense (K-1 income reduced), not a distribution; owner receives credit or exclusion statement. Confirm lender covenants treat PTET as a permitted tax payment (`covenant-compliance-tracker`). *Check:* payment confirmations are retained by number; GL account separate (`close:je` for the entries). Stage payments; do not initiate them.

### Escalate to the CPA before proceeding

- Any state whose current-year PTET statute, election form or payment due date has not been read from the DOR page on the day of use: list it as "not verified" and stop for that state.
- Tiered structures (an S-corp owning a partnership, or the reverse), trusts, or non-individual owners: eligibility and credit rules differ by state.
- Owners resident in a state that gives no credit or exclusion for PTET paid to another state: model the leakage before electing.
- Mid-year ownership changes or entity conversions: PTET base and election eligibility need state-by-state review.
- Payments are staged by the controller and released by the owner or CFO; the skill never initiates them.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| MAGI > USD 606,333 and state + property tax > USD 10,000 | Cap at floor: PTET deduction = full PTET paid; almost always go. |
| MAGI USD 505,000-606,333 | Each USD 1 of income costs USD 0.30 of deductible SALT: effective federal rate 37% × 1.30 = 48.1%. PTET removes this torpedo on the PTET-covered income. |
| MAGI < USD 505,000 and total SALT ≤ USD 40,400 | PTET adds no federal deduction; skip unless AGI-based phase-outs or state credit benefits matter. |
| Owner is a nonresident in a state with PTET and has a home-state credit that excludes it | Evaluate credit mismatch; may be negative. |
| Entity has C-corp or foreign owners | Many states' rules differ or exclude; verify. |
| Required payment date is before cash is available | Fund via distribution timing; do not borrow to fund PTET without lender approval. |
| 2030 reversion to USD 10,000 | Do not build a long-term plan on the temporary USD 40,400 cap; PTET value rises again in 2030. |

## Formulas

- **SALT cap (2026)** = max(USD 10,000; USD 40,400 − 0.30 × max(0; MAGI − USD 505,000)).
- **Floor MAGI** = 505,000 + (40,400 − 10,000) ÷ 0.30 = USD 606,333.
- **Federal saving** = PTET deduction not otherwise deductible × federal marginal rate × (1 − QBI offset), where QBI offset = 20% when the deduction is not wage-limited.
- **Torpedo rate** = marginal rate × (1 + 0.30) within the band.
- **Net PTET benefit** = federal saving − state credit leakage − cost of funding earlier (cash × cost of capital × months ÷ 12).

**Worked example** (USD, 2026; S-corp, MFJ owner; state PTET 6.0% [Est]; allocable income USD 1,200,000; owner MAGI before PTET USD 1,400,000; other SALT ≥ USD 10,000 so cap at floor) [Calc]:

| Item | Calculation | Result |
|---|---|---|
| Cap at MAGI 1,400,000 | max(10,000; 40,400 − 0.30 × 895,000) | USD 10,000 |
| PTET paid | 1,200,000 × 6.0% | USD 72,000 |
| Federal saving before QBI | 72,000 × 37% | **USD 26,640** |
| QBI offset (not wage-limited) | 72,000 × 20% × 37% | USD 5,328 |
| Net federal saving | 26,640 − 5,328 | **USD 21,312** |
| MAGI 520,000 owner (cap) | 40,400 − 0.30 × 15,000 | USD 35,900 |
| If that owner's SALT is USD 35,000 | below cap | PTET federal deduction gain USD 0 |

If the QBI deduction is wage-limited (above the threshold), the wage limit may already bind and the QBI offset is smaller; run `qbi-199a-planning`.

## Deliverable

1. **Verdict first:** `Pay PTET USD 72,000 to State X by 12/31/2026 (6.0% × USD 1,200,000). Net federal saving USD 21,312 after QBI offset; credit usable by Owner A in 2026; no carryforward. Deadline: 12/31/2026 payment.` (format; fill from data)
2. **SALT cap table** by owner MAGI.
3. **State table:** state | election deadline | payment dates | rate | credit/exclusion | benefit | source URL (state DOR) | verified date.
4. **Payment schedule** with amounts, funding source, and status (`proposed`).
5. **Owner credit allocation** by K-1.
6. **Not checked:** any state whose current-year rules were not read from the state DOR.

## Red flags

- PTET paid in the wrong year (paid in 2027 for the 2026 year but deducted in 2026).
- Election made after the state's deadline, or not made where required.
- Owner with no state liability to absorb the credit (carryforward only).
- Resident-state credit denied for PTET paid to another state.
- Tiered entities (S-corp holding partnership interests) in states that restrict.
- PTET treated as a distribution on the books.
- Using the old USD 10,000 cap or the 2025 USD 40,000 figure in a 2026 projection.

## Common mistakes

- Assuming PTET always saves tax; it does not when the owner's SALT fits under the cap.
- Forgetting that PTET reduces QBI.
- Missing quarterly/installment PTET dates in states that require them.
- Using memory for state rules; they change annually and several states changed regimes in 2025-2026 [unverified at primary source: state DOR pages not retrieved].
- Treating a PTET payment as a distribution on the books, which breaks the K-1 and the entity deduction tie-out.
- Missing that owners file nonresident returns to claim the credit.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Q3 (Sept-Oct) | Projection of MAGI and PTET decision | CFO; CPA |
| Before first state due date (often Mar-Jun) | Election and first installment | CPA files; CFO funds |
| Q4 (by 12/31) | True-up payment | CFO stages; owner approves |
| January | Reconcile to K-1s and confirm credits | Controller |

## Sources

- IRS Notice 2020-75 §§3.02, 4; IRC §164(b)(6)-(7) as amended by OBBBA P.L. 119-21 §70120.
- Verified 2026-12-08 at primary source: cap USD 40,000 (2025) and USD 40,400 (2026), then 101% a year to 2029 and USD 10,000 after 2029 (§164(b)(7)(A)); threshold USD 500,000 (2025), USD 505,000 (2026), then 101% a year (§164(b)(7)(B)); 30% reduction and USD 10,000 floor (§164(b)(7)(B)); half amounts for MFS (§164(b)(6)(B)).
- State rules: each state's DOR page (read at the time of use). Verify current.
- `references/rates-2026.md`; research corpus `research/02-tax.md` §2.13.
- For tax years beginning in 2027, use references/rates-2027.md.
