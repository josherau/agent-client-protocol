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
  depends_on: [client-context-setup, entity-selection-conversion, ma-tax-structuring]
  feeds: [tax-planning-meeting, equity-incentive-design, exit-readiness-program, ma-tax-structuring]
---

# QSBS §1202 Planning

Produces an eligibility file per issuer and per holder, the exclusion in USD at each possible sale date, and a list of actions (documentation, gifts, timing) with dates. Audience: founders, investors, CPA, and a buyer's tax diligence team. The governing principle: **eligibility is lost by facts that occur years before the sale; the file must be built from day one.**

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
| Aggregate gross assets (tax basis; FMV for contributed property) immediately before and after each issuance | Balance sheets, 409A, term sheets | Yes | STOP. No test without it. |
| Business description and asset use (active business 80% test) | Management | Yes | Ask. |
| Redemptions and buybacks within 2 years before/after issuance | Ledger, board minutes | Yes | Ask. |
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

1. **Test the issuer.** Domestic C-corporation (IRC §1202(c)(1)) for substantially all of the holder's holding period; not an S-corp or LLC taxed as a partnership during the period; not a DISC, RIC, REIT, REMIC, cooperative. *Check:* a timeline of entity classification from formation to date with filing evidence.
2. **Test the original issuance.** Stock acquired at original issue directly from the corporation for money, property (other than stock), or services (§1202(c)(1)(B)). Secondary purchases do not qualify except by gift, inheritance, or distribution from a partnership that held it. *Check:* each lot has an issuance date and consideration; services-issued stock has an 83 date/value.
3. **Test the gross-asset limit at each issuance.** Aggregate gross assets ≤ USD 75M immediately before and immediately after issuance for stock issued after 7/4/2025 (USD 50M before; indexed after 2026). Contributed property counts at FMV (§1202(d)(2)(B)). Measurement of the new USD 75M test (adjusted basis vs FMV for non-cash assets) is [?]: apply adjusted basis for cash and property per §1202(d) and flag it; commentators differ. *Check:* the test is computed on the post-money balance sheet including the cash from the issuance, and the controlled-group aggregation (§1202(d)(3)) is applied.
4. **Test the active business** (§1202(e)): ≥80% of assets by value used in an active qualified trade or business during substantially all of the holding period. Excluded fields: health, law, engineering, architecture, accounting, actuarial science, performing arts, consulting, athletics, financial services, brokerage, banking, insurance, farming, mining, hotels/motels/restaurants, and any trade where the principal asset is the reputation or skill of employees. Working capital held for reasonable needs (≤2 years) counts; excess non-business investment assets (>50% of assets in non-working-capital securities, real estate not used in the business) can disqualify. *Check:* annual 80% test log signed by the CFO.
5. **Test redemptions** (§1202(c)(3)): a redemption from the holder or related person within 1 year before/after issuance disqualifies that stock; significant redemptions (>5% of stock value in aggregate) within 2 years before/after issuance disqualify a proportional amount. Treas. Reg. §1.1202-2. *Check:* redemption log with dates and values; carve-outs for death, disability, services termination.
6. **Compute the exclusion by sale date** (Formulas). Per holder, per issuer: eligible gain cap = greater of USD 15M (indexed for tax years beginning after 2026) or 10x aggregate adjusted basis of QSBS disposed of in the year, less prior-year eligible gain used (§1202(b)). Percentage by holding period: <3 yrs 0%; ≥3 yrs 50%; ≥4 yrs 75%; ≥5 yrs 100%. Stock issued on or before 7/4/2025 keeps 100% at 5 years, USD 10M cap, USD 50M test. Tax on the non-excluded gain on the 50%/75% tiers: 28% rate [K] plus 3.8% NIIT where applicable. *Check:* a table for each possible sale date with USD excluded, USD taxed, tax in USD.
7. **Plan the levers.**
   - **Stacking:** each taxpayer has its own cap. Gifts of QSBS to non-grantor trusts or family members keep the donor's holding period (§1202(h)(2)(A); §1223(2)) and give the donee its own USD 15M cap; completed gifts only, with gift-tax return and valuation; grantor trusts do not multiply the cap (the grantor is the taxpayer). Anti-abuse: substance, no retained control, and no prearranged sale (step-transaction). Pass-through holders: partners/members get their share only for interests held when the partnership acquired the stock (§1202(g)).
   - **§1045 rollover:** if sold after >6 months but before the exclusion applies, reinvest in replacement QSBS within 60 days; defers gain; basis reduced; holding period tacks (§1223(13)). **Interaction with the new tiers is contested** (commentators cite §1223(13) as limiting use of the new tier rules where replacement stock is bought with rollover proceeds): verify current before relying. 
   - **LLC conversion:** QSBS stock basis = FMV at conversion, holding period starts then (§1202(i)); pre-conversion appreciation is taxed. Convert before value accumulates.
   - **S-corp converting to C:** clock starts at conversion; same FMV rule.
   - **State:** California does not conform (taxes the gain); verify each resident state (NJ, PA, MS, AL, HI listed as non-conforming [K]).
   *Check:* each lever carries a USD effect and a named risk.
8. **Build the documentation file** (day one, then annually): issuance board consent; stock purchase agreement with a §1202 representation by the company; gross-asset certificate at issuance and annually; 80% active-business log; redemption log; Section 83(b) elections; gift documents; Form 8949/Schedule D support at sale. *Check:* a buyer's counsel can reconstruct each test from the file in under a day.

### Escalate to tax counsel before proceeding

- Any gift program: gift-tax return (Form 709), valuation, trust drafting, and anti-abuse analysis are counsel's, not this skill's.
- Any conclusion that stock qualifies for a buyer's representation or an opinion: counsel issues it; this skill only builds the fact file.
- Redemptions, recapitalizations, or reorganizations within 2 years of an issuance: Treas. Reg. §1.1202-2 analysis by counsel.
- Gross assets within 15% of USD 75M at an issuance: counsel confirms the measurement approach ([?] adjusted basis vs FMV for the new limit) and the controlled-group aggregation.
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
6. **Not checked:** state conformity if the resident state was not provided; the gross-asset measurement question [?].

## Red flags

- Stock bought from another shareholder (secondary) treated as QSBS.
- LLC or S-corp history not reflected in the clock.
- Redemption or buyback within 2 years of a new issuance.
- Gross assets close to USD 75M with no certificate.
- Services business labeled "technology" with the owner's skill as the product.
- Investment assets or cash > working-capital needs for more than 2 years.
- Gifts made in contemplation of a signed LOI.

## Common mistakes

- Assuming the USD 15M cap is per company; it is per taxpayer per issuer.
- Applying the 3/4/5-year tiers to stock issued before or on 7/4/2025.
- Believing §1045 is a free reset of the clock; it preserves the holding period but adds uncertainty on the new tiers.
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

- IRC §§1202, 1045, 1223, 1(h)(4); Treas. Reg. §1.1202-2; OBBBA P.L. 119-21 §70431.
- Verified 2026-12-07 via web: EY https://taxnews.ey.com/news/2025-1407 ; Thomson Reuters https://tax.thomsonreuters.com/news/obbb-enhancements-to-qualified-small-business-stock-rules/ ; Holland & Knight, Gibson Dunn, Foley summaries. §1045 mechanics: Carta guide (secondary).
- Not verified: §1045/tier interaction, gross-asset measurement, state conformity list, 28% rate on non-excluded gain (statute knowledge). Verify current.
- Rates: `references/rates-2026.md`. Research corpus: `research/02-tax.md` §2.11.
