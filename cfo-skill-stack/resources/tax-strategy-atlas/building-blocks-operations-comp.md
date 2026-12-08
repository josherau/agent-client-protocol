# Tax strategy atlas — operations, compensation, benefits and credits (building blocks)

Scope: US federal. Current as of December 2026, after P.L. 119-21 ("OBBBA"). Code text is U.S. Code release point 119-154 (through P.L. 119-154, 2026-12-02); 2026 dollar amounts come from Rev. Proc. 2025-32 and Notice 2025-67 unless another source is named. This is a planning reference for a CFO stack, not tax advice for any taxpayer.

Conventions used in every entry:
- Verbatim quotes (40 words or fewer) for each cited figure are logged in `_work/claims-1.jsonl` (keys: entry, claim, status, primary_cite, quote). A claim with no quote there carries the tag `[unverified at primary source: ...]` in the text.
- Dollar worked examples are arithmetic illustrations. The marginal rate is stated in each one. Where I use 37%, that is the top individual rate, which remains in effect under OBBBA (Rev. Proc. 2025-32 §2.01). Where I use 21%, that is the §11(b) C corporation rate.
- Case citations are listed so the reader can pull them. Court opinion text was not reachable from this environment (ustaxcourt.gov and courtlistener.com did not respond), so every case is tagged unverified.
- Risk tiers: CORE (routine, statute-explicit), PLANNING (legitimate, needs facts and documentation), AGGRESSIVE (litigated or contested positions), AVOID (listed transaction, transaction of interest, Dirty Dozen, or abusive).
- Stack skill names refer to folders under `skills/`. "gap" means no skill executes it.

---

## Part 1. Deductions and timing

### Ordinary and necessary business expenses — IRC §162
- **What it does:** Allows a deduction for ordinary and necessary expenses paid or incurred in carrying on a trade or business, including a reasonable allowance for compensation for services actually rendered. Almost every other deduction in this atlas is a timing or measurement rule layered on this one. | **Who:** C corp, S corp, partnership, sole proprietor (individuals for trade or business expenses).
- **2026 limits:** No dollar cap. Statute: "There shall be allowed as a deduction all the ordinary and necessary expenses paid or incurred during the taxable year in carrying on any trade or business" (IRC §162(a)). Compensation must be "a reasonable allowance for salaries or other compensation for personal services actually rendered" (§162(a)(1)).
- **Mechanics:** Deduct on Schedule C, Form 1120, 1120-S line items or Form 1065. Accrual or cash method timing is governed by §446 and §461. Capital items are pushed to §263(a) (next entry).
- **Worked example:** $50,000 of paid advertising at a 37% individual marginal rate saves $18,500 federal income tax ($31,500 after-tax cost). At 21% C corp rate the saving is $10,500.
- **Substantiation file:** Invoice, proof of payment, business purpose note, contract or email trail, and for payments to related parties a written agreement and evidence of services performed.
- **Risk tier:** CORE.
- **IRS position / key cases / traps:** The test is both ordinary and necessary. Welch v. Helvering, 290 U.S. 111 (1933) and INDOPCO, Inc. v. Commissioner, 503 U.S. 79 (1992) are the standard citations [unverified at primary source: Supreme Court opinion text not fetched]. Personal expenses are excluded by §262; hobby and §183 issues arise when profit motive is weak.
- **Interactions:** Overridden or limited by §263 (capitalization), §274 (meals, gifts, travel substantiation), §280F, §162(m), §280G, §461(l), §163(j), §469. Reduces QBI under §199A and SE earnings under §1402.
- **OBBBA change:** None to §162(a) itself.
- **Stack skill:** year-end-tax-close (deduction cut-off and accrual review); tax-planning-meeting.

### Capitalization vs. repair; de minimis and small-taxpayer safe harbors — IRC §263(a), Treas. Reg. §§1.263(a)-1 to -3
- **What it does:** §263(a)(1) denies a deduction for "any amount paid out for new buildings or for permanent improvements or betterments made to increase the value of any property or estate." The tangible property regulations draw the line: betterment, restoration or adaptation is capitalized; routine repairs and maintenance are deducted. Safe harbors let small spend be expensed without analysis. | **Who:** all entity types.
- **2026 limits:**
  - De minimis safe harbor, taxpayer with an applicable financial statement (AFS): "$5,000 per invoice (or per item as substantiated by the invoice)" (Reg. §1.263(a)-1(f)(1)(i)(D)).
  - De minimis safe harbor, no AFS: the regulation says $500 (Reg. §1.263(a)-1(f)(1)(ii)(D)); Notice 2015-82 increased that limit "from $500 to $2,500," effective for taxable years beginning on or after January 1, 2016.
  - Safe harbor for small taxpayers (building property): building must have an unadjusted basis of $1,000,000 or less (Reg. §1.263(a)-3(h)(4)); average annual gross receipts for the three preceding years of $10,000,000 or less (§1.263(a)-3(h)(3)(i)); annual repair, maintenance and improvement spend on the building must not exceed "the lesser of— (i) 2 percent of the unadjusted basis" or $10,000 (§1.263(a)-3(h)(1)).
  - Routine maintenance safe harbor requires that the taxpayer reasonably expect to perform the work "more than once during the 10-year period" (Reg. §1.263(a)-3(i)(1)).
- **Mechanics:** De minimis election is made annually by attaching a statement to the timely filed original return (including extensions) "titled 'Section 1.263(a)-1(f) de minimis safe harbor election'" with name, address, TIN and the election statement (Reg. §1.263(a)-1(f)(5)). The taxpayer must follow a written accounting policy (or book policy if no AFS) at the start of the year and treat the item as an expense on its books. The small-taxpayer safe harbor is also elected on the return [unverified at primary source: the paragraph (h) election mechanics were not quoted].
- **Worked example:** A services company with $4 million average receipts owns a $900,000 office building (unadjusted basis). It spends $9,500 on roof repair and HVAC replacement parts in 2026. The cap is the lesser of 2% x $900,000 = $18,000 or $10,000, so $10,000 applies and the $9,500 is deducted under the safe harbor. At 37% that is $3,515 of federal tax saved in the year instead of a 39-year (or bonus-eligible, if QIP) capitalization analysis. If the spend were $10,500, no amount qualifies under the safe harbor and the facts-and-circumstances tests apply.
- **Substantiation file:** Written capitalization policy dated before the year, the election statement copy, invoices showing per-item amounts, fixed asset register showing items below threshold expensed, building unadjusted basis calculation, three-year receipts computation.
- **Risk tier:** CORE.
- **IRS position / key traps:** The de minimis test is per invoice, or per item as substantiated by the invoice. The safe harbor does not apply to "amounts paid for property that is or is intended to be included in inventory property" or to land (Reg. §1.263(a)-1(f)(2)). Betterment, restoration and adaptation tests are in Reg. §1.263(a)-3(j), (k) and (l).
- **Interactions:** §263A (if applicable), §168(k) and §179 (alternative route for bigger items), §481(a) adjustments if the policy changes a method (Form 3115).
- **OBBBA change:** None.
- **Stack skill:** fixed-asset-tax-depreciation; accounting-method-changes (Form 3115 for repairs-method changes).

### Section 179 expensing — IRC §179
- **What it does:** Lets a taxpayer elect to deduct the cost of qualifying tangible personal property and software in the year placed in service instead of depreciating it. Statute: "A taxpayer may elect to treat the cost of any section 179 property as an expense which is not chargeable to capital account" (§179(a)). | **Who:** any taxpayer except estates and trusts (§179(d)(4)). In a partnership or S corporation the limits apply at the entity and again at each partner or shareholder (§179(d)(8)).
- **2026 limits:**
  - Maximum deduction: statutory $2,500,000 (§179(b)(1), as amended by P.L. 119-21 §70306); 2026 inflation-adjusted amount "$2,560,000" (Rev. Proc. 2025-32 §4.24).
  - Phase-out: reduced dollar-for-dollar once §179 property placed in service exceeds $4,000,000 (§179(b)(2)); 2026 threshold "$4,090,000" (Rev. Proc. 2025-32 §4.24). The deduction is therefore zero at $6,650,000 (arithmetic: $4,090,000 + $2,560,000).
  - Business income limit: deduction cannot exceed taxable income from the active conduct of a trade or business (§179(b)(3)(A)); the excess carries forward (§179(b)(3)(B)).
  - Sport utility vehicles: cap of $32,000 for 2026 (§179(b)(5)(A); Rev. Proc. 2025-32 §4.24). An SUV for this purpose is a 4-wheeled vehicle "not subject to section 280F" and "rated at not more than 14,000 pounds gross vehicle weight" (§179(b)(5)(B)).
  - Qualified real property: the election may be made for qualified improvement property and for roofs, HVAC, fire protection and alarm systems and security systems placed on nonresidential real property (§179(e)(1)-(2)); the §179(e)(2) list begins with roofs [unverified at primary source: the remaining listed items (HVAC, fire protection, alarm, security) were not quoted].
  - OBBBA amendments apply to property placed in service in taxable years beginning after December 31, 2024 (P.L. 119-21 §70306(c)).
- **Mechanics:** Elect on Form 4562 Part I with the timely filed return (§179(c)(1)(B)); an election may be revoked (§179(c)(2)). Property must be "acquired by purchase for use in the active conduct of a trade or business" (§179(d)(1)(C)); related-party and carryover-basis acquisitions are not purchases (§179(d)(2)). No credit is allowed under §38 for an amount expensed (§179(d)(9)). Business use must stay above 50% or recapture applies (§179(d)(10)).
- **Worked example:** A calendar-year S corporation's sole owner (37% bracket, ordinary income in excess of $400,000) buys a $400,000 CNC machine and places it in service on December 20, 2026. A §179 election deducts $400,000, producing a 2026 federal income tax reduction of $148,000 (37% x $400,000). This is a timing benefit: the machine's basis is zero and a later sale triggers §1245 recapture. If §199A applies fully, the §179 deduction also reduces qualified business income, so the effective saving is approximately $118,400 (37% x 80% x $400,000) [illustrative arithmetic; §199A is limited by wages/UBIA and taxable-income limits].
- **Substantiation file:** Invoice, proof the asset was delivered and in service (not just ordered) by year-end, in-service date memo, business-use log for vehicles, Form 4562, fixed asset register, income limitation worksheet.
- **Risk tier:** CORE.
- **IRS position / key traps:** "Placed in service" is the test, not paid or ordered. Heavy SUV cap of $32,000 under §179 does not limit §168(k) bonus (see next entry). "Section 179 property" "shall not include any property described in section 50(b) (other than paragraph (2) thereof)" (§179(d)(1) flush) [unverified at primary source: the content of §50(b) was not traced]. State conformity varies widely; many states cap §179 at the pre-OBBBA amount [unverified at primary source: state law not within this atlas].
- **Interactions:** Competes with §168(k) (use §179 first for flexibility to choose assets, since bonus applies to the whole class unless elected out). Reduces QBI, interacts with §461(l) and §469 loss limits, and the carryover under §179(b)(3)(B) does not allow a deduction that creates an NOL. Recaptured under §1245.
- **OBBBA change:** Raised the limit from $1,000,000 to $2,500,000 and the phase-out threshold from $2,500,000 to $4,000,000 (before indexing), for property placed in service in tax years beginning after 12/31/2024.
- **Stack skill:** fixed-asset-tax-depreciation.

### Bonus depreciation — IRC §168(k) and new §168(n) qualified production property
- **What it does:** Allows a first-year deduction of a percentage of the adjusted basis of "qualified property." After OBBBA the percentage is 100% and permanent for property acquired after January 19, 2025. | **Who:** all taxpayers that depreciate qualified property; no income limit and no dollar cap.
- **2026 limits:**
  - Percentage: "an allowance equal to 100 percent of the adjusted basis of the qualified property" (§168(k)(1)(A)).
  - Qualified property: property "which has a recovery period of 20 years or less" (§168(k)(2)(A)(i)(I)), including computer software, water utility property, qualified film, television and live theatrical productions and (new) qualified sound recording productions (§168(k)(2)(A)(i)(II)-(VI)).
  - Used property qualifies if "such property was not used by the taxpayer at any time prior to such acquisition" and the §179(d)(2)-(3) purchase rules are met (§168(k)(2)(E)(i)).
  - Effective date: applies to "property acquired after January 19, 2025," and property is not treated as acquired after the date of a written binding contract (P.L. 119-21 §70301(e)(1), (4), note to §168).
  - Transitional election for the first taxable year ending after January 19, 2025: elect 40% (60% for longer-production-period property and aircraft) instead of 100% (§168(k)(10)(A)).
  - Excluded: property subject to the alternative depreciation system (§168(k)(2)(D)).
  - Election out by class of property (§168(k)(7)).
  - Qualified production property (QPP), new §168(n): 100% allowance for the portion of nonresidential real property used as an integral part of a qualified production activity, the construction of which begins "after January 19, 2025, and before January 1, 2029" (§168(n)(2)(A)(v)) and which is "placed in service before January 1, 2031" (§168(n)(2)(A)(vii)). Excludes office, administrative, lodging, parking, sales, research, software development and engineering space (§168(n)(2)(C)). Recapture applies if the property ceases to be used for production within 10 years of placed in service (§168(n)(5)). The election is made by the taxpayer; lessors cannot count lessee production use (§168(n)(2)(A) flush).
- **Mechanics:** Automatic unless elected out; report on Form 4562 Part II. Interim guidance for §168(k) as amended is in Notice 2026-11, and proposed regulations are forthcoming (Notice 2026-11 §1). Amount deducted reduces basis before regular MACRS (§168(k)(1)(B)).
- **Worked example (21% C corporation):** A C corporation buys $1,000,000 of 7-year equipment and places it in service in 2026. Bonus deduction year 1: $1,000,000 x 21% = $210,000 tax reduction. Without bonus, year-1 MACRS at 14.29% (Pub. 946 Table A-1) is $142,900, a reduction of $30,009. Acceleration is $179,991 in year 1. Over the full recovery the total deduction is the same; the benefit is time value (and any rate change).
- **Substantiation file:** Acquisition date evidence (binding contract date), in-service date, new/used analysis for used property (no prior use by taxpayer or predecessor), asset classes, election-out statement if any, Form 4562, and for QPP the construction-start evidence and production-activity use memo.
- **Risk tier:** CORE (bonus); PLANNING for §168(n) QPP because of construction-start, production-use and allocation facts.
- **IRS position / key traps:** Property acquired (including by written binding contract) on or before January 19, 2025 does not get the OBBBA 100% rate; it falls under the prior-law phase-down, which Notice 2026-11 §2.01 describes as having "phased down by 20 percentage points annually" (P.L. 119-21 §70301(e)(1), (4)). Real property that is residential rental or nonresidential real property itself (39-year) is not bonus-eligible (recovery period over 20 years) except through the QIP and QPP rules. A real property trade or business that elects out of §163(j) must depreciate its nonresidential real property, residential rental property and QIP under ADS (§168(g)(8)), which removes them from bonus (§168(k)(2)(D)).
- **Interactions:** Coordinates with §179 (cap-free but not income-limited), §461(l) excess business loss, §469, §163(j) (see that entry for the adjusted-taxable-income depreciation add-back), §199A (QBI reduction), state add-backs, §1245 recapture on sale, §280F caps for passenger autos.
- **OBBBA change:** §70301 restored 100% bonus permanently for property acquired after 1/19/2025; §70307 added §168(n) QPP; qualified sound recording productions were added to qualified property.
- **Stack skill:** fixed-asset-tax-depreciation.

### Cost segregation — IRC §168 class lives (Rev. Proc. 87-56; IRS Pub. 946)
- **What it does:** An engineering study splits the purchase price of a building into personal property (5- or 7-year), land improvements (15-year) and structural components (27.5- or 39-year), so the shorter-lived parts qualify for bonus depreciation under §168(k). | **Who:** any owner of acquired, constructed or improved real property (rental, owner-occupied commercial, short-term rental).
- **2026 limits:** Statutory recovery periods: "Residential rental property 27.5 years Nonresidential real property 39 years" (§168(c)). Qualified improvement property is 15-year property (§168(e)(3)(E)(vii)) and means "any improvement made by the taxpayer to an interior portion of a building which is nonresidential real property if such improvement is placed in service after the date such building was first placed in service" (§168(e)(6)(A)). Asset class lives for land improvements and other classes come from Rev. Proc. 87-56 as reproduced in IRS Pub. 946 Appendix B, Table B-1 asset class 00.3 (Land Improvements). Rev. Proc. 87-56 and the IRS Cost Segregation Audit Techniques Guide were not reachable at irs.gov in this environment [unverified at primary source: irb87-42.pdf and the ATG returned HTTP 404; relied on Pub. 946].
- **Mechanics:** Commission a study (engineering-based, with a written report). For property placed in service in the current year, depreciate the components on the first return. For previously placed property, file Form 3115 to claim the catch-up as a §481(a) adjustment in one year (no amended returns). Report on Form 4562.
- **Worked example:** Buyer acquires a $3,000,000 commercial building in 2026 (assume $500,000 land, $2,500,000 depreciable). Assume the study reclassifies 25% ($625,000, an estimate [Est]) to 5-, 7- and 15-year property. With 100% bonus the 2026 deduction on the reclassified portion is $625,000, versus roughly $16,000 of straight-line on the same dollars over 39 years ($625,000 / 39) in year one. Incremental first-year deduction approximately $609,000, worth about $225,000 at 37% (timing). Rate and reclassification percent vary widely by property type.
- **Substantiation file:** Cost segregation report with methodology, photographs and cost sources, closing statement and construction invoices, asset-by-asset schedule, Form 3115 copy for catch-up, fixed asset register with the new classes.
- **Risk tier:** PLANNING (legitimate; quality of the study drives audit risk).
- **IRS position / key traps:** IRS publishes an audit techniques guide on cost segregation (not fetched). Common problems: cost-estimation shortcuts without engineering support, personal property allocated to property that is actually structural components, and recapture on sale (§1245 ordinary income on the reclassified assets, taxed at ordinary rates, unrecaptured §1250 gain at up to 25% on the rest [unverified at primary source: §1(h) rate not quoted]). The 39-year building plus bonus creates large passive or §461(l) loss limitations that defer the benefit.
- **Interactions:** §168(k), §469 (see passive-activity entry), §461(l), §1245/§1250 on exit, state conformity, QBI (§199A W-2/UBIA limits).
- **OBBBA change:** 100% permanent bonus makes the reclassified portion immediately deductible; QPP (§168(n)) adds 100% expensing for qualifying new factory buildings (see above).
- **Stack skill:** fixed-asset-tax-depreciation; accounting-method-changes (Form 3115).

### Passenger auto caps, heavy SUVs and trucks over 6,000 lb — IRC §280F and §179(b)(5)
- **What it does:** §280F caps annual depreciation on "passenger automobiles" and requires business use above 50% for accelerated depreciation of listed property. Vehicles rated over 6,000 lb gross vehicle weight (many full-size SUVs, pickups and vans) are outside the "passenger automobile" definition and so avoid the annual dollar caps. | **Who:** all entity types and sole proprietors with business vehicles.
- **2026 limits:**
  - Passenger automobile: a 4-wheeled vehicle "rated at 6,000 pounds unloaded gross vehicle weight or less," and for a truck or van the test uses "gross vehicle weight" (§280F(d)(5)(A)).
  - Caps for passenger automobiles placed in service in 2026 (Rev. Proc. 2026-15, Tables 1 and 2): with §168(k) bonus — 1st tax year $20,300, 2nd $19,800, 3rd $11,900, each succeeding year $7,160. Without bonus — 1st tax year $12,300, with the other years the same.
  - Heavy SUV under §179: capped at $32,000 for 2026 (§179(b)(5)(A); Rev. Proc. 2025-32 §4.24); §168(k) bonus is not subject to that cap.
  - Business use: if listed property is not predominantly used in a qualified business use, the §168 deduction is computed under the alternative depreciation system (§280F(b)(1)).
  - Standard mileage rate 2026: "72.5 cents per mile for all miles of business use" (Notice 2026-10 §3).
- **Mechanics:** Form 4562 Part V (listed property). Keep a mileage log. §274(d) requires substantiation for listed property by adequate records (§274(d)(3)).
- **Worked example:** A contractor buys a $90,000 truck with 7,000 lb GVWR, used 100% for business, and places it in service in 2026. It is not a "passenger automobile," so §280F(a) caps do not apply. 100% bonus under §168(k) gives a $90,000 deduction, saving $33,300 at 37%, whether or not the vehicle is an "SUV" under §179(b)(5)(B); a pickup "equipped with a cargo area of at least 6 feet in interior length" is excluded from the SUV definition (§179(b)(5)(B)(ii)(II)), so the $32,000 §179 cap would not apply to it either. A $90,000 sedan under 6,000 lb placed in service in 2026 would be capped at $20,300 in year one, saving $7,511 at 37%.
- **Substantiation file:** Manufacturer GVWR plate or window sticker (the rating, not curb weight), purchase invoice, in-service date, contemporaneous mileage log with date, destination, purpose and odometer, percent business use calculation, Form 4562 Part V.
- **Risk tier:** PLANNING (legitimate by statute; documentation of GVWR and business use drives exposure).
- **IRS position / key traps:** Business use at or below 50% turns off accelerated depreciation and triggers recapture in later years (§280F(b)(2) recapture). Employer-provided vehicles used personally create W-2 income under Reg. §1.61-21 [unverified at primary source: §1.61-21 not quoted]. Executives' personal use of a pickup is the usual audit target.
- **Interactions:** §179, §168(k), §274(d), §62(c) accountable plans (mileage reimbursements), §280A, fringe benefit valuation under Reg. §1.61-21.
- **OBBBA change:** 100% bonus permanent applies to these vehicles; Rev. Proc. 2026-15 §2.02 notes §168(k) as amended by OBBBA.
- **Stack skill:** fixed-asset-tax-depreciation.

### Meals, entertainment and employee events — IRC §274
- **What it does:** Disallows entertainment, limits business meals to 50%, and disallows most employer-provided meals after 2025. | **Who:** all entity types.
- **2026 limits:**
  - Entertainment: no deduction for an item "with respect to an activity which is of a type generally considered to constitute entertainment, amusement, or recreation" (§274(a)(1)(A)).
  - Business meals: the deduction "shall not exceed 50 percent of the amount of such expense" (§274(n)(1)).
  - Employee recreational and social events (holiday parties, picnics) remain deductible: §274(e)(4) excepts "expenses for recreational, social, or similar activities (including facilities therefor) primarily for the benefit of employees."
  - Convenience-of-the-employer meals and eating facilities: "no deduction shall be allowed" for "any expense for meals described in section 119(a)" (§274(o)(2)); the OBBBA amendments (P.L. 119-21 §70305) apply to "amounts paid or incurred after December 31, 2025."
  - Substantiation: amount, time and place, business purpose and business relationship, by adequate records or sufficient corroborating evidence (§274(d)).
- **Mechanics:** Separate GL accounts for 50% meals, 100% meals (§274(e) exceptions such as those sold to customers (§274(e)(8)), and non-deductible entertainment. Track attendees and purpose on the receipt.
- **Worked example:** A firm spends $20,000 on client meals (50% deductible) and $8,000 on a holiday party (§274(e)(4), 100% deductible). Deduction = $10,000 + $8,000 = $18,000. At 37% the saving is $6,660. Client sports tickets of $5,000 give $0.
- **Substantiation file:** Itemized receipt, attendee names and business relationship, business purpose, date and place, and for party events a list showing all employees were eligible.
- **Risk tier:** CORE.
- **IRS position / key traps:** Entertainment is disallowed whatever the business purpose (§274(a)(1)(A)); where a meal and an entertainment event are billed together, the costs must be separately stated to support the 50% meal deduction [unverified at primary source: separate-statement rule is in Reg. §1.274-12, not quoted]. Meals at an office cafeteria for the employer's convenience lose all deduction beginning in 2026. The §274(e)(4) exception is limited to events for employees "other than employees who are highly compensated employees (within the meaning of section 414(q))".
- **Interactions:** §162, §132(e)(1) de minimis fringe (employee side), §61 (inclusion), state conformity.
- **OBBBA change:** P.L. 119-21 §70305 ended the deduction for convenience-of-employer meals and facility costs after 12/31/2025 and added a new exception for certain remote-site food provided to workers on fishing vessels and processing facilities (§274(n)(2)(C)(v)).
- **Stack skill:** year-end-tax-close (account mapping); gap for a dedicated meals-policy skill.

### Home office — IRC §280A(c)
- **What it does:** Allows a deduction for the business portion of a home used regularly and exclusively as a principal place of business, a place to meet clients, or a separate structure. | **Who:** self-employed individuals, partners (via partnership expense policies), and S corporation owners through an accountable-plan reimbursement; not W-2 employees after OBBBA.
- **2026 limits:**
  - Qualifying use: a portion "exclusively used on a regular basis" as the principal place of business, a place used by clients or customers, or a separate structure (§280A(c)(1)(A)-(C)).
  - Principal place of business "includes a place of business which is used by the taxpayer for the administrative or management activities of any trade or business" where there is no other fixed location for substantial administration (§280A(c)(1) flush).
  - Employees: only if the exclusive use is "for the convenience of his employer" (§280A(c)(1) flush); in practice employee deductions are unavailable because OBBBA "made permanent the disallowance for all miscellaneous itemized deductions that are subject to the two-percent of adjusted gross income floor" (Notice 2026-10 §3).
  - Income limit: deductions cannot exceed gross income from the business use (§280A(c)(5)).
  - Simplified method: "The area you use to figure your deduction is limited to 300 square feet," at a prescribed rate with a "maximum $5 per square foot" (IRS Pub. 587 (2025), simplified method), which caps the deduction at $1,500.
- **Mechanics:** Sole proprietors use Form 8829 or the simplified method on Schedule C. S corporation owners should be reimbursed by the corporation under a written accountable plan (see below) rather than deduct personally. Partners deduct unreimbursed partnership expenses (UPE) only under rules not covered here [unverified at primary source: UPE authority not traced].
- **Worked example:** A consultant uses 200 sq ft (10% of a 2,000 sq ft home) exclusively. Simplified method: 200 x $5 = $1,000 deduction, $370 saved at 37%. Actual-expense method with $30,000 of annual home costs: 10% = $3,000 deduction, $1,110 saved at 37% (income tax only; SE tax on the Schedule C also falls).
- **Substantiation file:** Floor plan with measurements, photographs of the exclusive space, mortgage/rent/utility bills, evidence of business use (client meetings, no other fixed location), Form 8829.
- **Risk tier:** CORE (exclusive use is the audit issue).
- **IRS position / key traps:** Exclusive use is strictly applied: a guest bed or family TV in the room defeats it. The 1997 amendment (principal place of business includes administrative activities) overrode Commissioner v. Soliman, 506 U.S. 168 (1993) [unverified at primary source: Supreme Court opinion text not fetched; the statutory amendment text is verified]. Depreciation on the home office portion is taxed at sale: the §121 exclusion "shall not apply to so much of the gain from the sale of any property as does not exceed the portion of the depreciation adjustments" for periods after May 6, 1997 (§121(d)(6)).
- **Interactions:** §121 (depreciation recapture), §62(c) accountable plans (S corp), §199A (reduces QBI), §1402.
- **OBBBA change:** §70110 made the suspension of miscellaneous itemized deductions permanent, closing the employee route.
- **Stack skill:** gap (partial coverage in s-corp-owner-compensation via accountable plan).

### Augusta Rule — IRC §280A(g)
- **What it does:** If a home used as a residence is "actually rented for less than 15 days during the taxable year," the rental income is excluded and rental deductions are disallowed. Paired with a business that pays the owner fair market rent, the business deducts the rent and the owner reports none. | **Who:** any individual homeowner with a business entity (C corp, S corp, partnership, or sole proprietorship, although a sole proprietor renting to himself is not a separate payer).
- **2026 limits:** Statute: "no deduction otherwise allowable under this chapter because of the rental use of such dwelling unit shall be allowed" (§280A(g)(1)) and "the income derived from such use for the taxable year shall not be included in the gross income of such taxpayer under section 61" (§280A(g)(2)). The threshold is fewer than 15 days of rental in the year. No dollar cap, but the rent must be fair market rent for a real business purpose.
- **Mechanics:** Written rental agreement with the company, board or shareholder meeting minutes or agenda, invoice and payment by the company from its own account, FMV support (three comparable quotes from local venues for the same use, per day), and the owner reports no rental income. The payer deducts the rent under §162(a)(3), which allows "rentals or other payments required to be made as a condition to the continued use or possession" of property for the business.
- **Worked example:** An S corporation owner hosts 12 days of corporate planning sessions at the home office, with documented comparable venue rates of $1,500 per day. Corporation deducts $18,000; owner excludes $18,000. Tax saved at a 37% pass-through rate is $6,660. (Plus no payroll tax on the rent because it is rent, not wages.) If the home is rented 15 or more days in the year, §280A(g) does not apply for the whole year and the rent is gross income, with rental deductions allowed under the ordinary rules.
- **Substantiation file:** Rental agreement, meeting agendas and attendee list, calendar showing dates and hours, comparable-venue price quotes, invoice, bank record of payment, property photos, and a log showing the home was rented fewer than 15 days across all renters (not only to the business).
- **Risk tier:** PLANNING. Becomes AGGRESSIVE where the rental amount is not supported by comparables or the meetings lack business substance.
- **IRS position / key cases / traps:** The case the atlas brief names for Augusta rent paid by an S corporation is Sinopoli v. Commissioner, T.C. Memo. 2023-105; read the opinion before relying on an Augusta position in an S corporation [unverified at primary source: opinion text not reachable, so the holding is not characterized here]. The line is hard: the 15th rental day loses the exclusion for the whole year.
- **Interactions:** §280A(a) general disallowance, §162, §162(a)(3), no double dip with a home-office deduction for the same space and days.
- **OBBBA change:** None.
- **Stack skill:** gap (s-corp-owner-compensation mentions the home office and should be paired with a rental agreement template).

### Accountable plans — IRC §62(c); Treas. Reg. §1.62-2
- **What it does:** Reimbursements to employees under a plan that requires business connection, substantiation and return of excess are not wages and are not reported on W-2; the employer deducts them. | **Who:** any employer, including S corp and C corp owner-employees.
- **2026 limits:** §62(c) provides that an arrangement is not treated as a reimbursement arrangement if it "does not require the employee to substantiate the expenses" or "provides the employee the right to retain any amount in excess of the substantiated expenses" (§62(c)(1)-(2)). Fixed-date safe harbor: "An advance made within 30 days of when an expense is paid or incurred, an expense substantiated to the payor within 60 days after it is paid or incurred, or an amount returned to the payor within 120 days" is within a reasonable period (Reg. §1.62-2(g)(2)(i)). Standard mileage 72.5 cents per mile for 2026 (Notice 2026-10 §3).
- **Mechanics:** Written plan; reimbursement only against expense reports (date, place, business purpose, amount); excess returned; no recharacterization of wages as reimbursements. Excess not returned: "the amounts paid under the arrangement that are in excess of the substantiated expenses are treated as paid under a nonaccountable plan" (Reg. §1.62-2(c)(5)).
- **Worked example:** An S corporation reimburses its owner-employee for 8,000 business miles at 72.5 cents ($5,800), a $120/month phone allocation ($1,440) and a documented home-office share ($3,000). Total $10,240 deductible by the corporation and not income to the owner. Saved at 37%: $3,789. Without the plan, the owner cannot deduct these as an employee (miscellaneous itemized deductions are permanently disallowed).
- **Substantiation file:** Signed plan document adopted before reimbursements, expense reports, mileage logs, receipts, evidence of return of excess advances.
- **Risk tier:** CORE.
- **IRS position / key traps:** Per diem and advance rules are in Reg. §1.62-2; a flat monthly "allowance" with no substantiation is wages. Reimbursing personal items or paying a salary-substitute fails.
- **Interactions:** §274(d), §280A, §162, payroll tax (amounts under an accountable plan "are exempt from the withholding and payment of employment taxes," Reg. §1.62-2(c)(4)), §132(d) working condition fringe.
- **OBBBA change:** Permanent suspension of employee misc. itemized deductions (P.L. 119-21 §70110) makes the accountable plan the only route for employee business expenses.
- **Stack skill:** s-corp-owner-compensation (accountable plan); tax-planning-meeting.

### Recurring item exception — IRC §461(h)(3)
- **What it does:** Lets an accrual-method taxpayer deduct a recurring liability in the year the all-events test is met even though economic performance happens after year-end, if performance occurs within the shorter of a reasonable period or 8½ months after year-end. | **Who:** accrual-method C corp, S corp, partnership, and accrual-method individuals.
- **2026 limits:** The general rule is that the all-events test "shall not be treated as met any earlier than when economic performance with respect to such item occurs" (§461(h)(1)). For services provided to the taxpayer, "economic performance occurs as such person provides such services" (§461(h)(2)(A)(i)). Exception: economic performance must occur "within the shorter of— (I) a reasonable period after the close of such taxable year, or (II) 8½ months after the close of such taxable year" (§461(h)(3)(A)(ii)). The item must be "recurring in nature" with consistent treatment (§461(h)(3)(A)(iii)), and either "not a material item" or give a more proper match (§461(h)(3)(A)(iv)). The exception does not apply to tax shelters (§461(i)(1)). For a calendar-year taxpayer, 8½ months after December 31, 2026 is September 15, 2027 [computed from the statute].
- **Mechanics:** Apply as an accounting method (consistent treatment); an item not previously deducted under the method needs a method change on Form 3115 [unverified at primary source: Form 3115 requirement for adoption of the recurring item method not quoted]. Keep an accrual schedule at year-end with the date services were performed or contract terms fixed, and proof of payment within the window.
- **Worked example:** An accrual-basis C corporation (21%) receives $200,000 of December 2026 maintenance services under a recurring annual contract, billed and fixed by December 31, and pays the invoice in March 2027. Economic performance for services occurs as services are provided, so the deduction is available in 2026 without the exception. If instead the liability is a year-end rebate that economically performs when paid (payment liabilities, Reg. §1.461-4 [unverified at primary source: §1.461-4 not fetched]) and it is paid by September 15, 2027, the exception can pull the $200,000 into 2026 for a $42,000 timing benefit at 21%.
- **Substantiation file:** Accrual schedule, contract or rebate program terms showing the liability was fixed by year-end, payment evidence dated within 8½ months, written explanation of consistent treatment and materiality or matching, prior-year treatment.
- **Risk tier:** CORE (statutory), PLANNING where materiality or matching is argued.
- **IRS position / key traps:** Reg. §1.461-5 provides the details for the recurring item exception, including the materiality factors (consideration of "the amount of the liability in absolute terms and in relation to the amount of other items of income and expense"). The exception is not available for workers' compensation and tort liabilities (§461(h)(3)(C)). Related-party accruals are separately limited by §267(a)(2).
- **Interactions:** §267(a)(2) and (e), §404(a)(5), §451(c), PTET payments (see PTET entry: deductibility of a state tax payment follows payment date unless an accrual method meets this exception).
- **OBBBA change:** None.
- **Stack skill:** year-end-tax-close; accounting-method-changes.

### Year-end bonuses, the 2½-month rule and related-party accruals — IRC §404(a)(5), §267(a)(2), Temp. Reg. §1.404(b)-1T
- **What it does:** An accrual-method employer can deduct a year-end bonus in the year earned if it is paid within 2½ months after year-end and the liability is fixed; but owner-employees and other related persons are held to the cash method for the deduction. | **Who:** accrual-method C corps, S corps, partnerships; the related-party rule bites hardest on S corporation shareholders.
- **2026 limits:**
  - Deferred-compensation presumption: compensation is treated as deferred "to the extent that compensation is received after the 15th day of the 3rd calendar month after the end of the employer's taxable year in which the related services are rendered" (Temp. Reg. §1.404(b)-1T, Q&A-2). For a calendar-year employer the 2026 bonus must be paid by March 15, 2027 [computed from the regulation].
  - Deferred compensation otherwise: a plan not described in §404(a)(1)-(3) is deductible "in the taxable year in which an amount attributable to the contribution is includible in the gross income of employees participating in the plan" (§404(a)(5)).
  - Related-party matching: where the payee's method of accounting means the amount is not includible unless paid, and both are related persons, "any deduction allowable under this chapter in respect of such amount shall be allowable as of the day as of which such amount is includible in the gross income of the person to whom the payment is made" (§267(a)(2)).
  - For S corporations the related group includes "any person who owns (directly or indirectly) any of the stock of such corporation" (§267(e)(1)(B)(ii)), so even a 1% shareholder is covered.
- **Mechanics:** Board or compensation committee resolution before year-end fixing the bonus pool and formula; payroll processing (withholding applies when paid); W-2 in the year paid.
- **Worked example:** An accrual-basis C corp (21%) declares a fixed $300,000 bonus pool for 40 non-owner employees on December 20, 2026 and pays it February 15, 2027. Deduction in 2026 = $300,000, tax benefit $63,000 (timing). If $100,000 of the pool is for the S corporation's sole shareholder, §267(a)(2)/(e) defers that $100,000 to 2027 when paid and included in his income.
- **Substantiation file:** Resolution with fixed amounts or formula, list of recipients, payroll register showing payment date, W-2s, shareholder-employee list.
- **Risk tier:** CORE.
- **IRS position / key traps:** A bonus subject to employer discretion after year-end fails the fixed-liability test [unverified at primary source: all-events/fixed-liability regulation §1.461-1(a)(2) not quoted]. Paying after the 2½-month window turns the bonus into deferred compensation deductible only when included by the employee.
- **Interactions:** §461(h), §409A short-term deferral (the 2½-month window is also the §409A short-term deferral period [unverified at primary source: Reg. §1.409A-1(b)(4) not quoted here; see §409A entry]), payroll deposits, §162(m) for public companies.
- **OBBBA change:** None.
- **Stack skill:** year-end-tax-close; s-corp-owner-compensation.

### Advance payments — IRC §451(c) and Reg. §1.451-8
- **What it does:** An accrual-method taxpayer receiving advance payments for goods, services or other items can elect to include the payment in income when it is recognized for financial reporting, with the remainder included in the year after receipt (a one-year deferral). | **Who:** accrual-method taxpayers (C corp, S corp, partnership, individuals with accrual businesses).
- **2026 limits:** The default is inclusion in the year of receipt: "include such advance payment in gross income for such taxable year" (§451(c)(1)(A)). With the election, the taxpayer includes the portion required under §451(b) (financial-statement recognition) in the year received and must "include the remaining portion of such advance payment in gross income in the taxable year following the taxable year in which such payment is received" (§451(c)(1)(B)). No dollar limit.
- **Mechanics:** Election is a method of accounting adopted by return or changed on Form 3115 under the automatic procedures in Rev. Proc. 2025-23, whose heading lists §451 [unverified at primary source: the specific section number for §451(c) method changes was not traced]. Detailed definitions (advance payment, AFS inclusion) are in Reg. §1.451-8 [unverified at primary source: regulation text fetched but not quoted].
- **Worked example:** A SaaS company (accrual, C corp at 21%) bills $1,200,000 of annual contracts in December 2026 for service beginning January 1, 2027. Its audited financial statements recognize $0 in 2026. With the §451(c) election it includes $0 in 2026 and $1,200,000 in 2027, deferring $252,000 of tax by one year. If the contracts started on July 1, 2026, financial statements would recognize about half in 2026 and the election would defer only the unrecognized remainder.
- **Substantiation file:** Revenue recognition schedule tied to the AFS, contract list with start dates, election statement or Form 3115, deferred revenue roll-forward.
- **Risk tier:** CORE.
- **IRS position / key traps:** Deferral is one year only. A taxpayer without an AFS uses the tax inclusion rules in the regulation [unverified at primary source: AFS/non-AFS distinction not quoted]. Interplay with ASC 606 contract modifications and unbilled receivables is a common error.
- **Interactions:** §448(c), §461(h), §263A, state conformity, QoE and valuation of deferred revenue.
- **OBBBA change:** None.
- **Stack skill:** revenue-recognition-606; accounting-method-changes.

### Small-business accounting-method exemptions — IRC §448(c), §263A(i), §471(c), §460(e)
- **What it does:** A single gross-receipts test opens four relief valves: the cash method for entities that §448(a) otherwise bars from it (a C corporation, a partnership with a C corporation partner, or a tax shelter, where "taxable income shall not be computed under the cash receipts and disbursements method of accounting"), exemption from UNICAP (§263A), simplified inventory accounting (§471(c)), and exemption from the percentage-of-completion method for small contracts (§460(e)). The same test exempts a business from the §163(j) interest limitation and defines the "eligible taxpayer" for the §174A retroactive election. | **Who:** any taxpayer whose three-year average annual gross receipts are at or under the threshold and which is not a tax shelter.
- **2026 limits:** Statute: the average annual gross receipts for "the 3-taxable-year period ending with the taxable year which precedes such taxable year" must not exceed $25,000,000 (§448(c)(1)), indexed; the 2026 amount is "$32,000,000" (Rev. Proc. 2025-32 §4.30). Aggregation: "All persons treated as a single employer under subsection (a) or (b) of section 52 or subsection (m) or (o) of section 414 shall be treated as one person" (§448(c)(2)). §263A: "this section shall not" apply to a taxpayer meeting the §448(c) test and not a tax shelter (§263A(i)). §471(c): for such a taxpayer, §471(a) does not apply and the inventory method is acceptable if it "treats inventory as non-incidental materials and supplies" or conforms to the AFS or books (§471(c)(1)(A)-(B)). §460(e)(1)(B)(ii): a contract is exempt from §460 if the taxpayer "meets the gross receipts test of section 448(c) for the taxable year in which such contract is entered into."
- **Mechanics:** Each is a method of accounting; change via Form 3115 with a §481(a) adjustment (positive adjustments generally spread over four years under the automatic procedures [unverified at primary source: four-year spread rule not quoted]). Test annually; once the threshold is exceeded the taxpayer must change back.
- **Worked example:** A distributor on the accrual method has a three-year average of $20 million of receipts (under $32 million) and A/R grew $2,000,000 during 2026. Switching to the cash method keeps the $2,000,000 of uncollected receivables out of 2026 income, a $740,000 deferral at 37% (an S corp with an owner at 37%). §481(a) cumulative adjustment on the switch is separate and generally taken into income over several years.
- **Substantiation file:** Gross receipts computation for each of the three years including all aggregated entities, written method statements, Form 3115 copies, prior-year books.
- **Risk tier:** CORE.
- **IRS position / key traps:** Aggregation under §52/§414 catches commonly controlled entities; omit one and the test is wrong. A tax shelter (§448(d)(3)) can never use these exemptions. Cash method does not remove inventory rules for non-§471(c) taxpayers.
- **Interactions:** §163(j)(3) exemption, §174A election, §451(c), §263A(i), state conformity.
- **OBBBA change:** None to the test; 2026 indexing to $32,000,000 per Rev. Proc. 2025-32.
- **Stack skill:** accounting-method-changes.

### Research or experimental expenditures — IRC §174A (new) and §174 (foreign)
- **What it does:** For amounts paid or incurred in taxable years beginning after 12/31/2024, domestic R&E is deductible again under new §174A; foreign R&E must still be capitalized and amortized over 15 years. | **Who:** all taxpayers with software and product development, engineering and lab costs.
- **2026 limits:**
  - Domestic: "there shall be allowed as a deduction any domestic research or experimental expenditures which are paid or incurred by the taxpayer during the taxable year" (§174A(a)).
  - Optional capitalization: election to amortize "ratably over such period of not less than 60 months" (§174A(c)(1)(B)); election made by the due date of the return including extensions (§174A(c)(2)); Rev. Proc. 2025-28 §6 provides the procedure.
  - Foreign: no deduction; amortization "ratably over the 15-year period beginning with the midpoint of the taxable year" (§174(a)).
  - Effective date: "amounts paid or incurred in taxable years beginning after December 31, 2024" (P.L. 119-21 §70302(e)(1)).
  - Small business retroactive election (eligible taxpayer meets the §448(c) test for the first tax year beginning after 12/31/2024): apply §174A as if effective for tax years beginning after 12/31/2021, by filing amended returns (P.L. 119-21 §70302(f)(1)). The election deadline was Monday, July 6, 2026 (Rev. Proc. 2025-28). That date has passed as of this atlas.
  - Unamortized 2022-2024 domestic amounts: elect to deduct the remaining unamortized amount "in the first taxable year beginning after December 31, 2024," or ratably over the two-year period beginning with that year (P.L. 119-21 §70302(f)(2)(A)); implemented as a method change on a cut-off basis with no §481(a) adjustment (§70302(f)(2)(B)).
- **Mechanics:** Report on the return; changes via Form 3115 under Rev. Proc. 2025-23 as modified by Rev. Proc. 2025-28 §7. Coordinate with §41 (see credits Part 3) and §280C(c).
- **Worked example:** A calendar-year C corp (21%) has $2,000,000 of domestic software development wages and contractor cost in 2026 and $3,000,000 of unamortized 2022-2024 capitalized costs (assumed). Deduct $2,000,000 in 2026 under §174A(a) (tax saved $420,000 in 2026), and elect to deduct the $3,000,000 unamortized balance in 2026 (another $630,000), instead of continuing the five-year amortization [illustrative arithmetic; the unamortized figure is assumed].
- **Substantiation file:** Project cost ledger split domestic vs foreign (by where the research is performed), wage allocation by project, contractor agreements showing location of work, election statements, Form 3115.
- **Risk tier:** CORE.
- **IRS position / key traps:** Domestic vs. foreign classification follows where the research is performed (§41(d)(4)(F)). Software development costs have been treated as R&E under §174 [unverified at primary source: Rev. Proc. 2000-50 / Notice 2023-63 not fetched]. Payments to foreign affiliates for research create foreign R&E amortizable over 15 years with no deduction on disposition (§174(d)).
- **Interactions:** §41 credit and §280C(c) reduction; §163(j) (ATI); §59(e) election; §1202; the "small business" definition shared with §448(c).
- **OBBBA change:** P.L. 119-21 §70302 added §174A and repealed the 5-year domestic amortization.
- **Stack skill:** rd-expensing-and-credit.

### Business interest limitation — IRC §163(j)
- **What it does:** Caps the business interest deduction at business interest income plus 30% of adjusted taxable income (ATI) plus floor plan financing interest; excess carries forward indefinitely. | **Who:** all entities with business interest, except exempt small businesses.
- **2026 limits:** Statute: "30 percent of the adjusted taxable income of such taxpayer for such taxable year" (§163(j)(1)(B)); disallowed interest "shall be treated as business interest paid or accrued in the succeeding taxable year" (§163(j)(2)). Small business exemption for a taxpayer that "meets the gross receipts test of section 448(c)" ($32,000,000 for 2026) (§163(j)(3)). ATI is computed without regard to "any deduction allowable for depreciation, amortization, or depletion" (§163(j)(8)(A)(v)), and without NOL and §199A deductions (§163(j)(8)(A)(iii)-(iv)); for years beginning after 12/31/2024 (P.L. 119-21 §70303(c)(1)). OBBBA also computes ATI without regard to amounts included under "sections 951(a), 951A(a), and 78" (§163(j)(8)(A)(vi), added by P.L. 119-21 §70342(a), applicable to taxable years beginning after December 31, 2025 under §70342(b)), and excludes interest "capitalized under section 263(g) or 263A(f)" from business interest (§163(j)(5), added by §70341(b), years beginning after 12/31/2025).
- **Mechanics:** Form 8990. Real property trades or businesses and farming businesses may make an irrevocable election out and use ADS (§163(j)(7)); electing out of the limit makes certain property ADS (§168(g)(8)).
- **Worked example:** A partnership with $50 million of receipts (not exempt) has $6,000,000 of business interest, EBITDA-based ATI of $20,000,000 and $4,000,000 of tax depreciation. With depreciation added back ATI = $20,000,000, cap = $6,000,000, so all interest is deductible. Under the EBIT-based computation (depreciation not added back), ATI = $16,000,000, cap $4,800,000, and $1,200,000 is disallowed. The EBITDA rule saves $444,000 at 37% in year one [illustrative arithmetic].
- **Substantiation file:** Form 8990 workpapers, ATI reconciliation, allocation of interest between business and investment, debt agreements, §448(c) computation for the exemption, partner allocation schedules.
- **Risk tier:** CORE.
- **IRS position / key traps:** Interest on debt used for investment is not business interest; a partnership applies the limit at the entity level and allocates excess business interest to partners (§163(j)(4)). The small business exemption excludes tax shelters.
- **Interactions:** §168(g)(8) ADS consequence of the real property election, §168(k), §174A, §461(l), §1.163(j)-1 regs, §59A BEAT.
- **OBBBA change:** §70303(a) struck the words "in the case of taxable years beginning before January 1, 2022," from §163(j)(8)(A)(v), making the depreciation, amortization and depletion add-back permanent for tax years beginning after 12/31/2024; §70341 and §70342 (years beginning after 12/31/2025) added the capitalized-interest carve-out and the §951/§951A/§78 ATI exclusion.
- **Stack skill:** debt-financing-selector; year-end-tax-close (gap for a dedicated §163(j) workpaper skill).

### Net operating losses — IRC §172
- **What it does:** Carries a business loss to other years. | **Who:** C corporations and individuals/pass-throughs with business losses.
- **2026 limits:** For losses arising in taxable years beginning after December 31, 2017, the deduction is limited to "80 percent of the excess (if any) of— (I) taxable income computed without regard to the deductions under this section and sections 199A and 250" over pre-2018 NOLs (§172(a)(2)(B)(ii)). Post-2017 NOLs carry forward "to each taxable year following the taxable year of the loss" (§172(b)(1)(A)(ii)(II)): no expiration and no carryback, except farming losses, which carry back two years (§172(b)(1)(B)(i)).
- **Mechanics:** Schedule/statement with the return; track NOL vintages (pre-2018 vs post-2017) and the §382 limit after ownership change [unverified at primary source: §382 not quoted here].
- **Worked example:** A C corporation has a $1,000,000 post-2017 NOL carryforward and 2026 taxable income of $800,000 before the NOL. The deduction is limited to 80% x $800,000 = $640,000; taxable income is $160,000 and federal tax at 21% is $33,600 (versus $168,000 without the NOL, a $134,400 saving). $360,000 carries forward.
- **Substantiation file:** NOL schedule by year of origin, returns for loss years, §382 study if there was an ownership change, state NOL conformity schedule.
- **Risk tier:** CORE.
- **IRS position / key traps:** The 80% limit makes cash taxes nonzero in profitable years; the NOL deduction is computed after §461(l) disallowed losses (treated as an NOL under §461(l)(2)). NOLs are not allowed to reduce QBI-based computations beyond §199A rules [unverified at primary source: §199A(c)(2) interaction not quoted].
- **Interactions:** §461(l), §382/§383, §163(j) ATI, §199A, §1202, state decoupling.
- **OBBBA change:** None to §172 (OBBBA §70601 changes §461(l)).
- **Stack skill:** income-tax-provision (valuation allowance); year-end-tax-close.

### Excess business loss limitation — IRC §461(l)
- **What it does:** Disallows non-corporate business losses above a threshold; the disallowed amount becomes an NOL carryforward. | **Who:** individuals, trusts, estates (C corporations are not subject); applied at partner or shareholder level for pass-throughs.
- **2026 limits:** Threshold "$256,000 ($512,000 for joint returns)" for 2026 (Rev. Proc. 2025-32 §4.31). An excess business loss is the excess of business deductions over "the sum of— (I) the aggregate gross income or gain ... attributable to such trades or businesses, plus (II) $250,000" indexed (§461(l)(3)(A)). Disallowed amounts "shall be treated as a net operating loss for the taxable year" (§461(l)(2)). Applied "at the partner or shareholder level" (§461(l)(4)(A)) and "after the application of section 469" (§461(l)(6)). Wage-employee deductions are excluded (§461(l)(3)(A) flush).
- **Permanence:** The codified text in the 12/2/2026 release still reads "before January 1, 2027" in §461(l)(1). OBBBA §70601(a) provides that, for taxable years beginning after December 31, 2026, the words "and before January 1, 2029," are struck (the 2022 amendment had moved the end date to 2029), so the limitation continues without an end date (note under §461: "applicable to taxable years beginning after Dec. 31, 2026, subsection (l)(1) of this section is amended by striking 'and before January 1, 2029,'"). I read the combined effect as permanent from 2027.
- **Mechanics:** Form 461; carryover is an NOL (80% limit, §172).
- **Worked example:** A married couple (MFJ) in 2026 has $1,200,000 of active business deductions (including 100% bonus) against $100,000 of business gross income. Excess business loss = $1,200,000 - ($100,000 + $512,000) = $588,000 disallowed and carried forward as NOL. The immediate benefit at 37% is reduced by $217,560 (deferred, then subject to the 80% NOL limit).
- **Substantiation file:** Form 461 computation, entity K-1 detail by business, §469 worksheet (applied first).
- **Risk tier:** CORE.
- **IRS position / key traps:** Real estate professional losses and active farm losses are inside the limit once §469 releases them. Capital gains and losses are excluded from the computation except as §461(l)(3)(B) allows.
- **Interactions:** Throttles §168(k), §179 and cost-segregation benefits for active owners; §469 first; §199A; §172.
- **OBBBA change:** §70601(a) struck the sunset date (effective for years beginning after 12/31/2026, see Permanence above) and §70601(b) re-based the inflation adjustment: for years beginning after 12/31/2025 the $250,000 amount is increased by the §1(f)(3) cost-of-living adjustment determined by substituting "2024" for "2016" (§461(l)(3)(C)).
- **Stack skill:** owner-1040-integration (gap for dedicated EBL workpaper).

### Passive activity rules, real estate professional status, and the short-term rental rule — IRC §469
- **What it does:** Passive losses offset only passive income. Two doors out: real estate professional status (rental real estate becomes non-passive if the taxpayer materially participates) and rentals with short average stays, which are not "rental activities" so ordinary material participation rules apply. | **Who:** individuals, estates, trusts, closely held C corps and personal service corps (§469(a)); partners and S corporation shareholders.
- **2026 limits:**
  - Real estate professional: "more than one-half of the personal services performed in trades or businesses by the taxpayer during such taxable year are performed in real property trades or businesses in which the taxpayer materially participates" (§469(c)(7)(B)(i)) and "more than 750 hours" (§469(c)(7)(B)(ii)). On a joint return one spouse must satisfy both tests separately (§469(c)(7)(B) flush).
  - Election to treat all rental real estate interests as one activity (§469(c)(7)(A) flush); made "by filing a statement with the taxpayer's original income tax return for the taxable year" (Reg. §1.469-9(g)(3)).
  - Small landlord allowance: "shall not exceed $25,000" (§469(i)(2)), reduced "by 50 percent of the amount by which the adjusted gross income of the taxpayer for the taxable year exceeds $100,000" (§469(i)(3)(A)). These amounts are not indexed.
  - Short-term rental rule: an activity involving tangible property "is not a rental activity" if "the average period of customer use for such property is seven days or less" (Reg. §1.469-1T(e)(3)(ii)(A)); the 30-day rule applies where significant personal services are provided (§1.469-1T(e)(3)(ii)(B)).
  - Material participation tests include 500 hours (Temp. Reg. §1.469-5T(a)(1)) and "more than 100 hours ... not less than the participation ... of any other individual" (§1.469-5T(a)(3)).
  - Vacation-home overlay: a dwelling is used as a residence if personal use exceeds "the greater of— (A) 14 days, or" 10% of rental days (§280A(d)(1)).
- **Mechanics:** Form 8582; election statement for the single-activity election; time logs by date and task.
- **Worked example (the "cost seg + STR loophole"):** A couple earning $400,000 of W-2 income buys a $900,000 vacation rental in 2026 with an average guest stay of 5 days, no significant services, and one spouse logs 300 hours (more than any property manager). A cost segregation study plus 100% bonus produces a $200,000 first-year tax loss. Because the average stay is seven days or less, the activity is not a rental activity under §1.469-1T(e)(3)(ii)(A), and with 100+ hours exceeding any other participant the owner materially participates under §1.469-5T(a)(3); the loss is non-passive and offsets W-2 income, saving $74,000 at 37%, subject to §461(l) (threshold $512,000, not binding here). If a manager or cleaner logs more hours than the owner, the loss stays passive.
- **Substantiation file:** Contemporaneous time log (date, hours, task), booking platform records showing average stay, cost segregation report, personal-use day count, property manager agreement and manager hours.
- **Risk tier:** CORE for the statutory real estate professional rules; PLANNING for the short-term rental route; AGGRESSIVE where hours are reconstructed after the fact [litigated frequently; case citations not fetched].
- **IRS position / key traps:** Hours as an employee do not count toward real estate professional status unless the employee is a 5% owner [unverified at primary source: §469(c)(7)(D)(ii) not quoted]. Courts disallow estimates and "ballpark" logs. Personal use above 14 days (or 10% of rental days) can turn the dwelling into a residence subject to §280A limits (§280A(d)(1), (c)(5)). §1411 NIIT still applies to rental income that remains passive.
- **Interactions:** §461(l) applies after §469 (§461(l)(6)); §168(k); §1411; §163(j) real property election; §199A (rental trade or business); §280A.
- **OBBBA change:** None.
- **Stack skill:** owner-1040-integration; fixed-asset-tax-depreciation (cost segregation).

### Net investment income tax — IRC §1411
- **What it does:** Adds 3.8% on the lesser of net investment income or the excess of modified AGI over a threshold. | **Who:** individuals, estates, trusts (not C corporations).
- **2026 limits:** "a tax equal to 3.8 percent of the lesser of— (A) net investment income for such taxable year, or" the MAGI excess (§1411(a)(1)). Thresholds: "$250,000" joint, ½ of that for married filing separately, and "$200,000" in any other case (§1411(b)); these are not indexed (no inflation adjustment in the statute text). Net investment income reaches income from a passive activity or trading (§1411(c)(2)), while income "derived in the ordinary course of a trade or business not described in paragraph (2)" is outside it (§1411(c)(1)(A)(i)).
- **Mechanics:** Form 8960; material participation planning (see §469) moves pass-through income out of NII; §1411(c)(4) limits gain on sale of a partnership or S corporation interest to the deemed asset sale gain.
- **Worked example:** MFJ with MAGI $500,000 and net investment income $180,000: tax = 3.8% x lesser of $180,000 or ($500,000 - $250,000 = $250,000) = $6,840. If the couple's S corporation pass-through income of $150,000 is non-passive because the spouse materially participates, that income is not NII; had it been passive, NII would be $330,000 and the tax 3.8% x $250,000 = $9,500.
- **Substantiation file:** Time logs supporting material participation, Form 8960, K-1 detail, passive activity grouping statements.
- **Risk tier:** CORE.
- **IRS position / key traps:** Active interest in a partnership or S corporation is not NII only if the activity is non-passive; real estate professional status does not by itself make rentals non-passive for §1411 without material participation [unverified at primary source: Reg. §1.1411-4 not quoted]. SE tax and NIIT do not overlap by design.
- **Interactions:** §469, §1402, §199A, §1202 (QSBS gain excluded from NII to the extent excluded), §121 gain.
- **OBBBA change:** None.
- **Stack skill:** owner-1040-integration; qsbs-1202-planning.

### Qualified business income deduction — IRC §199A
- **What it does:** Lets non-corporate owners deduct up to 20% of qualified business income from pass-throughs and sole proprietorships (plus 20% of qualified REIT dividends and PTP income). | **Who:** sole proprietors, partners, S corporation shareholders, trusts and estates; not C corporations (§199A(a): "a taxpayer other than a corporation").
- **2026 limits:**
  - Deduction is the lesser of the combined QBI amount or "20 percent of the excess (if any) of— (A) the taxable income of the taxpayer for the taxable year, over (B) the net capital gain" (§199A(a)).
  - Wage/UBIA limit above the threshold: the greater of "50 percent of the W-2 wages" or the sum of "25 percent of the W-2 wages ... plus 2.5 percent of the unadjusted basis immediately after acquisition of all qualified property" (§199A(b)(2)(B)).
  - 2026 threshold amounts (Rev. Proc. 2025-32 §4.26): joint $403,500, phase-in ends $553,500; all other returns $201,750 and $276,750; married filing separately $201,775 and $276,775.
  - Phase-in range: threshold plus "$75,000 ($150,000 in the case of a joint return)" (§199A(b)(3)(B)(i)(I), (d)(3)), widened from $50,000/$100,000 by OBBBA.
  - Specified service trades or businesses (SSTB) lose the deduction fully above the phase-in range; SSTB means §1202(e)(3)(A) services (without engineering and architecture), investment management, trading and dealing (§199A(d)(2)).
  - Minimum deduction: "greater of— (A) the amount ... or (B) $400" for taxpayers with at least "$1,000" of active QBI (§199A(i)); both amounts are indexed after 2026 (§199A(i)(3)).
  - Permanence: OBBBA §70105 struck the sunset; effective for taxable years beginning after 12/31/2025 (P.L. 119-21 §70105(c)).
- **Mechanics:** Form 8995 or 8995-A; aggregation elections and the entity-level wage allocation matter above the threshold. S corporation reasonable wages reduce QBI but raise W-2 wages for the limit (see S corporation entry).
- **Worked example:** Single S corporation owner, 2026 taxable income $180,000 (below the $201,750 threshold, in the 24% bracket per Rev. Proc. 2025-32 §4.01 Table 3), QBI $200,000. Deduction = lesser of 20% x $200,000 = $40,000 or 20% x $180,000 = $36,000, so $36,000. Tax saved at 24% = $8,640. If taxable income were $300,000 and the business is an SSTB, the deduction is zero.
- **Substantiation file:** Form 8995/8995-A worksheet, W-2 wages and UBIA by trade or business, SSTB analysis memo, aggregation statement, QBI loss carryforward schedule.
- **Risk tier:** CORE (SSTB classification and aggregation are PLANNING).
- **IRS position / key traps:** Reasonable compensation affects QBI; guaranteed payments and wages are not QBI. SSTB "crack and pack" splitting is scrutinized under Reg. §1.199A-5(c) [unverified at primary source: reg text cached but not quoted]. The deduction is computed after §461(l), §469 and §172 effects.
- **Interactions:** §1402 (QBI excludes wages and guaranteed payments), §163(j) ATI ignores §199A deduction, PTET (PTET reduces QBI), §1411, §1202.
- **OBBBA change:** Permanent; phase-in range widened to $75,000/$150,000; $400 minimum deduction; [P.L. 119-21 §70105].
- **Stack skill:** qbi-199a-planning.

### State and local tax deduction cap and pass-through entity tax (PTET) — IRC §164(b)(6)-(7), Notice 2020-75
- **What it does:** The individual SALT deduction is capped; an elective entity-level state income tax paid by a partnership or S corporation is deductible in computing entity income and so bypasses the cap. | **Who:** partnerships and S corporations in states with a PTET election; owners who itemize.
- **2026 limits:**
  - Cap: "applicable limitation amount" of "$40,000" for 2025 and "$40,400" for 2026 (§164(b)(7)(A)(i)-(ii)); 101% of the prior-year amount for 2027-2029 (§164(b)(7)(A)(iii)); "$10,000" for tax years beginning after 2029 (§164(b)(7)(A)(iv)).
  - Phase-down: reduced "by 30 percent of the excess (if any) of the taxpayer's modified adjusted gross income over the threshold amount" (§164(b)(7)(B)(i)); 2026 threshold "$505,000" (§164(b)(7)(B)(ii)(II)); the limit cannot fall below $10,000 (§164(b)(7)(B)).
  - Business-incurred taxes are outside the cap: the cap does not apply to "taxes ... paid or accrued in carrying on a trade or business" (§164(b)(6) flush).
  - PTET: Notice 2020-75 announces regulations under which Specified Income Tax Payments "are deductible by partnerships and S corporations in computing their non-separately stated income or loss" (§3.01), applying to payments made "on or after November 9, 2020" (§4).
- **Mechanics:** State election (annual or irrevocable, varies); entity pays estimated tax in the year the deduction is wanted (Notice 2020-75 §3.02); owners take a state credit or exclusion; K-1 reporting of PTET. Payment timing matters: a payment after December 31 for a calendar-year deduction is generally deductible in the year paid.
- **Worked example:** An S corporation with two 50% owners earns $2,000,000 ordinary income in 2026 and pays a 5% state PTET of $100,000 in 2026. Each owner's share of the entity deduction is $50,000; saved at 37% = $18,500 each, $37,000 total, whereas with a personal MAGI above the phase-down range the SALT cap is already $10,000 (floor) and personal state tax payments produce no federal benefit. (State credit to the owners offsets their state tax; net federal benefit equals the deduction x rate.)
- **Substantiation file:** State election confirmations, proof of payment dates, K-1 state tax statements, owner state credit worksheets.
- **Risk tier:** CORE (Notice 2020-75 is IRS guidance that taxpayers may rely on; the proposed regulations are described as forthcoming).
- **IRS position / key traps:** The benefit depends on whether the owner is capped; with the cap raised to $40,400 and phase-down starting at $505,000, the PTET benefit is reduced for owners below the threshold. Residents of a state with an unfavorable credit mechanism may lose the state-level offset [unverified at primary source: state law not within this atlas]. QBI is reduced by PTET (deductions reduce QBI).
- **Interactions:** §199A, §461(h) (timing), §469, state returns, partner basis (PTET reduces basis as a deductible expense).
- **OBBBA change:** §70120 raised the individual cap to $40,000 (2025), $40,400 (2026), indexing at 1% to 2029, then $10,000 from 2030, with a phase-down for MAGI above $500,000 ($505,000 in 2026); it did not change the PTET regime [P.L. 119-21 §70120].
- **Stack skill:** ptet-salt-planning.

### Reasonable compensation and S corporation distributions — IRC §§1401, 1402, 3101, 3121; Reg. §31.3121(d)-1
- **What it does:** S corporation shareholder-employees must be paid reasonable wages for services; remaining profit distributed as dividends is not subject to payroll tax. The planning point is the gap between the 15.3% payroll rate on wages and 0% on distributions. Self-employed sole proprietors and general partners pay SE tax on all net earnings. | **Who:** S corporation owner-employees (also C corporation owner-employees, for the deduction side).
- **2026 limits:**
  - Employee payroll tax: "6.2 percent of the wages" (§3101(a)) and "1.45 percent" (§3101(b)(1)), matched by the employer; additional Medicare "0.9 percent" above the §3101(b)(2) threshold.
  - SE tax: "12.4 percent" (§1401(a)) and "2.9 percent" (§1401(b)(1)) of self-employment income.
  - 2026 Social Security wage base: "$184,500 for remuneration paid in 2026" (SSA notice, Docket SSA-2025-0255).
  - Officers: "Generally, an officer of a corporation is an employee of the corporation," except an officer who "performs only minor services and who neither receives nor is entitled to receive, directly or indirectly, any remuneration" (Reg. §31.3121(d)-1(b)).
  - Reasonableness is the standard of §162(a)(1) ("reasonable allowance for ... compensation for personal services actually rendered").
- **Mechanics:** Payroll via Form 941 and W-2 for S corporation officers; distributions follow pro rata ownership; Rev. Rul. 74-44 (distributions not wages) is the typical citation [unverified at primary source: irs.gov copy returned HTTP 404 in this environment]. Document the reasonable compensation study (role, hours, market data, e.g., RCReports-type surveys or BLS data).
- **Worked example:** S corporation owner earns $300,000 of profit from the business; reasonable wage supported at $120,000. Payroll tax at 15.3% on $120,000 (all within the $184,500 base) = $18,360 (employee and employer halves combined). Taking $300,000 as wages would cost $184,500 x 12.4% + $300,000 x 2.9% = $22,878 + $8,700 = $31,578 (ignoring the additional Medicare tax). Difference: $13,218 of payroll tax saved by distributing $180,000 as profit rather than wages (plus income tax effects through §199A). As a sole proprietor, SE tax on $300,000 of net earnings would apply across the full amount [arithmetic; 92.35% factor not applied].
- **Substantiation file:** Written reasonable compensation analysis, job description and time records, comparable pay data, board minutes approving compensation, payroll records, Form 1120-S with officer compensation on line 7.
- **Risk tier:** CORE when wages are supportable; AGGRESSIVE where wages are zero or token. [Case law frequently cited includes Joseph Radtke, P.C. v. United States (E.D. Wis. 1989), Spicer Accounting v. United States (9th Cir. 1990), and David E. Watson, P.C. v. United States, 668 F.3d 1008 (8th Cir. 2012) -- unverified at primary source: opinion text not reachable.]
- **IRS position / key traps:** The IRS may recharacterize distributions as wages. Low wages also reduce retirement plan contribution capacity (compensation base for §415/§404) and QBI W-2 wage limit effects. Health insurance for more-than-2% shareholders is a W-2 item (see §162(l) entry). Partners: guaranteed payments and distributive share of general partners are SE income (§1402(a)); limited partner exception in §1402(a)(13) [unverified at primary source: not quoted].
- **Interactions:** §199A (wages are not QBI but support W-2 limit), §401(k)/§415 compensation bases, §162(l), §1411, state unemployment tax.
- **OBBBA change:** None.
- **Stack skill:** s-corp-owner-compensation; payroll-tax-compliance.

### Hiring your children — IRC §3121(b)(3), §3306(c)(5) and income tax rules
- **What it does:** Wages paid to a child for genuine services shift income to the child's lower bracket and can be exempt from FICA when the employer is a sole proprietorship or a partnership owned only by the parents. | **Who:** sole proprietors and partnerships owned entirely by parents; not corporations.
- **2026 limits:**
  - FICA exception: "service performed by a child under the age of 18 in the employ of his father or mother" (§3121(b)(3)(A)). A partnership qualifies only if "the requisite family relationship exists between the employee and each of the partners" (Reg. §31.3121(b)(3)-1(c)). "Services performed in the employ of a corporation are not within the exception" (Reg. §31.3121(b)(3)-1(d)), with a narrow exception for certain disregarded entities. S corporation and C corporation employers pay FICA on the child's wages.
  - The wages must be reasonable (§162(a)(1)) for services actually rendered.
  - Child's tax: wages are taxable income to the child, reduced by the standard deduction. For a dependent in 2026 it "cannot exceed the greater of (1) $1,350, or (2) the sum of $450 and the individual's earned income" (Rev. Proc. 2025-32 §4.14(2)), and the ceiling is the $16,100 amount for unmarried individuals (§4.14(1)).
  - FUTA: "service performed by an individual in the employ of his son, daughter, or spouse, and service performed by a child under the age of 21 in the employ of his father or mother" is excluded from FUTA employment (§3306(c)(5)).
- **Mechanics:** Real job, written job description, timesheets, payroll through the business (W-2 and withholding, or exemption from FICA where eligible), age-appropriate duties, pay at market rates, payment into the child's own account.
- **Worked example:** A sole proprietor in the 37% bracket pays his 16-year-old $15,000 for filing, social media and cleaning (documented 600 hours at $25/hour). The business deducts $15,000, saving $5,550 of income tax at 37%. The child's standard deduction is the lesser of $16,100 and ($15,000 + $450) = $15,450, so her taxable income is $0 and her federal income tax is $0 [computed from Rev. Proc. 2025-32 §4.14]. Because the employer is a sole proprietorship and she is under 18, no FICA applies; a corporate employer would owe 15.3% x $15,000 = $2,295 of combined payroll tax on the same wages. Net family income-tax saving is $5,550 [arithmetic].
- **Substantiation file:** Job description, time records, payroll records and W-2, bank transfers to the child's account, evidence of work product, comparable wages for similar roles.
- **Risk tier:** PLANNING (legitimate when services are real and wages reasonable); AGGRESSIVE if no real work.
- **IRS position / key traps:** Wages that exceed the value of services are not deductible; wages for household chores are not business expenses. For S corporations and C corporations, the FICA exemption is lost.
- **Interactions:** §162(a)(1), §3121(b)(3), Roth IRA contributions by the child based on earned income, kiddie tax (not applied to earned income), §199A (wages reduce QBI).
- **OBBBA change:** None.
- **Stack skill:** payroll-tax-compliance (gap for a family-employment skill).


---

## Part 2. Compensation and benefits

### 2.1 Health benefits: §105/§106, ICHRA, QSEHRA, §125, §223, §162(l)
- **What it does / who:** Employer-paid health coverage is excluded from the employee's income (§106) and reimbursements are tax-free (§105). A cafeteria plan (§125) lets employees pay premiums and FSA contributions pre-tax. HSAs (§223) give a deduction, tax-free growth and tax-free medical withdrawals. Self-employed owners and more-than-2% S corporation shareholders get an above-the-line deduction (§162(l)).
- **2026 limits:**
  - HSA contribution: $4,400 self-only, $8,750 family. VERIFIED: "deductible health plan is $4,400." and "deductible health plan is $8,750." (Rev. Proc. 2025-19). The $1,000 age-55 catch-up is statutory (§223(b)(3)) [unverified at primary source: not quoted in this pass].
  - HDHP minimum deductible $1,700 self-only / $3,400 family. VERIFIED: "not less than $1,700 for self-only coverage or $3,400 for family coverage" (Rev. Proc. 2025-19).
  - Health FSA: $3,400, carryover $680. VERIFIED: "spending arrangements is $3,400. If the cafeteria plan permits the carryover of unused" (Rev. Proc. 2025-32 §4).
  - QSEHRA reimbursement caps for 2026 [unverified at primary source: Rev. Proc. 2025-25 figures not located in the cache; check before use].
  - OBBBA: telehealth and other remote care may be disregarded when testing HDHP status. VERIFIED: "(E) Safe harbor for absence of deductible for telehealth" (§223(c)(2)(E)). Direct primary care arrangements are not treated as a disqualifying health plan. VERIFIED: "A direct primary care service arrangement shall not be treated as a health plan for purposes of subparagraph (A)(ii)." Bronze and catastrophic marketplace plans as HDHP-eligible [unverified at primary source: not quoted in this pass].
- **Mechanics:** ICHRA (Reg. §54.9802-4) lets an employer reimburse individual-market premiums by class of employee with no dollar cap; the employer must offer on the same terms within a class and send a notice. §162(l): for a >2% S corporation shareholder the corporation pays or reimburses the premium, includes it in Box 1 W-2 wages (not FICA wages), and the shareholder deducts it under §162(l). Self-employed deduction is limited to earned income from the business and is unavailable for months when eligible for an employer-subsidized plan. VERIFIED: "there shall be allowed as a deduction under this section an amount equal to the amount paid during the taxable year for insurance which constitutes medical care for" (§162(l)(1)).
- **Worked example:** S corporation owner-employee (35% marginal federal rate, 2.9% Medicare not applicable to the premium) funds a family HSA to $8,750 through payroll under a §125 plan. Federal income tax saved = $8,750 x 35% = $3,062.50; FICA saved on a §125 payroll contribution = $8,750 x 15.3% = $1,338.75 only if the shareholder is not a >2% owner (>2% owners cannot participate in §125 plans, so contributions are made outside §125 and deducted on Form 1040). For a >2% owner, the saving is the income tax of $3,062.50 [arithmetic].
- **Substantiation file:** Plan document, ICHRA notice, class definitions, premium receipts, HSA eligibility records, W-2 Box 1 inclusion for >2% owners.
- **Risk tier:** CORE (HSA, §125 for non-owners, §162(l)); PLANNING (ICHRA class design); AVOID (reimbursing owner-employee premiums outside the Notice 2008-1 mechanics).
- **IRS position / traps:** Notice 2008-1 conditions the >2% shareholder deduction on the premium being established by the corporation and reported in W-2 wages [unverified at primary source: Notice 2008-1 is cached but not quoted here]. HSA contributions by non-owner employees through §125 escape FICA; >2% S corporation shareholders and partners cannot use §125.
- **Interactions:** §1402 (SE tax base not reduced by §162(l)), §199A (QBI reduced by §162(l)), §280G none, ACA affordability.
- **OBBBA change:** HSA telehealth safe harbor made permanent; DPC arrangements compatible with HSAs; bronze/catastrophic HSA eligibility [unverified at primary source].
- **Stack skill:** gap (no benefits-design skill).

### 2.2 Dependent care §129, educational assistance §127, transportation §132(f)
- **What it does:** Tax-free employer fringe benefits: dependent care assistance, student loan or tuition help, qualified transportation.
- **2026 limits:**
  - §129 exclusion: VERIFIED "shall not exceed $7,500 ($3,750 in the case of a separate return by a married individual)." (OBBBA raised it from $5,000).
  - §127 exclusion: VERIFIED "If, but for this paragraph, this section would exclude from gross income more than $5,250"; VERIFIED indexing: "In the case of any taxable year beginning after 2026, both of the $5,250 amounts" (so 2027 and later are indexed, 2026 stays $5,250).
  - §132(f): VERIFIED monthly limit "is $340." for both transit and parking (Rev. Proc. 2025-32 §4.16).
- **Worked example:** Corporation pays $5,250 of tuition for a non-owner employee (22% bracket, 7.65% employee FICA, 7.65% employer FICA). Employee tax saved = $5,250 x (22% + 7.65%) = $1,556.63; employer saves $5,250 x 7.65% = $401.63 [arithmetic]. §127 and §129 benefits to >5% owners are limited by the owner-concentration tests (§127(b)(3), §129(d)(4)) [unverified at primary source: not quoted].
- **Substantiation file:** Written plan, nondiscrimination testing, expense receipts, Form 2441 information for §129.
- **Risk tier:** CORE.
- **Traps:** Owner share of §129/§127 benefits may not exceed 25% of the total; qualified transportation is not deductible by the employer after TCJA (§274(a)(4)) [unverified at primary source: not quoted in this pass].
- **OBBBA change:** §129 cap $5,000 to $7,500; §127 indexing begins after 2026; student-loan repayment under §127 made permanent [unverified at primary source].
- **Stack skill:** gap.

### 2.3 Qualified plans: §401(k), §402(g), §415, §401(a)(17), §404
- **What it does:** Pre-tax or Roth deferrals plus employer contributions.
- **2026 limits (Notice 2025-67), all VERIFIED:**
  - Deferrals: "is increased from $23,500 to $24,500."
  - Defined contribution limit: "is increased in 2026 from $70,000 to $72,000."
  - Defined benefit limit: "is increased from $280,000 to $290,000."
  - Compensation limit: "is increased from $350,000 to $360,000."
  - Catch-up: "from $7,500 to $8,000" (ages 60-63 remain $11,250).
  - Roth catch-up wage threshold: "is increased from $145,000 to $150,000."
- **Employer deduction limit:** VERIFIED "25 percent of the compensation otherwise paid or accrued during the taxable year to the beneficiaries" (§404(a)(3)). Timing: VERIFIED "a taxpayer shall be deemed to have made a payment on the last day of the preceding taxable year if the payment is on account of such taxable year" (§404(a)(6)), so employer contributions may be made up to the extended return date.
- **Mechanics:** Employee deferrals are not part of the 25% limit. Profit-sharing contribution up to the lesser of 25% of eligible pay or the §415(c) limit. A solo 401(k) for a sole proprietor: employee deferral $24,500 plus up to 20% of net earnings from self-employment (after the SE tax deduction) up to the combined $72,000.
- **Worked example:** S corporation owner paid W-2 wages of $150,000, 35% bracket. Deferral $24,500 plus profit-sharing 25% x $150,000 = $37,500, total $62,000 (below $72,000). Income tax deferred = $62,000 x 35% = $21,700; the corporation's contribution of $37,500 is a deduction that also reduces K-1 income [arithmetic]. Roth deferral gives no current deduction.
- **Substantiation file:** Plan document, adoption agreement, Form 5500 (needed once assets exceed $250,000 for one-participant plans [unverified at primary source: threshold not quoted]), contribution computation, testing.
- **Risk tier:** CORE.
- **Traps:** Late deferral deposit; exceeding 402(g) across multiple employers; compensation definition for self-employed individuals; ADP/ACP and top-heavy testing.
- **OBBBA change:** None to limits; SECURE 2.0 Roth catch-up rule now effective for high earners per the threshold above.
- **Stack skill:** gap (retirement plan design).

### 2.4 SEP, SIMPLE, cash balance and §412
- **SEP (§408(k)):** Employer contributions up to 25% of compensation capped at the §415(c) $72,000 limit, deductible by the extended due date (§404(h) and §404(a)(6)). Compensation limit $360,000 VERIFIED above.
- **SIMPLE:** Deferral limit VERIFIED "is increased from $16,500 to $17,000." Employer match or 2% nonelective.
- **Cash balance / defined benefit:** §415(b) limit VERIFIED at $290,000. Deduction is the actuarially determined contribution under §404(a)(1) subject to §412 minimum funding; a plan requires an enrolled actuary, annual funding and a Form 5500 [unverified at primary source: §404(a)(1) and §412 text not quoted].
- **Worked example:** Owner age 55 of a profitable professional practice (37% bracket) adds a cash balance plan with a $150,000 funded contribution next to a 401(k). Federal tax deferral = $150,000 x 37% = $55,500 per year [arithmetic]; payroll and §199A interactions reduce the net benefit (the deduction reduces QBI).
- **Risk tier:** PLANNING; requires consistent funding for multiple years and employee coverage testing under §410(b) and §401(a)(4).
- **Traps:** Abusive 412(e)(3) and "springing cash value" life insurance arrangements (Notice 2007-81, Rev. Rul. 2004-20) [unverified at primary source: not fetched]; plan terminations within a few years invite a "not a bona fide plan" challenge.
- **OBBBA change:** None.
- **Stack skill:** gap.

### 2.5 Equity compensation: §83, §83(b), §409A, §422, §423, §280G, §162(m)
- **§83(b):** Election must be made within 30 days of transfer. VERIFIED: "shall be made not later than 30 days after the date of such transfer." No extension exists; a late election is invalid [unverified at primary source: Reg. §1.83-2 text not re-quoted in this pass, though the file is cached].
- **§409A:** Noncompliant deferred compensation is taxed when vested plus a 20% additional tax and premium interest. VERIFIED: "an amount equal to 20 percent of the compensation which is required to be included in gross income." and "the interest determined under this clause for any taxable year is the amount of interest at the underpayment rate plus 1 percentage point". Safe harbor valuation and discounted-option rules in Reg. §1.409A-1(b)(5) [unverified at primary source: not quoted].
- **ISOs (§422):** VERIFIED "(d) $100,000 per year limitation" and holding periods "no disposition of such share is made by him within 2 years from the date of the granting of the option nor within 1 year after the transfer". ISO exercise is an AMT preference item [unverified at primary source].
- **ESPP (§423):** VERIFIED "in no case may such rate exceed $25,000 of fair market value of such stock" and "an amount equal to 85 percent of the fair market value of the stock at the time such option is granted, or".
- **§280G/§4999:** VERIFIED "equals or exceeds an amount equal to 3 times the base amount." and "a tax equal to 20 percent of the amount of such payment." Private companies can cleanse through a more than 75% shareholder vote (§280G(b)(5)) [unverified at primary source: not quoted].
- **§162(m):** Public company deduction cap of $1,000,000 per covered employee. OBBBA adds, for taxable years beginning after 2026, the five highest compensated employees. VERIFIED: "in the case of taxable years beginning after December 31, 2026, such employee is among the 5 highest compensated employees for the taxable year".
- **Worked example (83(b)):** Founder receives 1,000,000 restricted shares at $0.001 FMV, vesting over 4 years. Election within 30 days: income = $1,000 (zero if paid for at FMV); later appreciation of $5,000,000 is long-term capital gain at 20% = $1,000,000, instead of ordinary income at 37% = $1,850,000 on vesting. Saving $850,000 [arithmetic at stated rates; ignores NIIT].
- **Substantiation:** Signed 83(b) with proof of mailing within 30 days, 409A valuation report, board approvals, option ledger.
- **Risk tier:** CORE (83(b), 409A valuation); PLANNING (ISO/AMT timing, NQDC design); AGGRESSIVE (backdated or discounted options).
- **OBBBA change:** §162(m) expansion as quoted.
- **Stack skill:** gap (equity-comp skill missing).

### 2.6 NQDC and split-dollar
- **NQDC:** Must satisfy §409A (election timing, fixed payment events). Employer deduction deferred until the employee includes (§404(a)(5), verified in Part 1 year-end bonus entry). Rabbi trust funding protects against employer discretion but not creditors.
- **Split-dollar:** Reg. §1.7872-15 loan regime and §1.61-22 economic benefit regime [unverified at primary source: 1.7872-15 is cached but not quoted in this pass].
- **Risk tier:** PLANNING; AVOID for employer-owned life insurance without §101(j) notice and consent.
- **Stack skill:** gap.

### 2.7 §45E small employer pension startup credit
- **What it does:** Credit for the costs of establishing a retirement plan. VERIFIED: 50% of startup costs ("the small employer pension plan startup cost credit determined under this section for any taxable year is an amount equal to 50 perce[nt]") with a per-year cap of the greater of "(A) $500, or" the per-employee amount for non-highly compensated employees, up to $5,000 [unverified at primary source: per-employee amount, 3-year period and the 100-employee limit are in §45E(b)].
- **Worked example:** 8-employee employer (all 8 are eligible non-highly-compensated employees) incurs $6,000 of qualified startup costs in year 1. Rate: 100%, not 50%, for employers with 50 or fewer employees (§45E(e)(4): "subsection (a) shall be applied by substituting "100 percent" for "50 percent""). Cap: greater of $500 or the lesser of $250 × 8 = $2,000 and $5,000, so $2,000 (§45E(b)(1)). Credit = lesser of 100% × $6,000 = $6,000 and $2,000 = **$2,000** per year for the first credit year and the 2 following years (§45E(b)(1)); the same costs are not deductible to the extent of the credit (§45E(e)(2)). A separate employer-contribution credit applies to contributions to a defined contribution plan (§45E(f)) [arithmetic; quotes verified at US Code release point 119-154].
- **Risk tier:** CORE. **Stack skill:** gap.

---

## Part 3. Credits

### 3.1 §41 research credit and §41(h) payroll offset
- **What it does:** Credit for qualified research expenses (QREs).
- **Rates (VERIFIED):** Regular credit "20 percent of the excess (if any) of" QREs over a base; alternative simplified credit "equal to 14 percent of so much of the qualified research expenses for the taxable year as exceeds 50 percent of the average".
- **Payroll offset for startups:** VERIFIED "The amount specified in any election made under this subsection shall not exceed $250,000." and the gross receipts test "of such entity for the taxable year is less than $5,000,000". The statute adds a further $250,000 for years after 2022 (against the employer share of Medicare tax) [Statute line: "the amount in subclause (I) shall be increased by $250,000"].
- **Mechanics:** QREs are wages, supplies and 65% of contract research. Domestic research is expensed under §174A; the §280C(c) reduction applies unless the reduced credit election is made [unverified at primary source: §280C not quoted]. A 4-part test (technological in nature, permitted purpose, elimination of uncertainty, process of experimentation). Reg. §1.41-4 is cached.
- **Worked example:** Software firm with $800,000 of QRE wages. ASC credit: base = 50% of 3-year average QREs; assuming a prior average of $400,000, excess = $800,000 - $200,000 = $600,000 and credit = 14% x $600,000 = $84,000 [arithmetic; assumption stated]. Under the reduced credit election the credit is 79% of that (21% haircut) [unverified at primary source].
- **Substantiation file:** Project lists, time records or interviews, wage allocations, contemporaneous documentation, Form 6765 sections.
- **Risk tier:** PLANNING; AGGRESSIVE for broad allocations without documentation.
- **IRS position:** Cases requiring documentation of the process of experimentation (e.g., Siemer Milling, Little Sandy Coal) [unverified at primary source: opinions not fetched].
- **OBBBA change:** §174A restores immediate expensing of domestic research expenditures, simplifying the credit/deduction interplay.
- **Stack skill:** gap (R&D credit skill).

### 3.2 WOTC §51
- **Status:** VERIFIED: "shall not include any amount paid or incurred to an individual who begins work for the employer after December 31, 2025." No WOTC for hires after 2025 unless Congress extends it. As of December 2026, no extension is confirmed in the cached primary sources [unverified at primary source: a later enactment cannot be excluded].
- **Planning:** Claim for hires through 12/31/2025 using the Form 8850 filed within 28 days of the start date [unverified at primary source: 28-day rule not quoted here]; wages credit up to 40% of the first $6,000 for most categories.
- **Risk tier:** CORE (for 2025 hires only). **Stack skill:** gap.

### 3.3 §45S paid family and medical leave
- **Status:** Permanent after OBBBA. VERIFIED: "struck out subsec. (i)" (the sunset). Policy must pay at least half of normal wages: "The policy requires that the rate of payment under the program is not less than 50 percent of the wages normally paid to such employee for services performed for the employer." The credit rate runs from 12.5% increased by 0.25 points per point above 50%, up to 25% ("12.5 percent increased (but not above 25 percent)").
- **Worked example:** Employer pays 100% of wages during $40,000 of qualifying leave. Rate = 12.5% + 0.25 x 50 = 25%; credit = 25% x $40,000 = $10,000 [arithmetic from statute rate; the OBBBA §70304 amendments also permit premiums paid to insurers to count].
- **Risk tier:** CORE. **Stack skill:** gap.

### 3.4 §45B FICA tip credit
- **What:** Credit equal to the employer FICA on tips above the minimum wage level. VERIFIED: "the employer social security credit determined under this section for the taxable year is an amount equal to the excess employer social security tax paid or incurred".
- **Worked example:** Restaurant with $200,000 of qualifying tips: 7.65% x $200,000 = $15,300 credit; the wage deduction is reduced by the credit [arithmetic].
- **OBBBA:** Extends the credit to certain beauty service businesses [unverified at primary source: not quoted].
- **Risk tier:** CORE.

### 3.5 §45F employer-provided child care credit
- **OBBBA §70401 (VERIFIED):** rate "substituted '40 percent (50 percent in the case of an eligible small business)' for '25 percent'." Cap: "shall not exceed $500,000 ($600,000 in the case of an eligible small business)." Indexing after 2026.
- **Worked example:** Small business spends $1,000,000 on a qualified on-site child care facility; 50% x $1,000,000 = $500,000, below the $600,000 cap [arithmetic].
- **Risk tier:** PLANNING (facility must meet state licensing and the enrollment/principal-business tests [unverified at primary source: not quoted]).

### 3.6 §179D, §45L, §48E/§45Y
- **§179D:** VERIFIED sunset: "This section shall not apply with respect to property the construction of which begins after June 30, 2026." 2026 inflation-adjusted rate: "deduction under § 179D(b)(2) is $0.59 increased (but not above $1.19) by $0.02 for". Property under construction before 7/1/2026 still qualifies.
- **§45L:** VERIFIED "This section shall not apply to any qualified new energy efficient home acquired after June 30, 2026."
- **§48E/§45Y:** Wind and solar facilities have a termination rule (VERIFIED heading "(4) Termination for wind and solar facilities"); placed-in-service after 2027 unless construction began by the statutory date [unverified at primary source: subparagraph text not quoted; confirm Treasury begin-construction guidance].
- **Risk tier:** PLANNING; deadlines are binding.
- **Stack skill:** gap.

---

## Strategy literature map

| Strategy | Code sections | Risk tier | When worth it (est. USD materiality threshold) |
|---|---|---|---|
| Hire your kids | §3121(b)(3), §162, §63(c)(5) | PLANNING | Sole proprietor or partnership with business income above about $30,000 and real child work; saving roughly $5,000 or more |
| Augusta rule | §280A(g) | PLANNING | Home suited to business meetings, tax-rate 32%+, rental of 14 days or fewer; saving about $5,000-$15,000; documentation and market rate essential |
| Cost seg + STR loophole | §168(k), §469(c)(7)/Reg. §1.469-1T(e)(3), §461(l) | PLANNING / AGGRESSIVE | Property basis above about $750,000 and high W-2 income; first-year deduction above about $150,000 |
| PTET | §164(b)(6), state PTET statutes | CORE | Pass-through income above about $200,000 in a PTET state and SALT cap already used |
| Cash balance + 401(k) stack | §401(k), §404, §412, §415(b) | PLANNING | Owner age 45+, steady profit above about $300,000 and a small, stable staff |
| Solo or profit-sharing 401(k) | §401(k), §404(a)(3) | CORE | Any owner with net income above about $60,000 |
| Accountable plan | Reg. §1.62-2 | CORE | Any entity reimbursing employee expenses above about $2,000/yr |
| S corporation reasonable comp | §1402, §3121, Reg. §31.3121(d)-1 | PLANNING | Net business income above about $100,000; saving about $5,000-$20,000 SE tax |
| Management company | §162, §482, §267 | AGGRESSIVE | Multiple related operating entities and pass-through income above about $500,000; heavy documentation required |
| Captive insurance (§831(b)) | §831(b), §162 | AGGRESSIVE | Premiums above about $500,000 and genuine risk distribution; IRS listed-transaction risk [unverified at primary source: not fetched] |
| R&D credit + §174A | §41, §174A, §41(h) | PLANNING | Qualified research wages above about $150,000 |
| ICHRA/HSA | §105, §106, §223, Reg. §54.9802-4 | CORE | Any employer; HSA saving about $3,000 per family |
| §83(b) early exercise / founder equity | §83(b), §409A, §1202 | CORE | Any restricted-stock grant with a low current FMV |
| ISO/ESPP planning | §422, §423, §55 | PLANNING | Option gain above about $100,000 |
| §280G cleansing | §280G(b)(5) | PLANNING | Private target with change-of-control payments over 3x base amount |
| NQDC | §409A, §404(a)(5) | PLANNING | Executive pay above about $500,000 wanting deferral |
| Employer child care credit | §45F | PLANNING | Child care spend above about $200,000 |
| Paid leave credit | §45S | CORE | Qualifying leave pay above about $20,000 |
| Year-end accrual and bonus timing | §461(h), §404(a)(5), §267 | CORE | Accrual-basis taxpayers with year-end bonuses above about $50,000 |
| §174A/§163(j)/§461(l) planning | §174A, §163(j), §461(l) | PLANNING | Businesses with research cost or interest above about $250,000 or losses above the §461(l) cap ($256,000/$512,000 in 2026) |
