# Tax strategy atlas, part 2: capital and exit, entity and structuring, international, wealth, anti-abuse

Scope: US federal. Current as of 2026-12-08 (US Code release point 119-154, P.L. 119-21 "OBBBA"). Verification: every statutory figure below carries a pinpoint cite and was matched against the local primary-source cache (OLRC Title 26 release point 20261202_119-154, P.L. 119-21 GPO text, eCFR, irs.gov documents); the verbatim quotes live in `_work/claims-2.jsonl`. Anything not matched is tagged `[unverified at primary source: reason]`. Case citations are unverified unless stated. Worked examples are illustrations at stated assumed rates, not advice; rates assumed: 37% ordinary, 20% long-term capital gain, 3.8% NIIT (§1411), 25% unrecaptured §1250 gain, 28% for the taxable portion of §1202 gain. Dollar examples are arithmetic, not legal figures.

Risk tiers: CORE = routine, statute-explicit; PLANNING = legitimate, needs facts and documentation; AGGRESSIVE = litigated or contested; AVOID = listed transaction, transaction of interest, Dirty Dozen, or abusive.

## Part A. Capital and exit

### Qualified small business stock exclusion — IRC §1202
- Excludes a tiered share of gain on sale of C-corporation stock originally issued to the holder | Individuals, trusts, estates, and pass-through owners (S corps and partnerships pass the exclusion through); not C corporations (§1202(a)(1): "In the case of a taxpayer other than a corporation"). S corporations cannot themselves issue QSBS because the issuer must be a C corporation.
- Limits (stock acquired after the applicable date, i.e. after July 4, 2025): exclusion 50% at 3 years, 75% at 4 years, 100% at 5+ years (§1202(a)(1)(B), (a)(5); quote "3 years 50% 4 years 75% 5 years or more 100%"). Per-issuer cap is the greater of $15,000,000 (indexed after 2026, §1202(b)(4)(B), (b)(5)(A)) or 10 times aggregate adjusted basis (§1202(b)(1)(B)). Gross assets of issuer must not exceed $75,000,000 before and immediately after issuance (§1202(d)(1)(A)-(B)), indexed for years after 2026. Stock acquired on or before July 4, 2025 stays on the old regime: 50%/75%/100% by acquisition date, more than 5 years, $10,000,000 cap (§1202(a)(1)(A), (b)(4)(A)). The per-issuer inflation index for 2027 is not yet published [unverified at primary source: first index year is 2027, no Rev. Proc. published as of this atlas date].
- Mechanics: original issue for money, property or services (§1202(c)(1)); at least 80% of assets used in an active qualified trade or business for substantially all of the holding period (§1202(e)(1)(A)); excluded trades include health, law, engineering, architecture, accounting, consulting, financial services, hotels, restaurants, farming (§1202(e)(3)). Redemption taint windows (§1202(c)(3)(A)-(B)). Holder reports on Form 8949 (code Q) and Schedule D. Corporation should keep a QSBS representation memo and gross-asset schedule at each issuance. Pass-through: exclusion flows to a partner or shareholder only if held when the entity acquired the stock (§1202(g)(2)(B)).
- Worked example: Founder holds QSBS acquired Aug 2025, sells in Aug 2029 (4 years) for a $12,000,000 gain. Excluded 75% = $9,000,000 (within $15,000,000 cap). Taxable $3,000,000 at 28% + 3.8% = $954,000. Without §1202: $12,000,000 x 23.8% = $2,856,000. Saved: $1,902,000. At 5 years: tax on the federal side is $0, saving $2,856,000.
- Substantiation file: stock ledger and issuance documents (original issue), board minutes and balance sheets at each issuance showing gross assets, active-business asset analysis, redemption log for the 4-year and 2-year windows, evidence of C-corp status through the holding period, and the §1202(d)(1)(C) reports if requested.
- Risk tier: CORE for clean venture-style issuances; PLANNING for conversions to C status, service-adjacent businesses, and asset-test close calls.
- IRS position / key cases / traps: The 80% active-business test and "reputation or skill" exclusion (§1202(e)(3)(A)) drive most disputes. Redemptions near issuance disqualify. Holding period starts at issuance (stock issued for contributed property is treated as acquired on the exchange date, with basis not below FMV of the property: §1202(i)(1)). Non-excluded gain is "28-percent rate gain" (§1(h)(4)(A)(ii), (h)(7)). [unverified at primary source: no case law fetched]
- Interactions: replaces the former 7% AMT preference for post-2010 stock (§57(a)(7) applies only to "stock acquired on or before the date of the enactment of the Creating Small Business Jobs Act of 2010"). §1045 rollover; §1244 ordinary loss on the same stock; excluded gain is outside §1411 NIIT; state conformity varies (CA, PA, others do not conform) [unverified at primary source: state law not in scope]. | OBBBA §70431: tiered 3/4/5-year schedule (applies to stock acquired after July 4, 2025), cap raised $10M to $15M with indexing, gross asset limit raised $50M to $75M with indexing (stock issued after July 4, 2025).
- Stack skill: qsbs-1202-planning

### QSBS rollover — IRC §1045
- Defers gain when QSBS held more than 6 months is sold and replaced with other QSBS within 60 days | Individuals, trusts, estates (not corporations); partnerships and S corps pass through.
- Limits: holding more than 6 months; replacement purchased "during the 60-day period beginning on the date of such sale" (§1045(a)(1)); gain recognized only to the extent amount realized exceeds replacement cost; deferred gain reduces basis of the replacement (§1045(b)(3)).
- Mechanics: elect on the return for the year of sale (Form 8949 with "R" code adjustment; Schedule D instructions); replacement must itself qualify under §1202(c) at purchase. Holding period of the replacement tacks for §1202 purposes only to the extent allowed (§1045(b)(4)); only the first 6 months of the replacement's holding period count for the §1202(c)(2) active-business test.
- Worked example: QSBS held 8 months sold for $2,000,000, gain $1,500,000; $2,000,000 reinvested in new QSBS within 60 days. Gain deferred: $1,500,000. Tax deferred at 23.8% = $357,000 (deferral, not elimination; the §1202 clock is a separate question).
- Substantiation file: sale confirmation and basis records, purchase confirmation for replacement stock within 60 days, issuer's QSBS representation on the replacement, election statement.
- Risk tier: PLANNING.
- IRS position / key cases / traps: Replacement must be QSBS when bought, so diligence the new issuer before the 60-day window closes. Deferred gain is basis-reduction, so the exit math later is larger gain on the replacement. [unverified at primary source: Form 8949 code instruction text not fetched]
- Interactions: §1202 holding-period tacking under §1223 does not apply for the §1045 qualification test (§1045(b)(4)(A)). | OBBBA: no direct change to §1045; benefits indirectly from the new 3-year tier (shorter holds can still be QSBS gain).
- Stack skill: qsbs-1202-planning (mentions §1045; no dedicated skill)

### Like-kind exchange — IRC §1031
- Defers gain on exchange of real property held for business or investment for like-kind real property | All taxpayers; real property only after 2017 (TCJA).
- Limits: "No gain or loss shall be recognized on the exchange of real property held for productive use in a trade or business or for investment" (§1031(a)(1)). Property held primarily for sale is excluded (§1031(a)(2)). Identify replacement property within 45 days and complete within 180 days (§1031(a)(3)(A), (B)(i)); the 180-day period is cut short by "the due date (determined with regard to extension) for the transferor's return" (§1031(a)(3)(B)(ii)). Boot is taxed to the extent received (§1031(b)).
- Mechanics: use a qualified intermediary (Reg. §1.1031(k)-1); report on Form 8824 with the return; related-party exchanges are disqualified if either side disposes of the property "before the date 2 years after the date of the last transfer" (§1031(f)(1)(C)). Depreciation recapture carries to replacement property basis.
- Worked example: Relinquish property for $3,000,000 with adjusted basis $1,000,000, gain $2,000,000 including $600,000 unrecaptured §1250 gain. Tax if sold: $600,000 x (25% + 3.8%) = $172,800 plus $1,400,000 x 23.8% = $333,200 = $506,000. Fully exchanged into $3,000,000 replacement with equal debt: $0 current tax; $506,000 deferred (the gain stays in a lower carryover basis).
- Substantiation file: exchange agreement and QI agreement, identification notice dated within 45 days, closing statements for both legs, Form 8824, proof of investment or business intent for both properties.
- Risk tier: CORE for straightforward real-estate exchanges; PLANNING for DSTs and related-party exchanges; AGGRESSIVE for exchanges where "held for investment" intent is thin (recent purchase, short hold).
- IRS position / key cases / traps: The intent-to-hold requirement is the usual audit hook for property acquired shortly before or after the exchange. Personal property (equipment, vehicles, intangibles) no longer qualifies.
- Interactions: §453 installment sale cannot be combined with a deferred exchange except as boot treatment; §1245/§1250 recapture is deferred with the gain; §121 can sit alongside on mixed-use property. | OBBBA: none.
- Stack skill: gap (only a mention inside ma-tax-structuring and fixed-asset-tax-depreciation).

### Involuntary conversions — IRC §1033
- Defers gain when property is destroyed, condemned or seized and proceeds are reinvested in similar property | All taxpayers.
- Limits: replacement property must be "similar or related in service or use" (§1033(a)(1)), purchased within 2 years after the close of the first year gain is realized (§1033(a)(2)(B)(i)); 3 years for condemned business or investment real property (§1033(g)(4)); special rules for weather-related livestock sales (§1033(e)) and federally declared disasters (§1033(h)).
- Mechanics: elect by omitting gain from the return for the year realized and attaching a statement; if replacement is not completed, amend or file for the year of realization. Basis of replacement = cost less deferred gain (§1033(b)).
- Worked example: Condemnation award $1,500,000 on property with basis $400,000, gain $1,100,000; replacement purchased for $1,600,000 within 3 years. Recognized gain $0; deferred $1,100,000 x 23.8% = $261,800.
- Substantiation file: condemnation or casualty documentation (proving threat of seizure or event), proceeds trace, replacement purchase documents, and the election statement.
- Risk tier: CORE.
- IRS position / key cases / traps: "Similar or related in service or use" is a functional test for owner-users and a "same relationship of services" test for investors; replacing with stock needs control (§1033(a)(2)(A)).
- Interactions: stacks poorly with §1031 on the same property (choose one); §453 can apply to the portion of the award received over time. | OBBBA: none.
- Stack skill: gap.

### Installment sales — IRC §453
- Spreads recognition of gain across the years payments are received | All taxpayers selling non-dealer property.
- Limits: an installment sale is "a disposition of property where at least 1 payment is to be received after the close of the taxable year in which the disposition occurs" (§453(b)(1)); installment method is the default ("shall be taken into account ... under the installment method", §453(a)(1)); excluded for dealer dispositions (§453(b)(2)(A), (l)) and publicly traded stock or securities (§453(k)(2)(A)); election out under §453(d) on timely return. Recapture income is recognized in year of sale (§453(i)(1)(A)). Related-party resale within 2 years accelerates (§453(e)(1)).
- Mechanics: Form 6252 each year; Reg. §15a.453-1; interest on the note under §483/§1274; the note's gross profit percentage is fixed at closing. Escrow and pledge rules (§453A(d)) can be treated as payment.
- Worked example: Sell business assets for $5,000,000 over 5 equal annual payments, total gain $4,000,000 (assume all LTCG for illustration), $800,000 gain recognized per year. Total tax at 23.8% = $951,200, paid at $190,240 per year instead of $951,200 in year one. No change in rate at the top bracket; the value is time value and bracket management.
- Substantiation file: signed note and security agreement, purchase-price allocation (Form 8594), Form 6252 per year, payment ledger.
- Risk tier: CORE.
- IRS position / key cases / traps: Monetized installment sales (installment note plus a loan against it) are listed/identified as abusive (see Part E). Depreciation recapture is front-loaded.
- Interactions: §453A interest charge above $5M; §453B on dispositions of the note; §1239 for related-party depreciable property; §453(g) related-party depreciable sales. | OBBBA: none.
- Stack skill: ma-tax-structuring; tax-controversy-and-risk (monetized installment sale warning)

### Interest on large installment obligations — IRC §453A
- Imposes an interest charge on deferred tax when outstanding installment obligations exceed $5,000,000 | Non-dealers with large notes.
- Limits: applies where the sales price exceeds $150,000 (§453A(b)(1)) and "the face amount of all such obligations ... exceeds $5,000,000" (§453A(b)(2)(B)); interest = applicable percentage x deferred tax liability x underpayment rate under §6621(a)(2) (§453A(c)(2)); applicable percentage = excess of face amount over $5,000,000 divided by total face amount (§453A(c)(4)).
- Mechanics: computed on Form 6252 Part III (interest is taken into account as interest expense: §453A(c)(5)); pledge rule treats a loan secured by the note as payment (§453A(d)).
- Worked example: $8,000,000 of installment obligations outstanding at year-end; unrecognized gain $6,000,000; max rate under §1(h) taken at 20% (§453A(c)(3)); deferred tax liability $1,200,000; applicable percentage (8,000,000 - 5,000,000) / 8,000,000 = 37.5%; interest base $450,000; at an assumed 7% underpayment rate (illustrative; use the rate published for the month) the annual charge is $31,500.
- Substantiation file: Form 6252, schedule of outstanding obligations, rate table by month.
- Risk tier: CORE.
- IRS position / key cases / traps: Structure notes under $5,000,000 per seller (separate sellers, separate years) cautiously; pledging the note accelerates recognition.
- Interactions: part of §453; also limits pledge-based monetization. | OBBBA: none.
- Stack skill: gap.

### Disposition of installment obligations — IRC §453B
- Triggers gain when an installment note is sold, gifted, distributed or satisfied at other than face | All holders of installment notes.
- Limits: gain or loss results to the extent of the difference between basis of the obligation and the amount realized or FMV ("If an installment obligation is satisfied at other than its face value or distributed, transmitted, sold, or otherwise disposed of, gain or loss shall result", §453B(a)); basis of the obligation is face value less the unreported income (§453B(b)); transmission at death does not trigger gain except as to income in respect of a decedent (§453B(c)).
- Mechanics: report on the return for the year of disposition; interplay with §691 at death (no basis step-up on the deferred gain).
- Worked example: Note with basis $0 and FMV $1,000,000 gifted to a child: the donor recognizes $1,000,000 of gain at 23.8% = $238,000 in the gift year. Held until death instead: no §453B gain, but the note is IRD to the heir with no basis step-up.
- Substantiation file: valuation of the note at disposition, gift or sale documents.
- Risk tier: CORE (trap-avoidance rule).
- IRS position / key cases / traps: Sales of notes to an IDGT or family members are dispositions; the installment-sale-to-IDGT strategy sells appreciated assets (not an existing installment note) to avoid this.
- Interactions: §691; §2512 for gifts. | OBBBA: none.
- Stack skill: gap.

### Opportunity Zone regime (OZ 1.0 and OZ 2.0) — IRC §§1400Z-1, 1400Z-2
- Defers (and potentially excludes) capital gain reinvested in a qualified opportunity fund (QOF) | All taxpayers with eligible capital gain; reinvest through a partnership or corporation QOF.
- Limits: elect to exclude gain invested "in a qualified opportunity fund during the 180-day period beginning on the date of such sale or exchange" (§1400Z-2(a)(1)(A)). OZ 1.0: no election for any sale or exchange after December 31, 2026 (§1400Z-2(a)(2)(B), pre-amendment) and deferred gain is included on the earlier of disposition or December 31, 2026 (§1400Z-2(b)(1)(B), pre-amendment). OZ 2.0 (amounts invested after December 31, 2026, P.L. 119-21 §70421(c)(5)(A)): the inclusion date becomes "the date which is 5 years after the date the investment in the qualified opportunity fund was made" (§1400Z-2(b)(1)(B)), with a 10% basis step-up (30% for a qualified rural opportunity fund) after 5 years (§1400Z-2(b)(2)(B)(iii)(I)) and a basis step-up to FMV at the 30-year point (§1400Z-2(c)). Rural area excludes cities or towns above 50,000 population (§1400Z-2(b)(2)(C)(ii)). Zone designations are re-determined at each decennial determination date (§1400Z-1(c)(2)(C): first date July 1, 2026; designations last 10 years from the applicable start date, §1400Z-1(e)(1)-(2)).
- Mechanics: QOF self-certifies on Form 8996; investor elects on Form 8949 and files Form 8997 annually [unverified at primary source: form instructions not re-read]; 90% investment standard with a monthly penalty at the underpayment rate (§1400Z-2(f)); partner 180-day timing rules sit in Reg. §1.1400Z2(a)-1 [unverified at primary source: regulation text not fetched].
- Worked example (OZ 2.0): $1,000,000 gain reinvested in a QOF in 2027. Year 5 (2032): include $900,000 after 10% step-up, tax at 23.8% = $214,200 vs $238,000 today (saves $23,800 plus 5 years' deferral). If the QOF investment grows by $2,000,000 and is held 10+ years, the appreciation is excluded: saves 23.8% x $2,000,000 = $476,000 (the §1400Z-2(c) election).
- Substantiation file: Form 8996, Form 8997, 180-day computation, QOF operating agreement and asset test workpapers, proof of original gain character.
- Risk tier: PLANNING.
- IRS position / key cases / traps: The investment-quality risk (tax-driven real estate) usually exceeds the tax benefit. Missing the 180-day window kills the election. Inclusion date for pre-2027 investments is still December 31, 2026, so 2026 returns include that deferred gain. [unverified at primary source: Reg. §1.1400Z2 text not re-fetched here]
- Interactions: §1231 gain eligible only on net basis; §1202 gain cannot be invested twice. | OBBBA §70421: makes OZ permanent, rolling 5-year deferral, new 30% basis step-up for rural funds, rural substantial-improvement threshold 50% of basis (§1400Z-2(d)(2)(D)(ii) as amended), decennial re-designation.
- Stack skill: gap (mentioned in tax-planning-meeting and ma-tax-structuring).

### Capital asset and §1231 gain — IRC §§1221, 1231
- Sets the character of business and investment gains: capital assets vs. ordinary property vs. §1231 property | All taxpayers.
- Limits: depreciable property and real property used in a trade or business are not capital assets ("property, used in his trade or business, of a character which is subject to the allowance for depreciation provided in section 167, or real property used in his trade or business", §1221(a)(2)) and instead get §1231 treatment (net gain is long-term capital gain; net loss is ordinary). Net §1231 gain is recharacterized as ordinary income "to the extent such gain does not exceed the non-recaptured net section 1231 losses" of the 5 most recent preceding years (§1231(c)(1), (c)(2)(A)). Self-created patents, copyrights and similar property are excluded from capital asset status (§1221(a)(3)).
- Mechanics: Form 4797 Part I (§1231) and Part III (recapture); Schedule D for capital assets.
- Worked example: Business has $120,000 of net §1231 losses in prior 5 years (not yet recaptured). It sells land at a $300,000 gain: $120,000 is ordinary (37% = $44,400) and $180,000 is LTCG (20% = $36,000). Had the losses been absent, the full $300,000 would be 20% = $60,000. Extra tax from lookback: $20,400.
- Substantiation file: asset ledger, holding-period evidence, Form 4797 per year with §1231 loss history.
- Risk tier: CORE.
- IRS position / key cases / traps: Dealer status ("held primarily for sale to customers", §1221(a)(1)) turns gain into ordinary income; lot-splitting and sub-division activity are the usual fact patterns. [unverified at primary source: case law not fetched]
- Interactions: §1245/§1250 recapture sits above §1231; §453 and §1031 operate on the same assets. | OBBBA: none.
- Stack skill: fixed-asset-tax-depreciation

### Depreciation recapture — IRC §§1245, 1250
- Converts gain on depreciated property to ordinary income (§1245) or 25% unrecaptured gain (§1250) | All taxpayers.
- Limits: §1245 ordinary income is the lesser of recomputed basis or amount realized over adjusted basis (§1245(a)(1)); for §1250 property "the applicable percentage of the lower of ... additional depreciation" (§1250(a)(1)(A)) applies only to accelerated depreciation (rare for post-1986 real estate on straight line), but unrecaptured §1250 gain is taxed at "25 percent" (§1(h)(1)(E)).
- Mechanics: Form 4797 Part III; sale of a partnership or S-corporation interest triggers §751 hot-asset inclusion for recapture items.
- Worked example: Equipment fully expensed under §179/bonus ($600,000 cost, basis $0) sold for $400,000. All $400,000 is §1245 ordinary income at 37% = $148,000 (versus $80,000 if it were 20% LTCG). Extra: $68,000. Bonus and cost segregation accelerate the deduction; recapture on sale takes it back at ordinary rates.
- Substantiation file: depreciation schedule, Form 4562 history, sale price allocation (Form 8594 in asset deals).
- Risk tier: CORE.
- IRS position / key cases / traps: Cost segregation lowers current tax but raises the ordinary-income component of an exit; model both sides.
- Interactions: §1239 recharacterizes related-party depreciable sales; §453(i) accelerates recapture in installment sales (see §453). | OBBBA: permanent 100% bonus allowance (§168(k)(1)(A)) for property acquired after January 19, 2025 (P.L. 119-21 §70301 effective-date note), which raises recapture exposure on exit.
- Stack skill: fixed-asset-tax-depreciation; purchase-price-allocation

### Small business stock ordinary loss — IRC §1244
- Converts a loss on qualifying small-corporation stock from capital to ordinary | Individuals (and partnerships' individual partners) who bought the stock at original issue; not C or S corporations as holders.
- Limits: ordinary loss capped at "$50,000" per year, "$100,000, in the case of a husband and wife filing a joint return" (§1244(b)(1)-(2)); the issuing corporation must be a "small business corporation" with money and property received for stock, capital contributions and paid-in surplus not above "$1,000,000" (§1244(c)(3)(A)); stock must be issued "for money or other property (other than stock and securities)" (§1244(c)(1)(B)); active-business receipts test over the 5 most recent years (§1244(c)(1)(C)).
- Mechanics: no election; report loss on Form 4797 Part II (ordinary) and track basis; excess loss is capital.
- Worked example: Founder (single, 37% bracket) invests $100,000 in a startup that fails. Ordinary loss $50,000 x 37% = $18,500 saved; the other $50,000 is capital (offsets gains, then $3,000 per year against ordinary income).
- Substantiation file: stock certificates and subscription agreement, evidence the shares were issued directly to the taxpayer for cash or property, corporate capitalization schedule at issuance, receipts-test workpaper.
- Risk tier: CORE.
- IRS position / key cases / traps: Shares bought on a secondary market, shares issued for services, and shares issued for other stock do not qualify.
- Interactions: alternative to §165(g) capital treatment; the same stock may later be QSBS (§1202) but the two benefits address opposite outcomes (gain vs loss). | OBBBA: none.
- Stack skill: tax-planning-meeting (single mention); otherwise gap.

### Worthless securities and bad-debt losses — IRC §165(g)
- Allows a loss when stock or securities become worthless | All taxpayers.
- Limits: a worthless security that is a capital asset is "treated as a loss from the sale or exchange, on the last day of the taxable year, of a capital asset" (§165(g)(1)); a security of an affiliated domestic corporation "shall not be treated as a capital asset" (§165(g)(3)), giving an ordinary loss, where the taxpayer owns stock meeting §1504(a)(2) (80% vote and value) (§165(g)(3)(A)) and the subsidiary derived more than 90% of gross receipts from active sources (§165(g)(3)(B)).
- Mechanics: deduction in the year of worthlessness (identifiable event; timing is the key issue); 7-year refund period for a worthless-security loss claim: "the period shall be 7 years from the date prescribed by law for filing the return" (§6511(d)(1)).
- Worked example: Parent corporation owns 100% of an operating subsidiary that fails in 2026; stock basis $400,000. Ordinary loss under §165(g)(3) offsets operating income at 21% = $84,000; as a capital loss it would be usable only against capital gains.
- Substantiation file: evidence of worthlessness (insolvency, cessation, liquidation, abandonment) for the specific year, basis schedule, receipts analysis for the 90% test.
- Risk tier: PLANNING.
- IRS position / key cases / traps: Year-of-worthlessness disputes; partial worthlessness is not allowed for stock. [unverified at primary source: authority not fetched]
- Interactions: §1244; §382 on loss corporations; §267 for related-party transactions. | OBBBA: none.
- Stack skill: gap.

### Home sale exclusion — IRC §121
- Excludes gain on sale of a principal residence | Individuals (not entities); includes a residence owned through a single-member LLC or grantor trust.
- Limits: owned and used as principal residence "for periods aggregating 2 years or more" within the 5-year period ending on the sale (§121(a)); exclusion up to $250,000 (§121(b)(1)) or $500,000 for qualifying joint returns (§121(b)(2)(A)); once per 2 years (§121(b)(3)); gain attributable to depreciation after May 6, 1997 is not excluded (§121(d)(6)); partial exclusion for unforeseen events (§121(c)).
- Mechanics: report on Form 8949/Schedule D only if gain exceeds the exclusion or a Form 1099-S is received; home-office depreciation claimed after May 6, 1997 is recaptured at 25% (unrecaptured §1250 gain) even if the rest of the gain is excluded.
- Worked example: Married couple sells a home with $700,000 gain after 6 years: exclude $500,000; taxable $200,000 at 23.8% = $47,600. Tax saved on the excluded $500,000 at 23.8% = $119,000.
- Substantiation file: closing statement, purchase and improvement records for basis, evidence of residence (driver's license, voter registration, utility bills), depreciation history if business use.
- Risk tier: CORE.
- IRS position / key cases / traps: Use of Augusta rule or home office reduces or reintroduces recapture; second home flipping fails the once-per-2-years and 2-of-5 tests.
- Interactions: §280A, §1250 recapture; §1034 repealed. | OBBBA: none.
- Stack skill: gap (individual-level; closest is owner-1040-integration).

## Part B. Entity and structuring

### Incorporation and capital contributions — IRC §351 (with §357(c))
- Defers gain when property is contributed to a corporation for stock and the transferors control it | Any transferors (individuals, partnerships, entities) to a C or S corporation.
- Limits: "No gain or loss shall be recognized if property is transferred to a corporation by one or more persons solely in exchange for stock in such corporation" and the transferors are in control immediately after (§351(a)); control = at least 80% of vote and 80% of other classes (§368(c)); boot triggers gain "but not in excess of" the boot (§351(b)(1)); liabilities assumed over total adjusted basis are gain (§357(c)(1)).
- Mechanics: contribution agreement, stock issued, §351 statement with the return (Reg. §1.351-3) [unverified at primary source: reg text not fetched]; the corporation takes carryover basis (§362(a)); transferor stock basis is asset basis adjusted for boot and liabilities (§358) [unverified at primary source: §358 not quoted].
- Worked example: Founder contributes IP with basis $50,000 and FMV $2,000,000 for 100% of a new corporation. Gain avoided today: $1,950,000 x 23.8% = $464,100 deferred (carryover basis). If the corporation assumes $300,000 of liabilities against $50,000 basis, §357(c) gain is $250,000.
- Substantiation file: contribution agreement, valuations, stock ledger, liability schedule, binding commitments (if any) to dispose of stock (control-defeating).
- Risk tier: CORE.
- IRS position / key cases / traps: Pre-arranged sales of the stock can break control; contributions of encumbered property trigger §357(c); services-for-stock is taxable compensation.
- Interactions: §1202 (stock for property: basis at least FMV, §1202(i)(1)); §1239; §482 for related transfers. | OBBBA: none.
- Stack skill: entity-selection-conversion; ma-tax-structuring

### Reorganizations — IRC §368 (A, B, C, D, F, G)
- Allows mergers, share exchanges and restructurings to be tax-free to shareholders and corporations | Corporations and their shareholders.
- Limits: reorganization definition at §368(a)(1)(A)-(G); "a statutory merger or consolidation" (A); F = "a mere change in identity, form, or place of organization of one corporation, however effected" (F); control = at least 80% (§368(c)); continuity of interest and business enterprise (Reg. §1.368-1) [unverified at primary source: regulation text not fetched].
- Mechanics: plan of reorganization, §368 statement (Reg. §1.368-3), Form 8937 for public companies where required [unverified at primary source: not fetched].
- Worked example: Target shareholders with $1,000,000 basis exchange stock worth $10,000,000 solely for acquirer stock in an A reorganization: $9,000,000 of gain deferred; deferred tax at 23.8% = $2,142,000. Any cash (boot) is taxed to the extent of gain.
- Substantiation file: merger agreement, board and shareholder approvals, valuation, continuity analyses, §368 statements.
- Risk tier: CORE for plain-vanilla mergers; PLANNING for multi-step deals (step transaction).
- IRS position / key cases / traps: Step-transaction recharacterization (see Rev. Rul. 2001-46 on two-step mergers) [unverified at primary source: ruling not fetched].
- Interactions: §354, §356, §358, §361, §381, §382, §384; with §338(h)(10) in "failed reorganization" situations (Reg. §1.338(h)(10)-1(c)(2)). | OBBBA: none.
- Stack skill: ma-tax-structuring

### Corporate spin-offs — IRC §355
- Distributes a controlled corporation's stock to shareholders tax-free | Distributing and controlled C corporations and their shareholders.
- Limits: solely stock of a controlled corporation distributed (§355(a)(1)(A)); not a "device" for distributing earnings (§355(a)(1)(B)); both corporations must have conducted an active trade or business "throughout the 5-year period ending on the date of the distribution" (§355(b)(2)(B)); gain is recognized at the corporate level if the distribution is part of a plan under which persons acquire "a 50-percent or greater interest" (§355(e)(2)(A)(ii), (e)(4)).
- Mechanics: IRS private letter ruling (optional; see Rev. Proc. 2017-52 and later) [unverified at primary source: not fetched]; Reg. §1.355-5 statements.
- Worked example: Distributing owns a subsidiary worth $10,000,000 with $2,000,000 basis. A taxable distribution triggers $8,000,000 corporate gain x 21% = $1,680,000 plus shareholder dividend tax; a qualifying §355 spin avoids both.
- Substantiation file: business-purpose memo, 5-year active business evidence, control and device analysis, no-plan representation for §355(e).
- Risk tier: PLANNING (typically needs a tax opinion or ruling).
- IRS position / key cases / traps: Pre-arranged acquisitions after the spin (§355(e)) and Morris Trust-type structures; the device test.
- Interactions: §336(e), §368(a)(1)(D), §355(d). | OBBBA: none.
- Stack skill: ma-tax-structuring (mention only); gap for dedicated spin analysis.

### Deemed asset sales — IRC §338(h)(10), §336(e), §338(g)
- Treats a stock sale as an asset sale to give the buyer a basis step-up | Buyer corporation and S-corporation or corporate-group sellers.
- Limits: §338(a)(1): the target "shall be treated as having sold all of its assets at the close of the acquisition date at fair market value in a single transaction"; qualifying purchase means a "qualified stock purchase" of §1504(a)(2) stock in a 12-month period (§338(d)(3)); §338(h)(10) election "may be made for T if P acquires stock ... from a selling consolidated group, a selling affiliate, or the S corporation shareholders in a qualified stock purchase" (Reg. §1.338(h)(10)-1(c)(1)); §336(e) covers sales to non-corporate buyers by a seller owning §1504(a)(2) stock; §338(g) election due by the 15th day of the 9th month after the acquisition month (§338(g)(1)). All S shareholders (selling or not) take the deemed-sale items under §1366 (Reg. §1.338(h)(10)-1(d)(5)(i)).
- Mechanics: §338(h)(10) election on Form 8023 (signed by "all of the shareholders of the target, including" non-selling shareholders, per the form instructions); allocation per §1060/§338(b)(5) on Form 8883; §336(e) statements under Reg. §1.336-2(h) [unverified at primary source: regulation text not fetched]. Form 8023 instructions are in the local cache.
- Worked example: Buyer pays $10,000,000 for an S corporation with $3,000,000 asset basis. A §338(h)(10) election gives a $7,000,000 step-up, mostly amortizable over 15 years (§197(a)): about $466,667 of deductions per year; at a 25% buyer rate the nominal tax value is $1,750,000. Sellers pay tax on the deemed asset sale (character depends on asset mix, recapture at ordinary rates) instead of a pure capital gain on the stock.
- Substantiation file: Form 8023, Form 8883, purchase price allocation, S election validity file (Form 2553, acceptance letter), shareholder consents.
- Risk tier: CORE when the target has a valid S election; AGGRESSIVE if S validity is doubtful (an invalid S election makes the election unavailable and the buyer exposed).
- IRS position / key cases / traps: Regular §338(g) is rarely used because it triggers a second level of tax. The S-election validity risk drives most buyers to use the F-reorganization structure (next entry).
- Interactions: §1374 built-in gains tax for recently converted C corporations [unverified at primary source: five-year period text not matched]; §453 installment treatment; §1060 allocation; §197 amortization. | OBBBA: none direct (bonus depreciation at 100% for acquired used property in a qualifying purchase is covered in Part 1).
- Stack skill: ma-tax-structuring; purchase-price-allocation

### F-reorganization step-up structure — IRC §368(a)(1)(F); Rev. Rul. 2008-18
- Lets an S corporation be converted to a holding-company structure so the buyer can acquire the LLC interests as an asset purchase without an S-election risk | S corporations and buyers/private equity.
- Limits: F reorganization is "a mere change in identity, form, or place of organization of one corporation, however effected" (§368(a)(1)(F)). Rev. Rul. 2008-18 holds that the original S election "does not terminate but continues for Newco" and "Newco must obtain a new EIN" (Rev. Rul. 2008-18, Holding, Situation 1); the old corporation is made a QSub and then converted to an LLC; buyer purchases the LLC interests (treated as an asset purchase).
- Mechanics: sellers form Newco, contribute S corporation stock; QSub election (Form 8869) on the old corporation [unverified at primary source: Form 8869 instructions not fetched]; convert to LLC; sell LLC interests; Newco keeps the S election. Rollover equity can be structured in the same transaction.
- Worked example: same economics as the §338(h)(10) example (step-up $7,000,000, $466,667 per year over 15 years), but if the S election is later found invalid the buyer's step-up still holds because the purchase is of an LLC (disregarded entity). The seller's rollover can be tax-deferred under §721.
- Substantiation file: F-reorg steps plan with dates, Form 8869, new EIN letters, LLC conversion documents, purchase agreement.
- Risk tier: CORE (widely used and ruling-supported); PLANNING for the order of steps and timing of conversions.
- IRS position / key cases / traps: Order of steps and new-EIN compliance; state transfer taxes on LLC conversion; rollover under §721 versus §368.
- Interactions: §197 amortization (15 years), §1060; §1361(b)(3) (QSub). | OBBBA: none.
- Stack skill: ma-tax-structuring; purchase-price-allocation

### Purchase price allocation and amortization — IRC §1060, §197
- Fixes the buyer's and seller's treatment of asset-deal consideration across asset classes | Buyers and sellers in asset acquisitions.
- Limits: consideration is allocated "in the same manner as amounts are allocated to assets under section 338(b)(5)" (§1060(a)); a written agreement on allocation is binding on the parties (§1060(a)); goodwill and most acquired intangibles amortize "ratably over the 15-year period" (§197(a)); Form 8594 reports the allocation.
- Mechanics: seven asset classes, residual method; Form 8594 for both parties with the return for the year of sale; later adjustments (earn-outs) on a supplemental Form 8594.
- Worked example: $10,000,000 purchase. Allocating an extra $1,000,000 to equipment (eligible for 100% bonus under §168(k)(1)(A), property acquired after Jan 19, 2025) instead of goodwill gives the buyer a year-one deduction instead of $66,667 per year over 15 years. Buyer tax at 25% nominal value is the same $250,000 but arrives sooner; seller pays ordinary rates on any §1245 recapture (37% vs 20%), so the extra seller cost is up to $170,000 on $1,000,000 of recapture. This is why the allocation is negotiated.
- Substantiation file: signed allocation schedule, appraisals, Forms 8594 filed consistently by both sides.
- Risk tier: CORE.
- IRS position / key cases / traps: Allocation inconsistent with the agreement is a penalty and audit target; the Danielson rule limits parties' ability to disavow the agreement [unverified at primary source: case not fetched].
- Interactions: §1245/§1250 recapture; §1239 (related parties); §453 (installment method excludes recapture). | OBBBA: bonus depreciation permanence (see Part 1).
- Stack skill: purchase-price-allocation

### Related-party depreciable sales — IRC §1239 (see also §267)
- Recharacterizes gain on sales of depreciable property between related parties as ordinary income | Controlled entities and their owners.
- Limits: "any gain recognized to the transferor shall be treated as ordinary income if such property is, in the hands of the transferee, of a character which is subject to the allowance for depreciation" (§1239(a)).
- Mechanics: automatic; no election; related persons defined in §1239(b); §267(a)(1) disallows deduction of a loss on a sale between related persons specified in §267(b).
- Worked example: Owner sells a building (not land) with $400,000 gain to his wholly owned LLC taxed as a corporation: $400,000 is ordinary at 37% = $148,000 rather than 20% LTCG = $80,000; extra tax $68,000.
- Substantiation file: appraisals, sale documents, related-party analysis.
- Risk tier: CORE (trap-avoidance).
- IRS position / key cases / traps: Common when owners sell property to a new management or opco entity (see management-company stacking in the literature map).
- Interactions: §453(g) applies the same logic to installment sales of depreciable property to controlled entities; §267 defers related-party losses. | OBBBA: none.
- Stack skill: gap.

### Partnership allocations — IRC §704(b), §704(c)
- Lets partners allocate income, loss and deduction by agreement, within substantial-economic-effect limits, and forces built-in gain/loss on contributed property back to the contributor | Partnerships and LLCs taxed as partnerships.
- Limits: a partner's share "shall, except as otherwise provided in this chapter, be determined by the partnership agreement" (§704(a)); if an allocation "does not have substantial economic effect" it is reallocated by the partner's interest in the partnership (§704(b)(2)); regulations: "First, the allocation can have substantial economic effect in accordance with paragraph (b)(2) of this section" (Reg. §1.704-1(b)(1)(i)). Contributed property: income, gain, loss and deduction are shared "so as to take account of the variation between the basis of the property to the partnership and its fair market value at the time of contribution" (§704(c)(1)(A)); distribution of contributed property to another partner "within 7 years" triggers contributor gain (§704(c)(1)(B)).
- Mechanics: capital accounts maintained under Reg. §1.704-1(b)(2)(iv); targeted allocations or traditional/curative/remedial methods for §704(c) (Reg. §1.704-3) [unverified at primary source: §1.704-3 text not fetched]; Schedule K-1 reporting; Form 1065 Schedule M-2 and tax-basis capital reporting [unverified at primary source: instructions not re-read].
- Worked example: Partner contributes land basis $200,000, FMV $1,000,000 to a partnership. On a later sale at $1,000,000 the $800,000 built-in gain is allocated to the contributing partner under §704(c) (tax at 23.8% = $190,400); the other partners are not taxed on it.
- Substantiation file: partnership agreement with capital-account and allocation provisions, contribution valuations, §704(c) method election, annual capital-account roll-forward.
- Risk tier: CORE for plain pro-rata; PLANNING for special allocations (substantial-economic-effect analysis); AGGRESSIVE for allocations that shift tax attributes without economic risk.
- IRS position / key cases / traps: Special allocations that lack economic effect or substantiality are reallocated; "waterfall" ordering and deficit-restoration drafting are the usual issues.
- Interactions: §§704(d) (loss limit), 465, 469 (at-risk/passive limits), §751, §737 (distributions of contributed property to other partners). | OBBBA: none.
- Stack skill: gap (year-end-tax-close and distributions-and-payout-policy mention §704(b) in passing).

### Disguised sales and disguised payments — IRC §707(a)(2), Reg. §1.707-3
- Recharacterizes partner-partnership transactions that look like sales or compensation | Partnerships and partners.
- Limits: related transfers by a partner and the partnership that, "when viewed together, are properly characterized as a sale or exchange of property" are treated as a sale (§707(a)(2)(B)); an allocation and distribution for services that "when viewed together, are properly characterized as a transaction occurring between the partnership and a partner acting other than in his capacity as a member of the partnership" is treated as a payment to a non-partner (§707(a)(2)(A)). Reg. §1.707-3(c)(1): "if within a two-year period a partner transfers property to a partnership and the partnership transfers money or other consideration to the partner" the transfers are presumed a sale unless facts "clearly establish" otherwise; transfers more than two years apart are presumed not to be a sale (Reg. §1.707-3(d)) [unverified at primary source: (d) not quoted]; disclosure under Reg. §1.707-8.
- Mechanics: Disclosure statement under Reg. §1.707-8 for transfers within the 2-year window; sale treatment is reported on the partnership's Form 1065 and the partner's return.
- Worked example: Partner contributes property worth $2,000,000 (basis $500,000) to a partnership and within 18 months receives a $1,000,000 cash distribution that is not a reasonable preferred return or operating-cash-flow distribution: $1,000,000/$2,000,000 = 50% is treated as sold, $750,000 gain recognized (about $178,500 at 23.8%).
- Substantiation file: contribution and distribution records, operating-cash-flow analysis, debt-financing exception workpaper, disclosure statement.
- Risk tier: CORE (trap avoidance); AGGRESSIVE where partners try to pull equity out as "loans" or "guaranteed payments".
- IRS position / key cases / traps: The IRS targets fee waivers and carried-interest structures as disguised payments for services. OBBBA §70602 rewrote the opening words of §707(a)(2) from "Under regulations prescribed by the Secretary" to "Except as provided by the Secretary" (IRC §707(a)(2) as amended), so the services rule operates by statute without waiting for final regulations; it applies to services performed and property transferred after July 4, 2025 (P.L. 119-21 §70602(b)). Proposed regulations under §707(a)(2)(A) have not been finalized [unverified at primary source: Federal Register status not checked].
- Interactions: §721, §731, §751, §1061, §83; management fee waivers. | OBBBA §70602 (above).
- Stack skill: gap.

### Partnership contributions, distributions and hot assets — IRC §§721, 731, 751
- Defers gain on contributing property, limits distribution gain to cash over basis, and keeps ordinary-income "hot assets" ordinary when an interest is sold | Partnerships and partners.
- Limits: §721(a): "No gain or loss shall be recognized to a partnership or to any of its partners in the case of a contribution of property to the partnership in exchange for an interest in the partnership." Exception: investment-company partnerships (§721(b)). Distributions: "gain shall not be recognized to such partner, except to the extent that any money distributed exceeds the adjusted basis of such partner's interest" (§731(a)(1)). Sale of an interest: the part attributable to unrealized receivables and inventory "shall be considered as an amount realized from the sale or exchange of property other than a capital asset" (§751(a)).
- Mechanics: Form 8308 for §751(a) exchanges (report to IRS and transferee) [unverified at primary source: form instructions not fetched]; Reg. §1.751-1(a)(3) statement with the return.
- Worked example: Partner sells a 20% interest for $2,000,000; basis $400,000; $300,000 of the amount realized is attributable to depreciation recapture and receivables (hot assets). Ordinary income $300,000 x 37% = $111,000 and capital gain $1,300,000 x 23.8% = $309,400 (assuming no unrecaptured §1250 split).
- Substantiation file: partnership balance sheet at tax basis and FMV, §751 computation, Form 8308, closing statement.
- Risk tier: CORE.
- IRS position / key cases / traps: Failing to include hot assets understates ordinary income; the 2-year disguised-sale presumption can recast contributions followed by distributions.
- Interactions: §743(b)/§754, §453 (installment treatment of sale of partnership interests), §1061 (3-year holding for carried interests), §1411 (NIIT on gain from active partnership interests is limited by §1411(c)(4)) [unverified at primary source: not quoted]. | OBBBA: none.
- Stack skill: entity-selection-conversion; ma-tax-structuring

### Inside-basis step-up on partnership interest transfers — IRC §743(b), §754
- Lets a buyer of a partnership interest (or an heir) adjust partnership asset basis for their share | Partnerships that elect, and partnerships with a substantial built-in loss.
- Limits: no adjustment "unless the election provided by section 754 ... is in effect" (§743(a)); the §743(b) adjustment is mandatory where the partnership has a substantial built-in loss, defined as an adjusted basis exceeding fair market value "by more than $250,000" (§743(d)(1)(A)) or an allocation of loss of more than $250,000 to the transferee (§743(d)(1)(B)); election: "If a partnership files an election, in accordance with regulations ... the basis of partnership property shall be adjusted" (§754); election applies to all later transfers and distributions until revoked.
- Mechanics: statement attached to a timely Form 1065 for the year of transfer (Reg. §1.754-1(b)) [unverified at primary source: reg text not fetched]; §755 allocation among assets; Form 8308 and the transferee statement under Reg. §1.743-1(k)(2) [unverified at primary source: regulation text not fetched].
- Worked example: Buyer pays $5,000,000 for an interest with inside basis share $2,000,000. §743(b) step-up $3,000,000, if allocated to 15-year §197 property = $200,000 per year; at 37% = $74,000 per year of tax saved until recovered.
- Substantiation file: §754 election statement, §755 allocation workpaper, purchase price and partner basis schedule.
- Risk tier: CORE.
- IRS position / key cases / traps: Buyers often negotiate for the seller or partnership to make the election; for tiered partnerships the election must be at each tier; the adjustment can be negative.
- Interactions: §751, §197, §168(k) (used property eligible for bonus when not previously used by the taxpayer) [unverified at primary source: Reg. §1.168(k)-2(b)(3) not quoted here]. | OBBBA: none.
- Stack skill: ma-tax-structuring; entity-selection-conversion

### Profits interests for service providers — Rev. Proc. 93-27, Rev. Proc. 2001-43 (IRC §83, §721)
- Grants equity in future profits to key people without a tax event at grant | Partnerships and LLCs taxed as partnerships (not corporations).
- Limits: "the Internal Revenue Service will not treat the receipt of the interest as a taxable event for the partner or the partnership" (Rev. Proc. 2001-43 §2, describing Rev. Proc. 93-27); a profits interest is "a partnership interest other than a capital interest" (Rev. Proc. 93-27 §2.02 as described); a capital interest "would give the holder a share of the proceeds if the partnership's assets were sold at fair market value and then the proceeds were distributed in a complete liquidation" (§2.01 as described). Rev. Proc. 2001-43 §4: treat the service provider as owner from grant; and "neither the partnership nor any of the partners deducts any amount (as wages, compensation, or otherwise) for the fair market value of the interest." The service provider "need not file an election under section 83(b)" (Rev. Proc. 2001-43 §3). Rev. Proc. 93-27 §4.02 exceptions (income-stream interests, disposal within two years, publicly traded partnership interests) [unverified at primary source: Rev. Proc. 93-27 full text could not be fetched; the irs.gov file in the cache is an error page].
- Mechanics: set a threshold (liquidation) value at grant, with a safe-harbor "distribution threshold" equal to the then-FMV; issue with a vesting schedule; many advisers still file a protective §83(b) election [unverified at primary source: practice, not a rule].
- Worked example: LLC worth $10,000,000 grants a key manager a 5% profits interest with a $10,000,000 threshold. Grant value in a liquidation is $0, so no income at grant; the manager is taxed on 5% of later appreciation at capital gain rates (subject to the 3-year §1061 hold). If the company is sold two years later for $14,000,000, 5% x $4,000,000 = $200,000 of gain flows through; because the 3-year hold is not met under §1061(a), it is short-term (ordinary) rate 37% = $74,000 tax; at 3+ years, 23.8% = $47,600.
- Substantiation file: operating agreement amendment with distribution threshold, valuation at grant, board consent, K-1 history.
- Risk tier: CORE.
- IRS position / key cases / traps: Interests with a capital shift (catch-up) or a guaranteed return can fail safe harbor; the §83 regulations on compensatory partnership interests (Reg. §1.83-3(l), proposed) [unverified at primary source: not fetched]. For S corporations a profits interest is unavailable (one class of stock).
- Interactions: §1061 (3-year hold), §707(a)(2)(A), §83(b); self-employment tax on a service partner's share (§1402(a)). | OBBBA: none.
- Stack skill: equity-incentive-design

### Carried interest holding period — IRC §1061
- Requires a 3-year holding period for long-term capital gain on partnership interests received for services in investment-type businesses | Partners holding "applicable partnership interests" (private equity, hedge fund, real estate and venture managers).
- Limits: the part of net long-term capital gain that would not be long-term if "3 years" replaced "1 year" "shall be treated as short-term capital gain, notwithstanding section 83 or any election in effect under section 83(b)" (§1061(a)); an applicable partnership interest is one held "in connection with the performance of substantial services ... in any applicable trade or business" (§1061(c)(1)); excluded: an interest "directly or indirectly held by a corporation" (§1061(c)(4)(A)) and "any capital interest ... commensurate with" capital contributed (§1061(c)(4)(B)).
- Mechanics: Form 1065 K-1 reporting by the partnership of 1-year and 3-year gain amounts; partner computes the recharacterization on a worksheet attached to the return.
- Worked example: Manager's share of gain on a sale after 2 years is $1,000,000: recharacterized to short-term, taxed at 37% + 3.8% = $408,000 vs $238,000 at long-term rates: extra $170,000.
- Substantiation file: holding-period schedule by asset, capital-interest documentation (if relying on the (c)(4)(B) exception), K-1 §1061 statements.
- Risk tier: CORE for compliance; AGGRESSIVE for avoidance tools (S-corporation blockers, "management company" conversions).
- IRS position / key cases / traps: The corporate-holder exclusion does not help S corporations: "the following entities are not treated as corporations for purposes of section 1061— (i) An S corporation for which an election under section 1362(a) is in effect" (Reg. §1.1061-3(b)(2)). Blocker-corporation structures therefore need a true C corporation.
- Interactions: §83(b), §707(a)(2), §1(h). | OBBBA: none.
- Stack skill: equity-incentive-design (one mention).

### Publicly traded partnership trap — IRC §7704
- Treats a partnership with traded or readily tradable interests as a corporation unless 90% of income is "qualifying income" | Partnerships and LLCs; relevant to syndication and secondary-market trading.
- Limits: "a publicly traded partnership shall be treated as a corporation" (§7704(a)); PTP = interests "traded on an established securities market" or "readily tradable on a secondary market (or the substantial equivalent thereof)" (§7704(b)(1)-(2)); exception where "90 percent or more of the gross income ... consists of qualifying income" in each year (§7704(c)(2)); qualifying income includes interest, dividends, real property rents, and natural resource income (§7704(d)). OBBBA §70524 amended §7704(d)(1)(E) for taxable years beginning after December 31, 2025 (P.L. 119-21 §70524(b)) (see the Amendments note to §7704).
- Mechanics: Reg. §1.7704-1(h) private-placement safe harbor (100-partner limit) [unverified at primary source: regulation not fetched]; avoid trading platforms and matching services.
- Worked example: A real-estate LLC with 150 investors trades interests on a secondary platform. If treated as a PTP with non-qualifying income, corporate-level tax at 21% applies: on $2,000,000 of income, $420,000 of entity tax before distributions.
- Substantiation file: interest transfer restrictions, 100-partner count, qualifying-income computation.
- Risk tier: CORE (trap avoidance).
- IRS position / key cases / traps: Transfer-restriction hygiene in LLC agreements; tokenized or crowd-funded interests.
- Interactions: §469 (PTP losses are suspended by PTP), §199A. | OBBBA §70524 (above).
- Stack skill: gap.

### Management-company and entity stacking — IRC §482, §269, §267, §61 (assignment of income)
- Shifts income among related entities (opco, property company, management company, IP holder) through fees and leases | Closely held groups of S corporations, C corporations and partnerships.
- Limits: §482 allows the IRS to "distribute, apportion, or allocate gross income, deductions, credits, or allowances between or among such organizations, trades, or businesses" under common control (§482); related-party losses and accrual-method deductions to cash-method related parties are deferred or disallowed (§267(a)(1)-(2)); acquisitions with a principal purpose of evading tax can be denied deductions (§269(a)); the assignment-of-income doctrine (Lucas v. Earl, 281 U.S. 111 (1930)) [unverified at primary source: opinion not fetched] taxes income to the person who earns it.
- Mechanics: written intercompany agreements, arm's-length pricing (Reg. §1.482-9 for services; the cost-based services method), invoices, actual services performed by management-company employees, reasonable compensation for owners (see S-corp compensation in Part 1).
- Worked example: Operating S corporation pays a management company (owned by the same owner) a $300,000 fee for services actually performed by its own employees. If respected, it moves $300,000 from the S corporation (passthrough, 37% plus possible SE tax) to a management C corporation at 21%: roughly $48,000 saved before distribution tax. If the services are fictional, §482 reallocates the income back and penalties apply.
- Substantiation file: management services agreement, time or cost records, employees on management-company payroll, evidence of benefit to opco, market comparables.
- Risk tier: PLANNING when real services and real employees exist; AGGRESSIVE when the management company has no staff; AVOID for circular sham fees.
- IRS position / key cases / traps: The economic-substance and substance-over-form doctrines (§7701(o)) and the §482 "clearly to reflect income" authority are the main tools. [unverified at primary source: case law not fetched]
- Interactions: §199A (aggregation and SSTB rules; QBI effects of fees), §1402 (SE tax), §1239, §453(g), §1060. | OBBBA: none.
- Stack skill: intercompany-transfer-pricing; holdco-operating-model; entity-selection-conversion

## Part C. International

### Foreign-derived deduction eligible income (FDDEI, formerly FDII) — IRC §250
- Gives domestic C corporations a deduction on export-type income | Domestic C corporations only (not S corporations, partnerships or individuals).
- 2026 limits: deduction = "33.34 percent of the foreign-derived deduction eligible income" plus "40 percent of" net CFC tested income (§250(a)(1)(A)-(B)); OBBBA changed these from 37.5% and 50% and renamed the income terms, for "taxable years beginning after December 31, 2025" (P.L. 119-21 §70321(b); renames under §70323(c)). FDDEI covers property "sold by the taxpayer to any person who is not a United States person" that "is for a foreign use" and services provided to persons or property outside the U.S. (§250(b)(1)). Taxable-income limitation at §250(a)(2). Statutory rate 21% [IRC §11(b), not re-quoted here]: effective rate on FDDEI = 21% x (1 - 0.3334) = about 14.0%; on NCTI = 21% x (1 - 0.40) = 12.6% before foreign tax credits.
- Mechanics: Form 8993 computes the deduction; documentation of foreign-use and foreign-person status (Reg. §1.250(b)-3 documentation rules) [unverified at primary source: regulation text not fetched; Form 8993 instructions not re-read].
- Worked example: C corporation has $5,000,000 of deduction eligible income that qualifies as FDDEI. Deduction = $5,000,000 x 33.34% = $1,667,000; tax saved at 21% = $350,070. Effective rate on that income about 14.0% versus 21%.
- Substantiation file: customer location and foreign-use evidence by invoice, services-location analysis, deduction eligible income computation (Form 8993), allocation of expenses.
- Risk tier: CORE for clearly foreign sales; PLANNING for sales through intermediaries and services.
- IRS position / key cases / traps: The sale must be to a foreign customer for foreign use; sales to a U.S. reseller that exports require evidence. Deduction eligible income is reduced by allocable expenses "other than interest expense and research or experimental expenditures" (§250(b)(3)(A)(ii)), and it excludes income from sales of intangible property and depreciable property (§250(b)(3)(A)(i)(VII)); sales to a non-related buyer "for further manufacture or other modification within the United States" are not foreign use (§250(b)(2)(B)(i)).
- Interactions: §951A/NCTI share the same §250 limit; §1202 irrelevant; IC-DISC is the pass-through analog. | OBBBA §70321 (rates), §70322 (deduction eligible income excludes intangible and depreciable property dispositions after June 16, 2025: P.L. 119-21 §70322(a)(3) note), §70323 (renaming).
- Stack skill: international-tax-compliance-basics (names GILTI/BEAT; check against this entry); tax-credits-and-incentives (gap on §250).

### Net CFC tested income (NCTI, formerly GILTI) — IRC §951A
- Currently taxes a U.S. shareholder's share of CFC tested income | U.S. shareholders of controlled foreign corporations; the §250 deduction and §960(d) credit are corporate-only.
- 2026 limits: each U.S. shareholder "shall include in gross income such shareholder's net CFC tested income" (§951A(a)). OBBBA renamed GILTI to NCTI, repealed the qualified business asset investment (QBAI) exemption ("struck out former subsec. (d) which related to qualified business asset investment") and applies to taxable years beginning after December 31, 2025 (P.L. 119-21 §70323(c)). Deemed-paid foreign tax credit = "90 percent" (was 80%) of the inclusion-related taxes (§960(d)(1)); with the §250 deduction at 40%, the corporate rate on NCTI is 12.6% and foreign taxes of about 14% fully offset it (12.6% / 90% = 14%), before the expense-allocation rules.
- Mechanics: Form 8992 (U.S. shareholder inclusion), Form 5471 for each CFC, Form 1118 for the credit, §250 on Form 8993; individual shareholders may elect §962 to be taxed as a corporation on the inclusion [unverified at primary source: §962 text not re-quoted].
- Worked example: C-corporation shareholder has $1,000,000 of NCTI. §250 deduction $400,000; taxable $600,000 x 21% = $126,000; with foreign taxes paid by the CFC of $150,000 (15% rate), 90% credit = $135,000 which wipes out the $126,000 (credit usable subject to §904 limits). Net U.S. residual $0 (illustrative: ignores the §78 gross-up and §904 limits). Without the credit, the effective rate is 12.6%.
- Substantiation file: CFC E&P and tested income workpapers, Forms 5471/8992, foreign tax computations by basket, §250 computation.
- Risk tier: CORE (mandatory regime); PLANNING for high-tax exclusion elections and §962 elections.
- IRS position / key cases / traps: Individuals who own CFCs without a §962 election pay ordinary rates on NCTI with no credit; this is the biggest planning point for owner-operators of foreign subsidiaries.
- Interactions: §245A, §904, §960, §78 gross-up, §959 previously taxed income, §954(b)(4) high-tax exception. | OBBBA §70323 (rename, QBAI repeal), §70312 (90% credit), both for tax years beginning after 12/31/2025.
- Stack skill: international-tax-compliance-basics; year-end-tax-close (mentions)

### Foreign dividends deduction — IRC §245A
- Provides a 100% deduction for the foreign-source portion of dividends from foreign subsidiaries | Domestic C corporations that are U.S. shareholders of specified 10-percent owned foreign corporations.
- Limits: deduction "equal to the foreign-source portion of such dividend" (§245A(a)); a holding period of more than 365 days in a 731-day period (§246(c)(5)(A) as it applies to §245A; the text substitutes "365 days" for "45 days").
- Mechanics: Form 1120 Schedule C; no foreign tax credit on dividends eligible for the deduction (§245A(d)) [unverified at primary source: (d) not quoted here].
- Worked example: Domestic parent receives a $2,000,000 dividend from a 100%-owned foreign subsidiary (foreign-source, holding period met). Deduction $2,000,000; U.S. tax $0 versus $420,000 at 21%.
- Substantiation file: subsidiary E&P and dividend ledger, ownership chart, holding-period evidence.
- Risk tier: CORE.
- IRS position / key cases / traps: Hybrid dividends are excluded (§245A(e)) [unverified at primary source: not quoted]; extraordinary disposition rules (Reg. §1.245A-5) [unverified at primary source: regulation text not fetched].
- Interactions: §951A (NCTI taxes the earnings first), §964(e) gain on stock sale recharacterized as dividend. | OBBBA: none to §245A text; related §70322 rules for intangibles dispositions affect §367(d).
- Stack skill: international-tax-compliance-basics

### Interest-charge DISC (IC-DISC) — IRC §§991-997
- Converts part of export income from ordinary rates to dividend rates via a related-party commission | Pass-through exporters (S corporations, partnerships, sole proprietors) with qualified export receipts; shareholders are usually the owners.
- Limits: a DISC must have "95 percent or more" of gross receipts as qualified export receipts and qualified export assets of at least 95% of asset basis (§992(a)(1)(A)-(B)), one class of stock with par or stated value "at least $2,500" (§992(a)(1)(C)), and an election; the DISC "shall not be subject to the taxes imposed by this subtitle" (§991). Taxable income of the DISC attributable to qualified export receipts above $10,000,000 is deemed distributed (§995(b)(1)(E)); shareholders pay interest on deferred tax at the base-period T-bill rate (§995(f)(1)); distributions are treated first as out of previously taxed income (§996(a)(1)). Commission pricing may follow "The '4 percent' gross receipts method, the '50-50' combined taxable income method, and the section 482 method" (Reg. §1.994-1(a)).
- Mechanics: IC-DISC is a domestic corporation that files Form 1120-IC-DISC; election on Form 4876-A; related supplier pays a deductible commission; DISC distributes dividends to shareholders. [unverified at primary source: forms not fetched]
- Worked example: S corporation exporter has $20,000,000 of qualified export sales with $4,000,000 of combined taxable income. A 50-50 commission = $2,000,000, deductible to the S corporation at 37% (saves $740,000 of ordinary tax) and taxed as a dividend to the owner at 20% + 3.8% (= $476,000) when distributed. Net saving about $264,000 per year [Est: assumes qualified-dividend rates apply to the IC-DISC dividend; confirm against §1(h)(11)].
- Substantiation file: IC-DISC commission agreement, qualified export receipts schedule (ship-to/destination, foreign use), annual DISC return and election, board minutes, bank account for the DISC.
- Risk tier: CORE (statute-explicit; well-trodden); PLANNING for pricing and "export property" status.
- IRS position / key cases / traps: Commission must be properly computed under Reg. §1.994-1; DISC cannot be a mere paper entity (separate bank account, timely commission payments).
- Interactions: §199A (commission reduces QBI), §250 is the C-corporation analogue, state conformity varies. | OBBBA: none direct; the new 2026 §250 FDDEI rate makes IC-DISC relatively less attractive for C corporations (which cannot use it effectively) but unchanged for pass-throughs.
- Stack skill: gap (only a DISC mention in qsbs-1202-planning).

### Base erosion and anti-abuse tax (BEAT) — IRC §59A
- Minimum tax on large corporations making deductible payments to related foreign parties | Applicable taxpayers: corporations with average annual gross receipts of at least $500,000,000 and a base erosion percentage of 3% or higher.
- 2026 limits: rate "10.5 percent" of modified taxable income (§59A(b)(1)(A); OBBBA raised from 10%), taxpayers with "average annual gross receipts ... at least $500,000,000" and a base erosion percentage of "3 percent (2 percent in the case of a taxpayer described in subsection (b)(2)(B)) or higher" (§59A(e)(1)(B)-(C)); S corporations, RICs and REITs are not applicable taxpayers (§59A(e)(1)(A)); effective for taxable years beginning after December 31, 2025 (P.L. 119-21 §70331(d)).
- Mechanics: Form 8991 annual computation; base-erosion payments tracked by payee.
- Worked example: Applicable taxpayer has modified taxable income $100,000,000; BEAT = 10.5% x $100,000,000 = $10,500,000 against regular tax liability reduced by credits of, assume, $9,000,000 (illustrative): BEAT liability $1,500,000.
- Substantiation file: gross-receipts aggregation, base-erosion percentage workpaper, list of related foreign payees and payment categories.
- Risk tier: CORE (compliance).
- IRS position / key cases / traps: Most middle-market companies are below the $500,000,000 gross receipts threshold; affiliated groups aggregate.
- Interactions: §59A(c) (modified taxable income), §250, §163(j). | OBBBA §70331: rate 10.5% and removal of former §59A(b)(2) (the scheduled post-2025 modifications) for tax years beginning after 12/31/2025.
- Stack skill: international-tax-compliance-basics

### Foreign sellers of partnership interests — IRC §864(c)(8), §1446(f)
- Treats a foreign person's gain on selling a partnership interest as U.S. effectively connected to the extent of the partnership's ECI assets | Nonresident alien and foreign corporate partners in partnerships with U.S. trades or businesses; relevant to U.S. buyers (withholding) and to fund and holdco structures.
- Limits: gain or loss "on the sale or exchange of all (or any portion of) such interest shall be treated as effectively connected" to the extent of the deemed-sale amount (§864(c)(8)(A)-(B)); the transferee "shall be required to deduct and withhold a tax equal to 10 percent of the amount realized on the disposition" (§1446(f)(1)).
- Mechanics: transferee withholds and files Form 8288 with Form 8288-A; transferor claims credit on its return; partnership may be liable for under-withholding (§1446(f)(4)) [unverified at primary source: not quoted]. Reg. §1.1446(f)-2 certification exceptions (nonforeign affidavit) [unverified at primary source: regulation in cache but not quoted here].
- Worked example: Foreign individual sells a 30% interest for $3,000,000; ECI portion of deemed-sale gain $2,000,000 at 37% = $740,000; buyer must withhold $300,000 (10% of $3,000,000) unless exceptions apply.
- Substantiation file: partner certification of non-foreign status (Form W-9), transferee withholding file, valuation of deemed sale.
- Risk tier: CORE.
- IRS position / key cases / traps: Grecian Magnesite, 149 T.C. 63 (2017), rejected the Rev. Rul. 91-32 position for a foreign partner's sale; §864(c)(8) was enacted to restore it [unverified at primary source: case and ruling not fetched].
- Interactions: §897(g) for U.S. real property interests, §1445. | OBBBA: none.
- Stack skill: gap.

## Part D. Wealth, estate, gift and charitable

### Estate, gift and GST exemption — IRC §2010(c), §2631(c)
- Shelters lifetime and death transfers from federal transfer tax | Individuals (US citizens and residents); portability for spouses.
- 2026 limits: basic exclusion amount "is $15,000,000" (§2010(c)(3)(A), set by OBBBA §70106 from $5,000,000 base); indexed for decedents dying after 2026 (§2010(c)(3)(B)); for 2026 "the generation-skipping transfer exemption amount under § 2631(c) is equal to $15,000,000" (Rev. Proc. 2025-32 §2.14). The surviving spouse also gets the "deceased spousal unused exclusion amount" (§2010(c)(2)(B), portability); top rate "40 percent of the excess ... over $1,000,000" of the tentative tax base (§2001(c)(1)).
- Mechanics: Form 706 (estate), Form 709 (gifts above annual exclusion, GST allocation); portability requires that the executor file an estate tax return "on which such amount is computed" and elect (§2010(c)(5)(A)); use-it-or-lose-it planning is no longer pressing because the 2026 amount is permanent law with indexing.
- Worked example: Married couple with $35,000,000 estate dying in 2026 using portability: $30,000,000 shelters; $5,000,000 taxable x 40% = $2,000,000 estate tax. Without portability election by the first death (and unused exclusion), $15,000,000 would be lost.
- Substantiation file: appraisals, gift tax returns, Form 706 with a portability election, GST allocations.
- Risk tier: CORE.
- IRS position / key cases / traps: State estate and inheritance taxes have far lower thresholds (not covered here). Anti-clawback regulations protect gifts made under a higher exclusion [unverified at primary source: Reg. §20.2010-1(c) not fetched].
- Interactions: §2503(b) annual exclusion, §1014 basis step-up, §2036 inclusion. | OBBBA §70106: $15,000,000 basic exclusion (from $5,000,000 pre-sunset base), permanent; indexed from 2027.
- Stack skill: gap (estate-level topics only appear as mentions in qsbs-1202-planning, tax-planning-meeting).

### Annual exclusion gifts — IRC §2503(b)
- Excludes small per-donee gifts from taxable gifts each year | Any donor; spouses may split gifts (§2513).
- 2026 limits: "the first $19,000 of gifts to any person (other than gifts of future interests in property)" (Rev. Proc. 2025-32 §4.42(1)); statutory base "the first $10,000" indexed (§2503(b)(1)-(2)); gifts of future interests do not qualify.
- Mechanics: no return needed if gifts are within the exclusion and not split; use Crummey withdrawal powers for trust gifts (Crummey v. Commissioner, 397 F.2d 82 (9th Cir. 1968)) [unverified at primary source: opinion not fetched].
- Worked example: Two parents give 3 children $19,000 each per parent per year = $114,000 out of the estate each year; at a 40% estate rate, $45,600 of future estate tax avoided per year (if the estate would otherwise exceed the exclusion).
- Substantiation file: gift ledger, transfer documents, trust Crummey notices, Form 709 if splitting.
- Risk tier: CORE.
- IRS position / key cases / traps: Gifts of closely held interests with transfer restrictions may be future interests; Crummey notices must be real.
- Interactions: §529(c)(2)(B) five-year election; §2010 exclusion; §2642(c) GST annual exclusion. | OBBBA: none.
- Stack skill: gap.

### Grantor retained annuity trust (GRAT) — IRC §2702
- Transfers appreciation above the §7520 rate to heirs with little or no gift tax | Individuals with appreciating assets.
- Limits: a retained interest that is not a qualified interest is valued at zero (§2702(a)(2)(A)); a qualified interest includes "the right to receive fixed amounts payable not less frequently than annually" (§2702(b)(1)), valued under §7520 (§2702(a)(2)(B)). A "zeroed-out" GRAT sets the annuity so the gift is near zero. The grantor must survive the term or the assets are pulled back (§2036(a)(1)).
- Mechanics: irrevocable trust, annuity payments in cash or in kind from the trust, Form 709 at funding; rolling short-term GRATs capture volatility; the §7520 rate for the month of funding drives the hurdle (not fetched: monthly IRS rulings).
- Worked example (illustrative; assumed 5% §7520 rate [Est]): $5,000,000 funded into a 2-year zeroed-out GRAT; annuity $2,689,024; asset grows 10% a year: $403,049 remains for the children; estate tax saved about $161,220 at 40%. If assets do not exceed the hurdle, the trust returns everything to the grantor with no tax cost beyond fees.
- Substantiation file: trust instrument, annuity schedule, valuation, Form 709, proof of timely annuity payments.
- Risk tier: CORE for plain short-term GRATs; PLANNING for longer terms and for assets with valuation discounts.
- IRS position / key cases / traps: Mortality risk (the grantor must outlive the term); missed annuity payments or prepayment errors can taint the trust; Walton v. Commissioner, 115 T.C. 589 (2000), validated zeroed-out GRATs [unverified at primary source: opinion not fetched].
- Interactions: §2036/§2038 (inclusion if the grantor dies in term), §671-679 grantor trust status (income tax paid by grantor), §1014 (assets included in the grantor's estate receive a basis step-up; assets passing outside the estate do not). | OBBBA: none.
- Stack skill: gap.

### Intentionally defective grantor trusts and sales to IDGTs — IRC §§671-679
- Freezes asset values for estate tax while the grantor pays income tax on trust income | Individuals with a high-growth asset and exemption (seed gift) available.
- Limits: items of a grantor trust are "included in computing the taxable income and credits of the grantor" (§671); the typical trigger is the swap power: "a power to reacquire the trust corpus by substituting other property of an equivalent value" held in a nonfiduciary capacity (§675(4)(C)), or income for the grantor's spouse (§677(a)). Sale of appreciated assets to the trust for a note: no income tax recognition on the sale to a grantor trust (Rev. Rul. 85-13) [unverified at primary source: ruling not fetched]; grantor's payment of the trust's income tax is not a gift (Rev. Rul. 2004-64) [unverified at primary source: ruling not fetched]; the note should bear at least the AFR (§7872/§1274(d)).
- Mechanics: seed gift of about 10% of the sale price (convention, not a rule) using the §2010 exclusion; sale at appraised, discounted value; note of 9 years or more at the AFR; trust pays interest annually.
- Worked example (illustrative, rates assumed [Est]): Sell a $10,000,000 business interest valued at $7,000,000 (30% discount) to an IDGT for a $6,300,000 interest-only note at an assumed 4.5% AFR with a $700,000 seed gift. If the interest grows 8% a year for 9 years ($13,993,032), the trust repays $6,300,000 principal plus $2,551,500 of interest and keeps about $5,141,532 outside the estate: estate tax saved at 40% about $2,056,600. If growth is below the AFR, the technique loses.
- Substantiation file: appraisal supporting the sale price, trust agreement, executed note, interest payment proof, seed gift documentation, Form 709.
- Risk tier: PLANNING (well-known, but valuation and substance risk).
- IRS position / key cases / traps: No statute or regulation expressly blesses the sale-for-note structure; its treatment rests on rulings and practice; Rev. Rul. 2023-2 holds assets in an IDGT do not get a §1014 basis step-up at death unless included in the estate [unverified at primary source: ruling not fetched].
- Interactions: §2036, §453B (do not sell an existing installment note), §7872, §1411, GST (gift to trust must allocate GST exemption). | OBBBA: higher exclusion makes seed gifts easier.
- Stack skill: gap (qsbs-1202-planning mentions grantor trusts for stacking).

### Intra-family loans and the AFR — IRC §7872, §1274(d)
- Lets a family member lend at the applicable federal rate without a gift | Lenders and borrowers who are individuals.
- Limits: a below-market gift loan treats forgone interest as "transferred from the lender to the borrower, and retransferred by the borrower to the lender as interest" (§7872(a)(1)); gift loans between individuals of "the aggregate outstanding amount of loans ... [not] exceed[ing] $10,000" are exempt (§7872(c)(2)(A)); the AFR for the month is published in monthly IRS revenue rulings [unverified at primary source: December 2026 AFR not fetched].
- Mechanics: written note, interest at or above the AFR for the term (short, mid, long), interest actually paid; lender reports interest income.
- Worked example: $1,000,000 loan to an adult child at an assumed 4% AFR [Est] instead of a 0% loan: forgone interest would be $40,000 per year of gift and income to the lender; at the AFR there is no gift and the $40,000 is interest income of the lender (taxed at the lender's rate), deductible by the child only if the loan qualifies (e.g., investment interest).
- Substantiation file: signed note, payment history, AFR table for the loan month.
- Risk tier: CORE.
- IRS position / key cases / traps: Loans never repaid or forgiven are gifts; forgiven notes can create income to the borrower.
- Interactions: §2503(b), §453B, §163(d). | OBBBA: none.
- Stack skill: intercompany-transfer-pricing (§7872 for intercompany loans); holdco-operating-model

### Estate inclusion traps — IRC §§2035, 2036, 2038, 2042
- Pulls transferred property back into the gross estate when the decedent keeps control or enjoyment | All transferors.
- Limits: inclusion of property in which the decedent retained "the possession or enjoyment of, or the right to the income from, the property" (§2036(a)(1)) unless it was "a bona fide sale for an adequate and full consideration in money or money's worth" (§2036(a)); powers to alter, amend, revoke (§2038(a)); gifts within 3 years that would otherwise be included (§2035(a)).
- Mechanics: no election; avoided by drafting (no retained interest, independent trustees) and consideration structure.
- Worked example: Parent transfers a $5,000,000 business to a trust but keeps the right to income for life: the full $5,000,000 is in the estate; estate tax at 40% = $2,000,000 on amounts above the exclusion, and the transfer saved nothing.
- Substantiation file: trust instruments, evidence of actual arm's-length consideration, history of distributions.
- Risk tier: CORE (trap avoidance).
- IRS position / key cases / traps: Family limited partnerships where the donor kept use of the assets or controlled distributions are the classic §2036 cases (Estate of Powell, 148 T.C. 392 (2017); Strangi) [unverified at primary source: opinions not fetched].
- Interactions: §2702, §2704, §2001 adjusted taxable gifts. | OBBBA: none.
- Stack skill: gap.

### Valuation discounts and the §2704 status — IRC §2704
- Family entities (FLPs, LLCs) are valued at discounts for lack of control and marketability | Family entity owners.
- Limits: "any applicable restriction shall be disregarded in determining the value of the transferred interest" when the transferor and family hold control "immediately before the transfer" (§2704(b)(1)(A)-(B)); lapse of voting or liquidation rights is a transfer (§2704(a)) [unverified at primary source: (a) not quoted]. The 2016 proposed regulations that would have curtailed discounts were withdrawn (Treasury announcement of Oct. 2017) [unverified at primary source: not fetched]. The common discount range (20-35%) is a practitioner convention, not a rule.
- Mechanics: qualified appraisal with discount analysis; gift of non-voting interests; consistent reporting.
- Worked example: $10,000,000 of partnership assets; a 30% combined discount [Est] values a gifted 100% non-controlling interest at $7,000,000; $3,000,000 less transfer value, which at a 40% rate is $1,200,000 of tax shifted.
- Substantiation file: appraisal, entity formation documents with a non-tax purpose, evidence of actual operation and distributions.
- Risk tier: PLANNING.
- IRS position / key cases / traps: Late-formed entities with no business purpose, commingling, and retained control invite §2036 attacks.
- Interactions: §2036, §2701/§2702, §6662 valuation penalties. | OBBBA: none.
- Stack skill: gap.

### Special use valuation and estate tax deferral — IRC §2032A, §6166
- Reduces estate tax value of farm and business real estate (§2032A) and defers estate tax on closely held business interests (§6166) | Estates of family farmers and closely held business owners.
- 2026 limits: §2032A requires "50 percent or more of the adjusted value of the gross estate" to be qualified real or personal property (§2032A(b)(1)(A)); the reduction cannot exceed $1,460,000 for 2026 decedents (Rev. Proc. 2025-32 §4.41). §6166 applies if the business interest "exceeds 35 percent of the adjusted gross estate" (§6166(a)(1)); the "2-percent portion" dollar amount for 2026 is $1,940,000 (Rev. Proc. 2025-32 §4.51).
- Mechanics: elections on the timely Form 706 (§2032A recapture agreement under §2032A(d)(2)); §6166: the first installment is due not more than 5 years after the tax due date (§6166(a)(3)); the installment count is in §6166(a)(1) [unverified at primary source: count not quoted].
- Worked example: Family farm worth $8,000,000 at market, $6,540,000 at use value (decrease $1,460,000 = the limit): taxable estate falls by $1,460,000; at 40% saves $584,000 of estate tax, subject to additional estate tax if the heir disposes of the property or stops qualified use "within 10 years after the decedent's death" (§2032A(c)(1)).
- Substantiation file: appraisals at FMV and use value, material participation evidence, lien/bond arrangements.
- Risk tier: CORE when the facts fit.
- IRS position / key cases / traps: Qualified use and material-participation tests are heavily litigated; interest on the deferred amount is not deductible in some cases.
- Interactions: §2010 exclusion (now $15,000,000 reduces how many estates need these); §1014. | OBBBA: indirect (higher exemption).
- Stack skill: gap.

### Charitable remainder trusts (CRAT/CRUT) — IRC §664
- Sells appreciated assets inside an exempt trust, pays the donor an income stream, and gives the remainder to charity | Individuals with appreciated assets (business interests after exit).
- Limits: CRAT pays "not less than 5 percent nor more than 50 percent of the initial net fair market value" (§664(d)(1)(A)); CRUT pays "a fixed percentage (which is not less than 5 percent nor more than 50 percent) of the net fair market value of its assets, valued annually" (§664(d)(2)(A)); remainder to charity at least "10 percent of the initial net fair market value" (§664(d)(1)(D)).
- Mechanics: irrevocable trust (Form 5227 annually); distributions taxed to the beneficiary under the four-tier system of §664(b) [unverified at primary source: (b) not quoted]; the charitable deduction is the present value of the remainder, subject to §170(b) limits (§170(b)(1)(C) 30% for appreciated property).
- Worked example: Founder transfers $5,000,000 of stock with $500,000 basis into a 5% CRUT. The sale inside the trust triggers no tax; avoided immediate capital gains tax of $4,500,000 x 23.8% = $1,071,000, deferred as capital gain tier income is paid out ($250,000 in year 1 at 5%). Charitable deduction: PV of the remainder (typically 20-40% of funding at these terms [Est]).
- Substantiation file: trust instrument (using IRS sample forms), qualified appraisal for non-publicly-traded assets (Form 8283), annual Form 5227, trustee records.
- Risk tier: PLANNING (CORE when funded with marketable securities before a binding sale).
- IRS position / key cases / traps: Funding after a binding sale triggers assignment-of-income (Rev. Rul. 78-197 line of authority) [unverified at primary source: not fetched]; the CRT's 5%-of-corpus probability test (Rev. Rul. 77-374) [unverified at primary source: ruling not fetched]. Warning: the IRS now lists a CRAT-plus-commercial-annuity arrangement as a listed transaction effective July 9, 2026 (see Part E, "Other listed transactions"), and Reg. §1.643(a)-8 and Notice 2008-99 (sale of CRT interests) are also on the listed and transaction-of-interest pages; a CRT that follows the §664(b) tier rules is unaffected.
- Interactions: §1202 (QSBS gifted to a CRT), §453 (installment obligation contribution), §170(e), §4941 self-dealing. | OBBBA: §170 limits changed as below.
- Stack skill: gap (a single mention in tax-planning-meeting and ptet-salt-planning).

### Charitable contribution deduction — IRC §170 (OBBBA changes)
- Deducts gifts to qualified charities | Individuals (itemizers and, from 2026, non-itemizers) and corporations.
- 2026 limits: individuals get a deduction only above a floor: "exceeds 0.5 percent of the taxpayer's contribution base for the taxable year" (§170(b)(1)(I)); cash to public charities up to 60% of contribution base (§170(b)(1)(G)(i)); appreciated capital gain property to public charities 30% (§170(b)(1)(C)(i)); corporations: deduction only above 1% and up to 10% of taxable income (§170(b)(2)(A)(i)-(ii)); non-itemizers get "$1,000 ($2,000 in the case of a joint return)" for cash gifts, excluding DAF gifts (§170(p), §170(p)(2)). §68 as amended reduces itemized deductions of 37%-bracket taxpayers by "2/37" of the lesser of itemized deductions or the income above the bracket threshold (§68(a)). These apply to taxable years beginning after December 31, 2025 (P.L. 119-21 §70425(c), §70424(b), §70111(c)).
- Mechanics: Form 8283 for non-cash over $500, qualified appraisal over $5,000 (Reg. §1.170A-16) [unverified at primary source: reg text not fetched]; contemporaneous written acknowledgment for $250+ (§170(f)(8)) [unverified at primary source: not quoted]; 5-year carryover.
- Worked example: $100,000 cash gift by a 37%-bracket MFJ taxpayer with AGI $2,000,000 and itemized deductions under the 2/37 threshold. Floor = 0.5% x $2,000,000 = $10,000; deductible $90,000; the §68 reduction cuts the rate from 37% to 35% (2/37 reduction): $90,000 x 35% = $31,500, versus $37,000 before 2026. Cost of the new rules on this gift: $5,500.
- Substantiation file: acknowledgment letters, Form 8283, qualified appraisal for property above $5,000, donee Form 990 verification (Pub. 78 / TEOS).
- Risk tier: CORE.
- IRS position / key cases / traps: Bunching to exceed the floor and standard deduction is now more valuable; appreciated securities avoid gain and are limited to 30% of the contribution base.
- Interactions: §68, §199A (taxable income), §4966 DAFs, §664. | OBBBA §70425 (0.5% floor), §70426 (corporate 1% floor), §70424 (non-itemizer $1,000/$2,000), §70111 (§68 2/37).
- Stack skill: year-end-tax-close; tax-planning-meeting (check vs this entry); qbi-199a-planning

### Donor-advised funds and bunching — IRC §4966, §170
- Front-loads several years of charitable giving into a DAF to exceed the standard deduction and floor, then grants over time | Individuals and families (donor-advised funds are sponsoring-organization accounts).
- Limits: a 20% excise on taxable distributions by the sponsor (§4966(a)(1)) and 5% on managers (§4966(a)(2)); DAF contributions are not allowed in the non-itemizer deduction (§170(p)(2)); a qualified charitable distribution from an IRA cannot go to a DAF (§408(d)(8)(B)(i)). 2026 standard deduction for joint filers is $32,200 (Rev. Proc. 2025-32 §4.14).
- Mechanics: contribute appreciated securities to the DAF in the bunching year; take the deduction in that year subject to 30%/60% limits and the 0.5% floor; recommend grants later.
- Worked example (MFJ, assumed 24% marginal rate [Est]; AGI $250,000; other itemized deductions $12,000; $15,000 of annual giving). Without bunching: itemized $27,000 is below the $32,200 standard deduction each year. With bunching: give 3 years ($45,000) to a DAF in year 1; deductible = $45,000 - 0.5% floor ($1,250) = $43,750; itemized $55,750 vs $32,200 standard: extra deduction of $23,550; tax saved at 24% = $5,652 over the three years.
- Substantiation file: DAF contribution acknowledgment, security transfer records, grant history.
- Risk tier: CORE.
- IRS position / key cases / traps: Donors cannot receive benefits from DAF grants (e.g., pay pledges, event tickets); the DAF sponsor controls the funds.
- Interactions: §170(b) limits, §408(d)(8) QCD, §6115. | OBBBA §70424-70425 (floor and non-itemizer rules).
- Stack skill: gap.

### Private foundations — IRC §§4940-4945
- Family-controlled charitable vehicle with excise taxes for misuse | Individuals and families with large charitable intent.
- Limits: tax of "1.39 percent of the net investment income" (§4940(a)); self-dealing tax of "10 percent of the amount involved" (§4941(a)(1)); minimum investment return "5 percent of the excess" of assets over acquisition indebtedness (§4942(e)(1)); excess business holdings tax "10 percent of the value of such holdings" (§4943(a)(1)); jeopardizing investments (§4944) and taxable expenditures (§4945) [unverified at primary source: rates not quoted here].
- Mechanics: Form 1023 for recognition, annual Form 990-PF; qualifying distributions by the end of the following year.
- Worked example: Foundation with $5,000,000 of assets must distribute about 5% x $5,000,000 = $250,000 per year; net investment income $200,000 x 1.39% = $2,780 excise tax.
- Substantiation file: governing documents, board minutes, grant records, disqualified-person conflict log.
- Risk tier: CORE when run to the rules; AVOID for self-dealing (rent, loans, compensation to insiders).
- IRS position / key cases / traps: Self-dealing is per se (no fairness defense); contribution of closely held stock runs into the excess business holdings rule (§4943).
- Interactions: §170(b)(1)(B) limits (30% of contribution base for cash gifts to nonoperating foundations) [unverified at primary source: not quoted]. | OBBBA: none to §§4940-4945 (the OBBBA tiered excise on certain university endowments is outside scope).
- Stack skill: gap.

### Qualified charitable distributions — IRC §408(d)(8)
- Moves up to the annual QCD limit from an IRA to charity tax-free and counts toward required minimum distributions | IRA owners age 70½ or older.
- 2026 limits: up to $100,000 base excluded from gross income (§408(d)(8)(A)) as indexed to $111,000 for 2026 (Notice 2025-67); payment must be "made directly by the trustee to an organization described in section 170(b)(1)(A)" (§408(d)(8)(B)(i)) and cannot go to a DAF or §509(a)(3) organization (§408(d)(8)(B)(i)).
- Mechanics: trustee check payable to the charity; reported on Form 1099-R/1040 line "QCD" [unverified at primary source: form line not checked].
- Worked example: IRA owner age 73 with a $60,000 RMD and $20,000 of annual giving; a $20,000 QCD excludes $20,000 from income; at an assumed 24% bracket, tax saved $4,800 (and no charitable floor or itemizing needed).
- Substantiation file: custodian QCD records, charity acknowledgment.
- Risk tier: CORE.
- IRS position / key cases / traps: Distribution must be direct; a check delivered to the donor is not a QCD.
- Interactions: RMD satisfaction, §170 (no deduction for the QCD amount), IRMAA/Medicare premium effects. | OBBBA: none.
- Stack skill: retirement-plan-tax-design (check vs this entry)

### Section 529 plans — IRC §529
- Tax-free growth for education savings; superfunding via five-year gift election | Donors and beneficiaries.
- Limits: contributions are completed gifts that are not future interests (§529(c)(2)(A)); donors can elect to spread contributions above the annual exclusion "ratably over the 5-year" period (§529(c)(2)(B)); 5 x $19,000 = $95,000 per donor in 2026. OBBBA raised the K-12 distribution cap to "not more than $20,000 in expenses described in subsection (c)(7)" (§529(e)(3)(A)), effective for taxable years beginning after December 31, 2025 (P.L. 119-21 §70413(b)(2)), and expanded the K-12 expenses definition for distributions after July 4, 2025 (§70413(a)(2)); credentialing expenses were added by §70414 for distributions after July 4, 2025.
- Mechanics: state plan accounts; Form 1099-Q for distributions; Form 709 to elect five-year spreading.
- Worked example: Grandparents contribute $95,000 in 2026 to a 529 and elect five-year spreading on Form 709: $95,000 leaves the estate immediately; at 40% potential estate tax $38,000 avoided.
- Substantiation file: 529 statements, Form 709 election, expense receipts for qualified distributions.
- Risk tier: CORE.
- IRS position / key cases / traps: Non-qualified distributions pay tax and a 10% additional tax on earnings (§529(c)(6)) [unverified at primary source: not quoted].
- Interactions: §2503(b), §530A, §529A (ABLE). | OBBBA §70413, §70414, §70117 (ABLE contributions).
- Stack skill: gap.

### Trump accounts — IRC §530A (OBBBA new)
- IRA-like account for minors with a $5,000 annual contribution cap | Children (account beneficiaries) with parents, relatives and employers contributing.
- Limits: the aggregate of contributions for a calendar year before the beneficiary turns 18 "shall not exceed $5,000" (§530A(c)(2)(A)), indexed for taxable years after 2027 (§530A(c)(2)(C)); "No deduction shall be allowed under section 219" (§530A(c)(1)); "no distribution shall be allowed before the first day of the calendar year in which the account beneficiary attains age 18" (§530A(d)(1)); applies to taxable years beginning after December 31, 2025 (P.L. 119-21 §70204(e)). The federal pilot program deposit for qualifying births and the employer contribution exclusion under §128 are in the same section of the Act [unverified at primary source: §6434 and §128 text not quoted here].
- Mechanics: elect on Form 4547 [unverified at primary source: form not fetched]; trustee must be a bank or approved entity; invests in index funds (eligible investment definition in §530A).
- Worked example: Parents contribute $5,000 per year for 18 years at an assumed 7% growth [Est]: about $5,000 x 34.0 (annuity factor) = $170,000 pre-tax (tax treatment follows traditional IRA rules at distribution).
- Substantiation file: custodian statements, election form, contribution tracking vs the $5,000 cap.
- Risk tier: CORE.
- IRS position / key cases / traps: Excess contributions are taxed under §530A rules; employer contributions are in the exempt category (§530A(c)(2)(B)) [unverified at primary source: not quoted].
- Interactions: §219/§408 IRA rules, §529. | OBBBA §70204 (new).
- Stack skill: gap.

## Part E. Anti-abuse and AVOID list

Reading guide: entries here are guardrails, not planning tools. Any strategy in Parts A-D that touches a listed transaction, transaction of interest or Dirty Dozen scheme below drops to AVOID regardless of its tier above. Source for the listings: the irs.gov Listed transactions page and Transactions of interest page as fetched 2026-12-08 (page dates Aug 2026), the Dirty Dozen page (updated 2026-03-09), the Federal Register, and OLRC Title 26 release point 119-154.

### Economic substance doctrine and the strict-liability penalty — IRC §7701(o), §6662(b)(6), (i), §6664(c)(2)
- Codified two-prong test; transactions that fail it lose the tax benefit and draw a 20% or 40% penalty with no reasonable-cause defense | Every taxpayer; most acute for structured and tax-motivated deals.
- Limits: a transaction has economic substance "only if" (A) "the transaction changes in a meaningful way (apart from Federal income tax effects) the taxpayer's economic position, and" (B) "the taxpayer has a substantial purpose (apart from Federal income tax effects) for entering into such transaction" (§7701(o)(1)). Profit potential counts "only if the present value of the reasonably expected pre-tax profit from the transaction is substantial in relation to the present value of the expected net tax benefits" (§7701(o)(2)(A)); "Fees and other transaction expenses shall be taken into account as expenses in determining pre-tax profit" (§7701(o)(2)(B)). The codification applies only where the doctrine is relevant: "The determination of whether the economic substance doctrine is relevant to a transaction shall be made in the same manner as if this subsection had never been enacted." (§7701(o)(5)(C)); "The term 'transaction' includes a series of transactions." (§7701(o)(5)(D)). Penalty: 20% base (§6662(a)); trigger is "Any disallowance of claimed tax benefits by reason of a transaction lacking economic substance (within the meaning of section 7701(o)) or failing to meet the requirements of any similar rule of law." (§6662(b)(6)); the rate becomes 40% for a "nondisclosed noneconomic substance transaction", meaning facts "not adequately disclosed in the return nor in a statement attached to the return" (§6662(i)(1)-(2)); an amended return filed after first IRS contact does not cure ("In no event shall any amendment or supplement to a return of tax be taken into account", §6662(i)(3)). Reasonable cause is unavailable: "Paragraph (1) shall not apply to any portion of an underpayment which is attributable to one or more transactions described in section 6662(b)(6)" (§6664(c)(2)).
- Mechanics: document (1) the pre-tax economic change, (2) the non-tax purpose in contemporaneous board or manager minutes, (3) a pre-tax profit model net of fees; if a position is still close, disclose on Form 8275 or the return to keep the rate at 20% [unverified at primary source: Form 8275 instructions not fetched].
- Worked example: A transaction disallowed with $500,000 of tax at issue: disclosed = $100,000 penalty (20%); nondisclosed = $200,000 (40%); interest runs from the original due date in both cases; no reasonable-cause or advice-of-counsel defense is available.
- Substantiation file: business-purpose memo dated before closing; pre-tax profit model including fees and foreign taxes; non-tax alternatives considered; engagement letter and fee schedule.
- Risk tier: n/a (doctrine); PLANNING only where non-tax purpose is documented; AVOID for any structure whose only return is the tax benefit.
- IRS position / key cases / traps: Courts split on the "flexible" versus "conjunctive" tests pre-codification, and §7701(o) now makes the test conjunctive. Representative authorities: Gregory v. Helvering, 293 U.S. 465 (1935); Frank Lyon Co. v. United States, 435 U.S. 561 (1978); Southgate Master Fund v. United States, 659 F.3d 466 (5th Cir. 2011) [unverified at primary source: opinions not fetched; secondary literature only establishes the doctrine exists]. Strict-liability treatment also applies to "any similar rule of law" (for example, substance over form), so the 40% exposure is not limited to §7701(o) itself.
- Interactions: §6662A (reportable transactions), §6707A, §6501(c)(10), §6751(b) supervisory approval for penalties [unverified at primary source: §6751 not quoted].
- Stack skill: gap (no skill covers disclosure and penalty exposure).

### Reportable-transaction disclosure and penalties — IRC §§6011, 6707A, 6662A, 6501(c)(10), 6707, 6708
- Mandatory Form 8886 disclosure of listed transactions and transactions of interest; large penalties that apply even if the deduction is later allowed | Participants (taxpayers) and material advisors.
- Limits (participants): the §6707A penalty is "75 percent of the decrease in tax shown on the return as a result of such transaction" (§6707A(b)(1)), capped at "$200,000 ($100,000 in the case of a natural person)" for a listed transaction (§6707A(b)(2)(A)) and "$50,000 ($10,000 in the case of a natural person)" for any other reportable transaction (§6707A(b)(2)(B)); the floor is "$10,000 ($5,000 in the case of a natural person)" (§6707A(b)(3)). The Commissioner may rescind only for non-listed transactions (§6707A(d)(1)(A): "the violation is with respect to a reportable transaction other than a listed transaction"). A "listed transaction" is "a reportable transaction which is the same as, or substantially similar to, a transaction specifically identified by the Secretary as a tax avoidance transaction for purposes of section 6011." (§6707A(c)(2)). The separate §6662A accuracy penalty is 20% of the reportable transaction understatement (§6662A(a)), raised to 30% when disclosure was not made (§6662A(c)). Limitations: for an undisclosed listed transaction "the time for assessment of any tax imposed by this title with respect to such transaction shall not expire before the date which is 1 year after the earlier of" the date the information is furnished or the date a material advisor furnishes the list (§6501(c)(10)). Material advisors: $50,000 per failure (§6707(b)(1)), and for a listed transaction "the greater of" $200,000 or 50% of gross income from the advice (§6707(b)(2)); the investor-list penalty is "$10,000 for each day of such failure after such 20th day" (§6708(a)(1)).
- Mechanics: Reg. §1.6011-4(b)(2) defines a listed transaction as one that "is the same as or substantially similar to one of the types of transactions that the Internal Revenue Service (IRS) has determined to be a tax avoidance transaction"; the term "transaction" "includes any series of steps carried out as part of a plan" (Reg. §1.6011-4(b)(1)). File Form 8886 with the return for each year of participation and send a separate copy of the initial-year Form 8886 to OTSA (address on the irs.gov listed-transactions page).
- Worked example: Natural person claims a $1,000,000 tax decrease from a listed transaction and does not file Form 8886: §6707A penalty = lesser of 75% x $1,000,000 and the $100,000 cap = $100,000; plus §6662A at 30% of the understatement if the deduction is disallowed ($300,000 on a $1,000,000 understatement); plus the assessment period stays open for the listed transaction (§6501(c)(10)).
- Substantiation file: Form 8886 copies (return and OTSA), material-advisor disclosure number (Form 8918 reference), engagement letters showing who is the material advisor [unverified at primary source: Form 8918 not fetched].
- Risk tier: n/a (compliance); any listed-transaction participation = AVOID.
- IRS position / key cases / traps: The penalty is computed on the tax decrease, not on whether the position wins; non-listed transactions can be rescinded but listed ones cannot be. CIC Services, LLC v. IRS, 593 U.S. 209 (2021) (pre-enforcement challenge to a reporting notice not barred by the Anti-Injunction Act) [unverified at primary source: opinion not fetched].
- Interactions: §7701(o), §6676, §6694, Circular 230 §10.34 [unverified at primary source: not fetched].
- Stack skill: gap.

### Syndicated conservation easements — IRC §170(h)(7), §6662(b)(10), §6501(c)(10); Notice 2017-10
- Investors in a pass-through that holds land receive an inflated easement deduction several times their investment | Investors, promoters, appraisers; listed transaction.
- Limits: a partnership's contribution "shall not be treated as a qualified conservation contribution for purposes of this section if the amount of such contribution exceeds 2.5 times the sum of each partner's relevant basis in such partnership." (§170(h)(7)(A)). Exceptions: made "at least 3 years after the latest of" the relevant acquisition dates (§170(h)(7)(C)); family partnerships where "substantially all of the partnership interests in such partnership are held, directly or indirectly, by an individual and members of the family of such individual" (§170(h)(7)(D)(i)); and contributions "the conservation purpose of which is the preservation of any building which is a certified historic structure" (§170(h)(7)(E)). Penalties: "Any disallowance of a deduction by reason of section 170(h)(7)" is a §6662 item (§6662(b)(10)); the rate is 40% (§6662(h)(2)(D): "any disallowance of a deduction described in subsection (b)(10)"); no reasonable-cause defense (§6664(c)(2)). Congress deemed such a disallowed contribution a listed transaction "as a transaction specifically identified by the Secretary as a tax avoidance transaction for purposes of section 6011 of such Code." (Pub. L. 117-328, div. T, §605(a)(3), note to §170). Notice 2017-10 describes promotional materials offering a deduction "that equals or exceeds an amount that is two and one-half times the amount of the investor's investment" and identifies "Transactions entered into on or after January 1, 2010" as "listed transactions" effective December 23, 2016. The irs.gov Listed transactions page continues to list "Notice 2017-10 - Syndicated Conservation Easement Transactions", and the 2026 Dirty Dozen item 9 names "inflated appraisals of donated property using syndicated conservation easements or art."
- Mechanics: legitimate individual easements (a single owner, qualified appraisal, baseline report, recorded deed, perpetual protection) are outside this entry; the AVOID tier applies to syndicated pass-through offerings marketed on a deduction-to-investment multiple.
- Worked example: Investors contribute $200,000 to a partnership and receive a $600,000 allocated deduction (3.0x, above the 2.5x ceiling): federal benefit at 37% = $222,000. If disallowed under §170(h)(7): tax of $222,000 + 40% penalty of $88,800 = $310,800 plus interest, against a $200,000 outlay, with no reasonable-cause defense and an open statute of limitations unless Form 8886 was filed.
- Substantiation file (for a legitimate single-owner easement): qualified appraisal, baseline documentation, recorded deed, mortgage subordination, Form 8283.
- Risk tier: AVOID (syndicated); AGGRESSIVE for any pass-through easement outside the (h)(7) exceptions; PLANNING for a single-owner or family-held easement.
- IRS position / key cases / traps: Litigation has attacked the procedure and the valuation rules rather than the idea that inflated easements are abusive: the Tax Court held Notice 2017-10 procedurally invalid under the APA (Green Valley Investors, LLC v. Commissioner, 159 T.C. 80 (2022)); the Eleventh Circuit invalidated the extinguishment-proceeds regulation (Hewitt v. Commissioner, 21 F.4th 1336 (11th Cir. 2021)) while the Sixth Circuit upheld it (Oakbrook Land Holdings, LLC v. Commissioner, 28 F.4th 700 (6th Cir. 2022)); Mann Construction, Inc. v. United States, 27 F.4th 1138 (6th Cir. 2022), concerned a different notice (Notice 2007-83, the life-insurance welfare-benefit listing above). Statutory §170(h)(7) applies independently of Notice 2017-10 for contributions after December 29, 2022 [unverified at primary source: opinions not fetched; case holdings come from secondary literature and must be confirmed before reliance; the effective-date rule is in the Pub. L. 117-328 §605(c) note to §170].
- Interactions: §170(f)(11) qualified appraisal, §6662(e)-(h) valuation penalties, §6676 erroneous refund claims [unverified at primary source: not quoted].
- Stack skill: gap.

### Micro-captive insurance — IRC §831(b), §6011; T.D. 10029 (90 FR 3534); Notice 2016-66
- Related-party insurance company electing to be taxed only on investment income to deduct premiums on the operating side | Closely held operating businesses and their advisors.
- Limits: the §831(b) election requires "the net written premiums (or, if greater, direct written premiums) for the taxable year do not exceed $2,200,000," (§831(b)(2)(A)(i)) and diversification, including "no more than 20 percent of the net written premiums (or, if greater, direct written premiums) of such company for the taxable year is attributable to any one policyholder" (§831(b)(2)(B)). Final regulations T.D. 10029, 90 FR 3534 (Jan. 14, 2025), "Micro-Captive Listed Transactions and Micro-Captive Transactions of Interest" (added Reg. §§1.6011-10 and 1.6011-11), state "These regulations are effective on January 14, 2025." A Captive "elects under section 831(b) of the Internal Revenue Code (Code) to include in taxable income only taxable investment income". The listed transaction applies where the captive provides financing back to the insured side (financing factor) or where the loss ratio is "less than 30 percent" over "the most recent ten taxable years" (Reg. §1.6011-10(b)(2)(ii), (c)(2)); the transaction of interest threshold is a loss ratio "less than 60 percent", computed over the most recent ten years or all years if fewer, plus the same financing prong (Reg. §1.6011-11(b)(2)(ii), (c)). Notice 2016-66 is the earlier transaction of interest describing contracts "that the parties treat as insurance contracts". Notice 2025-24 is penalty relief: per the IRS page, "The IRS waives penalties for late disclosure filings" made by July 31, 2025. The IRS also runs a "Micro-captive insurance campaign" (LB&I active campaigns page).
- Mechanics: legitimate small-captive insurance requires real risk distribution, arm's-length actuarial premiums, claims history, and no loan-backs; filing is Form 8886 for participants.
- Worked example: Operating company pays $1,500,000 a year of premium to a related micro-captive; deduction at 21% = $315,000 per year. If the captive's 10-year loss ratio is under 30%, the arrangement is a listed transaction: a corporation faces up to $200,000 per year under §6707A(b)(2)(A) for non-disclosure, 30% of the $315,000 understatement ($94,500) under §6662A(c), and an open limitations period (§6501(c)(10)); a disallowance on economic-substance grounds can instead draw the 40% rate of §6662(i) if undisclosed (the coordination rules in §6662A(e) limit stacking of §6662 and §6662A penalties on the same understatement).
- Substantiation file: actuarial feasibility study and premium pricing, claims-paying history, risk-distribution evidence (policyholder pool, third-party risk share), captive financials, absence of loans back to the insured or owners.
- Risk tier: AVOID where the loss ratio is under 30% over ten years or financing is provided back; AGGRESSIVE otherwise (transaction of interest below 60%); PLANNING only for a captive with real third-party risk distribution and a documented claims record.
- IRS position / key cases / traps: Tax Court cases disallowing micro-captive deductions include Avrahami v. Commissioner, 149 T.C. 144 (2017), Caylor Land & Development v. Commissioner, T.C. Memo. 2021-30, and Reserve Mechanical Corp. v. Commissioner, T.C. Memo. 2018-86 (aff'd 10th Cir. 2022) [unverified at primary source: opinions not fetched; secondary literature only establishes that these cases exist]. Ten-year computation means a young captive "cannot have a Listed Transaction Loss Ratio Computation Period", but the transaction-of-interest test still applies.
- Interactions: §816 insurance company status, §162 premium deductions, §7701(o), §6707A, estate planning when the captive is owned by family trusts (§2036).
- Stack skill: gap.

### Other listed transactions and transactions of interest relevant to this atlas
- The IRS lists these items on its Listed transactions and Transactions of interest pages; any marketed strategy resembling them is AVOID until the facts are mapped | Taxpayers, material advisors, return preparers.
- Listed transactions (irs.gov Listed transactions page, fetched 2026-12-08): "Treasury Regulation § 1.643(a)-8 – Certain Distributions from Charitable Remainder Trusts"; "Notice 2003-22 - Offshore Deferred Compensation Arrangements"; "Notice 2004-8 - Abusive Roth IRA Transactions"; "Notice 2004-30 - S Corporation Tax Shelter Involving Shifting Income to Tax Exempt Organization"; "Notice 2007-83 - Abusive Trust Arrangements Utilizing Cash Value Life Insurance Policies Purportedly to Provide Welfare Benefits"; "Notice 2015-73 - Basket Option Contracts"; and Notice 2017-10 (above). The page also carries "This notice identifies certain Charitable Remainder Annuity Trust (CRAT) arrangements as Listed Transactions effective July 9, 2026." and "Legitimate CRATs that properly apply the §664(b) distribution-tier rules are not affected by the listed transaction designation." The page displays the number as "Notice 2026-13851"; that string looks like a Federal Register document number rather than an IRB notice number, so confirm the notice number against the Internal Revenue Bulletin before citing [unverified at primary source: notice text not fetched; only the irs.gov page summary was read].
- Transactions of interest (irs.gov Transactions of interest page): "Potential for Avoidance of Tax Through Sale of Charitable Remainder Trust Interests" (Notice 2008-99); "This transaction uses a grantor trust, and the purported termination and subsequent re-creation of the trust's grantor trust status" (Notice 2007-73); "Contribution of Successor Member Interest" (Notice 2007-72); basket contracts (Notice 2015-74); and the micro-captive notice (Notice 2016-66). A transaction of interest is "a transaction that the IRS and the Treasury Department believe is a transaction that has the potential for tax avoidance or evasion".
- Dirty Dozen 2026 (IR-2026-30, March 5, 2026, the latest list as of this atlas): item 6 "Abusive undistributed long-term capital gains claims." (Form 2439 claims); item 9 non-cash charitable schemes including inflated easement and art appraisals; item 4 "Misleading tax advice on social media."; the remaining items are phishing, impersonation, fake charities, ghost preparers, overstated-withholding schemes and OIC mills.
- Malta and other foreign "pension" structures: marketed to US owners as a way to move business income or appreciated assets into a foreign personal retirement scheme and take distributions at a claimed treaty-favored or tax-free rate; the foreign-trust and foreign-account reporting rules (Forms 3520, 3520-A, 8938 and FBAR) would be in play, and the IRS has challenged such structures in examinations as reported in secondary literature [unverified at primary source: no irs.gov page for a Malta-specific listing was found at the hosts reachable on 2026-12-08; secondary literature only establishes that the strategy is marketed].
- Monetized installment sales: sale to an intermediary who pays the seller a loan in the sales-year in an effort to defer gain under §453 while receiving cash; the IRS position, as reported in secondary literature, is that the seller has in substance received the sale proceeds through the intermediary's loan, so deferral under §453 is denied [unverified at primary source: the Listed transactions and Transactions of interest pages fetched 2026-12-08 do not list it; no Chief Counsel text was fetched; secondary literature only]. See the §453, §453A entries in Part A for the statute-explicit installment-sale rules.
- Worked example (CRAT listed transaction) [Est]: a CRAT funded with $2,000,000 of stock having $200,000 basis sells it and buys a commercial annuity; the beneficiary reports annuity payments under §72 rather than the §664(b) tiers, deferring or avoiding the $1,800,000 of embedded gain: at 23.8% that is $428,400 of tax the structure tries not to report, and from July 9, 2026 the IRS treats the pattern as a listed transaction [unverified at primary source: transaction description is the irs.gov page summary only].
- Risk tier: AVOID for every item above.
- IRS position / key cases / traps: The §6707A cap depends on "listed" status; a transaction of interest is capped at the non-listed amount. Check Notice 2025-24 and any later waiver before assuming penalties apply.
- Interactions: Part D CRT entry, §453 entries, §2036 entries, QSBS entries.
- Stack skill: gap.

### Substance over form and the step transaction doctrine — Reg. §1.701-2, Reg. §1.6011-4(b)(1), §7701(o)
- Common-law rules that collapse formally separate steps into one integrated transaction or recharacterize form to match economics | Anyone doing multi-step exits (F-reorg then sale, installment sale to IDGT, contribute-then-sell to a CRT or DAF).
- Limits: the partnership anti-abuse regulation states that "The partnership must be bona fide and each partnership transaction or series of related transactions (individually or collectively, the transaction) must be entered into for a substantial business purpose." (Reg. §1.701-2(a)(1)) and "The form of each partnership transaction must be respected under substance over form principles." (Reg. §1.701-2(a)(2)). For disclosure, a "transaction" "includes any series of steps carried out as part of a plan" (Reg. §1.6011-4(b)(1)); for §7701(o), "The term 'transaction' includes a series of transactions." (§7701(o)(5)(D)). The common-law tests are the binding commitment test, the mutual interdependence test and the end result test.
- Mechanics: sequence steps so each has independent economic effect and genuine risk, separate steps by real time and risk where the law allows (for example, seasoning a gift before a sale), and record the independent business reason for each step.
- Worked example: A founder gifts QSBS to a non-grantor trust on Monday and the trust sells under a binding purchase agreement on Tuesday. Under assignment-of-income principles the gain is likely taxed to the founder: $5,000,000 gain x 23.8% = $1,190,000 of tax that was meant to shift to the trust, plus a §6662 accuracy penalty of 20% ($238,000) if the position is disallowed; a gift completed before a bona fide, non-binding sale process avoids the collapse.
- Substantiation file: step plan with dates; evidence that each step could have failed (market risk, no binding commitment); counsel memos kept privileged.
- Risk tier: PLANNING (sequencing discipline) / AGGRESSIVE (compressed steps).
- IRS position / key cases / traps: Authorities: Commissioner v. Court Holding Co., 324 U.S. 331 (1945); Minnesota Tea Co. v. Helvering, 302 U.S. 609 (1938); Penrod v. Commissioner, 88 T.C. 1415 (1987); McDonald's Restaurants of Illinois, Inc. v. Commissioner, 688 F.2d 520 (7th Cir. 1982); Rev. Rul. 78-197 (assignment of income on a pre-sale CRT funding) [unverified at primary source: no opinions or rulings fetched; the doctrines are established by secondary literature only].
- Interactions: §7701(o), §6662(b)(6), §269, §482, §1001 (F-reorg and §338(h)(10) entries in Part A).
- Stack skill: gap.

### Employee retention credit (closed) — IRC §3134 and OBBBA §70605
- COVID-era payroll credit now closed to new claims, with enforcement penalties for promoters | Employers who claimed or were pitched the credit; "ERC mill" promoters.
- Limits: OBBBA §70605(d) provides that no credit or refund may be allowed after enactment "unless a claim for such credit or refund was filed by the taxpayer on or before January 31, 2024" (OBBBA §70605(d), notwithstanding §6511). The assessment period for credits claimed is extended: it "shall not expire before the date that is 6 years after the latest of" the listed dates (OBBBA §70605(e), amending §3134(l)). A COVID-ERTC promoter that fails due-diligence requirements "shall pay a penalty of $1,000 for each such failure." (OBBBA §70605(a)(1)).
- Mechanics: employers who filed by Jan 31, 2024 remain subject to examination for six years; employers who have unfiled claims cannot now file; amended claims for amounts already claimed should be reviewed against the withdrawal and settlement programs [unverified at primary source: IRS ERC withdrawal and voluntary disclosure program pages not fetched].
- Worked example: An employer claimed $400,000 of ERC on a Form 941-X filed in 2023 and received the refund; with the 6-year period running from the later of the return due date and the claim, the IRS can assess in 2029 or later; repayment of an invalid claim = $400,000 plus interest, and in the 20% accuracy-penalty case $80,000 more.
- Substantiation file: gross-receipts-decline or government-order evidence by quarter, Form 941-X copies, controlled-group analysis, written promoter engagement.
- Risk tier: AVOID for any new or late claim (barred); AGGRESSIVE for filed claims with unsupported eligibility.
- IRS position / key cases / traps: The IRS placed ERC claims on the Dirty Dozen in earlier years and ran a withdrawal program [unverified at primary source: those releases not fetched; the 2026 list fetched here does not include ERC].
- Interactions: §6501, §6676, §6694, controlled groups (§52(a)/(b)), PPP forgiveness double dipping [unverified at primary source: not quoted].
- Stack skill: gap.

## Strategy literature map

Scope: marketed strategies in the capital and exit, entity, international, wealth and anti-abuse domains. Operations and compensation strategies (hire your kids, Augusta rule, cost segregation with the STR loophole, PTET, cash balance plus 401(k), solo 401(k), accountable plans, reasonable compensation, R&D, ICHRA and the rest) are mapped in building-blocks-operations-comp.md and are not repeated. "Est." marks an author estimate of the point at which the strategy usually justifies its cost; it is not a legal threshold. A tier of AVOID overrides any other column. Secondary literature establishes only that these strategies are marketed.

| Strategy | Code sections | Risk tier | When worth it (est. USD materiality threshold) |
|---|---|---|---|
| QSBS exclusion with planned issuance dates | §1202, §1045, §1244 | CORE | Expected gain above about $1,000,000 (Est.); the per-issuer cap is the greater of $15,000,000 or 10x basis (Part A entry); founders should paper original issuance and the 3/4/5-year tiers |
| QSBS stacking with non-grantor trusts | §1202(b), §1202(h), §643(f), §§671-679 | AGGRESSIVE | Expected gain well above the per-taxpayer cap, roughly $15,000,000 or more (Est.); each trust must be a separate taxpayer, and §643(f) aggregates trusts with the same grantor and beneficiaries when "a principal purpose of such trusts is the avoidance of the tax imposed by this chapter"; a gift transferee takes the donor's holding period (§1202(h)(1)) |
| QSBS rollover into new QSBS | §1045 | CORE | Gain above about $250,000 (Est.) from stock held 6+ months and a replacement purchase within 60 days |
| Section 1244 ordinary loss on founder stock | §1244 | CORE | Founder capital at risk above about $100,000 (Est.) in a first-time issuer |
| Installment sale of a business or appreciated asset | §453, §453A, §453B | CORE | Gain above about $1,000,000 (Est.) with payments over two or more years; §453A interest charge applies above $5,000,000 of obligations |
| Installment sale to an IDGT | §§671-679, §1001, §2036, Rev. Rul. 85-13 | PLANNING | Assets above about $3,000,000 (Est.) with high expected growth and unused exemption; Rev. Rul. 85-13 treats a sale to a grantor trust as a non-event for income tax |
| Monetized installment sale | §453, §453A | AVOID | No threshold; see Part E. Not on the IRS listed-transaction page fetched 2026-12-08, but the position has been challenged [unverified at primary source: secondary literature only] |
| 1031 exchange, including DST replacement property | §1031, §1250, §1014 | PLANNING | Deferred gain above about $250,000 (Est.) and real property only (§1031(a)(1): "real property held for productive use in a trade or business or for investment"); DST interests qualify only under IRS guidance [unverified at primary source: Rev. Rul. 2004-86 not fetched]; §1014 basis step-up at death eliminates the deferred gain |
| Opportunity Zone (OZ 1.0 and OZ 2.0) | §1400Z-1, §1400Z-2 | PLANNING | Eligible gain above about $500,000 (Est.) and a 10-year hold; OZ 2.0 rolling designation under OBBBA §70421 |
| CRT for exit (CRUT or CRAT) | §664, §170, §4941 | PLANNING | Appreciated asset above about $2,000,000 (Est.) before a binding sale and a real charitable intent; CRAT-plus-annuity pattern is AVOID (listed from July 9, 2026) |
| F-reorganization step-up and §338(h)(10) sale | §368(a)(1)(F), §338(h)(10), §336(e), §1060 | PLANNING | Purchase price above about $5,000,000 (Est.) for an S corporation with a buyer who will pay for basis |
| Purchase price allocation and personal goodwill | §1060, §197, §1239, §1221 | PLANNING | Deal value above about $2,000,000 (Est.) and a documented separate owner relationship; recapture and §1239 ordinary income narrow the benefit |
| Profits interests for key people | Rev. Proc. 93-27, Rev. Proc. 2001-43, §83, §721 | CORE | Partnership value expected to grow by $1,000,000 or more (Est.); Rev. Proc. 93-27 [unverified at primary source: PDF not retrievable; Rev. Proc. 2001-43 text restating it was read] |
| Carried-interest planning | §1061, Reg. §1.1061-3 | PLANNING | Promote or carry above about $500,000 per year (Est.); three-year holding period |
| §754 election and §743(b) basis step-up | §743(b), §754, §755 | PLANNING | Inside-basis gap above about $250,000 (Est.) on a purchased interest |
| Disguised-sale and debt-financed distribution planning | §707(a)(2), Reg. §1.707-3, Reg. §1.752 | PLANNING | Contributions with leveraged distributions above about $500,000 (Est.); OBBBA §70602 rewrote §707(a)(2) to apply "Except as provided by the Secretary" for services and transfers after July 4, 2025 |
| Management company and entity stacking | §482, §269, §267, §61 | AGGRESSIVE | Related pass-through income above about $500,000 (Est.) with real services, arm's-length fees and separate books; no federal rate benefit by itself |
| Captive insurance (§831(b) micro-captive) | §831(b), T.D. 10029, Notice 2016-66, §§6707A, 6662A | AGGRESSIVE; AVOID if listed | Premium above about $500,000 (Est.) and genuine risk distribution; AVOID if the 10-year loss ratio is under 30% or financing flows back (Part E) |
| IC-DISC | §§991-997, §1(h)(11) | PLANNING | Qualified export receipts above about $2,000,000 and export net income above about $500,000 (Est.); dividend taxed at the qualified-dividend rate [Est] |
| FDDEI (formerly FDII) planning | §250, OBBBA §70321, §70322 | CORE | C corporation with foreign-use sales above about $1,000,000 (Est.) |
| NCTI (formerly GILTI) and §960 planning | §951A, §960, §962 | PLANNING | CFC tested income above about $250,000 (Est.); individual owners can test a §962 election ("in the case of a United States shareholder who is an individual and who elects to have the provisions of this section apply for the taxable year") |
| Foreign dividends deduction (§245A) repatriation | §245A | CORE | Foreign subsidiary earnings above about $1,000,000 (Est.) available for repatriation |
| BEAT management | §59A, OBBBA §70331 | CORE (large groups) | Groups at or above the $500,000,000 gross receipts test (Part C entry); not relevant below it |
| Malta and foreign "pension" plans | §§402, 404, 6038D, 6048, 6038 | AVOID | No threshold; see Part E [unverified at primary source: secondary literature only] |
| Annual exclusion gifts and 529 superfunding | §2503(b), §529 | CORE | Taxable estate within reach of the $15,000,000 exemption (Est. threshold: net worth above about $10,000,000); $19,000 per donee for 2026 |
| Lifetime exemption use through a SLAT | §2010, §2523, §2036 | PLANNING | Couple with net worth above about $20,000,000 (Est.) using exemption before the next law change; §2523(a) gift-to-spouse deduction is the funding mechanic and the spouse-beneficiary design must avoid reciprocal-trust and §2036 problems |
| GRAT rolling | §2702, §2036, §7520 | PLANNING | Assets above about $2,000,000 (Est.) with volatile growth and a short term; works when growth exceeds the §7520 rate |
| Intra-family loans and the AFR | §7872, §1274(d), §7520 | PLANNING | Loan above about $1,000,000 (Est.) to a family trust or child |
| Family limited partnership and valuation discounts | §2704, §2036, §2512 | AGGRESSIVE | Closely held assets above about $5,000,000 (Est.) with a bona fide non-tax purpose; §2036 inclusion is the main trap |
| Dynasty trust and GST exemption allocation | §2631, §2642, §2010 | PLANNING | Funding above about $5,000,000 (Est.); GST exemption of the same basic amount |
| ILIT and estate liquidity | §2042, §2035 | PLANNING | Life insurance above about $1,000,000 (Est.) in an estate near or above the exemption; three-year rule under §2035 |
| DAF bunching and appreciated-stock gifts | §170, §4966, OBBBA §70425 | CORE | Annual giving above about $20,000 (Est.); the 0.5% contribution-base floor raises the value of bunching |
| Qualified charitable distributions | §408(d)(8) | CORE | IRA owners 70½ or older giving above about $5,000 per year (Est.) |
| Private foundation | §§4940-4945, §170(b)(1)(F) | PLANNING | Annual giving above about $1,000,000 (Est.) and appetite for compliance cost |
| Individual conservation easement | §170(h) | PLANNING | Land with a documented appraised easement value above about $250,000 (Est.) and a perpetual conservation purpose |
| Syndicated conservation easement | §170(h)(7), Notice 2017-10, §6662(b)(10) | AVOID | No threshold; deduction above 2.5x partner basis is disallowed (Part E) |
| Trump accounts for children | §530A, OBBBA §70204 | CORE | Any child with a US family able to contribute up to $5,000 per year |
| Estate tax deferral and special-use valuation | §6166, §2032A | PLANNING | Closely held business or farm above about $2,000,000 (Est.) of estate value in a taxable estate |
| Step-transaction and sequencing discipline for multi-step exits | Reg. §1.701-2, §7701(o), Reg. §1.6011-4 | PLANNING | Any multi-step exit above about $1,000,000 (Est.); see Part E |
| ERC late claims and "ERC mills" | §3134, OBBBA §70605 | AVOID | Closed to new claims after January 31, 2024 (OBBBA §70605(d)); no threshold |
