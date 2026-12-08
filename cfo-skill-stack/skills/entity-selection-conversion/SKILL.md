---
name: entity-selection-conversion
description: >-
  Models C-corp vs S-corp vs LLC-taxed-as-partnership on a multi-year total-tax basis including exit, then maps
  the conversion mechanics and traps (Form 2553 timing, §1374 built-in gains, §351/§357(c), one-class-of-stock,
  QSBS clock reset, state overlays). Use when a user says "should we elect S-corp", "C-corp or LLC", "convert our
  LLC", "S to C", "entity structure for the raise", "reasonable payout ratio", or "holdco structure". Not for
  owner pay inside an existing S-corp (use s-corp-owner-compensation), QSBS eligibility detail (qsbs-1202-planning)
  or deal-time structure (ma-tax-structuring).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, qsbs-1202-planning, s-corp-owner-compensation, qbi-199a-planning, ptet-salt-planning]
  feeds: [tax-planning-meeting, ma-tax-structuring, holdco-operating-model, equity-incentive-design]
---

# Entity Selection and Conversion

Produces a recommendation memo with a Year 1-5 plus exit total-tax model for each candidate structure, a sensitivity table (payout ratio, growth, rate scenario), and a dated conversion plan. Audience: owner(s), outside CPA and counsel, and investors where equity is being raised. The rules of thumb are inputs to the model, never the answer: **run the model**.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to entity choice. Lenses firing by default: tax (this skill is the tax lens, so bullets state the cash and value consequence of each structure), value (exit), people, risk. No pricing bullet.

- **Compare after-tax cash to the owners over the hold, not entity tax.** Year-1 to year-5 plus exit, with the owners' realistic hold horizon and payout; a structure that saves tax in the operating years and costs more at sale is not a saving, and the horizon the owners actually intend decides which candidate wins. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#patient-long-hold-capital-design); [FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda))
- **The payout ratio is a cash fact.** Pass-through owners pay tax on income the business keeps, so a high-retention plan needs tax distributions that are not available for reinvestment; show the breakeven payout beside the cash the owners need each year. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#owner-distributions-that-outrun-cash))
- **A conversion is a one-way door with a clock.** Election dates, the built-in-gain period and any QSBS holding period start or reset on conversion, and reversing costs time and fees; set a go/no-go date before the election deadline and record what would reopen the decision. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Value lens: the entity shapes what a buyer will pay.** Asset versus stock treatment, basis step-up and rollover options differ by form, so model the buyer's preferred structure and the price discount a buyer may ask for a form that gives no step-up. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#ev-to-equity-bridge-and-working-capital-peg))
- **Pre-mortem the eligibility.** Investor preferred stock, a non-US holder or a disproportionate distribution ends S status; list the events that would break eligibility and gate the equity raise and the share-class design on them before the election is filed. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#equity-class-anatomy-and-archetypes); [FW](../../resources/secret-cfo/FRAMEWORKS.md#capital-raise-game-plan))
- **Co-owners may want different answers.** Owners differ in state, basis, QSBS candidacy and cash needs; map who gains and who loses under each structure before the memo goes out, and settle any side payment in writing rather than in the model. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#intent-hierarchy-and-the-eight-political-faces))

## When to use / when not

| Use | Route instead |
|---|---|
| New entity, or "should we elect S?" (Form 2553 window: 2 months 15 days, §1362(b)(1)(B)) | Owner pay, basis, distributions inside an S-corp → `s-corp-owner-compensation` |
| Venture raise or QSBS ambitions: C-corp vs LLC | QSBS eligibility tests and stacking → `qsbs-1202-planning` |
| Converting LLC to S/C, or S to C, mid-life | Sale structuring (F-reorg, §338(h)(10)) → `ma-tax-structuring` |
| Holdco/subsidiary tax-classification map | Consolidation and eliminations → `holdco-consolidation-pack`; intercompany → `intercompany-transfer-pricing` |
| Entity change is part of year-end planning | Orchestration → `tax-planning-meeting` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Current entity type, state of formation, tax classification history (Form 2553/8832, IRS acceptance letter CP261) | CPA, IRS letters | Yes | STOP. Ask for the IRS acceptance letter. |
| 3 years of financials, owner W-2, distributions | QBO/NetSuite/Xero, Gusto | Yes | STOP and list the missing years. |
| Owners: count, residency, type (individual, trust, entity, nonresident alien), % each | Cap table, Carta, operating agreement | Yes | STOP. Owner type decides S eligibility. |
| States of operation and owner residence | CLIENT.md | Yes | Ask. State overlays can reverse the answer. |
| Exit horizon and type (sale, hold, recapitalization); equity raise plans | Owner | Yes | Ask. Without it model hold-5-years and label [Est]. |
| Expected payout ratio (distributions ÷ after-tax profit) | Owner, `distributions-and-payout-policy` | Yes | Model 30% / 70% / 100%. |
| Balance sheet: asset basis, liabilities, accumulated E&P (if ever a C-corp), NOLs | CPA | Yes for conversions | STOP for the conversion plan. |

## Procedure

**Model routing:** Steps 1, 2, 5 (data collection, model arithmetic, filing timeline) are mechanical: Haiku or a script. Steps 3, 4, 6, 7 (eligibility judgment, trap review, recommendation) stay with the top model.

1. **Establish the legal and tax classification as filed**, not as assumed. Obtain the Form 2553/8832 and the IRS acceptance letter. *Check:* election effective date and shareholder consents exist; a missing letter is a finding, but it does not affect the election's validity (Rev. Proc. 2022-19 §2.03(4), §3.04(2)); request a replacement letter through the IRS Business and Specialty Tax Line, 800-829-4933, or for practitioners the Practitioner Priority Service, 866-860-4259 (Rev. Proc. 2022-19 §3.04(1)); Form 8822-B is a change-of-address/responsible-party form, not a copy request [unverified at primary source: Form 8822-B instructions not retrieved].
2. **Build the total-tax model, Year 1-5 plus exit,** for each candidate using `references/rates-2026.md`. Include: entity tax, owner tax on distributions, payroll/SE tax, §199A, state entity and PTET, NIIT, and exit tax. Use a fixed marginal-rate assumption per owner and show it. *Check:* each structure's total taxes + retained cash = pre-tax profit (nothing leaks).
3. **Test S-corp eligibility** (IRC §1361(b)(1)): domestic corporation; no more than 100 shareholders (family members may be treated as one shareholder, §1361(c)(1)); only individuals, estates, certain trusts (QSST/ESBT), exempt orgs (§1361(c)(2), (c)(6)); no nonresident alien; one class of stock (Treas. Reg. §1.1361-1(l)): identical rights to distribution and liquidation proceeds under the governing provisions. An LLC taxed as a partnership as owner is disqualifying. *Check:* owner-by-owner eligibility table.
4. **Test C-corp advantages that the model must price:** QSBS potential (stock issued after 7/4/2025: exclusion capped per issuer at the greater of USD 15M or 10x basis, 5-year hold for 100%; §1202(a)(5), (b)(1), (b)(4)(B)); preferred stock and multiple classes for investors; retained-earnings compounding at 21% with no owner tax until distributed; fringe benefits fully deductible. *Check:* if investors expect preferred, an S-corp is not available; stop modeling it.
5. **Compute conversion cost and traps** for the chosen path (see Conversion mechanics). *Check:* each trap has a USD amount or "n/a" with the reason.
6. **Run sensitivities:** payout ratio (30/70/100%), growth (profit ±30%), rate scenario (SALT cap falls to USD 10,000 in 2030), exit year and exit price, state overlays. Identify the breakeven payout ratio where C and S total tax are equal. *Check:* breakeven shown with its formula.
7. **Recommend, with authority level and risk,** and a go/no-go list for counsel (operating agreement, shareholder agreement, consents, state filings). Name who signs: CPA for classification, counsel for state-law conversion, board/member consent.

## Decision matrix

| Factor | C-corp | S-corp | Partnership/LLC |
|---|---|---|---|
| Entity-level tax | 21% federal + state | None federal (except §1374 BIG, §1375; some states) | None |
| Owner tax on distributions | 23.8% on qualified dividends | None within basis | None |
| Payroll/SE | W-2 only | W-2 only; distributions escape FICA (reasonable comp required) | SE tax on active owner income (limited partner exception narrow) |
| §199A | None | Yes (wage-limited above threshold) | Yes |
| Exit | QSBS exclusion possible; stock sale single tax | Stock sale capital gain; step-up only via asset deal/§338(h)(10)/F-reorg | Interest sale; §754 step-up; §751 hot assets |
| Equity | Preferred, options, any holders | One class, ≤100 eligible holders | Special allocations, profits interests |
| Losses | Trapped; NOL 80% limit | Pass through (basis, at-risk, §469, §461(l)) | Pass through incl. debt basis |

Practitioner rules of thumb (not law; [Est]): C-corp tends to win when payout < ~30% of profits, when VC-backed or QSBS-eligible, or when a strategic stock deal is likely. S-corp tends to win for owner-operators distributing most profit with > USD 80,000-100,000 above reasonable comp. Partnership tends to win for real estate, funds, and special allocations.

## Conversion mechanics and traps

| Path | Mechanics | Traps and amounts |
|---|---|---|
| LLC/partnership → S-corp | Form 2553 within 2 months 15 days of the intended effective date (§1362(b)(1); late-election relief within 3 years and 75 days of the requested effective date, Rev. Proc. 2013-30). A timely S election by an eligible entity is itself an election to be classified as an association, so Form 8832 is not needed first (Treas. Reg. §301.7701-3(c)(1)(v)(C)); a partnership electing association status is deemed to contribute all assets and liabilities to the association for stock and liquidate, distributing the stock to the partners (§301.7701-3(g)(1)(i)). | §357(c): liabilities > basis creates gain; one class of stock; payroll starts; state fees. If it was a C-corp within 5 years: §1374 BIG tax at 21% (§1374(b)(1)) on built-in gain recognized in the 5-year recognition period (§1374(d)(7)). |
| LLC → C-corp | Form 8832 or state-law conversion (Rev. Rul. 2004-59: assets-over) [unverified at primary source: the revenue ruling text could not be retrieved]; an elective change is a deemed §351 contribution (Treas. Reg. §301.7701-3(g)(1)(i)). | **QSBS basis for contributed property = FMV at conversion** (§1202(i)(1)); pre-conversion appreciation is not excluded; the stock is treated as acquired on the exchange date. Gross assets test applies at that time (USD 75M post-7/4/2025). |
| S → C | Revoke with the consent of shareholders holding more than one-half of the shares (§1362(d)(1)(B); Treas. Reg. §1.1362-6(a)(3)) or terminate by event; a revocation made by the 15th day of the 3rd month is effective for that year, otherwise the next year, or a later date specified (§1362(d)(1)(C)); 5-year wait to re-elect (§1362(g)). | AAA post-termination transition period of generally 1 year (§1371(e)(1), §1377(b)); §481(a) from cash to accrual method if applicable (the §448(c) test is USD 32M for 2026). |
| C → S | Form 2553 by 3/15 for calendar year (§1362(b)(1)(B)). | §1374 BIG tax over the 5-year recognition period; accumulated E&P: passive-income tax §1375 and termination after 3 consecutive years (§1362(d)(3)); LIFO recapture §1363(d). Typically unattractive. |
| Holdco/subs | S-corp parent may own QSubs (§1361(b)(3); Form 8869): single entity. C-corp parent files a consolidated return (at least 80% of vote and value, §1504(a)(2); Forms 1122 and 851) [unverified at primary source: Form 8869, 1122 and 851 instructions not retrieved]. An LLC taxed as a partnership cannot own S-corp stock. | Controlled-group aggregation for §448(c) and benefit plans (§§414(b),(c)). |
| State overlays | CA 1.5% S-corp tax (min USD 800); NYC UBT; TX franchise (margin) tax; state PTET [unverified at primary source: state statutes not retrieved; leginfo.legislature.ca.gov and statutes.capitol.texas.gov blocked] | Verify per state, current year. |

## Partnership traps: allocations, disguised sales and the PTP rule (IRC §§704, 707, 7704)

Added 2026-12-08 from the tax strategy atlas (entries 58, 59, 64); quotes verified and logged in `verification/wealth-results.jsonl`.

- **Allocations (§704(b)).** A partner's share "shall, except as otherwise provided in this chapter, be determined by the partnership agreement" (§704(a)), but an allocation that "does not have substantial economic effect" is reallocated by the partners' interests in the partnership (§704(b)(2)). Plain pro-rata allocations are CORE; special allocations (waterfalls, preferred returns, target capital accounts) are PLANNING and need a capital-account roll-forward under Reg. §1.704-1(b)(2)(iv) [unverified at primary source: paragraph text not quoted]; allocations that shift tax attributes without economic risk are AGGRESSIVE.
- **Contributed property (§704(c)).** Items are shared "so as to take account of the variation between the basis of the property to the partnership and its fair market value at the time of contribution" (§704(c)(1)(A)); a distribution of the property to another partner "within 7 years" triggers gain to the contributor (§704(c)(1)(B)). Worked example [Calc]: partner contributes land (basis USD 200,000, value USD 1,000,000); on a USD 1,000,000 sale the USD 800,000 built-in gain goes to the contributor (23.8% = USD 190,400), not to the other partners. The §704(c) method (traditional, curative, remedial) is chosen in the agreement; Reg. §1.704-3 [unverified at primary source: not fetched].
- **Disguised sales (§707(a)(2)(B)).** Related transfers that "when viewed together, are properly characterized as a sale or exchange of property" are treated as a sale. Reg. §1.707-3(c)(1) presumes a sale "if within a two-year period a partner transfers property to a partnership and the partnership transfers money or other consideration to the partner" unless the facts clearly establish otherwise; disclose under Reg. §1.707-8 [unverified at primary source: not quoted]. Worked example [Calc]: partner contributes property worth USD 2,000,000 (basis USD 500,000) and 18 months later takes a USD 1,000,000 cash distribution that is not a reasonable preferred return or operating cash flow: 50% is treated as sold, USD 750,000 of gain, about USD 178,500 at 23.8%.
- **Disguised payments for services (§707(a)(2)(A)).** An allocation and distribution that, viewed together, is a transaction with a partner "acting other than in his capacity as a member of the partnership" is treated as a payment to an outsider. P.L. 119-21 §70602 changed the opening words of §707(a)(2) to "Except as provided by the Secretary", effective for services performed and property transferred after July 4, 2025; proposed regulations are not final [unverified at primary source: Federal Register status not checked]. Fee-waiver and carried-interest structures are the target.
- **Publicly traded partnership (§7704).** "A publicly traded partnership shall be treated as a corporation" (§7704(a)); a PTP has interests traded on an established securities market or "readily tradable on a secondary market" (§7704(b)), unless "90 percent or more of the gross income" is qualifying income each year (§7704(c)(2)). The private-placement safe harbor requires that "The partnership does not have more than 100 partners at any time during the taxable year of the partnership" (Reg. §1.7704-1(h)(1)(ii)). OBBBA §70524 amended §7704(d)(1)(E) for tax years beginning after December 31, 2025. Worked example [Calc]: a real estate LLC with 150 investors trading on a secondary platform that fails the income test owes 21% entity tax: USD 420,000 on USD 2,000,000 of income. Keep transfer restrictions in the agreement and avoid matching services.
- **Substantiation file.** Partnership agreement with allocation and capital-account provisions; contribution valuations; §704(c) method election; operating cash flow analysis for distributions; partner count and transfer restrictions.
- *Check:* every contribution followed by a distribution within 2 years has a §707 analysis; every special allocation has a substantial-economic-effect memo; the 100-partner count is documented annually.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Investor will hold preferred or non-US holder | S-corp ineligible. Choose C-corp or partnership. |
| Plan to sell business within 5 years at > USD 15M gain and QSBS-eligible | Model C-corp with QSBS cap; compare against S-corp asset-sale outcome. |
| Pass-through profit above reasonable comp < ~USD 80,000 | S-election savings may be below admin cost (payroll, 1120-S, state fees ~USD 3,000-6,000/yr [Est]). |
| Conversion to S from C within 5 years of sale | §1374 BIG tax at 21% on built-in gain: model before electing. |
| Owner is above §199A threshold, SSTB, low W-2 | QBI deduction may be zero; model without it. |
| Prior S election unverified | Treat S status as a diligence risk; seek Rev. Proc. 2022-19 relief (§§3.03-3.06) or a §1362(f) PLR if defective. |
| Formation/conversion cost | Legal USD 5,000-25,000 plus state fees [Est]; include in the model. |

## Formulas

- **S-corp total tax** = (W + K − QBI deduction) × owner rate + FICA on W (both halves) + state; K = profit − W − employer FICA.
- **C-corp total tax** = (profit − W − employer FICA) × 21% + payout × after-tax corporate income × 23.8% + W × owner rate + FICA.
- **QBI deduction (above range, non-SSTB)** = min(20% × QBI, greater of 50% W-2 wages or 25% W-2 wages + 2.5% UBIA).
- **Breakeven payout ratio p\*** : solve S total tax = C total tax in p.
- **Exit tax (stock sale)** = (price − basis) × 20% + NIIT where applicable − QSBS exclusion × rate.

**Worked example** (USD, 2026; MFJ owner at 37% flat on all ordinary income for the model, no state, W = USD 200,000, profit before owner pay USD 800,000, non-SSTB; SS wage base USD 184,500) [Calc]:

| Item | S-corp | C-corp, 100% payout | C-corp, 30% payout |
|---|---|---|---|
| FICA, both halves on W = 12.4% × 184,500 + 2.9% × 200,000 | USD 28,678 | USD 28,678 | USD 28,678 |
| Pass-through K-1 or corporate taxable income = 800,000 − 200,000 − 14,339 | USD 585,661 | USD 585,661 | USD 585,661 |
| QBI deduction = min(20% × 585,661 = 117,132; 50% × 200,000) | USD 100,000 | n/a | n/a |
| Income tax | (785,661 − 100,000) × 37% = USD 253,695 | corp 585,661 × 21% = USD 122,989; owner wages 200,000 × 37% = USD 74,000; dividends 462,672 × 23.8% = USD 110,116 | corp USD 122,989; wages USD 74,000; dividends 138,802 × 23.8% = USD 33,035 |
| **Total tax** | **USD 282,373** | **USD 335,783** | **USD 258,702** (plus USD 323,871 retained in the corporation, taxed on later distribution or exit) |

At 100% payout the S-corp saves USD 53,410 per year. The C-corp at 30% payout is lower in current tax only because USD 323,871 is deferred; that is timing unless QSBS or a step-up at exit changes the end result. A partnership with the same owner and no W-2 (QBI deduction zero above the threshold except the USD 400 minimum; SE tax USD 48,702 = 12.4% × 184,500 + 2.9% × 738,800 + 0.9% × (738,800 − 250,000), where 738,800 = 92.35% × 800,000; the 0.9% additional Medicare threshold is USD 250,000 MFJ, §1401(b)(2), and that tax is not deductible, §164(f)(1); half of regular SE tax, USD 22,152, is deducted) totals about USD 336,506.

## Deliverable

1. **Verdict first:** `Recommend S-corp election effective 1/1/2027. 5-year tax USD 1.41M lower than C-corp at 100% payout; breakeven payout 31%. Exit assumption: asset sale; QSBS not available. Conversion cost USD 12,000.` (format; fill from model)
2. **Eligibility table** by owner.
3. **Five-year plus exit model** (xlsx, live formulas): rows per tax type, columns per structure, assumptions tab.
4. **Sensitivity table** and breakeven payout.
5. **Conversion plan:** step, form, deadline, signer, status (`proposed`).
6. **Risks:** inadvertent termination, BIG tax, state overlay, QSBS clock.
7. **Not checked:** state-by-state PTET or franchise tax if not provided.

## Red flags

- S-election with non-identical governing provisions (second class of stock; fix via Rev. Proc. 2022-19 §3.06 or a PLR). Disproportionate distributions alone do not create a second class when the governing provisions are identical (Rev. Proc. 2022-19 §3.02).
- Shareholder that is an LLC taxed as a partnership, a nonresident alien, or a non-qualifying trust.
- 2553 filed late with no relief request; no acceptance letter in the file.
- Conversion to C-corp for QSBS where pre-conversion value already exceeds the USD 15M cap.
- Reasonable comp ignored in the S-corp model (savings overstated).
- C-corp "retention" benefit counted without modeling the second layer of tax at exit.

## Common mistakes

- Using the "60/40" rule or a fixed salary-to-distribution ratio (no authority).
- Modeling one year only; the answer changes with payout and exit.
- Forgetting that §199A is wage-limited above the 2026 threshold (USD 201,750 single / USD 403,500 MFJ).
- Ignoring state franchise taxes and PTET, which can flip a close decision.
- Treating the Form 2553 deadline as flexible.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Formation, raise, or Q3 planning | Full model | CFO prepares; CPA signs classification |
| Before 3/15 (calendar year) | Form 2553 decision | Owner approves; CPA files |
| Annual | Re-test payout ratio and eligibility | CFO |
| Before any equity raise or sale | Re-run with the exit case | CFO; counsel |

## Sources

- IRC §§1361, 1362, 1363(d), 1371(e), 1374, 1375, 1377(b), 351, 357(c), 1202, 1401(b)(2), 164(f); Treas. Reg. §§1.1361-1(l), 1.1362-6, 301.7701-3; Rev. Rul. 2004-59 [unverified at primary source: text not retrieved]; Rev. Proc. 2013-30; Rev. Proc. 2022-19 §§2.03, 3.02-3.06.
- `references/rates-2026.md` for all rates; OBBBA P.L. 119-21.
- For tax years beginning in 2027, use references/rates-2027.md.
- Research corpus: `research/02-tax.md` §2.10. Verify current as of 2026-12-07.
