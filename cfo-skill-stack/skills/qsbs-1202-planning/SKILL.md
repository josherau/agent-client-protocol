---
name: qsbs-1202-planning
description: >-
  Tests whether stock qualifies as QSBS under IRC §1202 and quantifies the exclusion under the post-OBBBA tiers
  (50%/75%/100% at 3/4/5 years, USD 15M or 10x basis cap, USD 75M gross-asset test, stock issued after 7/4/2025),
  then plans stacking by gift, §1045 rollover, conversion traps, and the documentation file. Use when a user says
  "QSBS", "section 1202", "qualified small business stock", "tax-free exit", "convert LLC to C-corp for QSBS",
  "1045 rollover", "gift stock to trust", or "gross assets test". Not for choosing the entity overall
  (entity-selection-conversion), sale structure (ma-tax-structuring), or option/equity plan design
  (equity-incentive-design).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, entity-selection-conversion, ma-tax-structuring]
  feeds: [tax-planning-meeting, equity-incentive-design, exit-readiness-program, ma-tax-structuring]
---

# QSBS §1202 Planning

Produces an eligibility file per issuer and per holder, the exclusion in USD at each possible sale date, and a list of actions (documentation, gifts, timing) with dates. Audience: founders, investors, CPA, and a buyer's tax diligence team. The governing principle: **eligibility is lost by facts that occur years before the sale; the file must be built from day one.**

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to QSBS planning. The skill is the tax lens, so the bullets give the exit, cash and structure consequences. Lenses firing by default: tax, value (price of structure), people (founders and donees), risk.

- **Build the file for the buyer's diligence request.** The exclusion is only worth what a buyer's tax team will accept, and a gross-asset certificate or active-business log cannot be reconstructed after the issuance date. Draft the fact file against the likely tax diligence list, with counsel's acceptance as the milestone. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#financial-due-diligence-scope-price-as-diligence-staging))
- **Price the wait, do not just note the date.** Closing just short of a holding-period tier turns a larger exclusion into a delay: weigh the extra exclusion against the chance the deal moves, reprices or dies in the gap, and against what the buyer will pay for certainty. Written as a probability-weighted USD figure, not a rule of thumb. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#sell-now-or-fix-first-credibility-gap); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **Make QSBS a veto on cap-table events.** A buyback, secondary, recapitalization or reorganization inside the redemption windows can disqualify stock, and nobody running the round is looking for it. Put "QSBS check by tax counsel" into the closing checklist for every financing, redemption and conversion. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#capital-raise-game-plan); [FW](../../resources/secret-cfo/FRAMEWORKS.md#equity-class-anatomy-and-archetypes))
- **Gifts and conversions are one-way doors.** A completed gift to a trust or family member and an LLC-to-corporation conversion cannot be unwound if the sale never happens or the rules shift; require the expected extra exclusion to exceed the control given up and the legal cost, with the donor's family consent on record. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **The exclusion is a price term when the buyer wants assets.** An asset deal removes it at the corporate level, so quote the lost exclusion in USD and ask for a stock deal or a gross-up in the first term sheet round rather than discovering it at signing. Route to `ma-tax-structuring`. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#ev-to-equity-bridge-and-working-capital-peg); [FW](../../resources/secret-cfo/FRAMEWORKS.md#sell-side-information-memorandum-narrative))
- **Plan on the probability-weighted exclusion.** A services-heavy field, a gross-assets measurement near the cap or a missing issuance document each put part of the exclusion at risk; carry the exit model at the weighted figure, `[Est]` until counsel accepts, and never promise the full amount to a founder. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))

## When to use / when not

| Use | Route instead |
|---|---|
| New C-corp issuance; founder/investor stock | LLC vs C vs S decision → `entity-selection-conversion` |
| "Can we sell before year 5?" tier math | Deal form (asset vs stock, F-reorg, rollover) → `ma-tax-structuring` |
| Gifts to trusts or family to multiply the cap | Option/RSU/profits-interest design → `equity-incentive-design` |
| Diligence request for a §1202 opinion support file | Exit planning → `exit-readiness-program` |
| Year-end timing: avoid selling at 2 years 11 months | Orchestration → `tax-planning-meeting` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Issuer: legal entity history (LLC/S conversion dates), state of incorporation | Charter, Secretary of State | Yes | STOP. A partnership or S-corp period is disqualifying for that period. |
| Stock ledger: each issuance date, price, consideration (cash, property, services), holder | Carta, stock ledger, SPA | Yes | STOP. List missing issuances. |
| Aggregate gross assets (cash plus aggregate adjusted bases of other property, with contributed property taken at FMV, §1202(d)(2)) at all times before, and immediately after, each issuance | Balance sheets, 409A, term sheets | Yes | STOP. No test without it. |
| Business description and asset use (active business 80% test) | Management | Yes | Ask. |
| Redemptions and buybacks: any purchase from the holder or a related person in the 4-year window beginning 2 years before issuance; any purchases in the 2-year window beginning 1 year before issuance | Ledger, board minutes | Yes | Ask. |
| Holder basis, holding period start (original issuance date), gifted/inherited status | Holders, CPA | Yes | Ask. |
| Planned sale date, price, structure | Owner | Optional | Show exclusion at 3/4/5-year dates. |

If `clients/<client>/CLIENT.md` is absent, ask these before starting, then offer to create it:

1. Which legal entity issued the stock, and has it ever been an LLC or S-corp (dates)?
2. When was each issuance and for what consideration?
3. What were total assets at each financing?
4. What is the business, and any redemptions in the last 3 years?
5. Which states do the holders live in, and is a sale expected?

## Procedure

**Model routing:** Steps 2, 5, 6 (ledger extraction, gross-asset arithmetic, tier math) are mechanical: Haiku or script. Steps 1, 3, 4, 7 (qualification judgment, anti-abuse, stacking, memo) need top-model judgment.

1. **Test the issuer.** Domestic C corporation at issuance (IRC §1202(c)(1), (d)(1)) and for substantially all of the holder's holding period (§1202(c)(2)(A)); stock issued while the entity was an S-corp or an LLC taxed as a partnership is not QSBS; the issuer must be an eligible corporation, i.e. not a DISC, RIC, REIT, REMIC or cooperative (§1202(e)(4)). *Check:* a timeline of entity classification from formation to date with filing evidence.
2. **Test the original issuance.** Stock acquired at original issue directly from the corporation for money, property (other than stock), or services (§1202(c)(1)(B)). Secondary purchases do not qualify except by gift, inheritance, or distribution from a partnership that held it. *Check:* each lot has an issuance date and consideration; services-issued stock has an 83 date/value.
3. **Test the gross-asset limit at each issuance.** Aggregate gross assets must not exceed USD 75M at all times before the issuance (§1202(d)(1)(A)) and immediately after it, counting the cash received in the issuance (§1202(d)(1)(B)), for stock issued after 7/4/2025 (USD 50M for earlier stock; the USD 75M is indexed after 2026, §1202(b)(4), the second paragraph so numbered, added by OBBBA §70431(c)(2)). "Aggregate gross assets" = cash plus the aggregate adjusted bases of other property; contributed property is measured at FMV at contribution (§1202(d)(2)(A)-(B)). The statute is explicit on the measure (adjusted basis, not FMV, except contributed property). *Check:* the test is computed on the post-money balance sheet including the cash from the issuance, and the controlled-group aggregation (§1202(d)(3)) is applied.
4. **Test the active business** (§1202(e)): ≥80% of assets by value used in an active qualified trade or business during substantially all of the holding period. Excluded fields (§1202(e)(3)): health, law, engineering, architecture, accounting, actuarial science, performing arts, consulting, athletics, financial services, brokerage, banking, insurance, financing, leasing, investing, farming, depletable-resource production or extraction (mining, oil and gas), hotels, motels, restaurants, and any trade where the principal asset is the reputation or skill of one or more employees. Working capital held for reasonably required needs counts as active, as do assets held for investment and reasonably expected to be used within 2 years for R&E or working capital increases; once the corporation is 2 years old, no more than 50% of assets can qualify as active by reason of this working-capital rule (§1202(e)(6)). The test also fails for any period in which more than 10% of the value of assets (net of liabilities) is portfolio stock or securities of non-subsidiaries (§1202(e)(5)(B)) or more than 10% of total asset value is real property not used in the active business (§1202(e)(7)). *Check:* annual 80% test log signed by the CFO.
5. **Test redemptions** (§1202(c)(3); Treas. Reg. §1.1202-2): (a) stock is disqualified if, at any time in the 4-year period beginning 2 years before its issuance, the issuer purchased any of its stock from the taxpayer or a related person (§267(b)/§707(b)); under the regulation only purchases above a de minimis amount count (more than USD 10,000 paid and more than 2% of the stock held by the taxpayer and related persons, §1.1202-2(a)(2)); (b) stock issued is disqualified if, in the 2-year period beginning 1 year before its issuance, the issuer purchased its stock with aggregate value exceeding 5% of the value of all its stock at the start of that period (§1202(c)(3)(B); de minimis rule at §1.1202-2(b)(2): more than USD 10,000 and more than 2%). The disqualification applies to the stock issued, not a proportional amount. *Check:* redemption log with dates and values; carve-outs under §1.1202-2(d) for termination of services, death, disability or mental incompetency, and divorce.
6. **Compute the exclusion by sale date** (Formulas). Per holder, per issuer: eligible gain cap = greater of USD 15M (indexed for tax years beginning after 2026) or 10x aggregate adjusted basis of QSBS disposed of in the year, less eligible gain from the same issuer taken in prior years (§1202(b)(1), (b)(4)(B), (b)(5)). Percentage by holding period: <3 yrs 0%; ≥3 yrs 50%; ≥4 yrs 75%; ≥5 yrs 100%. Stock acquired after 9/27/2010 and on or before 7/4/2025 keeps the 100% exclusion only when held more than 5 years (§1202(a)(1)(A), (a)(4)), with the USD 50M gross-asset test and a per-issuer limit of USD 10M (§1202(b)(4)(A)). Tax on the non-excluded gain on the 50%/75% tiers: 28% rate (§1(h)(1)(F), (h)(4), (h)(7)) plus 3.8% NIIT where applicable (§1411). *Check:* a table for each possible sale date with USD excluded, USD taxed, tax in USD.
7. **Plan the levers.**
   - **Stacking:** each taxpayer has its own cap. Gifts of QSBS to non-grantor trusts or family members keep the donor's holding period (§1202(h)(2)(A); §1223(2)) and give the donee its own USD 15M cap; completed gifts only, with gift-tax return and valuation; grantor trusts do not multiply the cap (the grantor is the taxpayer). Anti-abuse: substance, no retained control, and no prearranged sale (step-transaction). Pass-through holders: partners/members get their share only for interests held when the partnership acquired the stock and at all times thereafter (§1202(g)(2)).
   - **§1045 rollover:** if sold after >6 months but before the exclusion applies, reinvest in replacement QSBS within 60 days; defers gain; basis reduced; holding period tacks for the §1202(a) tiers (§1223(13), which excludes tacking only for §1202(a)(2) and (c)(2)(A)); the >6-month test is applied without tacking (§1045(b)(4)(A)); basis reduced by the deferred gain (§1045(b)(3)). **Interaction with the new tiers is unresolved:** §1202(a)(6)(B) fixes the acquisition date as the first day the stock was held after applying §1223, so replacement stock bought after 7/4/2025 with proceeds of older stock appears to take the older stock's acquisition date and its regime (3/4/5-year tiers and USD 15M cap apply only to stock acquired after 7/4/2025). No Treasury or IRS guidance was located at primary source; counsel confirms before relying. 
   - **LLC conversion:** stock received for property is treated as acquired on the exchange date, with basis for §1202 purposes not less than the property's FMV (§1202(i)(1)); pre-conversion appreciation is taxed. Convert before value accumulates.
   - **S-corp converting to C:** stock issued while the corporation was an S corporation is not QSBS (§1202(c)(1), (d)(1)); only stock issued after the conversion can qualify, so issue new stock after the conversion and run the gross-asset test at that issuance.
   - **State:** California does not conform (taxes the gain); verify each resident state (NJ, PA, MS, AL, HI listed as non-conforming) [unverified at primary source: state statutes not retrieved; leginfo.legislature.ca.gov blocked].
   *Check:* each lever carries a USD effect and a named risk.
8. **Build the documentation file** (day one, then annually): issuance board consent; stock purchase agreement with a §1202 representation by the company; gross-asset certificate at issuance and annually; 80% active-business log; redemption log; Section 83(b) elections; gift documents; Form 8949/Schedule D support at sale [unverified at primary source: Form 8949 instructions not retrieved]. *Check:* a buyer's counsel can reconstruct each test from the file in under a day.

### Escalate to tax counsel before proceeding

- Any gift program: gift-tax return (Form 709), valuation, trust drafting, and anti-abuse analysis are counsel's, not this skill's.
- Any conclusion that stock qualifies for a buyer's representation or an opinion: counsel issues it; this skill only builds the fact file.
- Redemptions, recapitalizations, or reorganizations within the §1202(c)(3) windows (4 years beginning 2 years before, and 2 years beginning 1 year before, an issuance): Treas. Reg. §1.1202-2 analysis by counsel.
- Gross assets within 15% of USD 75M at an issuance: counsel confirms the measurement (§1202(d)(2): cash plus adjusted basis; FMV for contributed property) and the controlled-group aggregation (§1202(d)(3), more than 50% test).
- §1045 rollovers: counsel confirms the replacement stock qualifies and how the new tiers apply to it.
- Label every computed exclusion `[Est]` until counsel has accepted the fact file.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Sale date at 2 yrs 11 months | Move closing past the 3-year date: 0% → 50%. Model the value of waiting vs deal risk. |
| Sale date at 3-4 yrs (post-7/4/2025 stock) | 50% exclusion (4 yrs: 75%); consider installment/earnout deferral to later years only if the cap is not binding. |
| Expected gain > cap | Consider gifts for stacking; each donee has own cap; compute the extra exclusion = additional donees × cap × tax rate. |
| Gross assets near USD 75M | Run the test before every round; a single issuance above the limit disqualifies that stock only (earlier stock keeps its status). |
| Issuer in a services-heavy field | Qualification doubtful; do not promise exclusion. |
| LLC with accumulated value | Convert early; cap exclusion at post-conversion appreciation. |
| Buyer insists on asset deal | Exclusion lost at the corporate level; negotiate stock deal or price gross-up (`ma-tax-structuring`). |

## Formulas

- **Eligible gain cap** = max(USD 15,000,000; 10 × aggregate adjusted basis) − eligible gain used in prior years (per issuer, per taxpayer).
- **Exclusion** = holding-period % × min(gain, cap).
- **Taxable gain** = gain − exclusion; **Tax** = (portion at 28% for tiers < 100%) × (28% + 3.8%) or remainder × 23.8%.
- **Gift stacking benefit** = (number of donees × cap) − unused cap, limited to gain, × 23.8%.
- **Value of waiting** = (higher % − current %) × min(gain, cap) × rate − expected cost of delay.

**Worked example** (USD, stock issued 3/1/2026; founder basis USD 100,000) [Calc]:

| Scenario | Calculation | Result |
|---|---|---|
| Sale 4/2031 (>5 yrs), price USD 20,000,000, gain USD 19,900,000 | Cap = max(15,000,000; 10 × 100,000 = 1,000,000) = 15,000,000; exclusion 100% × 15,000,000 | Excluded USD 15,000,000; taxable USD 4,900,000 × 23.8% = **USD 1,166,200** |
| Same, founder gifts shares to 2 non-grantor trusts (each ⅓) pre-sale | Each holder's gain ≈ 6.63M < cap | Taxable ≈ USD 0; saves ≈ USD 1,166,200 (subject to anti-abuse and valuation) |
| Sale 9/2029 (3.5 yrs), gain USD 10,000,000 | 50% × 10,000,000 = 5,000,000 excluded; 5,000,000 taxed at 28% + 3.8% = 31.8% | Tax **USD 1,590,000** |
| Wait to 3/2031 (5 yrs) for the same gain | 100% excluded | Tax USD 0; value of waiting USD 1,590,000 before time value and deal risk |

## Deliverable

1. **Verdict first:** `Founder lot A (issued 3/1/2026) qualifies on the facts in file; 100% exclusion available 3/1/2031; exclusion capped at USD 15,000,000; modeled sale tax USD 1,166,200 without gifts. Open item: gross-asset test at the Series A close.` (format; fill from data)
2. **Eligibility matrix:** test | authority | evidence | pass/fail/open.
3. **Exclusion table** by sale date and by holder.
4. **Lever table:** lever | USD effect | risk | deadline | owner.
5. **Documentation checklist** with status.
6. **Not checked:** state conformity if the resident state was not provided; the §1045 interaction with the post-7/4/2025 tiers.

## Red flags

- Stock bought from another shareholder (secondary) treated as QSBS.
- LLC or S-corp history not reflected in the clock.
- Redemption or buyback within the §1202(c)(3) windows of a new issuance (4 years beginning 2 years before; 2 years beginning 1 year before).
- Gross assets close to USD 75M with no certificate.
- Services business labeled "technology" with the owner's skill as the product.
- Investment assets or cash > working-capital needs for more than 2 years.
- Gifts made in contemplation of a signed LOI.

## Common mistakes

- Assuming the USD 15M cap is per company; it is per taxpayer per issuer.
- Applying the 3/4/5-year tiers to stock issued before or on 7/4/2025.
- Believing §1045 is a free reset of the clock; it preserves the holding period (§1223(13)) but §1202(a)(6)(B) likely carries the old stock's acquisition date and regime to the replacement stock.
- Forgetting state non-conformity (California taxes the whole gain).
- Treating an asset sale as eligible.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| At every issuance | Gross-asset certificate, SPA representation | CFO prepares; counsel signs |
| Annually | Active-business test log | CFO |
| 12 months before expected exit | Stacking and timing review | CFO; tax counsel |
| At sale | Computation and Form 8949 support | CPA |

## Sources

- IRC §§1202, 1045, 1223(13), 1(h)(1)(F), (h)(4), (h)(7); Treas. Reg. §1.1202-2; OBBBA P.L. 119-21 §70431.
- Verified 2026-12-08 at primary source (26 U.S.C. release point 20261202_119-154): §1202(a)(1), (a)(4)-(6), (b), (c), (d), (e), (g), (h), (i); §1045(a), (b); §1223(13); §1(h); Treas. Reg. §1.1202-2 (eCFR, current to 2026-12-01).
- Not verified at primary source: how §1045 replacement stock is treated under the post-7/4/2025 tiers (no guidance located); state conformity list [unverified at primary source: state tax authorities not retrieved].
- Rates: `references/rates-2026.md`. Research corpus: `research/02-tax.md` §2.11.
- For tax years beginning in 2027, use references/rates-2027.md.
