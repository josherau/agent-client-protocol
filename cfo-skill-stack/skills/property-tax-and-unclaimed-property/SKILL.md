---
name: property-tax-and-unclaimed-property
description: >-
  Runs the two state-level compliance cycles that sit outside income tax: business personal property (BPP) tax
  (asset-to-jurisdiction map, rendition, assessment review, appeal calendar, federal deduction timing) and unclaimed
  property or escheat (dormancy aging, owner due diligence, holder reports, Delaware examination and voluntary
  disclosure exposure, and the Texas v. New Jersey priority rules). Use when a user says "personal property tax",
  "BPP rendition", "assessment appeal", "unclaimed property", "escheat", "uncashed checks", "gift card breakage",
  "Delaware unclaimed property audit", "VDA". Not for sales and use tax (sales-use-tax-compliance), income tax nexus
  (state-income-tax-nexus), real property, or entity annual reports (entity-governance-calendar).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  tax_year: 2026
  depends_on: [cfo-operating-doctrine, client-context-setup, tax-compliance-calendar, state-income-tax-nexus, sales-use-tax-compliance, entity-governance-calendar, fixed-asset-tax-depreciation, close:reconcile]
  feeds: [tax-compliance-calendar, year-end-tax-close, audit-readiness, quality-of-earnings, exit-readiness-program, tax-controversy-and-risk]
---

# Property Tax and Unclaimed Property

Produces two control sets per client: (1) a business personal property tax file, being an asset-to-taxing-unit map, a rendition calendar, an assessment-review log and an appeal tracker; and (2) an unclaimed property file, being a dormancy-aged inventory by property type and owner state, a holder-report calendar, a prior-year exposure estimate and a voluntary disclosure decision. Audience: the CFO (cash and exposure), the controller (accruals and reconciliations), the outside CPA and, in a deal, the buyer's diligence team (unreported escheat is a standard debt-like item).

Governing principle: **the deadline is set by the taxing state, not the company, and a missed state deadline costs more than the tax.** BPP penalties attach to the rendition, not to the tax. Escheat liability accrues silently for years, then arrives as a multi-year examination with interest. Both regimes are statutory and state-specific: this skill fixes the process and the federal rules, and tags every state figure it could not read at the state's own code [unverified at primary source: state code sites other than the Delaware Code were not reachable]. Delaware parameters were read at the Delaware Code and are in `references/rates-2026.md`.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to property tax and escheat. Lenses firing by default: cash, risk and controls, people (ownership), tax (as the cash consequence of the filing choice).

- **Decide against the statutory clock.** The two live decisions are "appeal this assessment" and "disclose or wait on escheat"; each has a decider and a date set by the state, so put the appeal window and the holder-report date on the calendar the day the notice or period-end data arrives, not at filing season. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#forecast-purpose-test-default-to-no-re-forecast); [FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda))
- **Rank by probability times consequence, not tax due.** A small-tax county where a late rendition forfeits appeal rights or draws a penalty can outrank a larger county on the risk list; spend appeal effort only where documentary saving exceeds appeal cost. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case); [FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules))
- **Stale checks are a cash claim, not free cash.** Uncashed payroll and vendor checks and credit balances sit inside reconciled cash while a remittance with a multi-year look-back is coming; treat the aged inventory as a contingent outflow in the 13-week and the covenant cash test. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast))
- **Put the property-tax tail in every capex case.** Assessed value follows gross cost, and bonus depreciation does not reduce it in most states, so the year-one tax saving is not a property-tax saving; add the recurring annual levy per location to the asset's return before approval. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#capex-risk-map-and-j-curve))
- **Name an owner per property type.** Escheat sits between payroll, AP, treasury and tax, so nobody owns it; give payroll the uncashed wage checks and AP the vendor credits and voided checks, each with a monthly aging report, and see who voids checks without reissuing. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid); [FW](../../resources/secret-cfo/FRAMEWORKS.md#procure-to-pay-discipline))
- **Reopen the disclosure path on a trigger.** Sized exposure by owner state and year is the base; the reasonable worst case is state extrapolation without records. Any examination notice, third-party audit letter or sale process reopens the choice between disclosure and waiting. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))

## When to use / when not

| Use | Route instead |
|---|---|
| Tangible business property (equipment, furniture, leasehold improvements, in some states inventory) taxed by county or city each year | Real property tax, abatements on land and buildings → outside counsel or local assessor; cost segregation → `fixed-asset-tax-depreciation` |
| Uncashed payroll or vendor checks, customer credits, gift cards, stale deposits, unclaimed distributions | Sales and use tax registration and returns → `sales-use-tax-compliance` |
| Delaware-incorporated holder with no unclaimed property history | Delaware franchise tax and annual report → `entity-governance-calendar` |
| Prior-year escheat exposure before a sale or financing | Diligence adjustments and debt-like items → `quality-of-earnings`; deal-readiness → `exit-readiness-program` |
| Assessment notice, escheat examination letter | Notice response, penalty relief → `tax-controversy-and-risk` |
| New asset location or new state of customers | Income tax nexus → `state-income-tax-nexus`; calendar roll-in → `tax-compliance-calendar` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Fixed-asset register by location (county and taxing unit), cost, acquisition date, class, disposals | Fixed-asset subledger, `fixed-asset-tax-depreciation` | Yes for BPP | STOP for BPP. List locations with no register. |
| Prior-year rendition or business property statement and assessment notices (value, class, rate, deadline) | Assessor portal, CPA | Yes for BPP | Request from assessor; do not assume a value. |
| Leased equipment list (who is the lessor, who renders under the lease) | Leases, AP | Yes for BPP | Flag possible double assessment. |
| GL detail and aging for payroll liabilities, AP credits and voided checks, customer credits and deposits, gift card liability, stale bank-rec items | QBO/NetSuite/Xero, bank recs from `close:reconcile` | Yes for escheat | STOP for escheat. A blank balance is missing, not zero. |
| Owner records: name, last-known address (state), last contact or activity date, property type | AP, HRIS, CRM, payroll register | Yes for escheat | Property with no address goes to the state of incorporation (see Step 9). |
| State of incorporation of each holder entity, prior unclaimed property reports, any state letters | Charter, CLIENT.md, prior filings | Yes for escheat | STOP on exposure estimate. |

Intake if no CLIENT.md (5 questions): which states have owned or leased equipment; state of incorporation of every entity; do you issue gift cards or stored value; have you ever filed an unclaimed property report; any letter from a state treasurer or comptroller.

## Procedure

**Model routing:** Steps 1, 3, 8 and 12 (register mapping, value roll-forward, aging, record pulls) are mechanical: Haiku subagent or script writing to disk. Steps 2, 5, 6, 9, 10, 11 and 13 need judgment (deadlines, appeal merits, priority state, disclosure strategy) and stay with the top model.

**Part A: business personal property tax**

1. **Map assets to taxing units.** Tie the fixed-asset register (cost basis, not net book value) to the GL gross cost by location, then assign each asset to the county, city and special district where it sat on the state's lien or assessment date. Include fully depreciated assets still in use, construction in progress where the state taxes it, leased-in equipment, assets in transit and assets moved during the year. *Check:* register total = GL gross cost by location; unmapped assets = 0; list assets that moved with the date.
2. **Set the filing calendar per jurisdiction.** For each state, record the assessment date, the rendition or return due date, the extension rule, the exemption threshold and the penalty. Use `references/bpp-state-examples.md` as a format, not as the rule: every state row is `[unverified at primary source: state code site not reachable]` until you read the state statute or the assessor's current notice. *Check:* each row carries a due date and a named source (statute section or assessor notice dated within 12 months), or is flagged "confirm with assessor before use".
3. **Roll forward taxable cost.** Start from last year's rendered cost by class, add acquisitions at invoice cost including freight and installation, remove disposals with dates, and re-class. Taxable cost is tracked separately from tax depreciation: bonus depreciation and §179 do not reduce assessed value in most states; the assessor applies its own percent-good schedule [unverified at primary source: state valuation schedules not reachable]. *Check:* beginning cost + additions - disposals = ending cost, by class, tied to the register.
4. **File on time and keep proof.** File the rendition by the due date or file the extension before it. Retain the confirmation, the schedules and the filed copy. *Check:* confirmation number or stamped copy per jurisdiction.
5. **Review each assessment notice against the rendition.** Compare assessed value to rendered cost times the schedule factor; test classification, situs (asset not in the county on the assessment date), double assessment of leased equipment, and assets already disposed. Compute the tax the notice implies and the saving if the value is corrected. *Check:* variance between notice value and the recomputed value, in USD and %, with the cause.
6. **Calendar and decide the appeal.** The appeal window is the binding constraint: compute it from the notice date and the statute the day the notice arrives, and enter it in `tax-compliance-calendar`. Appeal when (recomputed saving) > (appeal cost, including any consultant contingent fee) and the evidence is documentary (invoices, disposal records, moves). *Check:* an appeal decision, dated, before the window closes; if the window is missed, record the loss.
7. **Accrue, pay and deduct.** Property taxes on personal property are deductible: §164(a)(2) allows "State and local personal property taxes", defined as ad valorem taxes imposed on an annual basis (§164(b)(1)). The individual SALT cap (§164(b)(6), USD 40,400 for 2026 under §164(b)(7)(A)(ii)) does not apply to taxes paid or accrued in carrying on a trade or business. For an accrual-basis taxpayer, economic performance for a tax generally occurs as the tax is paid (Reg. §1.461-4(g)(6)(i)); the recurring-item exception (§461(h)(3)) allows the deduction in the year the all-events test is met if payment is within 8½ months after year-end, the item is recurring and consistently treated, and it is either not material or better matches income. Route year-end entries to `close:je` and `year-end-tax-close`. *Check:* accrual by jurisdiction ties to the assessment notice; deduction year documented.

**Part B: unclaimed property (escheat)**

8. **Build the dormancy inventory.** List every item that can become abandoned: uncashed payroll checks, uncashed vendor checks and voided checks never reissued, AP debit and credit balances, customer credit balances and refunds, deposits, gift cards and stored value, unclaimed dividends or distributions to owners, securities, and unreconciled bank-rec items. For each: owner, last-known address and its state, last owner activity date, amount, property type. *Check:* inventory total ties to the GL accounts and the stale-item section of each bank rec; every row has a type and an owner state or the label "no address".
9. **Pick the claiming state (priority rules).** Apply Texas v. New Jersey, 379 U.S. 674 (1965): the first right to escheat intangible property lies in "the State of the creditor's last known address on the debtor's books and records or, absent such address or an escheat law, in the State of corporate domicile". Pennsylvania v. New York, 407 U.S. 206 (1972) applied the same two-step rule to money orders; Delaware v. New York, 507 U.S. 490 (1993) held that for securities distributions held by intermediaries the right belongs to the State in which the intermediary is incorporated. Delaware's statute follows the same order: it takes custody when the owner's last-known address is in Delaware (§1140) or, for a Delaware-domiciled holder, when no address exists or the address state does not provide for custodial taking (§1141(a)). *Check:* each row assigned a claiming state and the rule used (primary: address; secondary: incorporation); rows with no address are totalled separately as the Delaware-incorporation exposure.
10. **Apply the dormancy clock.** Use the property-type period of the claiming state. Delaware periods are in `references/rates-2026.md` (for example 5 years for wages, 5 years for customer credits and money orders, 3 years for securities, 15 years for traveler's checks; §1133). Other states differ and several use shorter periods for wages [unverified at primary source: other state codes not reachable]. Reset the clock on documented owner contact ("indication of owner interest", §1136), not on internal journal entries. *Check:* aging report with the dormancy date per item and the next report date.
11. **Owner due diligence, then report and remit.** Delaware requires first-class mail notice to the owner not more than 120 days nor less than 60 days before filing the report, when the property is USD 50 or more (any value for securities) and a valid address exists (§1148). For a report due **Mar 1, 2027** the Delaware window runs **Nov 1, 2026 to Dec 31, 2026** [Calc]. The annual report for most holders is due March 1 (§1144(a)), banks Nov 10 (§1144(b)), insurers Dec 20 (§1144(c)), and must be filed in a web-based record (§1142(a)). An extension may be requested before the due date and a partial payment stops interest on the amount paid (§1144(d)). *Check:* notice mailing proof per owner, report filed and payment confirmed by the due date.
12. **Keep the records.** Delaware: retain records for 10 years after the report is filed (§1145(a)); on notice of examination or election to enter voluntary disclosure, records back 10 years plus the applicable dormancy period (§1145(b)). Without records the State may estimate by extrapolation and statistical sampling (§1176(a)). *Check:* retention schedule names the system and the owner.
13. **Size prior-year exposure and choose the path.** For each year with no filing, estimate the property that met dormancy using the aging data (Formulas). Delaware paths: (a) voluntary disclosure through the Secretary of State, with interest and penalties waived for good-faith completion (§1173(a)(1)) and a look-back of 10 years before the presumption date (§1173(c)(2)); (b) wait and be selected: the State Escheator cannot start a new examination unless the person was first notified in writing of the chance to enter voluntary disclosure, or failed to comply with it (§1172(a)); the notice must be answered within 90 days or the person is referred to examination (§1173(b)). A whistleblower submission can start an examination and interest and penalties cannot then be waived (§1185(a)(4), §1191). *Check:* a one-page decision memo: exposure range, path, cash, owner, date; nothing filed or paid without CFO approval.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Delaware property, owner notice | Mail 60 to 120 days before the report if value is USD 50 or more; securities regardless of value (§1148). |
| Item has no last-known address | State of incorporation claims it (Texas v. New Jersey secondary rule); Delaware-incorporated holders report it to Delaware (§1141(a)(1)). |
| Last-known address is in a state that has no escheat law for that property | State of incorporation claims it (secondary rule). |
| Holder never filed and is Delaware-incorporated | Prefer voluntary disclosure over waiting: interest and penalty waived (§1173(a)(1)); examination penalties are heavier (§1183, §1185). |
| Examination after Aug 1, 2021, interest waiver requested | Interest cannot go below 20% of the past-due examination liability, or 1% under the expedited process (§1185(a)(1)-(2)). |
| Report filed late | Interest 0.5% per month, capped at 50% of the amount (§1183(a)); addition for late filing (§1183(b)) and late payment (§1183(c)). |
| Willful evasion | USD 1,000 per day to a USD 25,000 cap, plus 25% of the unreported value (§1184). |
| Gift card with an expiry date | Expiry cannot be earlier than 5 years from issue or last load (12 CFR 1005.20(e)(1)-(2)); dormancy and "amount unclaimed" follow the state statute (Delaware §1133(14)). |
| Assessment appeal window unknown | Treat as unknown risk; do not let it lapse. Ask the assessor the same day and calendar the earliest plausible date. |
| BPP value up, no asset additions | Test classification and schedule change before paying. |

## Formulas

- **BPP taxable value** = ending cost by class x assessor percent-good factor for the class and age (state schedule) [Est until the schedule is read].
- **BPP tax** = (taxable value - exemption) x combined millage rate, where the exemption and rate come from the state and taxing units [Est until read].
- **Appeal saving** = (assessed value - recomputed value) x combined millage rate x years the correction carries forward (if the state allows a carry-forward of the value).
- **Delaware interest on late remittance** = unpaid amount x 0.5% x months late, capped at 50% of the amount (§1183(a)).
- **Annual dormant balance** = items older than the dormancy period at the report cut-off, summed by property type and claiming state.
- **Unreported exposure estimate** = sum over each unfiled year (up to the look-back) of the annual dormant balance, plus interest if reached by examination; voluntary disclosure removes the interest and penalty component for good-faith completion.
- **Gift card unclaimed amount (Delaware)** = the maximum cost to the issuer of the merchandise, goods or services represented by the card, not the face value (§1133(14)).

**Worked example** [Calc], Delaware-incorporated holder, all figures USD:

| Item | Amount |
|---|---|
| Uncashed vendor checks, annual average over 10 look-back years (catch-all period, 5 years, §1133(17)) | 40,000 per year |
| Years in look-back | 10 |
| Principal if disclosed voluntarily (§1173(c)(2)) | 40,000 x 10 = **400,000** |
| Interest and penalty on the voluntary route (waived, §1173(a)(1)) | 0 |
| Illustration of the late-remittance interest rate if the full principal were remitted 12 months late (§1183(a), 0.5% x 12) | 400,000 x 6% = 24,000 |
| Examination with waiver requested: minimum interest floor, 20% of liability (§1185(a)(1)) | 400,000 x 20% = **80,000** |
| Same, expedited process (§1185(a)(2)) | 400,000 x 1% = 4,000 |

Assumption: the vendors have no address in the records, so Delaware is the secondary-rule claimant; the annual average is [Est]. The 20% and 1% rows are a reading of §1185(a)(1)-(2) for notices of examination after Aug 1, 2021.

## Deliverable

1. **Verdict line:** `Property tax and escheat, TY2026: 3 BPP jurisdictions, 2 renditions filed, 1 appeal window closes in 12 days (USD 18,400 saving est.). Unclaimed property: USD 412,000 dormant principal across 9 years, claimant Delaware; voluntary disclosure recommended, cash need USD 412,000 over 24 months.`
2. **BPP file:** asset-to-jurisdiction map, filing calendar, assessment review log, appeal tracker.
3. **Unclaimed property file:** dormancy inventory, claiming-state assignment, due-diligence mailing log, report calendar.
4. **Exposure memo:** years, principal, path, cash, owner, date; labeled `proposed`.
5. **Not checked** list: states with no statute read, owners with unverified addresses, items in dispute.
Nothing filed, mailed or paid without approval; every change is labeled `proposed` or `completed`.

## Red flags

- A county notice date with no appeal date on the calendar.
- Rendered cost below the GL gross cost for the location with no disposal schedule.
- Equipment moved to a new county or state with no new rendition.
- Voided checks that were never reissued and sit in a liability or other-income account for more than 12 months.
- Payroll liability account carrying unclaimed wages across several years.
- Delaware-incorporated entity, any customer or vendor credits and no unclaimed property report on file.
- Gift card liability with a "breakage" credit to revenue and no escheat analysis.
- Receipt of a state letter requesting records before anyone has answered it (the 90-day clock in §1173(b) runs).

## Common mistakes

- Using net book value or tax depreciation as the rendered value; the assessor uses original cost and its own schedule.
- Assuming the state of headquarters claims the property: the primary rule is the owner's last-known address; headquarters matters only through incorporation.
- Treating an internal journal entry or an auto-reissued check as owner contact.
- Reporting gift cards at face value in Delaware instead of cost to the issuer (§1133(14)).
- Missing the notice window: Delaware owner notices go out 60 to 120 days before the report, which is November and December for a March 1 report.
- Paying an assessment notice without comparing it to the rendition.
- Treating voluntary disclosure as an admission to avoid: it is the route that waives interest and penalty in Delaware (§1173(a)(1)).
- Letting the 10-year retention run out while an examination or a voluntary disclosure is open (§1145(b)).

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Jan 1 | Assessment-date asset snapshot by location | Controller |
| Per state due date (many Apr 1 or Apr 15) [unverified at primary source: state code sites not reachable] | BPP rendition filed | Controller; CPA reviews |
| On each assessment notice | Variance review; appeal decision inside the window | CFO decides, Controller prepares |
| Monthly | Stale-check and credit-balance sweep, bank-rec stale items | AP lead; Controller |
| Nov 1 to Dec 31 | Delaware owner notices for the Mar 1 report | AP lead |
| Mar 1 | Delaware holder report and payment (other states per their dates) | Controller; CFO signs |
| Annually in Q4 | Exposure re-estimate and voluntary-disclosure decision review | CFO |

## Sources

- IRC §164(a), (b)(1), (b)(6), (b)(7)(A)(ii); §461(h)(3); Reg. §1.461-4(g)(6)(i); 12 CFR 1005.20(e)(1)-(2).
- 12 Del. C. §§1133, 1136, 1139, 1140, 1141, 1142, 1144, 1145, 1148, 1172, 1173, 1176, 1183, 1184, 1185, 1191 (Delaware Code Online, Title 12, chapter 11, subchapter II, read 2026-12-08).
- Texas v. New Jersey, 379 U.S. 674 (1965); Pennsylvania v. New York, 407 U.S. 206 (1972); Delaware v. New York, 507 U.S. 490 (1993): United States Reports at govinfo.gov.
- State BPP rendition dates, exemptions and appeal windows: `references/bpp-state-examples.md`, all tagged unverified; read the state statute or the assessor's current notice before relying on any row.
- `references/rates-2026.md`; `references/escheat-priority-and-delaware.md`.
