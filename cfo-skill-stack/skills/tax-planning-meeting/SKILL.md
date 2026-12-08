---
name: tax-planning-meeting
description: >-
  Runs the Q3/Q4 tax planning cycle for an owner-operated business or holdco: full-year projection, ranked strategy
  menu that calls the specialist tax skills, after-tax savings per strategy with the arithmetic shown, and a dated
  implementation checklist built around Dec 31 (placed-in-service, plan adoption, PTET payment, 12/31/2026
  opportunity-zone gain recognition). Use when a user says "year-end tax planning", "tax projection", "how do we
  lower this year's tax", "tax planning meeting", "what should we do before Dec 31", or "estimated tax true-up".
  Not for return preparation (use year-end-tax-close), the filing calendar (tax-compliance-calendar), or a single
  strategy deep dive (route to the named specialist skill).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, tax-strategy-lens, entity-selection-conversion, s-corp-owner-compensation, qsbs-1202-planning, ptet-salt-planning, qbi-199a-planning, rd-expensing-and-credit, fixed-asset-tax-depreciation, ma-tax-structuring, retirement-plan-tax-design, small-business:tax-season-organizer]
  feeds: [year-end-tax-close, tax-compliance-calendar, board-pack-builder, distributions-and-payout-policy, tax-controversy-and-risk]
---

# Tax Planning Meeting

Produces the year-end decision package for the owner and the CPA: a do-nothing tax baseline, a menu of strategies ranked by after-tax cash saved per unit of effort and risk, a decision log, and an implementation tracker with evidence requirements. Audience: owner/CEO, the outside CPA who signs the return, and the board. It is the orchestrator for the ten tax-strategy skills; it holds the projection and the ranking, the specialists hold the mechanics.

The governing principle: **savings are measured in after-tax cash, not deductions.** A USD 300,000 equipment purchase that creates a USD 111,000 deferral is USD 189,000 of net cash out, not a saving. Only buy what the business needs.

As of 2026-12-07 there are **24 days** to 12/31/2026. Anything needing a third party (actuary, cost-seg engineer, state portal, equipment delivery) must start this week.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to year-end tax planning. The skill is the tax lens, so the bullets give the cash, sequencing and risk consequences. Lenses firing by default: tax, cash, people (advisors and owner), risk.

- **A deferral borrows from next year at that year's rate.** Before accelerating a deduction, check whether the later year carries a higher marginal rate, a sale, an entity change or an income step-up; a deferral that lands in the exit year or loses a QBI or PTET benefit can cost more than it saves. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition); [FW](../../resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf))
- **A year-end purchase spends covenant-test cash.** Equipment bought to save tax leaves the business in the same month a lender may measure liquidity or fixed charges, and adds a property-tax tail; test each lever against usable cash and the covenant test date, not only after-tax cash. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method); [FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash))
- **Whoever sells the lever is not scoring it.** A cost-segregation engineer, actuary or equipment dealer is paid when the owner acts; keep the spend filter and the risk weights with the preparer, and have the CPA rank the menu before any seller presents. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#buying-professional-services-on-outcomes-not-hours); [FW](../../resources/secret-cfo/FRAMEWORKS.md#advisor-conflict-clearance-and-warm-bench))
- **Decide the one-way, long-lead levers first.** Plan adoption, an entity move or an equipment order cannot be undone and need third parties, while prepaids and accruals can be settled in the last week; sequence the decision calendar by lead time and reversibility. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#capex-execution-success-definition-governance-and-fix-playbook); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **Test the ranking at low and high Q4 income.** The baseline rests on a forecast; rerun the plans at both ends and mark which levers only pay in one case as conditional, with the income level that turns them on or off written beside each. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor); [FW](../../resources/secret-cfo/FRAMEWORKS.md#unfunded-model-and-conditional-triggers))
- **Log declined levers with the owner's reason and the date to revisit.** A strategy declined this year is often right next year after a sale, a raise or a rate change; record the trigger that reopens it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#forecast-purpose-test-default-to-no-re-forecast))

## When to use / when not

| Use | Route instead |
|---|---|
| Q3 projection (Sept-Oct) or Q4 decision meeting (Nov 15-Dec 5; late is still worth running) | Preparing the return, book-to-tax, M-1/M-3 → `year-end-tax-close` |
| "What can we still do before Dec 31?" | Dates for all filings and estimates → `tax-compliance-calendar` |
| Owner wants a ranked list with USD savings | One strategy in depth → the specialist skill in the Strategy menu |
| Estimated-tax true-up (C-corp Dec 15; owner Jan 15) | State nexus exposure → `state-income-tax-nexus`; sales tax → `sales-use-tax-compliance` |
| Holdco with several entities and owners | Method changes (Form 3115) → `accounting-method-changes` |
| Aggressive or promoter-sold idea appears | Screen with `tax-controversy-and-risk` before it enters the menu |

## Inputs

Send the request list 7 days before the meeting. Read `clients/<client>/CLIENT.md` first (entity type, FYE, accounting method, states, owners).

| Input | Source | Req. | If missing |
|---|---|---|---|
| YTD P&L and balance sheet through the latest closed month (Sep 30 or Oct 31), Q4 forecast | QBO/NetSuite/Xero, `fpa-analyst` | Yes | STOP. List the missing months. Do not annualize a partial year without labeling it [Est]. |
| Entity chart: each entity's tax classification, owners, % ownership, states of activity | CLIENT.md, CPA | Yes | STOP. Ask the ≤5 intake questions: entity types, owners and %, states, accounting method, CPA contact. |
| Prior 2 years' returns (1120/1120-S/1065, owner 1040) | CPA | Yes | STOP for the baseline. The prior-year liability sets the estimated-tax safe harbor. |
| Owner personal income: W-2, K-1s, capital gains, rental, spouse income, itemized deductions, filing status | Owner, CPA | Yes for owner-level projection | Run entity-level only and label "owner-level projection not produced". |
| Estimated payments made YTD (federal and each state) | Bank, IRS/state portals | Yes | STOP for the true-up. |
| Capex plan with vendor, cost, contract date, expected in-service date | AP, `fpa-analyst`, Ramp | Yes for the equipment lever | Exclude the lever and list it as "not evaluated". |
| Payroll register YTD, headcount, ages of owners and staff, retirement plan documents | Gusto, plan administrator | Yes for retirement lever | Exclude the lever. |
| R&D project and staff list | Engineering, Gusto | Optional | Exclude `rd-expensing-and-credit` lever. |
| Planned transactions in the next 12 months: M&A, real estate, equity raise, owner exit | Owner | Yes | Ask directly. A planned sale changes the whole menu (route to `ma-tax-structuring`). |
| Open items from last year's planning memo | Prior memo | Optional | Note "no prior memo". |

## Procedure

**Model routing:** Steps 1, 2 (data pulls, safe-harbor math, YTD annualization) and 8 (tracker formatting) are mechanical: delegate to a Haiku subagent or a script. Steps 3 to 7 are judgment (lever selection, risk rating, ranking, memo) and stay with the top model.

1. **Confirm the facts and the date.** Record tax year, accounting method (cash/accrual), entity types, filing status and states. Compute days to 12/31 and to each lever's deadline (Deadline calendar below). *Check:* the CLIENT.md entity type matches the latest return filed; a mismatch is a finding (e.g., an LLC assumed S but never filed Form 2553).
2. **Build the do-nothing baseline.** For each entity and owner, project 2026 taxable income: YTD actual plus Q4 forecast, adjusted for book-to-tax items known (meals 50%, §174A, depreciation, PTET).
   - Federal: use `references/rates-2026.md`. Pass-through owners: ordinary at up to 37%, §199A, SE/FICA, NIIT 3.8% where applicable. C-corp: 21%.
   - State: each state's rate on its apportioned base.
   - Estimated-tax position: C-corp required annual payment is the lesser of 100% of current-year tax or 100% of prior-year tax (§6655(d)(1)(B)); a large corporation (taxable income of USD 1M or more in any of the 3 preceding years, §6655(g)(2); Treas. Reg. §1.6655-4) must use 100% of current-year tax and may use prior-year tax only for the first installment (§6655(d)(2)); individuals pay the lesser of 90% of current-year tax or 100% of prior-year tax, 110% if prior-year AGI exceeds USD 150,000 (USD 75,000 MFS) (§6654(d)(1)(B)-(C)). Compute the Q4 payment due (12/15/2026 C-corp; 1/15/2027 owner) and the expected balance due.
   - Marginal rate for each owner: federal + state + the SALT-cap torpedo (48.1% effective federal rate in the MAGI band USD 505,000-606,333 when state tax exceeds the cap; see `ptet-salt-planning`).
   *Check:* baseline total tax reconciles to prior-year effective rate within an explainable bridge (income change × marginal rate). Unexplained gap >10% → re-check inputs.
3. **Build and screen the menu.** Call `tax-strategy-lens` first: run its trigger map against the year's events (CLIENT.md, GL, owner interview) and its strategic tax questions, and take its materiality screen and risk-ladder tier for each lever; add any lever it opens that is not in the table below. For every lever, answer: applicable? input present? deadline still reachable? Drop levers failing any test and list them in "Not evaluated" with the reason.
4. **Quantify each surviving lever** with the formula in Formulas. For each: mechanism, authority, USD after-tax cash effect (current year and PV), cash needed now, cash cost of the underlying spend, deadline, risk rating, owner. Delegate the mechanics to the specialist skill and import its number; do not recompute a number the specialist owns.
5. **Apply the economic-substance and spend filters.**
   - IRC §7701(o): both an objective (meaningful change in economic position) and a subjective (substantial non-tax purpose) prong. A strategy whose only motive is tax is removed.
   - Spend filter: never spend USD 1 of cash to save less than USD 0.50 of tax unless the asset is needed anyway [H, house rule]. A pure deferral item is shown as PV benefit only.
   - Run `tax-controversy-and-risk` listed-transaction screen on anything promoter-sourced.
6. **Rank** by: (after-tax cash saved, PV) ÷ (effort days × risk weight). Risk weights: Low 1 (statute/regs, mechanical), Medium 2 (facts-intensive, documentation-dependent), High 4 (aggressive, promoter-sold). State the authority level for each position: "should" (clear authority), "more likely than not", or "substantial authority" (IRC §6662(d)(2)(B)).
7. **Build the scenario table:** Do nothing vs Plan A (all Low-risk levers) vs Plan B (A plus Medium). Columns: federal tax, state tax, total cash tax in 2026, deferred tax, PV benefit at 7% [Est], cash cost of underlying spend, risk, binding deadline. Show interactions: §199A is reduced by retirement contributions, bonus and PTET (they lower QBI; Reg. §1.199A-3(b)(1)(vi); Notice 2020-75); wage-related levers interact with `s-corp-owner-compensation`.
8. **Run the decision meeting** (90 minutes, agenda in Deliverable). Record each lever as Approved / Declined / Deferred with the owner's name and date. A declined recommendation is documented ("client-declined") for the audit trail and the engagement file.
9. **Issue the implementation tracker.** One row per approved lever: action, owner, due date, evidence to retain, status. Mark every row `proposed` until the owner or CPA confirms completion; never describe an action as done without the evidence in hand.
10. **Update estimates and schedule the January follow-up:** Q4 estimate amounts, true-up of PTET, retirement contribution deadlines (return due date), Form 3115 and election statements to attach to the return. Hand off to `year-end-tax-close` and `tax-compliance-calendar`.

## Strategy menu (call the specialist)

Built from `tax-strategy-lens` (trigger map, materiality screen, risk ladder and never-list; the full lever list with IRC sections and executing skills is in its trigger map and in `resources/tax-strategy-atlas/INDEX.md`). The rows below are the year-end core; anything the lens tiers AVOID never enters the menu.

| # | Lever | Specialist skill | Typical deadline | Default risk |
|---|---|---|---|---|
| a | Equipment: 100% bonus / §179, placed in service by 12/31 | `fixed-asset-tax-depreciation` | In service 12/31/2026 | Low |
| b | Cost segregation study (catch-up via Form 3115) | `fixed-asset-tax-depreciation`, `accounting-method-changes` | Study before return filing; asset owned at 12/31 | Low-Medium |
| c | PTET election and payment | `ptet-salt-planning` | State-specific; many 12/31 or return due date | Low |
| d | 401(k) + profit sharing + cash balance | `retirement-plan-tax-design` | Plan adoption 12/31 (CB; §401(b)(2) allows adoption through the return due date including extensions: confirm with the actuary); deferrals via payroll by 12/31 | Low |
| e | S-corp reasonable comp reset, accountable plan | `s-corp-owner-compensation` | Payroll before 12/31 | Medium |
| f | §174A election, §41 credit, payroll offset | `rd-expensing-and-credit` | Return due date | Low-Medium |
| g | QBI optimization (wages, aggregation, SSTB split) | `qbi-199a-planning` | Mostly 12/31 payroll | Medium |
| h | Entity change (S election, C conversion) | `entity-selection-conversion` | Form 2553: 2 months 15 days after year start | Medium |
| i | QSBS: gifting, §1045, hold-date management | `qsbs-1202-planning` | Before sale; clock dates | Medium |
| j | Sale structure: asset vs stock, F-reorg, §338(h)(10) | `ma-tax-structuring` | Before LOI signing | Medium |
| k | OZ 1.0 gain due 12/31/2026: confirm cash for the 2026 return | this skill | 12/31/2026 recognition; tax due with return | n/a (compliance) |
| l | Accounting method changes for catch-up deductions | `accounting-method-changes` | Return due date incl. extension | Low |
| m | Timing levers: accrued bonuses, prepaid expenses, bad debt, inventory write-down, charitable | this skill (Timing levers) | 12/31 | Low |
| n | Intercompany and management fee true-up | `intercompany-transfer-pricing` | 12/31 for books | Medium |

### Timing levers (owned here)

- **Cash method:** deduct expenses charged or mailed by 12/31; 12-month rule for prepaids (Treas. Reg. §1.263(a)-4(f)(1): the benefit may not extend beyond the earlier of 12 months after it is first realized or the end of the next taxable year); defer invoicing only where no constructive receipt (income is taxed when available).
- **Accrual method:** bonuses accrued at 12/31 and paid within 2.5 months are deductible in 2026 (Treas. Reg. §1.404(b)-1T), **except** amounts owed to a >50% C-corp owner, any S-corp shareholder or any partner, which are deductible only when paid (IRC §267(a)(2), (b), (e)). Recurring-item exception: 8½ months after year-end (§461(h)(3)(A)(ii)(II)). Advance payments: §451(c) one-year deferral election.
- **Write-offs:** bad debts by specific charge-off with documented collection effort; obsolete or subnormal inventory valued at bona fide selling prices less cost of disposition (Treas. Reg. §1.471-2(c)), or sold or destroyed by 12/31; abandoned assets; worthless stock (§165(g)); §1244 ordinary loss up to USD 50,000 / 100,000 MFJ.
- **Charitable:** C-corp deduction only above 1% of taxable income, 10% ceiling, 5-year carryforward; plan a gift only if donating anyway.
- **Distributions:** S-corp distributions pro rata and within basis (Form 7203); see `s-corp-owner-compensation`.

## Deadline calendar (Dec 31 execution)

| Date | Event | Evidence to retain |
|---|---|---|
| By 12/31/2026 | **Placed in service** (placed in a condition or state of readiness and availability for a specifically assigned function: Treas. Reg. §1.167(a)-11(e)(1); delivered, installed, tested). An invoice or deposit alone fails. | In-service memo, delivery receipt, photo/commissioning log |
| 12/31/2026 | **Cash balance plan adopted** (signed plan document and board/owner resolution). 12/31 is the conservative date: §401(b)(2) lets an employer that adopts a plan after year-end but before the return due date (including extensions) elect to treat it as adopted on the last day of the taxable year, so confirm the later date with the actuary and CPA before relying on it; 401(k) deferral elections effective via payroll by last 2026 pay date | Executed adoption agreement, actuary engagement letter |
| 12/31/2026 | **PTET** payment where the state requires a 2026 payment (state specific; some allow the return due date) | State payment confirmation by electronic reference |
| 12/31/2026 | **OZ 1.0 deferred gain recognized** (IRC §1400Z-2(b)(1)); tax due with the 2026 return, Form 8997/8949 [unverified at primary source: Form 8997 and 8949 instructions not retrieved] | QOF statements, Form 8997 |
| 12/15/2026 | C-corp 4th estimated payment | EFTPS confirmation |
| 12/31/2026 | Accountable plan written; owner comp reset runs through payroll before 12/31 | Plan document, payroll register |
| 1/15/2027 | Owner 4th estimate (individual) | IRS Direct Pay confirmation |
| Return due date (3/15/2027 S-corp/partnership if calendar, §6072(b); 4/15/2027 C-corp and individual, §6072(a); extended dates) | Profit-sharing contributions (deductible if made by the return due date including extensions, §404(a)(6)); §174A statements; Form 3115; election statements | Filed return copy |

Verify each date against `tax-compliance-calendar` and each state's current rules before the meeting.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Lever is deferral only (bonus, §179, prepaid expense) | Report PV benefit, not the nominal deduction. Do not recommend if the owner's expected marginal rate next year is higher. |
| Cash cost of the underlying spend exceeds the tax saved | Recommend only if the asset or spend is needed anyway (spend filter). |
| Expected 2026 taxable income < ~USD 100,000 per owner or NOL position | Deferral levers lose value; consider electing out of bonus (`fixed-asset-tax-depreciation`). |
| Owner MAGI > USD 606,333 and state tax paid > USD 10,000 | PTET is almost always positive: SALT cap sits at the USD 10,000 floor. |
| Owner age ≥ 45-50, stable profit 3+ years, nonowner staff cost <~30% of total contribution | Cash balance plan viable (`retirement-plan-tax-design`). |
| Planned sale in ≤24 months | Stop timing levers that depend on holding; run `ma-tax-structuring` first. |
| Any lever lacks documentary evidence at 12/31 | Mark "not achieved"; do not claim the saving in the memo. |
| Promoter-sourced strategy, success fee, confidentiality clause | High risk; `tax-controversy-and-risk` before inclusion. |

## Formulas

- **Permanent saving** = Δ deduction × owner marginal rate (federal + state, after SALT-cap effect).
- **Deferral PV benefit** = Δ tax × (1 − 1 ÷ (1 + r)^n) for a single reversing amount, or Σ over the reversal schedule of (tax deferred in year t − tax repaid in year t) ÷ (1 + r)^t. Default r = 7% [Est]; show 6% and 8%.
- **Retirement plan net** = (contribution × marginal rate) − (employee funding cost × (1 − corporate/owner rate)) − admin cost.
- **PTET net** = PTET paid × federal marginal rate − tax cost of any foregone itemized deduction already within the cap (zero when MAGI > USD 606,333 and other SALT ≥ USD 10,000).
- **Net cash effect** = tax saved − cash spent (when the spend is optional).
- **Ranking score** = PV after-tax saving ÷ (effort days × risk weight).

**Worked example** (USD, tax year 2026; S-corp owner, MFJ, state rate 6.0% [Est], federal marginal 37%, owner MAGI > USD 606,333, other SALT ≥ USD 10,000) [Calc]:

| Lever | Calculation | After-tax cash effect |
|---|---|---|
| PTET: pay 6.0% on USD 1,200,000 allocable income | 1,200,000 × 6.0% = USD 72,000 paid; × 37% | **USD 26,640 permanent** |
| Equipment needed anyway: USD 300,000, in service 12/22/2026, 100% bonus | 300,000 × 37% = USD 111,000 deferred; reversing over 7 yrs SL from 2027 [Est proxy; the actual MACRS mid-quarter schedule differs], PV at 7% | **USD 25,541 PV benefit** (USD 111,000 is timing, not saving) |
| Cash balance + 401(k) for owner age 52 | see `retirement-plan-tax-design` | imported |
| Optional purchase of USD 300,000 asset not needed | saves USD 111,000 tax, costs USD 300,000 cash | **−USD 189,000 net cash: reject** |

Ranking: PTET (permanent, Low risk, 1 day) outranks the bonus PV benefit; the optional purchase fails the spend filter.

## Deliverable

1. **One-line verdict first:**
   > (format example, figures illustrative) `Do-nothing 2026 tax: USD 612,400 federal+state (owner and entity). Approved plan lowers it by USD 78,300 permanent plus USD 25,500 PV timing; USD 41,000 cash needed before 12/31. Binding deadline: cash balance plan adoption 12/31/2026 (24 days).`
2. **Projection table** per entity and owner: taxable income, federal, state, SE/FICA, NIIT, total, effective and marginal rate, estimates paid, balance due. [Data]/[Calc]/[Est] tags.
3. **Strategy menu table:** lever | mechanism | authority | USD saved (permanent / PV) | cash needed | deadline | risk rating and authority level | owner | decision.
4. **Scenario table:** Do nothing / Plan A / Plan B.
5. **2-page memo:** baseline, decisions, savings, risks, "Not evaluated" list, items the CPA must confirm.
6. **Implementation tracker** (xlsx): action | owner | due | evidence | status (`proposed`/`completed`).
7. **Drafts only:** estimated-payment amounts, adoption resolutions, election statements are labeled `proposed`. Nothing is filed, signed or paid by this skill.

Meeting agenda (90 min): business update 10; projection 15; strategy menu 30; scenario table 15; decisions and owners 10; checklist 10.

## Red flags

- Recommending a purchase because it "saves tax" with no business need (net cash negative).
- Baseline built on a stale entity classification or last year's rates.
- Deferral counted as permanent savings; no PV or reversal.
- PTET or retirement lever claimed with no evidence of payment/adoption by 12/31.
- Ignoring QBI interaction: bonus, retirement and PTET all reduce QBI; the 20% deduction shrinks.
- State decoupling from bonus ignored (CA, NY partly, IL addback, PA): federal saving without state add-back.
- Owner with a planned exit treated with steady-state levers.
- Promoter strategy with a confidentiality clause or contingent fee.
- Equipment delivered but not installed on 12/31.

## Common mistakes

- Running the meeting in December with no third-party lead time; the cash balance plan and cost-seg study need weeks.
- Quoting the 2025 SALT cap (USD 40,000) or 2025 QBI thresholds in a 2026 projection; use `references/rates-2026.md`.
- Treating "deduction" as "saving"; omitting the cash cost.
- Assuming the §174A small-business retroactive window is open; it closed July 2026.
- Forgetting 12/31/2026 recognition of OZ 1.0 deferred gains in the cash forecast.
- Not recording declined recommendations.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Q1 (after filing) | Kickoff, prior-year lessons, entity review | CFO; CPA |
| June 30 | Mid-year projection; estimates check | Controller prepares; CFO reviews |
| Sept-Oct | **Projection meeting** | CFO leads; CPA attends |
| Nov 15-Dec 5 | **Decision meeting** | Owner decides; CPA confirms positions |
| By Dec 31 | Execution | Named owner per row |
| January | Evidence audit, estimates, hand-off to `year-end-tax-close` | CFO; CPA |

## Sources

- Rev. Proc. 2025-32 (2026 inflation adjustments); Notice 2025-67 and IRS IR-2025-111 (2026 plan limits); Notice 2026-11 (bonus depreciation); Rev. Proc. 2025-28 (§174A); Rev. Proc. 2026-15 (§280F). URLs in `references/rates-2026.md` status column are secondary sources; open the IRS primary before delivery.
- For tax years beginning in 2027, use references/rates-2027.md.
- IRC §§7701(o), 6662, 6654, 6655, 267(a)(2), 461(h), 451(c), 1400Z-2; P.L. 119-21 (OBBBA, 7/4/2025).
- Thomson Reuters SALT planning: https://tax.thomsonreuters.com/blog/how-the-one-big-beautiful-bill-reshapes-salt-planning/
- Research corpus: `research/02-tax.md` §0, §2.22. Verify current as of 2026-12-07.
