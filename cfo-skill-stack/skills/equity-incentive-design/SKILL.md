---
name: equity-incentive-design
description: >-
  Recommends and models the equity incentive instrument by entity type (profits interests for LLCs, options or
  restricted stock for C-corps, phantom equity and SARs for S-corps and others), sizes the pool, builds the payout
  waterfall at 1x/2x/3x exit values, and sets the 409A, ASC 718, 83(b) and QSBS hooks. Use when a user says "profits
  interest", "option pool", "phantom equity", "SAR", "management incentive plan", "give the GM equity", "409A",
  "83(b)", "QSBS for option holders", or "how much equity for the CEO". Not for cap-table modeling of financing rounds
  (equity-round-economics), the ASC 718 memo (technical-accounting-memo), or cash bonus design (sales-comp-margin-design).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, entity-selection-conversion, technical-accounting-memo, qsbs-1202-planning, s-corp-owner-compensation]
  feeds: [technical-accounting-memo, holdco-capital-allocation, board-pack-builder, ma-tax-structuring, exit-readiness-program]
---

# Equity Incentive Design

Produces the instrument recommendation memo, the dilution and payout waterfall at three exit values, the award term sheet, the approval resolutions, and the tax and accounting checklist. Audience: owners and board, the key managers receiving awards, tax counsel and the CPA (who sign off), and the auditor (ASC 718).

Principle: **the entity type decides the instrument.** A good plan on the wrong instrument creates a tax cost (409A, second class of stock, ordinary income at vesting) larger than the award.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to equity incentives. Lenses firing by default: people and incentives, tax (the cash consequence of each instrument), cash and capital, risk.

- **Name the behavior each instrument buys.** A profits interest with a threshold at today's value pays for growth beyond today; time-vested stock pays for staying; an exit-only award pays for the exit price. Pick the instrument by the causal line from the manager's decisions to the payout, and say which behavior is not being paid for. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#sweat-equity-and-clean-up-conversation))
- **An exit-linked award pays for dressing EBITDA.** Managers whose payout rises with the sale price have reason to defer maintenance, hold back hires and pull revenue forward in the year before a sale; add a holdback, a post-sale vesting tail or an earnings-quality condition. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#real-earnings-versus-exit-optics))
- **Phantom and cash-settled awards are deferred cash calls.** Model the payout at 1x, 2x and 3x exit values and at a downside, then test it against liquidity and covenants at the payment date; cash-settled awards that vest on a liquidity event can arrive when the company can least fund them. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#retention-bonus-in-distress); [FW](../../resources/secret-cfo/FRAMEWORKS.md#unfunded-model-and-conditional-triggers))
- **Tax lens: who owes tax, when, and with what cash.** Restricted stock and vesting events can create tax for the employee with no market to sell into, and the wrong instrument for the entity type can create a company-level cost larger than the award; confirm the entity and election position before the term sheet and route to `entity-selection-conversion` and `qsbs-1202-planning`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **The pool is a price the owners pay.** Show the owners' dilution and payout at 1x before sizing the pool, and note that a later round's pool top-up lands on existing holders; a grant that has vested cannot be undone, so grant in tranches against milestones. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#equity-class-anatomy-and-archetypes); [FW](../../resources/secret-cfo/FRAMEWORKS.md#four-ways-to-grow-with-stage-gate-funding))
- **Who is in and who is out is a signal.** Three to ten recipients means the next layer sees who was left out; document the selection rule, and test whether pay and equity together keep the team without one hero. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#seven-principles-for-attracting-and-keeping-a-team); [FW](../../resources/secret-cfo/FRAMEWORKS.md#durability-test-and-redeploying-disruptive-talent))

## When to use / when not

| Use | Route instead |
|---|---|
| Choosing profits interest vs option vs phantom vs SAR | Venture round dilution, SAFE conversion → `equity-round-economics` |
| Pool sizing and payout illustration | Expense recognition memo, auditor-ready → `technical-accounting-memo` (ASC 718 reference) |
| 409A/threshold valuation requirements | QSBS eligibility deep-dive → `qsbs-1202-planning` |
| Holdco manager equity at the opco or holdco level | Transaction bonus / TIP at a sale → `exit-readiness-program`, `ma-tax-structuring` |
| Cash bonus and commission design | `sales-comp-margin-design` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Entity type and tax classification of the **issuing** entity | CLIENT.md, formation docs | Yes | STOP. The instrument cannot be chosen without it. |
| Cap table, share classes, existing options/units, vesting | Carta, legal | Yes | STOP. |
| Current equity value and most recent valuation (409A or threshold), date | Valuation report | Yes | STOP for options/SARs/profits interests; phantom may proceed with a stated base value `[Est]` and the gap listed. |
| Participants: role, tenure, employee status (W-2 vs partner), state | HR, Gusto | Yes | STOP. |
| Objectives (retain, attract, align to exit), expected exit horizon | Owners | Yes | Ask; do not assume a sale. |
| Debt and distribution constraints (credit agreement: change-of-control, restricted payments on redemptions) | `covenant-compliance-tracker` | If any debt | List as open. |
| Existing plan documents and board approvals | Legal | If any | Note "no existing plan". |

## Procedure

**Model routing:** payout waterfall tables, pool dilution arithmetic, expense schedules and date checks (409A 12-month, 83(b) 30-day) are mechanical (script or Haiku). Instrument choice, 409A/second-class analysis, leaver terms, and the tax-risk position are judgment (top model). Counsel and CPA sign off; this skill never signs or files.

1. **Set goals and constraints.** Retain, attract, align to exit; who gets it (3-10 key managers typical for LMM); cash-neutral vs cash-settled; tax profile of holders. *Check:* a one-paragraph objective and eligible-participant list.
2. **Choose the instrument by entity type** (matrix in `references/instrument-matrix.md`):
   - **LLC taxed as partnership:** **profits interests** (standard), phantom units, SARs. Options on units are tax-complex.
   - **C-corp:** ISOs/NSOs, restricted stock with §83(b), phantom, SARs; RSUs rare in private companies (double-trigger).
   - **S-corp:** no second class of stock (Treas. Reg. §1.1361-1(l)); use phantom equity or SARs structured as unfunded deferred compensation (Reg. §1.1361-1(b)(4)), or options meeting the 90%-of-FMV strike safe harbor (§1.1361-1(l)(4)(iii)(C)). Restricted stock with an 83(b) election makes the holder a shareholder: single-class and eligibility checks apply.
   *Check:* the memo states why each rejected instrument was rejected.
3. **Valuation to set the threshold or strike.** Options and SARs: strike ≥ FMV at grant. Safe harbor presumption: independent appraisal dated within 12 months before grant with no material event since (Reg. §1.409A-1(b)(5)(iv)(B)(2)(i); start-up illiquid stock, (iv)(B)(2)(iii)). Refresh on: priced round, term sheet or LOI, material customer win/loss, > 20-25% change in run-rate or forecast `[Est]`, new debt or large distribution, key departure. Profits interests: a liquidation-value analysis sets the distribution threshold at grant-date equity value. *Check:* valuation date vs grant date shown; stale if > 12 months or after a material event.
4. **Profits interest mechanics** (Rev. Proc. 93-27; Rev. Proc. 2001-43):
   - Not a taxable event at grant if the interest is only a share of future profits above the threshold, **and** it is not (i) a substantially certain and predictable income stream (e.g. high-quality debt securities, net lease), (ii) disposed of within 2 years of receipt, or (iii) a publicly traded partnership interest.
   - Rev. Proc. 2001-43: treated as a partner from grant even if unvested, with no §83 inclusion at vesting, if the partnership and holder treat the holder as a partner from grant, take distributive share into account, and the partnership takes no deduction at grant or vesting. Rev. Proc. 2001-43 §3 says taxpayers within it need not file an §83(b) election; a protective §83(b) within 30 days (§83(b)(2)) is common practice; counsel confirm.
   - Documents: LLC agreement amendment creating profits-interest units with a distribution threshold; vesting 4-5 years and/or on a sale event; forfeiture; repurchase rights; drag/tag; transfer limits; tax distributions; capital-account book-ups (Reg. §1.704-1(b)(2)(iv)(f)).
   - Holder is a partner: K-1, self-employment tax where applicable, estimated payments; cannot also be a W-2 employee of the same partnership for that service (Rev. Rul. 69-184 [unverified at primary source: Rev. Rul. 69-184 text not found on irs.gov/pub/irs-drop (HTTP 404)]). §1061 (3-year rule) targets applicable partnership interests (investment funds); operating-business awards are usually outside, counsel confirm.
   - On conversion to a C-corp, units convert to stock at value; QSBS clock starts at conversion.
5. **Phantom equity and SARs and §409A.**
   - **Phantom equity:** contractual right to cash or equity equal to notional value; ordinary W-2 income when paid; employer deduction when paid. Either (a) short-term deferral: paid by the 15th day of the 3rd month after the year in which it vests (Reg. §1.409A-1(b)(4)), or (b) a 409A-compliant plan: permissible payment events only (separation from service, death, disability, change in control event as defined, fixed date or schedule, unforeseeable emergency), no employee payment-timing election after the deferral period starts, no acceleration. Failure: 20% additional tax plus premium interest (underpayment rate plus 1 percentage point) on the employee (IRC §409A(a)(1)(B)), plus state (CA 5%) [unverified at primary source: California statute not fetched], plus employer withholding/reporting exposure. The six-month delay applies to specified employees of public companies only (IRC §409A(a)(2)(B)(i)).
   - **SARs:** exempt from 409A when on service-recipient (common) stock, strike ≥ FMV at grant, no deferral feature beyond exercise (Reg. §1.409A-1(b)(5)(i)(B)). Cash or stock settlement.
   - Typical design: units = % of equity value above a base value; pool 5-10% `[Est]`; 4-year vest; accelerate on change in control (single or double trigger); forfeit on cause; payout installments over up to 3 years after a sale aligned to buyer payment; good/bad leaver rules.
   *Check:* each plan states its 409A path (exempt, short-term deferral, or compliant) and the payment events.
6. **ISOs, NSOs, restricted stock (C-corps).** ISO limit USD 100,000 first exercisable per employee per calendar year at grant FMV (IRC §422(d)); 10-year term (§422(b)(3)); 10% holder: 5-year term and 110% strike (§422(c)(5)); AMT on exercise spread; disqualifying disposition rules. §83(b) for restricted stock or early-exercised options within 30 days of transfer (IRC §83(b)(2)), no extension: missing it means ordinary income at each vest. *Check:* 83(b) filing log with date proof.
7. **QSBS for C-corp option and stock holders** (IRC §1202(a)(1), (a)(5), (b)(1), (d)(1) as amended by OBBBA, P.L. 119-21; verified against the U.S. Code 2026-12-08). Stock **issued after 4 Jul 2025**: exclusion 50% at 3 years, 75% at 4, 100% at 5; per-issuer cap the greater of USD 15M (indexed after 2026) or 10x basis; aggregate gross assets ≤ USD 75M at issuance (indexed); non-excluded gain taxed up to 28%. Stock issued on or before 4 Jul 2025 keeps 5-year / USD 10M / USD 50M rules. For option holders, **the stock is issued on exercise**, so the holding period and the gross-asset test run from exercise (not grant); early exercise with a timely 83(b) starts the clock at transfer. Excluded businesses: health, law, accounting, consulting, financial services, hospitality, farming, mining, any business whose principal asset is employee skill. S-corp and LLC-taxed-as-partnership equity does not qualify; an LLC converting to a C-corp starts the clock at conversion. §1045 rollover: stock held more than 6 months, replacement QSBS bought within 60 days (IRC §1045(a)); the 6-month period is unchanged by P.L. 119-21 in the current code text. Route eligibility to `qsbs-1202-planning`.
8. **Size the pool.** LMM / PE-backed: management pool 8-15% of fully diluted equity `[Est]`, 3-10 managers; owner-operated: 2-10% total, 4-5 year vest, often tied to a sale `[Est]`; venture-backed: seed 10-15%, Series A 10-15% post-money unallocated, later 5-10%, CEO 4-10%, C-level 1-3%, VP 0.5-1.5% `[Est; cite dataset and year (Carta, Pave, Option Impact) before quoting]`. State pre-money vs post-money explicitly. *Check:* pool % is stated on a fully diluted, post-grant basis with the formula.
9. **Payout waterfall.** Build holder payout at exit equity values 1x, 2x, 3x of current value (and downside 0.75x), after debt, fees and any preferred. *Check:* sum of payouts ≤ distributable equity; the threshold is applied (profits interests) or the strike (options).
10. **ASC 718 hooks.** Equity-classified awards: grant-date fair value over the service period; calculated value or practical expedient (ASU 2021-07, ASC 718-10-30-20A: reasonable application of a reasonable valuation method, presumption if 409A-type); forfeitures: estimate or as they occur; liability-classified (cash-settled SARs, phantom): remeasure each period; vesting upon a liquidity event: no expense until it occurs. **ASU 2024-01** (profits-interest scope): non-PBE effective for annual periods beginning after 15 Dec 2025 (FY2026 for calendar-year companies; KPMG, `[verify against the ASU]`); decide whether the award is within ASC 718 or ASC 710. Route the memo to `technical-accounting-memo`. *Check:* classification (equity vs liability) stated with the reason.
11. **Process and approvals.** Written consent of board/members; award agreements; cap-table entry reconciled to minutes (grant date = approval + mutual understanding of key terms); 83(b) log; K-1 mechanics; communications package with value illustration at three exit prices. Annual review. *Check:* every award has an approval date on or before grant date.
12. **Stage only.** Output is `proposed`; counsel drafts documents; CPA confirms tax; no grant is made.

## Decision rules & thresholds

| Condition | Rule | Action |
|---|---|---|
| LLC (partnership) and employees' upside is future growth | Profits interest | Threshold at current liquidation value |
| S-corp, want equity-like incentive | Phantom/SAR, or options ≥ 90% FMV strike | Do not issue a second class |
| C-corp, possible sale to strategic or QSBS-eligible business | Options/restricted stock from the issuing C-corp | Track gross assets ≤ USD 75M |
| Strike < FMV on any option/SAR | 409A failure | Do not grant; reprice or re-value |
| 409A valuation > 12 months old, or material event | Stale | Refresh before grant |
| Phantom payable at employee election | 409A violation risk | Fix payment events |
| Missed 83(b) (30 days) | Ordinary income at each vest | No cure; report to CPA |
| ISO value first exercisable > USD 100,000 / year | Excess is NSO | Recompute |
| Pool > 15% (LMM) | Challenge | Check dilution to owners at 1x |
| Award to non-employee consultant | ASC 718 still applies (ASU 2018-07) [unverified at primary source: ASC text is login-only and fasb.org returned HTTP 403] | Include in memo |

## Formulas

- `Profits interest payout = pool % × max(0, exit equity − threshold)` (single class, no preference)
- `Phantom payout = units % × max(0, exit equity − base value)`
- `Option intrinsic value = shares × max(0, exit price − strike)`
- `Pool % (fully diluted) = pool shares ÷ (existing shares + pool shares)`
- `Required pool top-up for target % post-grant = (T × existing) ÷ (1 − T) − current pool`
- `ASC 718 annual expense (straight-line) = grant-date fair value × shares ÷ service years` [unverified at primary source: ASC text is login-only and fasb.org returned HTTP 403]
- `Dilution to existing owners at exit = payout ÷ exit equity`

**Worked example** (USD M; LLC taxed as partnership; current equity value 20.00; 10% profits-interest pool; threshold 20.00; no preferred or debt in the waterfall for illustration; 2026-12-07):

| Exit equity value | Profits interest payout (10% × excess over 20.00) | Dilution to owners |
|---|---|---|
| 15.00 (0.75x) | 0.00 | 0.0% |
| 20.00 (1x) | 0.00 | 0.0% |
| 40.00 (2x) | **2.00** | 5.0% |
| 60.00 (3x) | **4.00** | 6.7% |

Comparison at 2x: a 5% phantom plan with base value 20.00 pays 5% × 20.00 = **1.00** as W-2 wages with a corporate-level deduction at payment, while the profits interest pays 2.00 as partnership allocation and distribution, with no deduction, and the holder reports K-1 income. Same pool %, different tax profile: show both, and the cost to owners.

ASC 718 example (C-corp): 100,000 options, calculated-value fair value USD 2.50 each, 4-year vest: total expense **USD 250,000**; straight-line **USD 62,500 per year** [Calc]; cap-table and expense schedule must tie.

## Nonqualified deferred compensation and split-dollar (IRC §§409A, 404(a)(5), 101(j); Reg. §§1.61-22, 1.7872-15)

Added 2026-12-08 from the tax strategy atlas (entry 30); quotes verified and logged in `verification/wealth-results.jsonl`.

- **§409A design test.** A plan must permit distribution only on defined events: "compensation deferred under the plan may not be distributed earlier than" separation from service, disability, death, a specified time, a change in control or an unforeseeable emergency (§409A(a)(2)(A)), and elections must be made on time. A failure includes the amount in income and adds an additional tax of "20 percent of the compensation which is required to be included in gross income" (§409A(a)(1)(B)(i)(II)), plus interest at "the underpayment rate plus 1 percentage point" back to the deferral year (§409A(a)(1)(B)(ii)). Treat every deferral, severance and bonus-delay clause as in scope.
- **Employer deduction timing.** The employer deducts deferred pay in the year it is "includible in the gross income of employees participating in the plan" (§404(a)(5)), not when accrued; model the book-tax difference. A rabbi trust protects against employer discretion but not creditors.
- **Employer-owned life insurance (§101(j)).** Death proceeds are limited to premiums paid unless an exception applies: "In the case of an employer-owned life insurance contract with respect to which the notice and consent requirements of paragraph (4) are met, paragraph (1) shall not apply to any of the following" (§101(j)(2)). Get written notice and consent before issuance; a missing consent turns the excess proceeds into income. Tier AVOID without it.
- **Split-dollar.** Two regimes: the economic benefit regime ("Paragraph (d) of this section sets forth rules for the taxation of economic benefits provided under a split-dollar life insurance arrangement", Reg. §1.61-22(a)) and the loan regime (Reg. §1.7872-15). Pick the regime in the documents before the first premium; the owner of the policy and who is entitled to the cash value decide it. Gift and estate consequences when the insured is an owner: `owner-wealth-and-estate-planning`.
- **Worked example [Calc].** Executive defers USD 300,000 of bonus under a plan that lets the executive pick the payment date after 3 years: a 409A failure includes USD 300,000 in income and adds USD 60,000 (20%) plus interest at the underpayment rate plus 1 point; the company deduction follows the income year. Fix with a fixed date or defined event.
- **Tier.** PLANNING for plan design; counsel and a plan document are required.
- *Check:* every deferral has a permitted payment event and an election date; every employer-owned policy has a signed notice and consent on file; the book-tax deduction schedule is built.

## Deliverable

1. **One-line verdict first:** `Recommend profits interests, 10% pool, threshold USD 20.0M (valuation dated 2026-11-15), 4-year vest plus sale-event acceleration. At 2x exit equity (USD 40.0M) payout USD 2.0M, 5.0% dilution to owners.`
2. Instrument comparison table (profits interest vs phantom vs SAR vs option) on tax to holder, tax to company, 409A, accounting, QSBS, complexity.
3. Waterfall at 0.75x/1x/2x/3x; dilution table; pool math.
4. Award term sheet: vesting, forfeiture, leaver (good/bad), repurchase price, drag/tag, tax distributions, transfer limits.
5. Approval resolutions (draft, `proposed`); tax checklist: 83(b) log, K-1 mechanics, 409A documentation, state items.
6. **Not checked:** e.g. "§1061 applicability not confirmed by counsel", "ASU 2024-01 scope conclusion pending auditor".

Counsel and CPA sign-off lines are required on the memo. House style applies.

## Red flags

- Options or SARs granted at a stale 409A value or after a term sheet using the old valuation.
- S-corp equity or distribution rights that create a second class of stock.
- Phantom plan payable on employee election or on a date the employee can change.
- "Promised equity" with no paper; no repurchase mechanics at departure.
- Pool created post-money vs pre-money confusion; pool > 15% LMM without owner buy-in.
- Profits interests granted to non-employee consultants without an ASC 718 analysis. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
- Cap table not reconciled to board minutes; grants dated before approval.
- 83(b) filed late or without proof of mailing.

## Common mistakes

- Granting profits interests with a zero threshold (that is a capital interest and taxable at grant).
- Treating QSBS holding period as starting at option grant instead of exercise.
- Counting the phantom plan as free: it is a cash liability, remeasured each period.
- Using one instrument for an owner-operator holdco and its opco without checking which entity issues it.
- Quoting venture-pool benchmarks for a lower-middle-market buyout.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| At design and before each grant | Valuation, instrument, approvals | CFO prepares; board approves; counsel/CPA sign off |
| Annually and on material events | 409A / threshold refresh | CFO |
| Quarterly | Expense true-up; cap table to expense schedule tie | Controller |
| Annually | Plan review: pool remaining, leaver events, communications | CFO and CEO |
| At a sale | Acceleration, payout mechanics, 409A short-term deferral timing | CFO; counsel |

## Sources

- IRS Rev. Proc. 93-27 [unverified at primary source: irs.gov copy not reachable; its terms are summarized in Rev. Proc. 2001-43 §2] and Rev. Proc. 2001-43 (read at irs.gov/pub/irs-drop/rp-01-43.pdf); Rev. Rul. 69-184 [unverified at primary source: not on irs.gov]; IRC §§83, 409A, 422, 1061, 1202, 1045; Treas. Reg. §§1.409A-1(b)(4), (b)(5)(i)(B), (b)(5)(iv)(B)(2), 1.1361-1(b)(4), (l)(4)(iii)(C), 1.704-1(b)(2)(iv)(f). Verify current as of 2026-12-07.
- OBBBA (P.L. 119-21 §70431): §1202 amendments, verified in 26 U.S.C. §1202 (tiers 50/75/100% at 3/4/5 years, USD 15M / USD 75M, indexed for tax years beginning after 2026; acquisition after the enactment date, 4 Jul 2025).
- FASB ASC 718; ASU 2021-07; ASU 2018-07; ASU 2024-01 [unverified at primary source: fasb.org returned 403; effective date from secondary source]. AICPA Practice Aid, *Valuation of Privately-Held-Company Equity Securities Issued as Compensation*.
- Research corpus: `research/06-strategic-cfo-holdco.md` §2.18; `research/01-accounting-audit-controls.md` §2.5; `research/02-tax.md` §2.11.
