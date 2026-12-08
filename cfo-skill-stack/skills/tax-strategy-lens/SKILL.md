---
name: tax-strategy-lens
description: >-
  The stack's standing tax lens for any business conversation, not only tax meetings. Maps a business event or
  decision (hiring, equipment, vehicles, real estate, raising capital, pricing and contract terms, year-end, entity
  change, the owner's home and family, R&D, export sales, benefits, retirement, sale of the business, gifting,
  charitable intent, new states, losses, debt) to the tax levers it opens, with IRC section, 2026 figure, risk tier
  and the stack skill that executes each lever. Asks the strategic tax questions in value order, screens levers for
  materiality against implementation and defense cost, and grades positions on a CORE / PLANNING / AGGRESSIVE / AVOID
  ladder with a never-list of listed transactions. Use for "tax angle on this", "after-tax answer", "what tax levers
  does this open", "is this strategy worth it", "is this legit". Not for the
  year-end projection and menu (tax-planning-meeting), return prep (year-end-tax-close), or a lever's mechanics (the
  executing skill it routes to).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, tax-controversy-and-risk, entity-selection-conversion, ma-tax-structuring, qsbs-1202-planning, ptet-salt-planning, s-corp-owner-compensation, fixed-asset-tax-depreciation, retirement-plan-tax-design, rd-expensing-and-credit, international-tax-compliance-basics]
  feeds: [cfo-router, tax-planning-meeting, business-case-evaluator, holdco-capital-allocation, exit-readiness-program, debt-financing-selector, acquisition-strategy-and-sourcing]
---

# Tax Strategy Lens

Produces the **tax lens block** that sits inside any strategic answer: the levers this event opens, the after-tax effect where the cash lands, the deadline that closes each option, the risk tier, and the skill that executes it. Audience: the fractional CFO in a live conversation with an owner, CEO or board, and every stack skill whose doctrine tax lens fires. It spots and ranks; the executing skills compute. Source of every rate and limit: the verified tax strategy atlas ([INDEX](../../resources/tax-strategy-atlas/INDEX.md); quotes in `resources/tax-strategy-atlas/_work/claims-*.jsonl`) and `references/rates-2026.md`. Nothing here is a figure the atlas or the rates file does not hold.

Governing principle: **every business decision has a tax shadow; name it while the decision is still open.** Most tax value is lost before the CPA hears about the event: the machine was ordered after December 31, the stock was gifted after the LOI, the S election was late, the export sales ran through the operating company for years.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition). This skill is the tax lens, so the bullets give the cash, risk, people and value consequences. Lenses firing by default: tax, cash, risk.

- **Rank on after-tax cash at the owner, not on deductions.** A deduction is worth the marginal rate of whoever bears it, and a deferral is worth only its present value; a pass-through's retained income is still a tax cash call on the owners. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf))
- **Most levers are one-way doors with a date.** An §83(b) election, a §1045 rollover, a placed-in-service date or a gift before a binding sale cannot be done later; surface the deadline in the first line, before the analysis. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda))
- **Size the reasonable worst case, not the pitch.** Tax at issue plus the 20% or 40% penalty plus interest plus defense fees is the downside of a PLANNING or AGGRESSIVE lever; correlated positions (an owner's comp, Augusta rent and management fee all tested in one exam) are sized together. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case); [FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing))
- **Whoever sells the strategy is not scoring it.** Promoters, captive managers and appraisers are paid when the owner acts; the tier and the never-list below are applied before any seller presents. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#buying-professional-services-on-outcomes-not-hours); [FW](../../resources/secret-cfo/FRAMEWORKS.md#three-lines-for-ethical-grey-zones))
- **Tax saved now can cost value at exit.** Cost segregation and bonus raise §1245 recapture at sale; a token owner salary is added back by the buyer's QoE; check the exit consequence of every lever. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))

## When to use / when not

| Use | Route instead |
|---|---|
| Any Standard or Full answer where the doctrine tax lens fires (`cfo-router` lens trigger) | Year-end projection, ranked menu and implementation tracker → `tax-planning-meeting` (it calls this skill for its menu) |
| A client mentions an event in the trigger map (live conversation, notes, board pack) | Computing one lever in depth → the executing skill in the trigger map |
| "Is this strategy worth it?" / "Is this legit?" / a promoter pitch | Listed-transaction gate, Form 8886, notices → `tax-controversy-and-risk` |
| Quarterly client review: "what tax questions should we be asking?" | Return preparation and book-to-tax → `year-end-tax-close` |
| Strategy work in a new client's first 90 days | Individual estate and gift briefs → `claude-for-financial-advisors:estate-and-tax-brief` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Entity chart: each entity's tax classification, owners and %, states | `clients/<client>/CLIENT.md` | Yes | STOP. Ask: entity types; owners and %; states; accounting method; CPA. Never assume S vs C. |
| The event or decision in the owner's words, with timing | Conversation, board materials | Yes | Ask "what is changing, when, and is anything signed?" |
| Owner marginal rates (federal, state) and filing status | CLIENT.md tax profile, CPA | Yes for USD sizing | Give the lever list unsized; label "rates not supplied". Never assume 37%. |
| Profit, payroll, receipts (3-year average for §448(c)) | GL, payroll | Yes for thresholds | Mark threshold-dependent levers "not tested". |
| Planned transactions in 24 months: sale, raise, real estate, new state, new country | Owner | Yes | Ask directly; a planned sale reorders everything (question 1). |
| Signed documents: LOI, purchase agreement, equipment PO, lease | Counsel, AP | If they exist | Ask; a binding commitment closes several levers. |
| Vendor quotes for implementation (actuary, engineer, appraiser, counsel) | Client, vendors | For the materiality screen | Show the screen with "cost: quote required". This skill states no fee. |

## Procedure

**Model routing:** steps 1 and 4 (extracting events from notes, pulling thresholds from the atlas and rates file) are mechanical: Haiku subagent or script. Steps 2, 3, 5-8 (question selection, screening, tiering, the lens block) need the top model.

1. **Extract the triggers.** Read the request, the meeting notes or the board pack; list every event that matches a row of the trigger map. *Check:* each event is tied to a row number, or written as "no row: escalate to CPA".
2. **Ask the strategic tax questions** in order (section below). Stop at the first question whose answer dominates the rest (a sale inside 24 months dominates timing levers). *Check:* the lens block names which question drove it.
3. **Open the levers.** For each trigger row, list the levers, the figure and cite, the deadline and the executing skill. Do not recompute a number an executing skill owns: import it. *Check:* every figure carries its atlas or rates-file cite; no rate is stated from memory.
4. **Test the thresholds.** §448(c) receipts (USD 32,000,000, Rev. Proc. 2025-32 §4.30), §199A taxable income, SALT phase-down MAGI, §461(l) loss, QSBS gross assets. *Check:* each threshold shows the client figure [Data] beside the limit.
5. **Run the materiality screen.** Pursue, park or drop each lever (screen below). *Check:* every lever has a PV saving or the word "unsized" with the missing input.
6. **Tier each lever on the risk ladder** and run the never-list. Anything on the never-list stops here and goes to `tax-controversy-and-risk`. *Check:* tier, authority level ("should", "more likely than not", "substantial authority", §6662(d)(2)(B)) and the substantiation file are written for each pursued lever.
7. **Check interactions and the exit.** §199A falls with retirement contributions, PTET and bonus; bonus and cost segregation raise §1245 recapture; §461(l) and §469 can defer the benefit; state conformity differs. *Check:* each pursued lever has one interaction line or "none found".
8. **Write the lens block** (Deliverable) and route each pursued lever to its executing skill with an owner and date. Everything is `proposed`; nothing is filed, elected or paid by this skill.

## Trigger map

Figures: 2026 unless stated. Cites point to the atlas entry (verified quote in `_work/claims-*.jsonl`) or `references/rates-2026.md`. Tier per atlas. "Gap" = no stack skill executes it yet; see the atlas INDEX "Coverage gaps".

| # | Event or decision | Lever it opens | IRC / authority | Figure (cite) | Tier | Executes |
|---|---|---|---|---|---|---|
| 1 | Hiring any employee | Paid family and medical leave credit | §45S | 12.5% rising to 25%; policy pays ≥ 50% of wages (§45S, permanent per OBBBA) | CORE | `tax-credits-and-incentives` |
| 2 | Hiring from targeted groups | WOTC | §51 | No credit for hires starting after 12/31/2025 (§51 as amended) | CORE (2025 hires only) | `tax-credits-and-incentives` |
| 3 | Hiring the owner's children | FICA/FUTA exemption, income shift | §3121(b)(3), §3306(c)(5) | FICA-free under 18, FUTA-free under 21, sole prop or parents-only partnership; child's standard deduction up to USD 16,100 (Rev. Proc. 2025-32 §4.14) | PLANNING | `payroll-tax-compliance` |
| 4 | Hiring engineers, building software | Domestic R&E expensing; research credit; payroll offset | §174A, §41, §41(h) | §174A deduction; ASC 14% over 50% of 3-yr average; offset up to USD 500,000/yr if receipts < USD 5M (rates §4) | CORE / PLANNING | `rd-expensing-and-credit` |
| 5 | Tipped workforce | FICA tip credit | §45B | Employer FICA on tips above the minimum-wage level (§45B(a)) | CORE | `tax-credits-and-incentives` |
| 6 | Employee child care | Child care credit | §45F | 50% for an eligible small business, cap USD 600,000 (40% / USD 500,000 otherwise; OBBBA §70401) | PLANNING | `tax-credits-and-incentives` |
| 7 | Health plan design | HSA, §125, ICHRA, FSA | §223, §125, §105/§106 | HSA USD 4,400 / 8,750 (Rev. Proc. 2025-19); FSA USD 3,400 (Rev. Proc. 2025-32 §4) | CORE; ICHRA classes PLANNING | `headcount-cost-modeling` |
| 8 | Fringe and education benefits | Dependent care, tuition, transit | §129, §127, §132(f) | USD 7,500; USD 5,250; USD 340/month (Rev. Proc. 2025-32 §4.16) | CORE | `headcount-cost-modeling` |
| 9 | Owner health insurance, >2% S shareholder | Above-the-line deduction | §162(l) | Premium in W-2 Box 1, deducted on the 1040 (§162(l)(1); Notice 2008-1) | CORE | `s-corp-owner-compensation` |
| 10 | Setting S corp owner pay | Wages vs distributions | §3121, §1402, §162(a)(1) | 15.3% to the USD 184,500 SS wage base (SSA notice) vs 0% on distributions | CORE; AGGRESSIVE if token | `s-corp-owner-compensation` |
| 11 | Owner expenses (miles, phone, home share) | Accountable plan | §62(c); Reg. §1.62-2 | 30/60/120-day safe harbor (§1.62-2(g)(2)(i)); 72.5 cents/mile (Notice 2026-10) | CORE | `s-corp-owner-compensation` |
| 12 | Starting a retirement plan | Startup credit | §45E | 50% (100% if ≤ 50 employees) of startup cost; cap greater of USD 500 or lesser of USD 250 × NHCEs or USD 5,000 (rates §8) | CORE | `retirement-plan-tax-design` |
| 13 | Owner wants to shelter profit | 401(k) + profit sharing | §402(g), §415(c), §404(a)(3) | USD 24,500 deferral; USD 72,000 DC; 25% of pay deductible; fund by return due date (§404(a)(6)) (Notice 2025-67) | CORE | `retirement-plan-tax-design` |
| 14 | Owner 45+, stable profit | Cash balance stack | §415(b), §412 | USD 290,000 DB limit (Notice 2025-67) | PLANNING | `retirement-plan-tax-design` |
| 15 | Equity grants in a corporation | §83(b), ISO, ESPP, 409A | §83(b), §422, §423, §409A | 30 days, no extension; ISO USD 100,000/yr; 409A failure 20% + interest | CORE / PLANNING | `equity-incentive-design` |
| 16 | Equity to key people in an LLC | Profits interest | Rev. Proc. 93-27, 2001-43; §1061 | No tax at grant; 3-year hold for LTCG on carry (§1061(a)) | CORE | `equity-incentive-design` |
| 17 | Buying equipment | Expensing | §179, §168(k) | §179 USD 2,560,000, phase-out from USD 4,090,000 (Rev. Proc. 2025-32 §4.24); 100% bonus if acquired after 1/19/2025 (§168(k)(1)(A)) | CORE | `fixed-asset-tax-depreciation` |
| 18 | Many small purchases | De minimis safe harbor | Reg. §1.263(a)-1(f) | USD 2,500 per item, USD 5,000 with AFS (Notice 2015-82); election with the return | CORE | `fixed-asset-tax-depreciation` |
| 19 | Buying vehicles | Heavy-vehicle route | §280F, §179(b)(5) | > 6,000 lb GVWR escapes §280F caps; car year-1 cap USD 20,300 with bonus (Rev. Proc. 2026-15); SUV §179 cap USD 32,000 (bonus not capped) | PLANNING | `fixed-asset-tax-depreciation` |
| 20 | Building repairs | Small-taxpayer safe harbor | Reg. §1.263(a)-3(h) | Lesser of 2% of UBIA or USD 10,000; UBIA ≤ USD 1M; receipts ≤ USD 10M | CORE | `fixed-asset-tax-depreciation` |
| 21 | Buying a building | Cost segregation + bonus | §168(e), §168(k); Rev. Proc. 87-56 | 39 / 27.5-yr building; 5/7/15-yr components get 100% bonus; QIP 15-yr (§168(e)(6)) | PLANNING | `fixed-asset-tax-depreciation`, `accounting-method-changes` |
| 22 | Building a plant | Qualified production property | §168(n) | 100%; construction begins after 1/19/2025 and before 1/1/2029; in service before 1/1/2031; 10-yr recapture | PLANNING | `fixed-asset-tax-depreciation` |
| 23 | Energy-efficient construction | §179D / §45L | §179D, §45L | §179D none if construction begins after 6/30/2026; §45L none for homes acquired after 6/30/2026 | PLANNING | `tax-credits-and-incentives` |
| 24 | Owner's rental or short-term rental losses | Non-passive loss route | §469; Reg. §1.469-1T(e)(3)(ii)(A) | Average stay ≤ 7 days; REP > 750 hours; then §461(l) USD 256,000 / 512,000 (Rev. Proc. 2025-32 §4.31) | PLANNING; AGGRESSIVE with reconstructed logs | `owner-1040-integration` |
| 25 | Swapping investment real estate | Like-kind exchange | §1031 | Identify 45 days, close 180 days; related-party 2-yr rule (§1031(f)) | CORE / PLANNING | `ma-tax-structuring` |
| 26 | Property condemned or destroyed | Involuntary conversion | §1033 | Replace within 2 years (3 for condemned business real property) | CORE | `fixed-asset-tax-depreciation` (§1033 section) |
| 27 | Raising equity / C corp formation | QSBS | §1202 | 50/75/100% at 3/4/5 yrs; cap greater of USD 15,000,000 or 10× basis; gross assets ≤ USD 75,000,000 (stock after 7/4/2025) | CORE | `qsbs-1202-planning` |
| 28 | Founder stock that may fail | Ordinary loss | §1244 | USD 50,000 / 100,000 MFJ per year; capital received ≤ USD 1,000,000 | CORE | `tax-planning-meeting` |
| 29 | Contributing property to an entity | Tax-free formation | §351, §721 | 80% control (§368(c)); liabilities over basis taxed (§357(c)) | CORE | `entity-selection-conversion` |
| 30 | Partner contributes, then takes cash | Disguised-sale trap | §707(a)(2); Reg. §1.707-3 | Transfers within 2 years presumed a sale | CORE (trap) | `entity-selection-conversion` (§707 section) |
| 31 | Borrowing | Interest deductibility | §163(j) | 30% of ATI with D&A add-back (permanent, OBBBA §70303); exempt if receipts ≤ USD 32M | CORE | `debt-financing-selector` |
| 32 | Loans to family or affiliates | AFR loans | §7872 | AFR or above; gift loans ≤ USD 10,000 exempt (§7872(c)(2)) | CORE | `intercompany-transfer-pricing` |
| 33 | Annual prepaid contracts | Advance-payment deferral | §451(c) | One-year deferral of the non-AFS portion | CORE | `revenue-recognition-606` |
| 34 | Year-end rebates, recurring liabilities | Recurring item exception | §461(h)(3) | Paid within 8½ months after year-end (9/15/2027 for 2026 [Calc]) | CORE | `year-end-tax-close` |
| 35 | Receipts under the small-business line | Cash method, §471(c), no UNICAP | §448(c) | USD 32,000,000 3-yr average (Rev. Proc. 2025-32 §4.30), aggregated | CORE | `accounting-method-changes` |
| 36 | Export sales, pass-through owner | IC-DISC | §§991-997 | 95% QER test; 4% of receipts or 50% of CTI commission (Reg. §1.994-1(a)) | PLANNING (statute CORE) | `international-tax-compliance-basics` |
| 37 | Export sales, C corporation | FDDEI deduction | §250 | 33.34% deduction, about 14.0% effective (OBBBA §70321) | CORE | `international-tax-compliance-basics` |
| 38 | Foreign subsidiary | NCTI, §960, §245A | §951A, §960(d), §245A | 40% deduction, 12.6% before credits; 90% deemed-paid credit; 100% DRD after 365-day hold | CORE / PLANNING | `international-tax-compliance-basics` |
| 39 | Foreign investor or partner | ECI on exit; withholding | §864(c)(8), §1446(f) | Buyer withholds 10% of amount realized | CORE | `international-tax-compliance-basics` |
| 40 | Year-end bonuses | 2½-month rule | §404(a)(5); Temp. Reg. §1.404(b)-1T; §267(a)(2) | Paid within 2½ months (3/15/2027 for 2026 [Calc]); S shareholders deduct only when paid | CORE | `year-end-tax-close` |
| 41 | Year-end, pass-through in a PTET state | PTET | §164(b)(6)-(7); Notice 2020-75 | SALT cap USD 40,400, cut 30% of MAGI over USD 505,000, floor USD 10,000 at about USD 606,333 (rates §5) | CORE | `ptet-salt-planning` |
| 42 | Year-end, pass-through profit | QBI deduction | §199A | 20%; threshold USD 201,750 single / 403,500 MFJ; phase-in USD 75,000 / 150,000 (Rev. Proc. 2025-32 §4.26) | CORE | `qbi-199a-planning` |
| 43 | Entity choice or conversion | C vs S vs partnership | §11(b), §1362 | 21% C rate vs 37% top individual; Form 2553 within 2 months 15 days | CORE / PLANNING | `entity-selection-conversion` |
| 44 | Several related entities | Management company, fees | §482, §269, §267 | Arm's length; no rate benefit without real staff | PLANNING; AGGRESSIVE without staff | `intercompany-transfer-pricing` |
| 45 | LLC with many investors or a trading platform | PTP trap | §7704 | Corporate tax unless ≥ 90% qualifying income | CORE (trap) | `entity-selection-conversion` (§7704 section) |
| 46 | Owner hosts business meetings at home | Augusta Rule | §280A(g) | Rented < 15 days: income excluded, payer deducts FMV rent | PLANNING | `s-corp-owner-compensation` |
| 47 | Owner works from home | Home office | §280A(c) | Exclusive, regular use; simplified USD 5/sq ft up to 300 sq ft (Pub. 587) | CORE | `owner-1040-integration` (sole prop); `s-corp-owner-compensation` (S corp) |
| 48 | Owner sells the home | Home sale exclusion | §121 | USD 250,000 / 500,000; 2 of 5 years; post-5/6/1997 depreciation not excluded | CORE | `owner-1040-integration` (§121 section) |
| 49 | Loss year | NOL; excess business loss | §172, §461(l) | NOL offsets 80% of taxable income, no expiry; EBL over USD 256,000 / 512,000 becomes NOL | CORE | `owner-1040-integration`, `income-tax-provision` |
| 50 | Failed subsidiary or worthless stock | Ordinary loss | §165(g)(3) | 80% owned, > 90% active receipts; 7-yr refund window (§6511(d)(1)) | PLANNING | `tax-planning-meeting` |
| 51 | Selling the business | Structure and basis step-up | §338(h)(10), §336(e), §368(a)(1)(F), §1060, §197 | Buyer amortizes step-up over 15 yrs; Form 8023 by 15th day of 9th month (rates §10) | CORE / PLANNING | `ma-tax-structuring`, `purchase-price-allocation` |
| 52 | Exit after heavy bonus or cost seg | Recapture | §1245, §1250 | Ordinary rates on §1245; 25% unrecaptured §1250 (§1(h)(1)(E)) | CORE | `ma-tax-structuring` |
| 53 | Seller financing or earnout | Installment sale | §453, §453A, §453B | Recapture in year of sale; interest charge above USD 5,000,000 of notes; gifting the note triggers gain | CORE | `ma-tax-structuring` (§453B section) |
| 54 | Selling QSBS early | QSBS rollover | §1045 | Held > 6 months; reinvest within 60 days | PLANNING | `qsbs-1202-planning` |
| 55 | Selling or buying a partnership interest | Hot assets; inside step-up | §751, §743(b), §754 | Mandatory adjustment if built-in loss > USD 250,000 (§743(d)) | CORE | `ma-tax-structuring` |
| 56 | Change-of-control payments | Golden parachute | §280G, §4999 | ≥ 3× base amount; 20% excise | PLANNING | `ma-tax-structuring` |
| 57 | Capital gain to reinvest | Opportunity Zone 2.0 | §1400Z-2 | Invest within 180 days; 5-yr inclusion, 10% step-up (30% rural); OZ 1.0 gain recognized 12/31/2026 | PLANNING | `ma-tax-structuring` (OZ 2.0 section); `tax-planning-meeting` (OZ 1.0 inclusion) |
| 58 | Gifting to family | Annual exclusion; exemption | §2503(b), §2010(c) | USD 19,000 per donee (Rev. Proc. 2025-32 §4.42); USD 15,000,000 exemption, 40% top rate | CORE | `owner-wealth-and-estate-planning` |
| 59 | Moving business value to heirs | GRAT, IDGT sale, discounts | §2702, §§671-679, §2704, §2036 | Hurdle = §7520 rate; grantor must survive the term; §2036 pulls back retained interests | PLANNING / AGGRESSIVE | `owner-wealth-and-estate-planning` |
| 60 | Charitable intent before an exit | CRT | §664 | Payout 5-50%; remainder ≥ 10%; fund before a binding sale | PLANNING | `exit-readiness-program` |
| 61 | Large annual giving | DAF bunching; foundation | §170, §4966, §4940 | 0.5% AGI floor (§170(b)(1)(I)); corp 1% floor, 10% cap; foundation 1.39% excise, 5% payout | CORE / PLANNING | `owner-1040-integration` (DAF); `owner-wealth-and-estate-planning` (foundation); `year-end-tax-close` (corporate floor) |
| 62 | Owner 70½+ with an IRA | QCD | §408(d)(8) | USD 111,000 (Notice 2025-67), direct to a public charity, not a DAF | CORE | `owner-1040-integration` (QCD section) |
| 63 | Children's education | 529 superfunding; Trump account | §529, §530A | 5 × USD 19,000 = USD 95,000 per donor; K-12 USD 20,000 (§529(e)(3)(A)); §530A up to USD 5,000/yr (OBBBA §70204) | CORE | `owner-wealth-and-estate-planning` |
| 64 | Expanding into a new state | Nexus, apportionment, PTET, sales tax | State law | No federal figure; state rules per executing skill | CORE | `state-income-tax-nexus`, `sales-use-tax-compliance` |
| 65 | Promoter pitch (captive, easement, ERC, foreign pension) | Never-list screen | §6707A, §7701(o) | See risk ladder | AVOID | `tax-controversy-and-risk` |

## The strategic tax questions (ask in this order)

Ordered by the USD typically at stake in the atlas worked examples. Stop when an answer dominates the rest.

1. **Is a sale, recapitalization or ownership change possible within 24 months?** Exit structure dwarfs operating levers: a §1202 exclusion at 4 years saves USD 1,902,000 on a USD 12M gain (atlas §1202 example); a step-up is worth USD 1,750,000 nominal to a buyer on a USD 7M step-up (atlas §338(h)(10) example). Route: `ma-tax-structuring`, `qsbs-1202-planning`, `exit-readiness-program`.
2. **Where does the cash land and who pays?** Entity type, owner marginal rates, tax distributions. A pass-through's retained profit is a cash call on the owners. Route: `entity-selection-conversion`.
3. **Is there a date that closes the option?** §83(b) 30 days; §1045 60 days; §1031 45/180 days; OZ 180 days; Form 2553; placed in service by 12/31; gift or CRT funding before a binding sale; Form 8023.
4. **Can character change?** Ordinary to capital (QSBS, profits interests, §1231), wages to distributions, ordinary commission to qualified dividend (IC-DISC), and the reverse traps (§1239, §1245, §1061, §751).
5. **Can the owner-level stack improve?** Retirement capacity (USD 72,000 DC; cash balance), §199A, PTET in the SALT band, NIIT exposure, §461(l).
6. **Is a credit being left unclaimed?** §41, §45S, §45F, §45E, §45B. Credits are dollar-for-dollar.
7. **Does timing help, and at what rate does it reverse?** Bonus, §179, §451(c), §461(h)(3), bonuses: present value only, and only if next year's rate is not higher.
8. **What does this do in each state?** New nexus, apportionment, PTET mechanics, sales tax on a new offer.
9. **Does a family or charitable goal change the sequence?** Gifting and CRT funding are worth most before value is fixed by a deal.
10. **How strong is the position and what must exist now?** Tier, authority level, substantiation file, disclosure. This is a gate on every lever above, not a lever itself.

## Materiality screen

USD thresholds are the atlas author estimates [Est] (literature maps in both atlas files), not legal thresholds. Implementation and defense cost is a client quote [Data] or the formula below; this skill states no fee.

| Lever | Worth pursuing when [Est] | Implementation needs | Defense exposure if challenged |
|---|---|---|---|
| PTET | Pass-through income > ~USD 200,000 in a PTET state, SALT cap already used | State election, timely payment | Low (Notice 2020-75) |
| Solo / profit-sharing 401(k) | Owner net income > ~USD 60,000 | Plan document, payroll | Low |
| Cash balance + 401(k) | Owner 45+, profit > ~USD 300,000, small stable staff | Actuary, multi-year funding | Medium (coverage testing) |
| S corp reasonable comp | Net income > ~USD 100,000 | Comp study, minutes | Medium; AGGRESSIVE if token wage |
| Accountable plan | Reimbursements > ~USD 2,000/yr | Written plan | Low |
| Hire your kids | Sole prop or parents-only partnership, income > ~USD 30,000, real work | Job description, timesheets, payroll | Medium (reasonableness) |
| Augusta Rule | Home suited to meetings, owner rate 32%+, ≤ 14 days | Lease, comparables, minutes | Medium; read Sinopoli first |
| R&D credit + §174A | Qualified research wages > ~USD 150,000 | Project and time records | Medium |
| Cost seg + STR | Basis > ~USD 750,000 and high W-2 income | Engineering study, time log | Medium to high (hours) |
| IC-DISC | Export receipts > ~USD 2,000,000 and export net income > ~USD 500,000 | DISC entity, commission computation, own bank account | Medium (pricing, export property) |
| QSBS planning | Expected gain > ~USD 1,000,000 | Issuance records, gross-asset schedule | Low if papered |
| Installment sale | Gain > ~USD 1,000,000 paid over 2+ years | Note, security, Form 6252 | Low |
| §1031 | Deferred gain > ~USD 250,000 | Qualified intermediary | Low to medium (holding intent) |
| F-reorg / §338(h)(10) | Price > ~USD 5,000,000, buyer pays for basis | Counsel, Form 8023 or 8869 | Low (ruling-supported) |
| CRT for exit | Appreciated asset > ~USD 2,000,000 before a binding sale, real charitable intent | Trust, qualified appraisal | Medium (sequencing) |
| GRAT / IDGT | Assets > ~USD 2-3M, high growth, unused exemption | Counsel, appraisal | Medium (valuation, §2036) |
| Management company | Related pass-through income > ~USD 500,000 with real staff | Agreements, payroll in the manager | High without staff |
| Captive (§831(b)) | Premium > ~USD 500,000 and real third-party risk | Actuary, risk pool | AVOID if listed tests met |

Screen rule: pursue when PV after-tax saving ≥ 2 × (implementation cost + expected defense cost) [H, house rule; it extends the `tax-planning-meeting` spend filter]; park when it passes only at the high-income case; drop when it fails or the tier is AVOID.

## Risk ladder

| Tier | Meaning (atlas) | Authority to proceed | Substantiation file before acting | Sign-off | Disclosure |
|---|---|---|---|---|---|
| **CORE** | Routine, statute-explicit | "Should" | Source documents, election statements, calculation | CFO; CPA reviews | None |
| **PLANNING** | Legitimate, needs facts and documentation | At least substantial authority (§6662(d)(2)(B)); usually "more likely than not" | The atlas entry's substantiation list, dated before the year-end or transaction; a non-tax business-purpose memo (§7701(o)(1)(B)); third-party study or appraisal where named | CPA signs the position before implementation | Consider Form 8275 where facts are close [unverified at primary source: Form 8275 instructions not fetched] |
| **AGGRESSIVE** | Litigated or contested | Written opinion from tax counsel; never in the default plan | Everything above plus the reasonable worst case: tax + 20% penalty (§6662(a)), 40% if a nondisclosed noneconomic-substance transaction (§6662(i)), no reasonable-cause defense for §7701(o) failures (§6664(c)(2)), plus interest and fees | Owner signs an informed-consent memo with the worst case in USD | Disclose to keep the rate at 20% |
| **AVOID** | Listed transaction, transaction of interest, Dirty Dozen or abusive | Never recommend | If already in: Form 8886 with the return and to OTSA; preserve records | Counsel; `tax-controversy-and-risk` | Mandatory (Reg. §1.6011-4) |

**Never-list** (atlas Part E; irs.gov pages fetched 2026-12-08). Any marketed strategy "the same as or substantially similar to" these (§6707A(c)(2)) is AVOID:

- Syndicated conservation easements (Notice 2017-10; §170(h)(7) disallows a partnership contribution above 2.5 × partners' relevant basis; 40% penalty, §6662(h)(2)(D)).
- Micro-captive insurance where the 10-year loss ratio is under 30% or premiums are financed back to the insured (Reg. §1.6011-10, T.D. 10029); under 60% is a transaction of interest (Reg. §1.6011-11). `tax-controversy-and-risk` records a 2026 court challenge to the listed designation [unverified at primary source]; the tier here does not change.
- Certain distributions from charitable remainder trusts (Reg. §1.643(a)-8); CRAT plus commercial annuity arrangements (listed effective 7/9/2026; notice number to be confirmed against the IRB); sales of CRT interests (Notice 2008-99, transaction of interest).
- Offshore deferred compensation (Notice 2003-22); abusive Roth IRA transactions (Notice 2004-8); S corporation income shifted to a tax-exempt organization (Notice 2004-30); welfare-benefit trusts using cash-value life insurance (Notice 2007-83); basket option contracts (Notice 2015-73).
- Grantor-trust toggling (Notice 2007-73) and successor member interests (Notice 2007-72), transactions of interest.
- Not on the IRS lists but treated as AVOID by the atlas: monetized installment sales; Malta and other foreign "pension" plans; any new or late ERC claim (barred after 1/31/2024, OBBBA §70605(d)); management fees with no staff behind them; inflated non-cash charitable appraisals (Dirty Dozen 2026 item 9).

Penalties if a never-list item is not disclosed: §6707A 75% of the tax decrease, capped at USD 200,000 (USD 100,000 for a natural person) for a listed transaction; §6662A 30% of the understatement; assessment period open until one year after disclosure (§6501(c)(10)).

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Sale, recap or ownership change likely within 24 months | Question 1 governs; suspend timing levers that depend on holding; route to `ma-tax-structuring` first |
| Binding agreement signed | Gift, CRT and sequencing levers on the sold asset are closed (assignment of income); say so |
| Lever's deadline is inside 30 days | Put the date in the first line of the lens block |
| Lever is a deferral only | Value at PV; reject if next year's marginal rate is higher |
| Lever is PLANNING and the substantiation file cannot exist by the deadline | Downgrade to "not achievable this year" |
| Tier AGGRESSIVE | Not in the default plan; owner informed-consent memo and counsel opinion required |
| Tier AVOID or never-list match | Stop; route to `tax-controversy-and-risk`; no USD saving is shown |
| Promoter contingent fee, confidentiality clause or deduction multiple | Treat as AVOID until mapped |
| Executing skill is "gap" | Name the gap, hand to the CPA, log it in the INDEX gap list |
| Figure not in the atlas or rates file | State no figure; write "verify at primary source" |

## Formulas

- **Permanent saving** = Δ taxable income × marginal rate of the payer (entity or owner, federal + state after the SALT cap effect).
- **Deferral PV** = Δ tax × (1 − 1 ÷ (1 + r)^n); r = 7% [Est] as in `tax-planning-meeting`.
- **Expected defense cost** = P(challenge) [Est] × (tax at issue + penalty rate × tax at issue + interest + professional fees [Data]).
- **Net lever value** = PV saving − implementation cost − expected defense cost.
- **Screen ratio** = PV saving ÷ (implementation cost + expected defense cost); pursue at ≥ 2.
- **Character gain** = amount × (ordinary rate − capital or dividend rate), from `references/rates-2026.md` §2.

Worked examples with the arithmetic and cites: `references/lever-economics.md`.

## Deliverable

The **tax lens block**, inserted in the doctrine frame of the host answer:

```
Tax lens (fires: owner taxed on USD 2.0M retained profit; export receipts USD 20M)
- Deadline first: equipment in service by 12/31/2026 (23 days).
- Levers: IC-DISC [PLANNING] ~USD 264,000/yr net [Est] -> international-tax-compliance-basics;
  §179/bonus USD 400,000 [CORE] USD 148,000 deferral (PV only) -> fixed-asset-tax-depreciation;
  Augusta 12 days [PLANNING] USD 6,660 -> s-corp-owner-compensation.
- Parked: cash balance (passes only at high-income case). Dropped: captive pitch (never-list).
- Exit check: bonus raises §1245 recapture at sale. Interaction: IC-DISC commission and bonus cut QBI.
- Position: all levers CORE/PLANNING; substantiation owners named. Confidence 75% the plan holds on exam.
```

At Full depth add a table: # | trigger | lever | figure and cite | tier | PV saving | cost | deadline | executes | owner. Unsized levers list the missing input. Everything is `proposed`.

## Red flags

- A tax lens line with a rate and no cite, or a 2025 figure in a 2026 answer.
- A deduction presented as a saving, with no cash cost or PV.
- A gift, CRT or trust step dated after an LOI with exclusivity or a binding agreement.
- An Augusta, home-office or management-fee position with no comparables, no minutes, no staff.
- A strategy sold with a confidentiality clause, contingent fee or deduction-to-investment multiple.
- QSBS claimed for stock of an S corporation or an excluded service business (§1202(e)(3)).
- Export sales by a pass-through with no IC-DISC review; a C corporation with foreign sales and no FDDEI computation.
- Owner pay at USD 0 or at the SS wage base while profit is several multiples higher.

## Common mistakes

- Waiting for the year-end meeting: most levers here are opened by events in March or July.
- Stating a lever without its executing skill, so nobody owns it.
- Treating every pass-through owner as 37%; rates come from CLIENT.md.
- Ignoring that §199A, PTET, retirement and bonus interact; the sum of the levers is less than the parts.
- Running timing levers in the year before a sale.
- Taking the atlas "Stack skill" line as current; use the INDEX, which maps the live skills.

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Every Standard or Full answer where the tax lens fires | Lens block | CFO (top model) |
| Quarterly client review | Run questions 1-10 against CLIENT.md; refresh the trigger list | CFO; CPA reviews |
| On any trigger event | Lens block within 5 business days, deadline first | CFO |
| Q3-Q4 | Feeds the menu of `tax-planning-meeting` | CFO; CPA |
| January | Swap `references/rates-2026.md`; refresh the atlas figures and INDEX | Stack maintainer |

## Sources

- Tax strategy atlas: `resources/tax-strategy-atlas/building-blocks-operations-comp.md`, `building-blocks-capital-exit-wealth.md`, INDEX; verified quotes in `_work/claims-1.jsonl` and `claims-2.jsonl` (US Code release point 119-154; P.L. 119-21).
- Rev. Proc. 2025-32 (2026 inflation amounts); Notice 2025-67 (plan limits, QCD); Rev. Proc. 2025-19 (HSA); Rev. Proc. 2026-15 (§280F); Notice 2026-10 (mileage); Notice 2020-75 (PTET); T.D. 10029 (micro-captives); Notice 2017-10; irs.gov Listed transactions and Transactions of interest pages (fetched 2026-12-08); IR-2026-30 (Dirty Dozen).
- IRC §§6662, 6664(c)(2), 6707A, 6662A, 6501(c)(10), 7701(o); Reg. §1.6011-4.
- Rates: `references/rates-2026.md`. Verify current as of 2026-12-08; case citations in the atlas are unverified at primary source.
- For tax years beginning in 2027, use references/rates-2027.md.
