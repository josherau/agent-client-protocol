---
name: ma-tax-structuring
description: >-
  Compares asset sale, stock sale, §338(h)(10)/§336(e), pre-closing F-reorganization, and rollover structures on
  seller after-tax proceeds and buyer step-up value, then prices the gross-up, earnout and installment treatment,
  §1060 allocation, transaction-cost deductions, and the deferral tools (§1031, §453, opportunity zones). Use when a
  user says "asset vs stock sale", "338(h)(10)", "F reorg", "rollover equity", "earnout taxes", "purchase price
  allocation tax", "step-up", "installment sale", "1031 exchange", or "what do we net after tax on this deal".
  Not for ASC 805 purchase accounting (use purchase-price-allocation), the LOI economics (loi-term-sheet-builder),
  or QSBS eligibility (qsbs-1202-planning).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, entity-selection-conversion, qsbs-1202-planning, fixed-asset-tax-depreciation]
  feeds: [loi-term-sheet-builder, purchase-price-allocation, exit-readiness-program, deal-financing-structure, tax-planning-meeting]
---

# M&A Tax Structuring

Produces a structure memo with a matrix of seller net after-tax proceeds and buyer NPV of step-up under each structure, the gross-up needed to make the seller whole, and the signing-to-closing tax checklist. Audience: seller owner, buyer deal team, deal counsel, and the CPA. The governing principle: **the step-up is worth more to the buyer than it costs the seller; structure and price are negotiated together, before the LOI is signed.**

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to deal structure. The skill is the tax lens, so the bullets give the cash and value consequence of each structure choice; a value bullet is included because the gross-up is a pricing decision.

- **Rank structures on after-tax cash to both sides, not on EV.** The right comparison is seller net proceeds against the buyer's PV of step-up; pre-tax headline prices flip order once each side's tax is included, so show the matrix on after-tax proceeds first. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **The gross-up is price by another name.** Paying the seller's incremental tax to get the step-up is a pricing decision: show the buyer's PV of step-up against it and the breakeven discount rate, and note that the step-up value depends on the buyer having taxable income to use it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#ev-to-equity-bridge-and-working-capital-peg); [FW](../../resources/secret-cfo/FRAMEWORKS.md#real-earnings-versus-exit-optics))
- **Timing of cash differs from timing of tax.** Installment notes, earnouts and escrows defer receipt and may defer tax, but the buyer's lender and the seller's liquidity each have their own constraint; show cash and tax by year so a deferral does not hide a cash squeeze. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#acquisition-financing-after-a-covenant-breach-six-steps))
- **S-election and QSBS validity are one-way doors.** An invalid election or a lost exclusion cannot be repaired after signing; run the status diligence first and let a doubt choose the safer structure (an F-reorganization) before price talks anchor on the wrong one. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging))
- **Allocation and compensation re-label the price.** The price allocation and any employment-linked payment change character and timing for both sides; agree them in the term sheet, with the seller's advisor, so that closing-week renegotiation does not reopen the economics. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **A named person owns the tax checklist from signing to closing.** The CPA owns the structure memo and elections, the controller the evidence (basis, in-service dates), the deal lead the deadlines; an unowned election deadline lapses quietly. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#deal-team-model-and-advisor-management))

## When to use / when not

| Use | Route instead |
|---|---|
| Buy-side or sell-side structure choice, before LOI | LOI economics, NWC peg, escrow → `loi-term-sheet-builder` |
| Seller asks "what do I net?" | Valuation and normalization → `lmm-valuation-and-normalization` |
| Earnout, seller note, rollover tax treatment | ASC 805 contingent consideration and PPA → `purchase-price-allocation` |
| Seller is a C-corp with QSBS holders | Eligibility and caps → `qsbs-1202-planning` |
| Real estate sale or reinvestment (§1031) | Fixed asset basis/recapture mechanics → `fixed-asset-tax-depreciation` |
| Funding the deal | `debt-financing-selector`, `deal-financing-structure` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Target entity type, owners and basis, state of incorporation, S-election history and IRS acceptance letter | Corporate records, CPA | Yes | STOP. S-election validity drives every structure. |
| Tax basis balance sheet (asset basis, §1245/§1250 recapture amounts, inventory, receivables, intangibles) | CPA | Yes | STOP. Seller net cannot be computed. |
| Purchase price, form of consideration (cash, note, rollover, earnout), buyer type (strategic, PE, holdco, individual) | LOI, term sheet | Yes | Ask. |
| Seller tax profile: bracket, state, NIIT status, QSBS, NOLs | Owner, CPA | Yes | Assume 37% / 20% / state rate; label [Est]. |
| Buyer: tax rate, discount rate, state | Buyer CFO | Yes | Use 25% blended and 8% [Est]. |
| Allocation by asset class and appraisals | Valuation firm | For §1060 | Draft allocation [Est]. |
| Tax diligence findings: nexus, payroll, §174, 409A, ERC, PTET | `quality-of-earnings`, CPA | Yes | List unknowns as price risk. |

## Procedure

**Model routing:** Steps 2, 5, 8 (basis extraction, matrix arithmetic, checklist build) are mechanical: Haiku or script. Steps 1, 3, 4, 6, 7, 9 (structure judgment, F-reorg design, allocation negotiation, risk) need the top model.

1. **Validate the target's tax status.** Obtain Form 2553 and the acceptance letter (CP261/CP277), shareholder list over time, and one-class-of-stock review. An invalid S-election makes a §338(h)(10) or an asset-form deal fail in substance (the target is a C-corp: double tax). *Check:* a written status conclusion with authority level; defects go to relief (Rev. Proc. 2022-19, PLR) before signing, or the F-reorg route is used.
2. **Map the structure options by target type.**
   - **C-corp target:** asset sale = double tax (21% under IRC §11(b) + shareholder tax on liquidation); stock sale = single tax and QSBS may apply; §338(g) buyer-only election rarely makes sense (target bears tax).
   - **S-corp target:** asset sale flows through; ordinary recapture (§1245), inventory and AR ordinary, goodwill capital; BIG tax (§1374) if converted from C within 5 years.
   - **Partnership/LLC:** buyer of all the interests is treated as buying assets (Rev. Rul. 99-6, Situations 1-2); §751 hot assets ordinary; §754 step-up.
   *Check:* the options list matches the entity type; no option is shown that the entity cannot use.
3. **Evaluate the stock-form-with-asset-treatment elections.**
   - **§338(h)(10):** S-corp target or member of a consolidated/affiliated group; qualified stock purchase of ≥80% (§1504(a)(2) vote and value) within a 12-month acquisition period by a corporate buyer (§338(d)(3), (h)(1)); joint election on Form 8023 signed by all S-corp shareholders and the buyer, due the 15th day of the 9th month after the acquisition-date month; Form 8883 with the returns. 
   - **§336(e):** seller-initiated; qualified stock disposition of ≥80% (§1504(a)(2)) within a 12-month disposition period (Treas. Reg. §1.336-1(b)(6), (7)); no corporate purchaser needed.
   - **F-reorganization pre-closing (Rev. Rul. 2008-18):** shareholders form NewCo S-corp, contribute target stock, QSub election (Form 8869), convert target to an LLC under state law (disregarded); buyer buys LLC interests = asset purchase for tax. Advantages: buyer gets step-up even if the S-election was invalid; contracts and permits stay and the target keeps its EIN (NewCo must obtain a new one: Rev. Rul. 2008-18, holding); supports rollover (§721 into a buyer partnership or §351). Cost USD 25,000-75,000 and 2-4 weeks [Est]. Must precede the sale.
   *Check:* required elections and deadlines listed with dates; state transfer taxes and bulk-sale clearance certificates noted.
4. **Design the rollover.** §721 (contribution to buyer partnership), §351(a) (to a corporation with ≥80% control by transferors, §368(c)) or §368 reorg. Typical 10-30% of seller proceeds in PE deals, 20-50% for holdco buyers [Est: research 03]. Rollover is tax-deferred only on the exchanged portion; cash boot is taxable. Profits interests for management: Rev. Proc. 93-27 (as clarified by Rev. Proc. 2001-43); protective §83(b) election within 30 days of transfer (§83(b)(2)). *Check:* deferred gain = rollover % × gain ratio; seller basis carryover recorded.
5. **Compute the matrix** (Formulas): seller net after tax (federal + state + NIIT) and buyer PV of step-up for each structure, plus the gross-up that equalizes the seller. *Check:* each cell shows the ordinary/capital split and the rate.
6. **Treat earnouts, notes, and escrows.**
   - Installment method (IRC §453) applies to deferred payments, including contingent earnouts (Treas. Reg. §15a.453-1(c)); not for inventory, publicly traded stock, or recapture income (§453(i): recapture recognized in year of sale); interest charge on installment obligations over USD 5,000,000 outstanding at year-end (§453A(b)(2)(B), (c)); imputed interest §§483/1274; related-party resale rule §453(e).
   - Earnout tied to continued employment is compensation: ordinary income to the seller, deductible to the buyer, payroll tax (IRC §61(a)(1), §162(a)(1), §3121(a)); §409A review. Otherwise purchase price.
   - Escrow/holdback: seller taxed when released unless the seller has no substantial restriction.
   - Election out of installment on the return if an up-front rate or NOL use is preferable.
   *Check:* each deferred payment has a character, timing and interest component.
7. **Allocate the price (IRC §1060; Form 8594; Treas. Reg. §1.338-6 for the elections).** Residual method across Classes I-VII; seller prefers goodwill (capital); buyer prefers short-lived assets (bonus: used property qualifies post-1/19/2025). Negotiate before signing and attach the schedule to the APA. Non-compete: ordinary to seller, 15-year amortization to buyer. *Check:* class-by-class table; consistency between buyer and seller Forms 8594/8883.
8. **Handle transaction costs and compensation.** Success-based fees: 70% safe-harbor election (Rev. Proc. 2011-29) with a statement on the timely return; other facilitative costs capitalized (§263(a)); transaction bonuses deductible, with §280G (private company: >75% shareholder vote exemption) and §409A review; accrued liabilities and tax indemnity; straddle-period allocation; §382 for NOLs of a C-corp target. *Check:* each cost has a deductible/capitalized tag.
9. **Run tax diligence on the sell side before the QoE.** 3 years' returns, S-election letter, shareholder eligibility, sales-tax nexus (voluntary disclosure before sale), payroll classification, §174 treatment, unclaimed property, 409A valuations, ERC claims, PTET elections, intercompany. Tax issues typically cost a price chip of 1-3x the exposure or an escrow [Est: research 03]. *Check:* an exposure schedule with USD amounts and fix status.

## Deferral tools (§1031, installment, OZ)

| Tool | Rule | Deadline / trap |
|---|---|---|
| §1031 | Real property only (post-2017) held for investment or business; a qualified intermediary or another Reg. §1.1031(k)-1(g) safe harbor in practice required | 45 days to identify (3-property, 200%, 95% rules); 180 days to close or return due date; boot taxable; Form 8824; recapture carries over; related-party 2-year hold |
| Installment §453 | Gain as payments received (IRC §453(a), (c)); stated interest at least the AFR (§1274(d); §483) | See Step 6 |
| Opportunity zones | OZ 1.0: deferred gain **recognized 12/31/2026** (§1400Z-2(b)(1)(B); tax due with the 2026 return); OZ 2.0: zones designated in 10-year rounds; first decennial determination date July 1, 2026; new rules apply to investments after 12/31/2026 (IRC §1400Z-1(c)(2)(C); OBBBA §70421) | Confirm cash for the 2026 liability |
| QSBS §1045 | Reinvest within 60 days into QSBS | See `qsbs-1202-planning` |

## Note dispositions, spin-offs and OZ 2.0 (IRC §§453B, 355, 1400Z-2)

Added 2026-12-08 from the tax strategy atlas (entries 44, 53, 45); quotes verified and logged in `verification/wealth-results.jsonl`.

- **Installment note disposition (§453B).** "If an installment obligation is satisfied at other than its face value or distributed, transmitted, sold, or otherwise disposed of, gain or loss shall result" (§453B(a)). Gifting, selling or distributing a seller note triggers the deferred gain. Worked example [Calc]: note basis USD 0, fair market value USD 1,000,000, gifted to a child: USD 1,000,000 of gain × 23.8% = USD 238,000 in the gift year. Transmission at death is carved out "except as provided in section 691", so the heir takes the note as income in respect of a decedent with no basis step-up. Trap: moving an existing seller note into a family trust; sell the appreciated asset to the trust instead (`owner-wealth-and-estate-planning`). Tier CORE (trap avoidance).
- **Spin-offs (§355).** A tax-free spin needs a distribution of "solely stock or securities" of a controlled corporation (§355(a)(1)(A)), no "device for the distribution of the earnings and profits" (§355(a)(1)(B)), and an active business in both corporations "throughout the 5-year period ending on the date of the distribution" (§355(b)(2)(B)). Corporate-level gain is recognized if the distribution is part of a plan under which a "50-percent or greater interest" is acquired (§355(e)(2)(A)(ii)); an acquisition "during the 4-year period beginning on the date which is 2 years before the date of the distribution" is presumed part of the plan (§355(e)(2)(B)). A pre-arranged sale of either company after the spin is the usual failure. Worked example [Calc]: subsidiary worth USD 10,000,000, basis USD 2,000,000: a taxable distribution means USD 8,000,000 × 21% = USD 1,680,000 of corporate tax plus shareholder dividend tax. Tier PLANNING; needs a tax opinion or ruling (Rev. Proc. 2017-52 and later [unverified at primary source: not fetched]).
- **Opportunity zones 2.0 for exit gain.** Gain reinvested "in a qualified opportunity fund during the 180-day period beginning on the date of such sale or exchange" can be deferred (§1400Z-2(a)(1)(A)). For amounts invested after December 31, 2026 (P.L. 119-21 §70421), inclusion falls on "the date which is 5 years after the date the investment in the qualified opportunity fund was made" (§1400Z-2(b)(1)(B)), with a basis increase of "10 percent (30 percent in the case of any investment in a qualified rural opportunity fund)" at 5 years (§1400Z-2(b)(2)(B)(iii)(I)) and a basis step-up to fair market value after 30 years. Worked example [Calc]: USD 1,000,000 of gain reinvested in 2027: in year 5 include USD 900,000, tax USD 214,200 versus USD 238,000 today; if the fund investment gains USD 2,000,000 and is held to the 10-year point the appreciation is excluded, worth 23.8% × USD 2,000,000 = USD 476,000. The 12/31/2026 inclusion for OZ 1.0 stays in `tax-planning-meeting`. Investment quality usually dominates the tax benefit, and a missed 180-day window ends the election. Forms 8996 and 8997 and Reg. §1.1400Z2(a)-1 [unverified at primary source: not re-read]. Tier PLANNING.
- *Check:* any note moved or gifted has a gain computation before signing; any spin has a no-plan representation and a counsel opinion; any OZ reinvestment has a dated 180-day calendar.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Buyer step-up PV > seller incremental tax | Pay the gross-up; the buyer still gains. Gross-up = incremental tax ÷ (1 − seller marginal rate on the extra price). |
| S-corp target, doubts on S validity | F-reorg (buyer gets step-up regardless). |
| C-corp target, QSBS holders | Stock sale; asset deal destroys exclusion. |
| LLC/partnership target | Interest sale; buyer step-up via a §754 election (partial purchase) or, if one buyer acquires all interests, Rev. Rul. 99-6 (treated as an asset purchase). |
| Seller rolls >20% and wants deferral | F-reorg + §721 rollover into buyer partnership. |
| Earnout contingent on employment | Treat as compensation; do not model as capital gain. |
| Contingent consideration > 30% of price | Expect a dispute; define the metric (see `loi-term-sheet-builder`). |
| Planned 12/31 closing | Evidence of fixed assets in service, §1060 schedule, estimated tax: run `tax-planning-meeting`. |

## Formulas

- **Seller net after tax** = price − debt payoff − fees − tax; tax = Σ (ordinary portion × ordinary rate + capital portion × capital rate + NIIT + state).
- **Asset sale gain** = allocated price − asset basis per class; **stock sale gain** = price − stock basis.
- **Buyer step-up value** = Σ_t (incremental deductions_t × buyer rate) ÷ (1 + r)^t; goodwill/§197 over 15 years; equipment immediate under bonus.
- **Gross-up** = incremental seller tax ÷ (1 − seller rate on the added price).
- **Deferred tax on rollover** = rollover % × (gain ÷ price) × price × capital rate.

**Worked example** (USD, 2026; S-corp target; price USD 20,000,000 cash; stock basis and aggregate asset basis USD 4,000,000; equipment FMV USD 2,000,000 with basis USD 500,000; remainder goodwill; seller 20% capital rate (NIIT assumed not to apply to an active owner, §1411(c)(4)), 37% ordinary; buyer 25% blended, 8% discount) [Calc]:

| Item | Calculation | Result |
|---|---|---|
| Stock sale gain and tax | (20,000,000 − 4,000,000) × 20% | **USD 3,200,000** |
| Asset-form gain | total gain USD 16,000,000; §1245 recapture USD 1,500,000 (2,000,000 − 500,000) ordinary; capital USD 14,500,000 | |
| Asset-form tax | 1,500,000 × 37% + 14,500,000 × 20% = 555,000 + 2,900,000 | **USD 3,455,000** |
| Seller incremental cost of step-up | 3,455,000 − 3,200,000 | USD 255,000 |
| Buyer PV of step-up | goodwill 14,500,000 ÷ 15 × 25% discounted 15 yrs at 8% = 2,068,541; equipment 1,500,000 step-up expensed yr 1: 347,222 | **USD 2,415,763** |
| Gross-up to seller | 255,000 ÷ (1 − 20%) | USD 318,750 |
| Buyer net gain after paying gross-up | 2,415,763 − 318,750 | USD 2,097,013 |
| F-reorg with 20% rollover (USD 4,000,000 rolled) | deferred gain 4,000,000 × 80% = 3,200,000; deferred tax ≈ 640,000 (capital rate; recapture share ignored) | Taxable cash USD 16,000,000 |

## Deliverable

1. **Verdict first:** `Recommend pre-closing F-reorg with 20% §721 rollover. Seller net USD 16.55M vs USD 16.80M stock-sale form (before fees; USD 3.2M of gain deferred by the rollover); buyer step-up PV USD 2.42M; gross-up needed USD 318,750.` (format; fill from data)
2. **Structure matrix:** structure | seller tax (ordinary/capital) | seller net | buyer step-up PV | gross-up | deadline | risk.
3. **Allocation schedule** (Classes I-VII) with seller/buyer positions.
4. **Earnout/note tax schedule:** timing, character, interest.
5. **Tax diligence exposure list** with USD and fix.
6. **Closing checklist:** F-reorg steps (state filings, 8869), Form 8023/8883 dates, Form 8594, 8-K style items, estimated tax. Drafts labeled `proposed`; counsel signs documents.
7. **Not checked:** state-level treatment, transfer taxes, §280G computations if not provided.

## Red flags

- Buyer demands §338(h)(10) but the target's S-election cannot be proven.
- Allocation to goodwill left to "after closing".
- Employment-contingent earnout modeled as capital gain.
- F-reorg proposed after the LOI exclusivity period starts to expire (timing 2-4 weeks).
- Rollover that includes cash or relief of liabilities above basis (taxable boot).
- Missing Form 8023 deadline (15th day of 9th month).
- Sales-tax nexus exposure discovered by the buyer.

## Common mistakes

- Treating seller preference (stock) and buyer preference (assets) as opposites without pricing the gross-up.
- Ignoring §453(i): recapture is taxed in the year of sale even on installment deals.
- Forgetting state taxes on the asset allocation, and bulk-sale clearances.
- Believing §338(h)(10) works for any corporation; the target must be an S-corp or affiliated-group member (Reg. §1.338(h)(10)-1(c)(1)).
- Using the LOI's EBITDA multiple without the after-tax proceeds table.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Pre-LOI | Structure matrix | CFO; tax counsel |
| LOI to SPA | Gross-up, allocation, F-reorg plan | CFO; counsel |
| Signing to closing | Elections, consents, state filings | Counsel; CPA |
| By the 15th day of the 9th month after the acquisition month | Form 8023 (if (h)(10); Reg. §1.338(h)(10)-1(c)(3)); Form 8883/8594 with the returns | CPA |

## Sources

- IRC §§1060, 338, 336(e), 453, 453A, 483, 1274, 721, 351, 368, 197, 1031, 1374, 1400Z-2, 263(a), 280G, 409A; Treas. Reg. §§1.338(h)(10)-1, 1.338-6, 15a.453-1; Rev. Rul. 2008-18, 99-6; Rev. Proc. 2011-29, 2022-19, 93-27, 2001-43.
- Research corpus: `research/02-tax.md` §§2.15-2.16; `research/03-mna.md` §§2.4, 2.8 (tax parts). OZ 1.0 12/31/2026 date: §1400Z-2(b)(1)(B); OZ 2.0: OBBBA §70421. Used-property bonus after 1/19/2025: §168(k)(2)(E)(i); Notice 2026-11 §3.03. Rates: `references/rates-2026.md`.
- For tax years beginning in 2027, use references/rates-2027.md.
