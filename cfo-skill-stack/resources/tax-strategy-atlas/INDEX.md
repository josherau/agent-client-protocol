# Tax strategy atlas: index

Contents: How to use · Index of all 93 entries · Coverage gaps · Atlas inconsistencies found while indexing

As of 2026-12-08. One row per atlas entry, in atlas order: entries 1-37 are in [building-blocks-operations-comp.md](building-blocks-operations-comp.md), entries 38-93 in [building-blocks-capital-exit-wealth.md](building-blocks-capital-exit-wealth.md). Verified quotes for every statutory figure are in `_work/claims-1.jsonl` and `_work/claims-2.jsonl`.

## How to use

- Start from an event, not this table: [`tax-strategy-lens`](../../skills/tax-strategy-lens/SKILL.md) maps business events to these levers, screens them for materiality and grades them on the risk ladder. Use this index to find the entry and the skill that executes it.
- "Executes" names the live stack skill as of this date. It replaces the atlas "Stack skill" lines, many of which were written before skills shipped and still say "gap".
- Tier is the atlas tier on the entry itself (CORE / PLANNING / AGGRESSIVE / AVOID). Where the entry gives a split tier, both are shown.
- "(section added)" marks the gaps closed with a new section in an existing skill on 2026-12-08 (22 in all: the first five, then 17 more); "(new skill)" marks the ten estate, gift and family-wealth entries covered by `owner-wealth-and-estate-planning`.

## Index of all 93 entries

| # | Plain name | IRC section | Who benefits | Tier | Executes | Entry |
|---|---|---|---|---|---|---|
| 1 | Ordinary business expenses | §162 | Any business | CORE | `year-end-tax-close` | [entry](building-blocks-operations-comp.md#ordinary-and-necessary-business-expenses--irc-162) |
| 2 | Repairs vs capitalization; de minimis safe harbor | §263(a); Reg. §1.263(a)-1(f), -3(h) | Any business buying assets or repairing property | CORE | `fixed-asset-tax-depreciation` | [entry](building-blocks-operations-comp.md#capitalization-vs-repair-de-minimis-and-small-taxpayer-safe-harbors--irc-263a-treas-reg-1263a-1-to--3) |
| 3 | Section 179 expensing | §179 | Businesses buying equipment | CORE | `fixed-asset-tax-depreciation` | [entry](building-blocks-operations-comp.md#section-179-expensing--irc-179) |
| 4 | Bonus depreciation; qualified production property | §168(k), §168(n) | Asset buyers; manufacturers building plants | CORE / PLANNING (§168(n)) | `fixed-asset-tax-depreciation` | [entry](building-blocks-operations-comp.md#bonus-depreciation--irc-168k-and-new-168n-qualified-production-property) |
| 5 | Cost segregation | §168; Rev. Proc. 87-56 | Owners of commercial or rental buildings | PLANNING | `fixed-asset-tax-depreciation`, `accounting-method-changes` | [entry](building-blocks-operations-comp.md#cost-segregation--irc-168-class-lives-rev-proc-87-56-irs-pub-946) |
| 6 | Vehicle caps and heavy SUVs | §280F, §179(b)(5) | Businesses buying vehicles | PLANNING | `fixed-asset-tax-depreciation` | [entry](building-blocks-operations-comp.md#passenger-auto-caps-heavy-suvs-and-trucks-over-6000-lb--irc-280f-and-179b5) |
| 7 | Meals, entertainment, employee events | §274 | Any business | CORE | `year-end-tax-close` (section added: Meals policy and account mapping) | [entry](building-blocks-operations-comp.md#meals-entertainment-and-employee-events--irc-274) |
| 8 | Home office | §280A(c) | Owners working from home | CORE | `owner-1040-integration` (section added: Home sale, sole-proprietor home office and the giving plan) (S corporation case stays in `s-corp-owner-compensation`) | [entry](building-blocks-operations-comp.md#home-office--irc-280ac) |
| 9 | Augusta Rule (home rented under 15 days) | §280A(g) | Homeowners with a business entity | PLANNING | `s-corp-owner-compensation` (section added) | [entry](building-blocks-operations-comp.md#augusta-rule--irc-280ag) |
| 10 | Accountable plans | §62(c); Reg. §1.62-2 | Employers incl. owner-employees | CORE | `s-corp-owner-compensation` | [entry](building-blocks-operations-comp.md#accountable-plans--irc-62c-treas-reg-162-2) |
| 11 | Recurring item exception | §461(h)(3) | Accrual-method businesses | CORE | `year-end-tax-close`, `accounting-method-changes` | [entry](building-blocks-operations-comp.md#recurring-item-exception--irc-461h3) |
| 12 | Year-end bonuses (2½-month rule) | §404(a)(5), §267(a)(2) | Accrual-method employers | CORE | `year-end-tax-close` | [entry](building-blocks-operations-comp.md#year-end-bonuses-the-2½-month-rule-and-related-party-accruals--irc-404a5-267a2-temp-reg-1404b-1t) |
| 13 | Advance payments deferral | §451(c); Reg. §1.451-8 | Businesses billing in advance | CORE | `revenue-recognition-606`, `accounting-method-changes` | [entry](building-blocks-operations-comp.md#advance-payments--irc-451c-and-reg-1451-8) |
| 14 | Small-business method exemptions (cash, inventory, UNICAP) | §448(c), §263A(i), §471(c), §460(e) | Businesses under the USD 32M receipts test | CORE | `accounting-method-changes` | [entry](building-blocks-operations-comp.md#small-business-accounting-method-exemptions--irc-448c-263ai-471c-460e) |
| 15 | Domestic R&E expensing | §174A, §174 | Companies doing research or software development | CORE | `rd-expensing-and-credit` | [entry](building-blocks-operations-comp.md#research-or-experimental-expenditures--irc-174a-new-and-174-foreign) |
| 16 | Business interest limit | §163(j) | Leveraged businesses over the receipts test | CORE | `debt-financing-selector` | [entry](building-blocks-operations-comp.md#business-interest-limitation--irc-163j) |
| 17 | Net operating losses | §172 | Loss-making businesses | CORE | `income-tax-provision` | [entry](building-blocks-operations-comp.md#net-operating-losses--irc-172) |
| 18 | Excess business loss limit | §461(l) | Owners with large pass-through losses | CORE | `owner-1040-integration` | [entry](building-blocks-operations-comp.md#excess-business-loss-limitation--irc-461l) |
| 19 | Passive loss rules, real estate professional, short-term rentals | §469 | Owners with rental activity | CORE / PLANNING | `owner-1040-integration` | [entry](building-blocks-operations-comp.md#passive-activity-rules-real-estate-professional-status-and-the-short-term-rental-rule--irc-469) |
| 20 | Net investment income tax | §1411 | High-income owners, passive investors | CORE | `owner-1040-integration` | [entry](building-blocks-operations-comp.md#net-investment-income-tax--irc-1411) |
| 21 | QBI deduction | §199A | Pass-through owners | CORE | `qbi-199a-planning` | [entry](building-blocks-operations-comp.md#qualified-business-income-deduction--irc-199a) |
| 22 | SALT cap and PTET | §164(b)(6)-(7); Notice 2020-75 | Pass-through owners in PTET states | CORE | `ptet-salt-planning` | [entry](building-blocks-operations-comp.md#state-and-local-tax-deduction-cap-and-pass-through-entity-tax-ptet--irc-164b6-7-notice-2020-75) |
| 23 | S corp reasonable compensation | §§1401-1402, 3101, 3121 | S corp owner-employees | CORE / AGGRESSIVE if token | `s-corp-owner-compensation`, `payroll-tax-compliance` | [entry](building-blocks-operations-comp.md#reasonable-compensation-and-s-corporation-distributions--irc-1401-1402-3101-3121-reg-313121d-1) |
| 24 | Hiring your children | §3121(b)(3), §3306(c)(5) | Sole props and parents-only partnerships | PLANNING | `payroll-tax-compliance` (section added) | [entry](building-blocks-operations-comp.md#hiring-your-children--irc-3121b3-3306c5-and-income-tax-rules) |
| 25 | Health benefits (HSA, §125, ICHRA, QSEHRA) | §§105, 106, 125, 223, 162(l) | Employers and employees; >2% S owners | CORE / PLANNING (ICHRA) | `headcount-cost-modeling` (section added) | [entry](building-blocks-operations-comp.md#21-health-benefits-105106-ichra-qsehra-125-223-162l) |
| 26 | Dependent care, education, transit benefits | §129, §127, §132(f) | Employers and employees | CORE | `headcount-cost-modeling` (section added) | [entry](building-blocks-operations-comp.md#22-dependent-care-129-educational-assistance-127-transportation-132f) |
| 27 | Qualified retirement plans (401(k), profit sharing) | §§401(k), 402(g), 415, 401(a)(17), 404 | Owners and employees | CORE | `retirement-plan-tax-design` | [entry](building-blocks-operations-comp.md#23-qualified-plans-401k-402g-415-401a17-404) |
| 28 | SEP, SIMPLE, cash balance | §408(k), §408(p), §412 | Owners 45+ with stable profit | PLANNING | `retirement-plan-tax-design` | [entry](building-blocks-operations-comp.md#24-sep-simple-cash-balance-and-412) |
| 29 | Equity compensation (§83(b), ISO, ESPP, 409A, §280G) | §§83, 409A, 422, 423, 280G, 162(m) | Employees and founders | CORE / PLANNING | `equity-incentive-design`; §280G in `ma-tax-structuring` | [entry](building-blocks-operations-comp.md#25-equity-compensation-83-83b-409a-422-423-280g-162m) |
| 30 | Nonqualified deferred comp and split-dollar | §409A, §101(j) | Executives and owners | PLANNING | `equity-incentive-design` (section added: Nonqualified deferred compensation and split-dollar) | [entry](building-blocks-operations-comp.md#26-nqdc-and-split-dollar) |
| 31 | Retirement plan startup credit | §45E | Small employers starting a plan | CORE | `retirement-plan-tax-design`, `tax-credits-and-incentives` | [entry](building-blocks-operations-comp.md#27-45e-small-employer-pension-startup-credit) |
| 32 | Research credit and payroll offset | §41, §41(h) | Research-active companies; startups | PLANNING | `rd-expensing-and-credit` | [entry](building-blocks-operations-comp.md#31-41-research-credit-and-41h-payroll-offset) |
| 33 | Work opportunity credit (2025 hires only) | §51 | Employers hiring targeted groups | CORE | `tax-credits-and-incentives` | [entry](building-blocks-operations-comp.md#32-wotc-51) |
| 34 | Paid family and medical leave credit | §45S | Employers paying leave | CORE | `tax-credits-and-incentives` | [entry](building-blocks-operations-comp.md#33-45s-paid-family-and-medical-leave) |
| 35 | FICA tip credit | §45B | Food and beverage employers | CORE | `tax-credits-and-incentives` | [entry](building-blocks-operations-comp.md#34-45b-fica-tip-credit) |
| 36 | Employer child care credit | §45F | Employers providing child care | PLANNING | `tax-credits-and-incentives` | [entry](building-blocks-operations-comp.md#35-45f-employer-provided-child-care-credit) |
| 37 | Energy deductions and credits (§179D, §45L, §48E/§45Y) | §179D, §45L, §48E, §45Y | Builders and building owners | PLANNING | `tax-credits-and-incentives` | [entry](building-blocks-operations-comp.md#36-179d-45l-48e45y) |
| 38 | Qualified small business stock exclusion | §1202 | C corp founders and investors | CORE / PLANNING | `qsbs-1202-planning` | [entry](building-blocks-capital-exit-wealth.md#qualified-small-business-stock-exclusion--irc-1202) |
| 39 | QSBS rollover | §1045 | QSBS holders selling before 5 years | PLANNING | `qsbs-1202-planning` | [entry](building-blocks-capital-exit-wealth.md#qsbs-rollover--irc-1045) |
| 40 | Like-kind exchange | §1031 | Real estate owners | CORE / PLANNING | `ma-tax-structuring` | [entry](building-blocks-capital-exit-wealth.md#like-kind-exchange--irc-1031) |
| 41 | Involuntary conversions | §1033 | Owners of condemned or destroyed property | CORE | `fixed-asset-tax-depreciation` (section added: Involuntary conversions (IRC §1033)) | [entry](building-blocks-capital-exit-wealth.md#involuntary-conversions--irc-1033) |
| 42 | Installment sales | §453 | Sellers taking notes or earnouts | CORE | `ma-tax-structuring` | [entry](building-blocks-capital-exit-wealth.md#installment-sales--irc-453) |
| 43 | Interest charge on large installment notes | §453A | Sellers with notes over USD 5M | CORE | `ma-tax-structuring` | [entry](building-blocks-capital-exit-wealth.md#interest-on-large-installment-obligations--irc-453a) |
| 44 | Disposition of installment obligations | §453B | Holders of installment notes | CORE | `ma-tax-structuring` (section added: Note dispositions, spin-offs and OZ 2.0) | [entry](building-blocks-capital-exit-wealth.md#disposition-of-installment-obligations--irc-453b) |
| 45 | Opportunity Zones (1.0 and 2.0) | §§1400Z-1, 1400Z-2 | Investors with capital gains | PLANNING | `ma-tax-structuring` (section added: Note dispositions, spin-offs and OZ 2.0) (OZ 1.0 inclusion on 12/31/2026 stays in `tax-planning-meeting`) | [entry](building-blocks-capital-exit-wealth.md#opportunity-zone-regime-oz-10-and-oz-20--irc-1400z-1-1400z-2) |
| 46 | Capital asset and §1231 gain | §§1221, 1231 | Sellers of business property | CORE | `fixed-asset-tax-depreciation` | [entry](building-blocks-capital-exit-wealth.md#capital-asset-and-1231-gain--irc-1221-1231) |
| 47 | Depreciation recapture | §§1245, 1250 | Sellers of depreciated assets | CORE | `fixed-asset-tax-depreciation`, `purchase-price-allocation` | [entry](building-blocks-capital-exit-wealth.md#depreciation-recapture--irc-1245-1250) |
| 48 | Small business stock ordinary loss | §1244 | Founders of failed small corporations | CORE | `tax-planning-meeting` | [entry](building-blocks-capital-exit-wealth.md#small-business-stock-ordinary-loss--irc-1244) |
| 49 | Worthless securities and bad debts | §165(g) | Parents of failed subsidiaries; investors | PLANNING | `tax-planning-meeting` | [entry](building-blocks-capital-exit-wealth.md#worthless-securities-and-bad-debt-losses--irc-165g) |
| 50 | Home sale exclusion | §121 | Owners selling their residence | CORE | `owner-1040-integration` (section added: Home sale, sole-proprietor home office and the giving plan) | [entry](building-blocks-capital-exit-wealth.md#home-sale-exclusion--irc-121) |
| 51 | Tax-free incorporation | §351, §357(c) | Founders contributing property | CORE | `entity-selection-conversion`, `ma-tax-structuring` | [entry](building-blocks-capital-exit-wealth.md#incorporation-and-capital-contributions--irc-351-with-357c) |
| 52 | Tax-free reorganizations | §368 | Merging corporations and their shareholders | CORE / PLANNING | `ma-tax-structuring` | [entry](building-blocks-capital-exit-wealth.md#reorganizations--irc-368-a-b-c-d-f-g) |
| 53 | Corporate spin-offs | §355 | Corporations dividing businesses | PLANNING | `ma-tax-structuring` (section added: Note dispositions, spin-offs and OZ 2.0) | [entry](building-blocks-capital-exit-wealth.md#corporate-spin-offs--irc-355) |
| 54 | Deemed asset sales | §338(h)(10), §336(e), §338(g) | S corp sellers and buyers | CORE / AGGRESSIVE if S validity doubtful | `ma-tax-structuring`, `purchase-price-allocation` | [entry](building-blocks-capital-exit-wealth.md#deemed-asset-sales--irc-338h10-336e-338g) |
| 55 | F-reorganization step-up | §368(a)(1)(F); Rev. Rul. 2008-18 | S corp sellers and buyers | CORE | `ma-tax-structuring`, `purchase-price-allocation` | [entry](building-blocks-capital-exit-wealth.md#f-reorganization-step-up-structure--irc-368a1f-rev-rul-2008-18) |
| 56 | Purchase price allocation and amortization | §1060, §197 | Buyers and sellers of a business | CORE | `purchase-price-allocation` | [entry](building-blocks-capital-exit-wealth.md#purchase-price-allocation-and-amortization--irc-1060-197) |
| 57 | Related-party depreciable sales trap | §1239, §267 | Owners selling assets to their own entities | CORE (trap) | `intercompany-transfer-pricing` (section added: Related-party sales of depreciable property and family loans) | [entry](building-blocks-capital-exit-wealth.md#related-party-depreciable-sales--irc-1239-see-also-267) |
| 58 | Partnership allocations | §704(b), §704(c) | Partnerships and LLCs | CORE / PLANNING | `entity-selection-conversion` (section added: Partnership traps: allocations, disguised sales and the PTP rule) | [entry](building-blocks-capital-exit-wealth.md#partnership-allocations--irc-704b-704c) |
| 59 | Disguised sales | §707(a)(2); Reg. §1.707-3 | Partners contributing then taking cash | CORE (trap) | `entity-selection-conversion` (section added: Partnership traps: allocations, disguised sales and the PTP rule) | [entry](building-blocks-capital-exit-wealth.md#disguised-sales-and-disguised-payments--irc-707a2-reg-1707-3) |
| 60 | Partnership contributions, distributions, hot assets | §§721, 731, 751 | Partners and LLC members | CORE | `entity-selection-conversion`, `ma-tax-structuring` | [entry](building-blocks-capital-exit-wealth.md#partnership-contributions-distributions-and-hot-assets--irc-721-731-751) |
| 61 | Inside basis step-up | §743(b), §754 | Buyers of partnership interests | CORE | `ma-tax-structuring` | [entry](building-blocks-capital-exit-wealth.md#inside-basis-step-up-on-partnership-interest-transfers--irc-743b-754) |
| 62 | Profits interests | Rev. Proc. 93-27, 2001-43; §83 | LLC service providers | CORE | `equity-incentive-design` | [entry](building-blocks-capital-exit-wealth.md#profits-interests-for-service-providers--rev-proc-93-27-rev-proc-2001-43-irc-83-721) |
| 63 | Carried interest holding period | §1061 | Fund and carry holders | CORE / AGGRESSIVE avoidance | `equity-incentive-design` | [entry](building-blocks-capital-exit-wealth.md#carried-interest-holding-period--irc-1061) |
| 64 | Publicly traded partnership trap | §7704 | LLCs with many or traded interests | CORE (trap) | `entity-selection-conversion` (section added: Partnership traps: allocations, disguised sales and the PTP rule) | [entry](building-blocks-capital-exit-wealth.md#publicly-traded-partnership-trap--irc-7704) |
| 65 | Management company and entity stacking | §482, §269, §267, §61 | Groups of related entities | PLANNING / AGGRESSIVE without staff | `intercompany-transfer-pricing`, `holdco-operating-model` | [entry](building-blocks-capital-exit-wealth.md#management-company-and-entity-stacking--irc-482-269-267-61-assignment-of-income) |
| 66 | Foreign-derived deduction (FDDEI) | §250 | C corps with foreign sales | CORE | `international-tax-compliance-basics` | [entry](building-blocks-capital-exit-wealth.md#foreign-derived-deduction-eligible-income-fddei-formerly-fdii--irc-250) |
| 67 | Net CFC tested income (NCTI) | §951A, §960 | US shareholders of foreign subsidiaries | CORE | `international-tax-compliance-basics` | [entry](building-blocks-capital-exit-wealth.md#net-cfc-tested-income-ncti-formerly-gilti--irc-951a) |
| 68 | Foreign dividends deduction | §245A | C corps with foreign subsidiaries | CORE | `international-tax-compliance-basics` (section added: Foreign dividends deduction (IRC §245A)) | [entry](building-blocks-capital-exit-wealth.md#foreign-dividends-deduction--irc-245a) |
| 69 | Interest-charge DISC | §§991-997 | Pass-through and closely held exporters | PLANNING (statute CORE) | `international-tax-compliance-basics` (section added) | [entry](building-blocks-capital-exit-wealth.md#interest-charge-disc-ic-disc--irc-991-997) |
| 70 | Base erosion and anti-abuse tax | §59A | Large corporations with foreign payments | CORE | `international-tax-compliance-basics` | [entry](building-blocks-capital-exit-wealth.md#base-erosion-and-anti-abuse-tax-beat--irc-59a) |
| 71 | Foreign sellers of partnership interests | §864(c)(8), §1446(f) | Foreign partners; buyers (withholding) | CORE | `international-tax-compliance-basics` | [entry](building-blocks-capital-exit-wealth.md#foreign-sellers-of-partnership-interests--irc-864c8-1446f) |
| 72 | Estate, gift and GST exemption | §2010(c), §2631(c) | Owners with estates over the exemption | CORE | `owner-wealth-and-estate-planning` (new skill, 2026-12-08) | [entry](building-blocks-capital-exit-wealth.md#estate-gift-and-gst-exemption--irc-2010c-2631c) |
| 73 | Annual exclusion gifts | §2503(b) | Families transferring wealth | CORE | `owner-wealth-and-estate-planning` (new skill, 2026-12-08) | [entry](building-blocks-capital-exit-wealth.md#annual-exclusion-gifts--irc-2503b) |
| 74 | GRAT | §2702 | Owners of high-growth assets | CORE / PLANNING | `owner-wealth-and-estate-planning` (new skill, 2026-12-08) | [entry](building-blocks-capital-exit-wealth.md#grantor-retained-annuity-trust-grat--irc-2702) |
| 75 | Sales to grantor trusts (IDGT) | §§671-679 | Owners shifting business value | PLANNING | `owner-wealth-and-estate-planning` (new skill, 2026-12-08) | [entry](building-blocks-capital-exit-wealth.md#intentionally-defective-grantor-trusts-and-sales-to-idgts--irc-671-679) |
| 76 | Intra-family and affiliate loans at AFR | §7872, §1274(d) | Families and related entities | CORE | `intercompany-transfer-pricing` (section added: Related-party sales of depreciable property and family loans) | [entry](building-blocks-capital-exit-wealth.md#intra-family-loans-and-the-afr--irc-7872-1274d) |
| 77 | Estate inclusion traps | §§2035, 2036, 2038, 2042 | Grantors of trusts and gifts | CORE (trap) | `owner-wealth-and-estate-planning` (new skill, 2026-12-08) | [entry](building-blocks-capital-exit-wealth.md#estate-inclusion-traps--irc-2035-2036-2038-2042) |
| 78 | Valuation discounts | §2704 | Families gifting entity interests | PLANNING | `owner-wealth-and-estate-planning` (new skill, 2026-12-08) | [entry](building-blocks-capital-exit-wealth.md#valuation-discounts-and-the-2704-status--irc-2704) |
| 79 | Special use valuation; estate tax deferral | §2032A, §6166 | Estates of farm and business owners | CORE | `owner-wealth-and-estate-planning` (new skill, 2026-12-08) | [entry](building-blocks-capital-exit-wealth.md#special-use-valuation-and-estate-tax-deferral--irc-2032a-6166) |
| 80 | Charitable remainder trusts | §664 | Owners with appreciated assets before a sale | PLANNING | `exit-readiness-program` (section added) | [entry](building-blocks-capital-exit-wealth.md#charitable-remainder-trusts-cratcrut--irc-664) |
| 81 | Charitable deduction (OBBBA floors and caps) | §170 | Individuals and corporations giving to charity | CORE | `year-end-tax-close`, `tax-planning-meeting` | [entry](building-blocks-capital-exit-wealth.md#charitable-contribution-deduction--irc-170-obbba-changes) |
| 82 | Donor-advised funds and bunching | §4966, §170 | Individuals with large annual giving | CORE | `owner-1040-integration` (section added: Home sale, sole-proprietor home office and the giving plan) | [entry](building-blocks-capital-exit-wealth.md#donor-advised-funds-and-bunching--irc-4966-170) |
| 83 | Private foundations | §§4940-4945 | Families with large giving | CORE / AVOID self-dealing | `owner-wealth-and-estate-planning` (new skill, 2026-12-08) | [entry](building-blocks-capital-exit-wealth.md#private-foundations--irc-4940-4945) |
| 84 | Qualified charitable distributions | §408(d)(8) | IRA owners 70½+ | CORE | `owner-1040-integration` (section added: Home sale, sole-proprietor home office and the giving plan) | [entry](building-blocks-capital-exit-wealth.md#qualified-charitable-distributions--irc-408d8) |
| 85 | 529 plans | §529 | Families saving for education | CORE | `owner-wealth-and-estate-planning` (new skill, 2026-12-08) | [entry](building-blocks-capital-exit-wealth.md#section-529-plans--irc-529) |
| 86 | Trump accounts | §530A | Families with children | CORE | `owner-wealth-and-estate-planning` (new skill, 2026-12-08) | [entry](building-blocks-capital-exit-wealth.md#trump-accounts--irc-530a-obbba-new) |
| 87 | Economic substance doctrine | §7701(o), §6662(b)(6), §6662(i) | Defensive: every planning position | n/a (gate) | `tax-controversy-and-risk` (section added: Economic substance memo and the strict-liability penalty) | [entry](building-blocks-capital-exit-wealth.md#economic-substance-doctrine-and-the-strict-liability-penalty--irc-7701o-6662b6-i-6664c2) |
| 88 | Reportable transaction disclosure and penalties | §§6011, 6707A, 6662A, 6501(c)(10) | Defensive: participants and advisors | n/a (compliance) | `tax-controversy-and-risk` | [entry](building-blocks-capital-exit-wealth.md#reportable-transaction-disclosure-and-penalties--irc-6011-6707a-6662a-6501c10-6707-6708) |
| 89 | Syndicated conservation easements | §170(h)(7); Notice 2017-10 | None: listed transaction | AVOID | `tax-controversy-and-risk` | [entry](building-blocks-capital-exit-wealth.md#syndicated-conservation-easements--irc-170h7-6662b10-6501c10-notice-2017-10) |
| 90 | Micro-captive insurance | §831(b); Reg. §§1.6011-10, -11 | None if listed tests met | AVOID / AGGRESSIVE | `tax-controversy-and-risk` | [entry](building-blocks-capital-exit-wealth.md#micro-captive-insurance--irc-831b-6011-td-10029-90-fr-3534-notice-2016-66) |
| 91 | Other listed transactions and transactions of interest | Reg. §1.6011-4; listed notices | None | AVOID | `tax-controversy-and-risk` | [entry](building-blocks-capital-exit-wealth.md#other-listed-transactions-and-transactions-of-interest-relevant-to-this-atlas) |
| 92 | Substance over form; step transaction | Reg. §1.701-2, §1.6011-4(b)(1) | Defensive: multi-step deals and gifts | PLANNING / AGGRESSIVE | `exit-readiness-program` (section added, partial) | [entry](building-blocks-capital-exit-wealth.md#substance-over-form-and-the-step-transaction-doctrine--reg-1701-2-reg-16011-4b1-7701o) |
| 93 | Employee retention credit (closed) | §3134; OBBBA §70605 | None for new claims | AVOID | `tax-controversy-and-risk` | [entry](building-blocks-capital-exit-wealth.md#employee-retention-credit-closed--irc-3134-and-obbba-70605) |

## Coverage gaps

As of 2026-12-08 every gap on the original list is closed: the 10 entries marked "New skill" are covered by [`owner-wealth-and-estate-planning`](../../skills/owner-wealth-and-estate-planning/SKILL.md), and the 17 marked "Section" have a section in the skill named below. Quotes are verified against primary sources and logged in `verification/wealth-results.jsonl`. The table keeps the original recommendation for the record, and the atlas "Stack skill" lines on these entries are stale.

| # | Entry | Status | Recommendation | Where |
|---|---|---|---|---|
| 72 | Estate, gift and GST exemption | Closed (new skill) | New skill | `owner-wealth-and-estate-planning`: Exemption position and portability (procedure step 1) |
| 73 | Annual exclusion gifts | Closed (new skill) | New skill | `owner-wealth-and-estate-planning`: Transfer techniques: annual exclusion gifts |
| 74 | GRAT | Closed (new skill) | New skill | `owner-wealth-and-estate-planning`: Transfer techniques: GRAT |
| 75 | Sales to grantor trusts (IDGT) | Closed (new skill) | New skill | `owner-wealth-and-estate-planning`: Transfer techniques: sale to an IDGT |
| 77 | Estate inclusion traps | Closed (new skill) | New skill | `owner-wealth-and-estate-planning`: Inclusion-trap screen (§§2035, 2036, 2038, 2042) |
| 78 | Valuation discounts (§2704) | Closed (new skill) | New skill | `owner-wealth-and-estate-planning`: Transfer techniques: valuation discounts and §2704 |
| 79 | Special use valuation; §6166 deferral | Closed (new skill) | New skill | `owner-wealth-and-estate-planning`: "Special-use valuation and §6166 for operating businesses" and the liquidity-at-death calculator (Formulas) |
| 83 | Private foundations | Closed (new skill) | New skill | `owner-wealth-and-estate-planning`: Philanthropy and family accounts: private foundation |
| 85 | 529 plans | Closed (new skill) | New skill | `owner-wealth-and-estate-planning`: Philanthropy and family accounts: 529 plans |
| 86 | Trump accounts (§530A) | Closed (new skill) | New skill | `owner-wealth-and-estate-planning`: Philanthropy and family accounts: §530A Trump accounts |
| 44 | Disposition of installment obligations (§453B) | Closed (section) | Section | `ma-tax-structuring`, section "Note dispositions, spin-offs and OZ 2.0" |
| 53 | Corporate spin-offs (§355) | Closed (section) | Section | `ma-tax-structuring`, section "Note dispositions, spin-offs and OZ 2.0" |
| 45 | Opportunity Zones 2.0 | Closed (section) | Section | `ma-tax-structuring`, section "Note dispositions, spin-offs and OZ 2.0" |
| 41 | Involuntary conversions (§1033) | Closed (section) | Section | `fixed-asset-tax-depreciation`, section "Involuntary conversions (IRC §1033)" |
| 57 | Related-party depreciable sales (§1239) | Closed (section) | Section | `intercompany-transfer-pricing`, section "Related-party sales of depreciable property and family loans" |
| 76 | Intra-family loans at AFR | Closed (section) | Section | `intercompany-transfer-pricing`, section "Related-party sales of depreciable property and family loans" |
| 58 | Partnership allocations (§704(b), (c)) | Closed (section) | Section | `entity-selection-conversion`, section "Partnership traps: allocations, disguised sales and the PTP rule" |
| 59 | Disguised sales (§707) | Closed (section) | Section | `entity-selection-conversion`, section "Partnership traps: allocations, disguised sales and the PTP rule" |
| 64 | Publicly traded partnership trap (§7704) | Closed (section) | Section | `entity-selection-conversion`, section "Partnership traps: allocations, disguised sales and the PTP rule" |
| 68 | Foreign dividends deduction (§245A) | Closed (section) | Section | `international-tax-compliance-basics`, section "Foreign dividends deduction (IRC §245A)" |
| 30 | NQDC and split-dollar | Closed (section) | Section | `equity-incentive-design`, section "Nonqualified deferred compensation and split-dollar" |
| 50 | Home sale exclusion (§121) | Closed (section) | Section | `owner-1040-integration`, section "Home sale, sole-proprietor home office and the giving plan" |
| 8 | Home office, sole proprietor | Closed (section) | Section | `owner-1040-integration`, section "Home sale, sole-proprietor home office and the giving plan" |
| 82 | Donor-advised funds and bunching | Closed (section) | Section | `owner-1040-integration`, section "Home sale, sole-proprietor home office and the giving plan" |
| 84 | Qualified charitable distributions | Closed (section) | Section | `owner-1040-integration`, section "Home sale, sole-proprietor home office and the giving plan" |
| 87 | Economic substance doctrine | Closed (section) | Section | `tax-controversy-and-risk`, section "Economic substance memo and the strict-liability penalty" |
| 7 | Meals and entertainment policy | Closed (section) | Section | `year-end-tax-close`, section "Meals policy and account mapping" |

Five highest-value gaps closed on 2026-12-08 with sections in existing skills (verified atlas cites only):

1. Augusta Rule (entry 9) in [`s-corp-owner-compensation`](../../skills/s-corp-owner-compensation/SKILL.md).
2. IC-DISC (entry 69) in [`international-tax-compliance-basics`](../../skills/international-tax-compliance-basics/SKILL.md).
3. Hiring your children (entry 24) in [`payroll-tax-compliance`](../../skills/payroll-tax-compliance/SKILL.md).
4. Tax-advantaged benefits menu (entries 25-26) in [`headcount-cost-modeling`](../../skills/headcount-cost-modeling/SKILL.md).
5. Pre-sale CRT funding and gift sequencing (entries 80, 92) in [`exit-readiness-program`](../../skills/exit-readiness-program/SKILL.md).

The remaining 27 gaps were closed later on 2026-12-08: 10 by the new skill [`owner-wealth-and-estate-planning`](../../skills/owner-wealth-and-estate-planning/SKILL.md) (entries 72-75, 77-79, 83, 85, 86) and 17 by sections in `ma-tax-structuring`, `fixed-asset-tax-depreciation`, `intercompany-transfer-pricing`, `entity-selection-conversion`, `international-tax-compliance-basics`, `equity-incentive-design`, `owner-1040-integration`, `tax-controversy-and-risk` and `year-end-tax-close` (entries 7, 8, 30, 41, 44, 45, 50, 53, 57-59, 64, 68, 76, 82, 84, 87). Quotes for all 27 are in `verification/wealth-results.jsonl`.

## Atlas inconsistencies found while indexing

1. §45E worked example (operations file, 2.7) states a USD 3,000 credit; with 8 non-HCEs the verified cap is the greater of USD 500 or the lesser of USD 250 × 8 = USD 2,000 and USD 5,000, so USD 2,000 (`skills/*/references/rates-2026.md` §8). Correct the example.
2. Stale "Stack skill" lines: 19 entries say "gap" but a live skill executes them (for example §41, retirement plans, equity compensation, credits, §1031, §453A, §1446(f), listed transactions, ERC).
3. Entry 68 (§245A) and entry 84 (QCD) named skills that did not mention them; both now have sections (2026-12-08).
4. Entries 35 (§45B) and 36 (§45F) have no "Stack skill" line.
5. Entry tier vs literature-map tier differs for §1031, §1045, §7872, IC-DISC and reasonable compensation; micro-captive is "[unverified]" in the operations literature map but verified in Part E. This index uses the entry tier.
6. `tax-controversy-and-risk` records a 2026 court partial vacatur of the micro-captive listing [unverified at primary source]; the atlas still treats it as listed. Checked 2026-12-08: the Federal Register API lists only TD 10029 (2025-01-14) and the 2023 proposed rule for IRS "micro-captive" documents, with no withdrawal or amendment; court opinions not reachable (courtlistener.com blocked). Treat TD 10029 as in force for disclosure; counsel confirms the scope of any court order.
7. The Mann Construction note in the easement entry says "listing above" for Notice 2007-83, which appears below it.
