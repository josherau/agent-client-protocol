---
name: purchase-price-allocation
description: >-
  Builds the acquisition accounting and tax allocation for a lower-middle-market deal: ASC 805 business-vs-asset screen,
  consideration at fair value (earnout, seller note, rollover), identified assets, goodwill and opening balance sheet,
  private-company alternatives (ASU 2014-18, ASU 2014-02 goodwill amortization), measurement period, and the tax allocation
  under IRC section 1060 and Form 8594 classes I-VII with the section 338(h)(10) and Form 8883 overlay. Use when a user says
  "purchase price allocation", "PPA", "ASC 805", "Form 8594", "goodwill", "opening balance sheet", "step-up". Not for choosing
  asset vs stock structure (ma-tax-structuring) or post-close NWC true-up (closing-funds-flow-and-true-up).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, technical-accounting-memo, ma-tax-structuring, fixed-asset-tax-depreciation, income-tax-provision, accounting-foundation-setup]
  feeds: [finance-integration-100-day, audit-readiness, year-end-tax-close, holdco-consolidation-pack, closing-funds-flow-and-true-up]
---

# Purchase Price Allocation

Produces two allocations that must reconcile in their differences: the **book** PPA under ASC 805 (fair values, goodwill, opening balance sheet, deferred taxes) and the **tax** allocation under IRC section 1060 (Form 8594, classes I-VII). Audience: auditor, lender (covenant EBITDA after amortization), CPA preparing the return, and the valuation specialist.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to acquisition accounting and tax allocation. Lenses firing by default: tax, value, risk and controls, stakeholders (auditor, lender).

- **Design back from the covenant and the auditor.** The first outside readers are the lender's compliance certificate and the first audit, so read the credit agreement's EBITDA and amortization definition before fixing intangible lives or the ASU 2014-02 and 2014-18 elections. Choosing lives first and discovering the covenant effect later is the wrong order. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method); [FW](../../resources/secret-cfo/FRAMEWORKS.md#audit-relationship-rule))
- **Tax lens: the class V-VII split moves after-tax cash in opposite directions.** What the buyer wants in short-lived or amortizable classes, the seller wants taxed as capital gain, so the allocation is a negotiated term that belongs in the purchase agreement, not a post-close schedule. Value the step-up in after-tax present value against what the seller charges for a 338(h)(10) or similar election. Route to `ma-tax-structuring`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Tag PPA noise as timing, not performance.** The inventory step-up unwinding through first-turn COGS, acquired-intangible amortization and contingent-consideration remeasurement all distort post-deal margins without any operating change. Show them as separate lines in the first flux and board pack so integration performance is read on the clean figure. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#adjusted-ebitda-bridge-review-and-mfcf-build))
- **Value lens: goodwill share is the price paid versus what was bought.** A goodwill ratio at the top of the skill's threshold range means the thesis rests on future earnings; carry it into the 12- and 36-month post-acquisition review so the deal sponsor owns the synergy case that justified it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-layer-capital-allocation-with-post-investment-review); [FW](../../resources/secret-cfo/FRAMEWORKS.md#real-earnings-versus-exit-optics))
- **Know who benefits from each judgment.** Management paying for the valuation has reason to favor goodwill and long lives (less amortization) and an earnout structure that avoids compensation expense; the auditor and the lender read the opposite way. Have the specialist report to the audit committee or owner, not the deal sponsor. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#own-the-accounting-and-fix-the-chart-of-accounts-when-data-needs-twisting))
- **The policy elections are one-way doors.** The private-company alternatives apply to all future acquisitions and existing goodwill, so decide them against the whole pipeline, not this deal; reopen when a PBE filing, IPO or sale to a PBE. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accounting-policy-changes-not-mid-year); [FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist))

## When to use / when not

| Use | Route instead |
|---|---|
| Acquisition closed or about to close; auditor asks for the PPA | Which structure (asset, stock, F-reorg, 338(h)(10)) | `ma-tax-structuring` |
| Private company choosing goodwill amortization and ASU 2014-18 | Accounting policy memo wording → `technical-accounting-memo` |
| Form 8594 / 8883 workpapers | Depreciation methods on stepped-up assets → `fixed-asset-tax-depreciation` |
| Measurement-period adjustment after NWC true-up | Computing the true-up → `closing-funds-flow-and-true-up` |
| Deferred tax lines | `income-tax-provision` |
| Day-1 consolidation | `holdco-consolidation-pack` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Executed purchase agreement: consideration, structure, earnout, note, allocation schedule | Counsel | Yes | STOP. |
| Acquisition date and control evidence | Agreement, closing set | Yes | STOP. |
| Closing balance sheet and final NWC statement | `closing-funds-flow-and-true-up` | Yes | Provisional only; label every amount provisional. |
| Fair value support: appraisals, fixed-asset listing, customer data, royalty rates, discount rates | Valuation firm, ERP | Yes for intangibles | For intangibles > USD 1-2M obtain a specialist; do not invent fair values. |
| Elected accounting alternatives (ASU 2014-02, 2014-18) | `accounting-foundation-setup` election register | Yes | Ask; do not assume. |
| Entity tax status of buyer and target (S-corp, LLC, C), 338(h)(10)/F-reorg decision | `ma-tax-structuring` | Yes | STOP for the tax allocation. |
| Earnout terms and employment link | Agreement | Yes | Ask. |

## Procedure

**Model routing:** Steps 4 (fair value roll-ups, schedules) and 10 (journal and workpaper formatting) are mechanical: script or Haiku. Steps 1-3, 5-9 (business determination, consideration classification, intangible selection, tax allocation positions) need the top model; fair values need a specialist.

1. **Business or asset acquisition (ASC 805-10-55-3A to 55-6).** Screen test: if substantially all of the fair value of gross assets is in a single identifiable asset or group of similar assets, it is an asset acquisition: cost allocated by relative fair value, no goodwill, transaction costs capitalized, no contingent consideration at fair value at close. Otherwise assess for inputs and a substantive process. *Check:* a one-page memo records the conclusion and the numbers used. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
2. **Identify the acquirer and acquisition date** (when control transfers, ASC 805-10-25-6). *Check:* date matches the closing set; if different from the legal closing, document why. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
3. **Measure consideration at fair value** (ASC 805-30-30-7): cash; seller note at fair value (discount if below market); rollover equity at fair value; contingent consideration at acquisition-date fair value (liability-classified is remeasured through earnings each period, ASC 805-30-35-1); escrows and holdbacks included. Exclude (account separately): post-combination compensation, including earnouts forfeited on termination of employment (ASC 805-10-55-25), settlement of pre-existing relationships, and acquirer transaction costs (expensed under ASC 805-10-25-23). *Check:* consideration reconciles to the funds flow plus non-cash items. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
4. **Recognize and measure identifiable assets and liabilities** (ASC 805-20-25, 805-20-30): AR at fair value; inventory (finished goods at selling price less costs to sell and a reasonable profit on selling effort); PP&E; leases (ASC 842: liability at present value of remaining payments, ROU asset adjusted for off-market terms); contract liabilities per ASC 606 (ASU 2021-08, applies to all entities); deferred taxes (ASC 740: none for tax-basis step-up in asset deals; DTL on book-tax differences in stock deals); assumed liabilities. *Check:* every balance sheet line has a fair value basis and source. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
5. **Identify intangibles.** Customer relationships (multi-period excess earnings), trade names and technology (relief-from-royalty), non-competes (with-and-without), backlog. Engage a valuation specialist above USD 1-2M of intangibles (cost USD 15-75K for LMM [Est]); discount rates for LMM intangibles are typically 15-25% [Est]. *Check:* discount rate, royalty rate and attrition are documented and consistent with the deal IRR.
6. **Apply private-company alternatives (non-PBEs only).**
   - **ASU 2014-18** (ASC 805-20-25-29): do not separately recognize customer-related intangibles that cannot be sold or licensed independently of the business, or non-competition agreements; fold them into goodwill. Requires also electing ASU 2014-02. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   - **ASU 2014-02** (ASC 350-20-35-62 through 35-66): amortize goodwill straight-line over 10 years or less; test for impairment only on a triggering event, at entity or reporting-unit level (ASU 2021-03 permits the triggering-event assessment at the reporting date only); impairment = excess of carrying amount over fair value, capped at goodwill. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   - Elections apply to all future acquisitions and existing goodwill; adopt prospectively at the start of a fiscal year; document preferability for a change. Trade names, technology and favorable terms are still recognized.
   - Lender impact: amortization is non-cash and normally added back to EBITDA, but confirm the credit agreement's definition (`covenant-compliance-tracker`).
   *Check:* the election register matches the PPA; separate customer-list valuations while claiming ASU 2014-18 is a finding. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
7. **Compute goodwill** = consideration + non-controlling interest + previously held interest − net identifiable assets. A negative amount is a bargain purchase: reassess every input before recognizing the gain (ASC 805-30-25-2 to 25-4). *Check:* goodwill ÷ consideration > 70-80% without intangible analysis invites auditor challenge. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
8. **Measurement period** (ASC 805-10-25-13 to 25-19): up to 1 year from the acquisition date; provisional amounts adjusted when new information about facts at the acquisition date arrives; adjustments recorded in the period identified (ASU 2015-16), not retrospectively. Calendar: provisional entries at 30-60 days; final valuation 60-120 days; NWC true-up and tax adjustments included. *Check:* a tracker lists each provisional amount, owner, and close date. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
9. **Tax allocation** (IRC §1060, Treas. Reg. §1.338-6) for asset purchases and deemed asset purchases (§338(h)(10), §336(e), LLC interests): allocate ADSP and AGUB through classes I-VII in order, residual to class VII. Contingent payments (earnout) enter the allocation only when fixed or paid and increase class VII after other classes are full; a supplemental Form 8594 follows. §197 intangibles (classes VI and VII) amortize over 15 years straight-line, regardless of book life. Agree the allocation schedule in the purchase agreement. *Check:* buyer and seller Forms 8594 match. Details and deadlines in `references/tax-classes-and-forms.md`.
10. **Opening balance sheet and journals.** Day-1 consolidation entry: eliminate investment vs equity, record fair value step-ups, deferred taxes, intangible amortization schedule (customer relationships 7-15 years, trade name 5-15 years or indefinite, non-compete over term). Optional push-down accounting (ASC 805-50) when lenders require it. Disclosures for non-PBEs: nature, consideration, major classes, goodwill; pro forma is not required. *Check:* the opening balance sheet equals closing balance sheet plus PPA adjustments; contingent consideration roll-forward is set up. Stage journals via `close:je`; never post. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Single asset holds substantially all fair value | Asset acquisition; capitalize costs; no goodwill |
| Intangibles > USD 1-2M or auditor requires | Third-party valuation |
| Non-PBE with acquisitive growth planned | Elect ASU 2014-02 and 2014-18 up front (saves 30-50% of valuation cost [Est]) [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403] |
| Earnout forfeited on termination of employment | Compensation expense, not consideration |
| Goodwill > 70-80% of price | Strengthen intangible analysis |
| Class V FMV below buyer's wish | Support with appraisal; unsupported shifting is audited |
| Measurement period ends | 1 year from acquisition date; no extension |
| S-corp target, 338(h)(10) | Form 8023 by 15th day of 9th month after acquisition month; verify S status first |
| Allocation differs between buyer and seller 8594 | Resolve before filing; both sides bound by the agreement |

## Formulas

- Consideration = cash + FV(seller note) + FV(rollover) + FV(contingent consideration) − items accounted separately
- Goodwill (book) = consideration + NCI − (fair value of identifiable assets − liabilities assumed)
- Annual goodwill amortization (ASU 2014-02) = goodwill ÷ useful life (≤ 10 years) [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
- ADSP/AGUB = amounts paid + liabilities assumed (contingent amounts when fixed)
- Class VII = ADSP − Σ classes I-VI
- §197 amortization per year = (class VI + class VII) ÷ 15
- Goodwill % of price = goodwill ÷ consideration

**Worked example** (USD K, asset purchase, closed 2026-10-01) [Calc]. Consideration: cash 9,000 + seller note at fair value 800 + earnout fair value 600 = **10,400**. Identifiable at fair value: cash 200, AR 1,100, inventory 900, equipment 1,700, less AP 700, accruals 300, contract liabilities 250 → net tangible **2,650**. Intangibles (specialist): customer relationships 1,800, non-compete 300, trade name 400 = 2,500.
Full PPA: goodwill = 10,400 − 2,650 − 2,500 = **5,250** (50.5% of consideration); annual intangible amortization 1,800 ÷ 10 + 300 ÷ 5 + 400 ÷ 10 = 280.
Private alternatives (ASU 2014-18 and 2014-02): customer relationships and non-compete fold in; trade name stays: goodwill = 10,400 − 2,650 − 400 = **7,350**, amortized over 10 years = **735** per year; no customer-list or non-compete valuation needed. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
Tax at close: ADSP = 9,000 cash + 800 note + liabilities assumed 1,250 = **11,050** (earnout enters when paid). Class I 200; III 1,100; IV 900; V 1,700; VI 2,500; VII = 11,050 − 6,400 = **4,650**. §197 amortization = (2,500 + 4,650) ÷ 15 = **476.7**/yr; when the 600 earnout is paid it adds to class VII (supplemental Form 8594): (7,150 + 600) ÷ 15 = **516.7**/yr. The book-tax difference of 600 on goodwill reverses through the earnout.

## Deliverable

1. **Headline:** `Goodwill USD 5.25M (50.5% of USD 10.4M consideration) under full PPA; USD 7.35M with ASU 2014-18/2014-02 elections (USD 0.735M/yr amortization). Tax class VII USD 4.65M at close.`
2. Business-vs-asset memo; PPA memo and schedule; opening balance sheet with day-1 entries (proposed).
3. Valuation summary with discount rates and sources; amortization schedule.
4. Tax: allocation schedule, Form 8594 draft workpaper (not filed), 8883/8023 timeline if applicable.
5. Measurement-period tracker; contingent consideration roll-forward; disclosure draft.
6. List of differences: book vs tax, buyer vs seller, provisional vs final. Everything `proposed`; CPA and auditor review.

## Red flags

- PPA started after audit fieldwork; closing balance sheet not equal to opening balance sheet after true-up.
- Earnout classified without documenting employment link; no deferred taxes recorded in a stock deal.
- Separate customer-list valuations while electing ASU 2014-18. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
- Goodwill > 70-80% of price with no intangible work.
- Buyer and seller 8594 mismatch; missed Form 8023 deadline.
- Ignoring ASU 2021-08 contract liabilities (deferred revenue haircut). [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]

## Common mistakes

- Expensing deal costs in an asset acquisition (capitalize) or capitalizing them in a business combination (expense).
- Applying ASU 2014-18 without ASU 2014-02, or electing for one deal only. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
- Treating goodwill amortization as tax relevant: tax follows §197 regardless of book life.
- Putting contingent consideration into ADSP at close without a fixed amount.
- Assuming bonus depreciation on class V without checking the current rule (verify with `ma-tax-structuring`).

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Day 0-30 | Provisional PPA entries | Controller; CFO |
| Day 60-120 | Final valuation, PPA memo | CFO with specialist; auditor reviews |
| Return due date | Form 8594 / 8883 workpapers | CPA; CFO signs off |
| Quarterly to month 12 | Measurement-period tracker, earnout remeasurement | Controller |
| Annual | Goodwill amortization, impairment trigger review | CFO |

## Sources

- ASC 805-10, 805-20, 805-30, 805-50, 350-20; ASU 2014-02, 2014-18, 2015-16, 2017-01, 2021-03, 2021-08 (FASB). Verify current codification; FASB had no confirmed 2026 private-company goodwill project in research (open item). [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
- IRC §§197, 1060, 338, 336(e), 453; Treas. Reg. §1.338-6, §1.263(a)-5; Rev. Proc. 2011-29; IRS Instructions for Forms 8594, 8883, 8023.
- AICPA/ASA/RICS "Valuation of Assets Acquired in a Business Combination."
- Research: `research/01-accounting-audit-controls.md` §2.7; `research/03-mna.md` §2.8. OBBBA depreciation items were not re-verified: see references file.
