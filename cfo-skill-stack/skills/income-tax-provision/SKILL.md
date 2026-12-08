---
name: income-tax-provision
description: >-
  Prepares the ASC 740 income tax provision for a US private company: entity gate (C-corp vs pass-through), current
  and deferred tax with temporary-difference roll-forward, valuation allowance, uncertain tax positions, PTET
  accounting policy, return-to-provision true-up, rate reconciliation and ASU 2023-09 disclosures (first effective
  FY2026 for non-PBEs). Use when a user says "tax provision", "ASC 740", "deferred taxes", "valuation allowance",
  "uncertain tax position", "effective tax rate", "PTET accounting", "return to provision", "ASU 2023-09", or an
  auditor requests the provision. Not for return preparation, planning or elections (year-end-tax-close,
  tax-planning-meeting, ptet-salt-planning) or non-tax technical memos (technical-accounting-memo).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, accounting-foundation-setup, close:adjust]
  feeds: [audit-readiness, audit-close-out, technical-accounting-memo, year-end-tax-close, deliverable-tieout-review, covenant-compliance-tracker]
---

# Income Tax Provision (ASC 740, private company)

Produces the book tax provision: current and deferred expense, balance-sheet accounts, valuation allowance, uncertain tax positions, rate reconciliation and the footnote, with a return-to-provision true-up. Audience: auditor, lender, CPA preparing the return, board. Scope is the book provision. Return preparation and planning belong to the tax skills.

Principle: **the entity's tax status decides the shape of the provision before any math.** A C-corp has full current and deferred federal and state tax. An S-corp or LLC taxed as a partnership has no federal entity-level expense, but may carry state entity taxes, built-in-gains exposure, and PTET.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the book provision. The skill is the tax lens, so the bullets give the cash and decision consequence of provision choices; no pricing bullet.

- **Book expense is not the cash tax.** Open the memo with current (cash) tax and deferred tax as separate numbers and the cash-tax date; owners and lenders read the total as money leaving, and a large deferred benefit from accelerated deductions means cash paid later, not saved. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker))
- **Entity status decides which question is asked.** For a pass-through the provision shows state entity taxes and PTET policy, while the owner tax distribution is the real cash call; say who pays federal tax and when, so retained income is not mistaken for tax-free income. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Spend precision on the swing items.** The valuation allowance, uncertain positions and a rate change dominate a small company's provision; keep permanent-difference line items to estimates unless one crosses materiality. Estimates in an interim provision are labelled and trued up when the return is filed. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target); [FW](../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor))
- **Separate law and policy from performance.** An enacted-law effect, a PTET election switch or a valuation-allowance release is a discrete item; show the effective rate with and without it so a one-off does not read as a trend. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check))
- **Valuation allowance is a statement about the plan.** Releasing it asserts future profits; check it against the forecast the board and lender have seen, and tell them first, since a release lifts equity and covenant ratios on paper only. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line); [FW](../../resources/secret-cfo/FRAMEWORKS.md#real-earnings-versus-exit-optics))
- **The reviewer owns uncertain positions.** Name who signs the more-likely-than-not conclusion and the documentation held; an aggressive position under the approver's comfort level is where the error sits. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response))

## When to use / when not

| Use | Route instead |
|---|---|
| Quarterly or annual book provision; auditor request | Year-end return workpapers, M-1/M-3 → `year-end-tax-close` |
| Valuation allowance, UTP, PTET policy decisions | PTET election strategy → `ptet-salt-planning`; entity choice → `entity-selection-conversion` |
| ASU 2023-09 disclosure build | Position memos on other ASC topics → `technical-accounting-memo` |
| Deferred tax effects of acquisition or depreciation changes | M&A structure → `ma-tax-structuring`; bonus/§179 planning → `fixed-asset-tax-depreciation` |
| §174A effects on deferreds | R&D expensing and credit → `rd-expensing-and-credit` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Entity tax classification and elections, owners, states filed | `client-context-setup`, prior returns | Yes | STOP. Never assume C-corp or S-corp. |
| Trial balance, pre-tax book income, prior-year provision and return | GL, CPA | Yes | STOP. |
| Tax basis balance sheet or fixed asset tax register, accruals, NOL and credit carryforwards, §163(j) carryforward | CPA workpapers | Yes for deferreds | Deliver current provision only; mark deferred "Not produced". |
| State apportionment, nexus footprint | State returns, `state-income-tax-nexus` | Yes if multistate | Use single blended rate as [Est]. |
| Three years of pre-tax results and forecast | Financials, `fpa-analyst` | Yes for valuation allowance | Cannot conclude; list as open. |
| Cash taxes paid by jurisdiction (from 1/1/2026) | Bank/AP ledger | Yes for ASU 2023-09 | Disclosure draft incomplete; list gap. |
| PTET payments and election filings | State portals, CPA | If applicable | Ask. |

## Procedure

**Model routing:** pulling TB and register data, computing current tax, deferred roll-forwards and the rate reconciliation are mechanical (script/Haiku). Valuation-allowance weighting, UTP measurement, PTET policy and disclosure judgments are top model.

1. **Entity gate.** C-corp: full provision. S-corp/LLC partnership: no federal entity expense; record state entity taxes (franchise, gross receipts, composite/withholding, PTET); disclose tax status; assess built-in-gains tax (IRC §1374, 5-year recognition period) for recent conversions. Holdco with mixed entities: provision by tax-paying entity. *Check:* classification cited to Form 2553/8832 or returns.
2. **Pre-tax book income by tax-paying entity and jurisdiction.** *Check:* ties to the GL consolidating schedule within USD 1.
3. **Permanent differences** (ASC 740-10-25): meals (50%, IRC §274(n)(1)), penalties, certain compensation, tax-exempt income, nondeductible items. *Check:* each item has a support reference.
4. **Temporary differences** (ASC 740-10-25-20): bonus/§179 depreciation vs book, accrued liabilities and bonuses, deferred revenue (IRC §451(b)/(c) advance-payment deferral), capitalized R&E and §174A elections, §163(j) carryforwards, NOLs (80% taxable income limit for post-2017 NOLs, IRC §172(a)(2)), §481(a) adjustments, inventory §263A, bad-debt reserve, stock comp, leases. *Check:* roll-forward by item: opening + current-year change = closing, opening ties to prior-year provision.
5. **Current tax.** Taxable income = book income ± permanent ± temporary; federal 21% (C-corp); state by apportionment with the federal benefit of state tax. *Check:* computed current tax within USD 100 of a bottoms-up recomputation.
6. **Deferred tax.** Temporary difference × enacted rate (federal 21% plus state net of federal benefit: blended = state + (1 − state) × 21%). Remeasure on enacted rate changes in the period of enactment (ASC 740-10-25-47). *Check:* DTA and DTL by jurisdiction, classified non-current (ASU 2015-17). [unverified at primary source: ASC text is login-only; amending ASU PDF unreachable (fasb.org HTTP 403)]
7. **Valuation allowance (ASC 740-10-30-17 to 25 [unverified at primary source: ASC text is login-only; amending ASU PDF unreachable (fasb.org HTTP 403)]).** Weigh four income sources: reversing taxable temporary differences, future taxable income, tax-planning strategies, carrybacks. Cumulative pre-tax loss over the most recent three years is strong negative evidence that forecasts alone rarely overcome. *Check:* written weighting of positive and negative evidence; allowance amount by jurisdiction.
8. **Uncertain tax positions (ASC 740-10-25-6, 30-7 [unverified at primary source: ASC text is login-only; amending ASU PDF unreachable (fasb.org HTTP 403)]).** Step 1: more likely than not to be sustained on technical merits (assume full knowledge by the taxing authority). Step 2: measure the largest amount more than 50% likely to be realized. Common SMB UTPs: worker classification, sales-tax and income-tax nexus, R&D credit, S-corp reasonable compensation. Choose and disclose penalties/interest classification. Non-PBEs are exempt from the tabular UTB reconciliation (740-10-50-15A) [M, confirm]. *Check:* a UTP register with amount, jurisdiction, statute of limitations date.
9. **PTET.** Policy election, applied consistently and disclosed: entity-level payment treated as (a) entity income-tax expense with deferred taxes, or (b) owner distribution. State-credit versus deduction mechanics and refund timing matter. Cap math and elections route to `ptet-salt-planning`. *Check:* policy recorded in `accounting-foundation-setup` register.
10. **Enacted-law effects.** Apply the 2025 federal act (P.L. 119-21, enacted July 4, 2025) in the period of enactment; see `references/rates-2026.md`: permanent 100% bonus depreciation for property acquired after Jan 19, 2025, §174A immediate domestic R&E expensing with small-business retroactive election and acceleration of remaining unamortized amounts, EBITDA-based §163(j), permanent §199A, SALT cap changes. *Check:* the catch-up appears in the correct period; tax agent confirms elections made.
11. **Rate reconciliation.** Statutory blended rate to effective rate: state, permanent items, credits, valuation allowance change, UTP, rate change, other. *Check:* sum of reconciling items equals total expense minus statutory expense, within USD 1.
12. **Return-to-provision true-up** when the return is filed (typically Q3/Q4 of the next year): difference between provision estimate and return as a current-period adjustment (change in estimate). *Check:* each difference classified (current, deferred, permanent) with a reason.
13. **ASU 2023-09 disclosures** (`references/asu-2023-09-disclosures.md`). *Check:* capture started 1/1/2026 for cash taxes by jurisdiction.
14. **Controls and staging.** Draft entries and footnote labeled `proposed`; hand to `close:je` for posting after approval. Never file, post or sign. *Check:* reviewer named; auditor pre-clear for UTP and valuation allowance.

## Decision rules & thresholds

| Condition | Rule | Authority |
|---|---|---|
| Realization of DTA more likely than not? No | Valuation allowance for the portion not realizable | ASC 740-10-30-5(e), 30-17 [unverified at primary source: ASC text is login-only; amending ASU PDF unreachable (fasb.org HTTP 403)] |
| Cumulative 3-year pre-tax loss | Strong negative evidence | ASC 740-10-30-21 to 23 [unverified at primary source: ASC text is login-only; amending ASU PDF unreachable (fasb.org HTTP 403)] |
| Position < 50% likely sustained | Do not recognize benefit | ASC 740-10-25-6 [unverified at primary source: ASC text is login-only; amending ASU PDF unreachable (fasb.org HTTP 403)] |
| Position > 50%: measurement | Largest amount > 50% likely on settlement | ASC 740-10-30-7 [unverified at primary source: ASC text is login-only; amending ASU PDF unreachable (fasb.org HTTP 403)] |
| NOL usage | Limited to 80% of taxable income (post-2017 NOLs) | IRC §172(a)(2)(B) |
| Law enacted during period | Effect in period of enactment, not effective date | ASC 740-10-25-47 [unverified at primary source: ASC text is login-only; amending ASU PDF unreachable (fasb.org HTTP 403)] |
| C-corp with deferred taxes absent | Finding | ASC 740 [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403] |
| S-corp, no state provision while operating in 10 states | Finding (entity-level state taxes, composite, PTET) | ASC 740 [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403] |
| ETR differs from blended statutory by > 3 points with no reconciliation | Finding | auditor expectation [H] |
| Sales tax economic nexus (typical USD 100,000 or 200 transactions) | UTP/accrual evaluation | Wayfair and state law; verify current per state |

## Formulas

- Blended statutory rate = state rate + (1 − state rate) × federal rate.
- Current tax = [taxable income × state rate] + [(taxable income − state tax) × 21%].
- Deferred tax expense = Δ(DTL − DTA) = net change in temporary differences × blended rate.
- Total expense = current + deferred; ETR = total expense ÷ pre-tax book income.
- Rate reconciliation check: statutory expense + permanent × blended rate ± credits ± allowance = total expense.

**Worked example** (USD, C-corp, FY26) [Calc]. Pre-tax book income 2,000,000. State 6.0% (conforming, single state); federal 21%. Permanent: nondeductible meals 50,000. Temporary: tax depreciation exceeds book by 300,000 (new DTL); accrued bonus not yet deductible 80,000 (new DTA).

| Line | Calculation | USD |
|---|---|---|
| Taxable income | 2,000,000 + 50,000 − 300,000 + 80,000 | 1,830,000 |
| State current | 1,830,000 × 6% | 109,800 |
| Federal current | (1,830,000 − 109,800) × 21% | 361,242 |
| **Current tax** | | **471,042** |
| Blended rate | 6% + 94% × 21% | 25.74% |
| Net DTL created | (300,000 − 80,000) × 25.74% | 56,628 |
| **Total expense** | 471,042 + 56,628 | **527,670** |
| **ETR** | 527,670 ÷ 2,000,000 | **26.38%** |

Reconciliation: statutory 2,000,000 × 25.74% = 514,800; meals 50,000 × 25.74% = 12,870; total 527,670. Ties; ETR is 0.64 points above blended statutory, explained by the meals item. Entry (proposed): Dr income tax expense 527,670; Cr income taxes payable 471,042; Cr deferred tax liability (net) 56,628.

**Worked example 2, pass-through with PTET** (USD) [Calc]. S-corp, pre-tax book income 1,500,000, owners' share of state tax 6.0%; PTET election: entity pays 90,000 (1,500,000 × 6.0%) in the election year. Policy (a): entity income-tax expense 90,000 (below pre-tax income, with a federal deduction at owner level not recorded at entity), so net income 1,410,000. Policy (b): charged to owner distributions, net income 1,500,000, equity distribution 90,000. Same cash, different net income (6.0%). Pick once, disclose, apply to every year; an auditor will compare year-to-year. Deferred taxes: none at entity level for federal; evaluate state-level temporary differences if the state taxes the entity.

**Valuation allowance check** (USD) [Calc]. DTA 400,000 (NOL 1,500,000 × 25.74% = 386,100 plus accrued items 13,900). Three-year pre-tax results: −300,000, −150,000, +50,000 (cumulative −400,000: strong negative evidence). Reversing DTLs available: 120,000. Forecast income 200,000/year is not enough to overcome history. Allowance = 400,000 − 120,000 = 280,000 unless a credible tax-planning strategy is documented; the 80% NOL limit also caps annual use at 80% of taxable income.

**Interim periods and UTP register.** Interim provisions use the estimated annual effective tax rate (ASC 740-270 [unverified at primary source: ASC text is login-only; amending ASU PDF unreachable (fasb.org HTTP 403)]): estimate full-year ordinary income and tax, apply the rate to year-to-date ordinary income, and book discrete items (law changes, allowance changes, UTP changes) in the period they occur. UTP register columns: position, jurisdiction, tax years open, gross benefit USD, recognized USD, unrecognized USD, interest and penalties USD, statute-of-limitations expiry, reviewer.

## Deliverable

1. **Verdict first:** `FY26 income tax expense USD 527,670 (ETR 26.38% vs 25.74% blended statutory): current USD 471,042, deferred USD 56,628; no valuation allowance; no UTP.`
2. Provision workbook (current, deferred roll-forward by item, allowance, UTP register, rate reconciliation), formulas not hardcodes.
3. Footnote draft including the ASU 2023-09 elements applicable to a non-PBE.
4. Memo on valuation allowance, PTET policy and UTP conclusions (route to `technical-accounting-memo` template).
5. Draft entries marked `proposed`; return-to-provision tracker.
6. **Not checked:** state apportionment, tax basis balances, elections not confirmed by CPA, items awaiting return filing.

## Red flags

- C-corp with no deferred taxes "because cash-basis tax."
- No state provision for a business operating in many states; no nexus review.
- ETR far from statutory with no reconciliation.
- Year-end 2025 statements lacking the enactment-period effect of the 2025 federal act, where applicable.
- S-corp with built-in-gains exposure and no analysis; PTET treated inconsistently year to year.
- Valuation allowance released on forecast alone after cumulative losses.

## Common mistakes

- Confusing the return's elections with book policy; deferred taxes follow the return as filed or expected.
- Recording UTP benefit on positions with weak technical merit because "no one audits us."
- Using the effective date instead of the enactment date for law changes.
- Forgetting state tax is deductible federally in the blended rate.
- Treating PTET as a federal pass-through tax with no book effect.
- Leaving discrete items (allowance changes, law changes) inside the annual effective-rate estimate instead of the period they occur.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Quarterly (BD+3 add-on) | Interim provision estimate | Controller; CFO reviews |
| Annual | Full provision, footnote, UTP and allowance memo | CFO; auditor review; CPA confirms tax inputs |
| On return filing | True-up | Controller; CPA |
| On law enactment | Effect memo in the enactment period | CFO; tax agent |

## Sources

- FASB ASC 740-10 (recognition, measurement, valuation allowance, UTP, disclosure); ASU 2023-09 (non-PBE effective annual periods beginning after Dec 15, 2025) [unverified at primary source: fasb.org returned HTTP 403; earlier checks were secondary summaries only]. Verify current.
- Pub. L. 119-21 (enacted July 4, 2025); Rev. Proc. 2025-28 on the §174A elections and method changes. Details in `references/rates-2026.md`; tax agent confirms.
- IRC §§172(a)(2), 163(j)(8)(A)(v), 174A, 199A(i), 451(b)-(c), 1374(d)(7), 164(b)(7), 168(k): verified 2026-12-08 at the US Code, release point 119-154.
- Research: `research/01-accounting-audit-controls.md` §2.6.
