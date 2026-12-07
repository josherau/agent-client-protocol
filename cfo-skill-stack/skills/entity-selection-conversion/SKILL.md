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
  depends_on: [client-context-setup, qsbs-1202-planning, s-corp-owner-compensation, qbi-199a-planning, ptet-salt-planning]
  feeds: [tax-planning-meeting, ma-tax-structuring, holdco-operating-model, equity-incentive-design]
---

# Entity Selection and Conversion

Produces a recommendation memo with a Year 1-5 plus exit total-tax model for each candidate structure, a sensitivity table (payout ratio, growth, rate scenario), and a dated conversion plan. Audience: owner(s), outside CPA and counsel, and investors where equity is being raised. The rules of thumb are inputs to the model, never the answer: **run the model**.

## When to use / when not

| Use | Route instead |
|---|---|
| New entity, or "should we elect S?" (Form 2553 window: 2 months 15 days) | Owner pay, basis, distributions inside an S-corp → `s-corp-owner-compensation` |
| Venture raise or QSBS ambitions: C-corp vs LLC | QSBS eligibility tests and stacking → `qsbs-1202-planning` |
| Converting LLC to S/C, or S to C, mid-life | Sale structuring (F-reorg, §338(h)(10)) → `ma-tax-structuring` |
| Holdco/subsidiary tax-classification map | Consolidation and eliminations → `holdco-consolidation-pack`; intercompany → `intercompany-transfer-pricing` |
| Entity change is part of year-end planning | Orchestration → `tax-planning-meeting` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Current entity type, state of formation, tax classification history (Form 2553/8832, IRS acceptance letter CP261/CP277) | CPA, IRS letters | Yes | STOP. Ask for the IRS acceptance letter. |
| 3 years of financials, owner W-2, distributions | QBO/NetSuite/Xero, Gusto | Yes | STOP and list the missing years. |
| Owners: count, residency, type (individual, trust, entity, nonresident alien), % each | Cap table, Carta, operating agreement | Yes | STOP. Owner type decides S eligibility. |
| States of operation and owner residence | CLIENT.md | Yes | Ask. State overlays can reverse the answer. |
| Exit horizon and type (sale, hold, recapitalization); equity raise plans | Owner | Yes | Ask. Without it model hold-5-years and label [Est]. |
| Expected payout ratio (distributions ÷ after-tax profit) | Owner, `distributions-and-payout-policy` | Yes | Model 30% / 70% / 100%. |
| Balance sheet: asset basis, liabilities, accumulated E&P (if ever a C-corp), NOLs | CPA | Yes for conversions | STOP for the conversion plan. |

## Procedure

**Model routing:** Steps 1, 2, 5 (data collection, model arithmetic, filing timeline) are mechanical: Haiku or a script. Steps 3, 4, 6, 7 (eligibility judgment, trap review, recommendation) stay with the top model.

1. **Establish the legal and tax classification as filed**, not as assumed. Obtain the Form 2553/8832 and the IRS acceptance letter. *Check:* election effective date and shareholder consents exist; a missing letter is a finding (request a duplicate via Form 8822-B/IRS letter request).
2. **Build the total-tax model, Year 1-5 plus exit,** for each candidate using `references/rates-2026.md`. Include: entity tax, owner tax on distributions, payroll/SE tax, §199A, state entity and PTET, NIIT, and exit tax. Use a fixed marginal-rate assumption per owner and show it. *Check:* each structure's total taxes + retained cash = pre-tax profit (nothing leaks).
3. **Test S-corp eligibility** (IRC §1361): domestic corporation; ≤100 shareholders; only individuals, estates, certain trusts (QSST/ESBT), exempt orgs; no nonresident alien; one class of stock (Treas. Reg. §1.1361-1(l)): identical distribution and liquidation rights. An LLC taxed as a partnership as owner is disqualifying. *Check:* owner-by-owner eligibility table.
4. **Test C-corp advantages that the model must price:** QSBS potential (stock issued after 7/4/2025: up to USD 15M per issuer excluded, 5-year hold for 100%); preferred stock and multiple classes for investors; retained-earnings compounding at 21% with no owner tax until distributed; fringe benefits fully deductible. *Check:* if investors expect preferred, an S-corp is not available; stop modeling it.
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
| LLC/partnership → S-corp | Form 2553 within 2 months 15 days of the intended effective date (late-election relief Rev. Proc. 2013-30). Deemed §351 contribution if the LLC elects corporate status (Form 8832 then 2553; Treas. Reg. §301.7701-3). | §357(c): liabilities > basis creates gain; one class of stock; payroll starts; state fees. If it was a C-corp within 5 years: §1374 BIG tax at 21% on built-in gain recognized in the recognition period. |
| LLC → C-corp | Form 8832 or state-law conversion (Rev. Rul. 2004-59: assets-over). §351 contribution. | **QSBS basis for contributed property = FMV at conversion** (§1202(i)); pre-conversion appreciation is not excluded; holding period begins at conversion. Gross assets test applies at that time (USD 75M post-7/4/2025). |
| S → C | Revoke by >50% of shareholders (Treas. Reg. §1.1362-6) or terminate by event; effective on date specified or the next year; 5-year wait to re-elect (§1362(g)). | AAA post-termination distribution period 1 year; §481(a) from cash to accrual method if applicable; LIFO recapture. |
| C → S | Form 2553 by 3/15 for calendar year. | §1374 BIG tax 5 years; accumulated E&P: passive-income tax §1375 and termination at 3 years (§1362(d)(3)); LIFO recapture §1363(d). Typically unattractive. |
| Holdco/subs | S-corp parent may own QSubs (Form 8869): single entity. C-corp parent files a consolidated return (≥80% vote and value, §1504(a); Form 1122, 851). An LLC taxed as a partnership cannot own S-corp stock. | Controlled-group aggregation for §448(c) and benefit plans (§§414(b),(c)). |
| State overlays | CA 1.5% S-corp tax (min USD 800); NYC UBT; TX franchise (margin) tax; state PTET | Verify per state, current year. |

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Investor will hold preferred or non-US holder | S-corp ineligible. Choose C-corp or partnership. |
| Plan to sell business within 5 years at > USD 15M gain and QSBS-eligible | Model C-corp with QSBS cap; compare against S-corp asset-sale outcome. |
| Pass-through profit above reasonable comp < ~USD 80,000 | S-election savings may be below admin cost (payroll, 1120-S, state fees ~USD 3,000-6,000/yr [Est]). |
| Conversion to S from C within 5 years of sale | §1374 BIG tax at 21% on built-in gain: model before electing. |
| Owner is above §199A threshold, SSTB, low W-2 | QBI deduction may be zero; model without it. |
| Prior S election unverified | Treat S status as a diligence risk; seek Rev. Proc. 2022-19 relief or PLR if defective. |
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

At 100% payout the S-corp saves USD 53,410 per year. The C-corp at 30% payout is lower in current tax only because USD 323,871 is deferred; that is timing unless QSBS or a step-up at exit changes the end result. A partnership with the same owner and no W-2 (QBI deduction zero above threshold, SE tax USD 49,152) totals about USD 336,059.

## Deliverable

1. **Verdict first:** `Recommend S-corp election effective 1/1/2027. 5-year tax USD 1.41M lower than C-corp at 100% payout; breakeven payout 31%. Exit assumption: asset sale; QSBS not available. Conversion cost USD 12,000.` (format; fill from model)
2. **Eligibility table** by owner.
3. **Five-year plus exit model** (xlsx, live formulas): rows per tax type, columns per structure, assumptions tab.
4. **Sensitivity table** and breakeven payout.
5. **Conversion plan:** step, form, deadline, signer, status (`proposed`).
6. **Risks:** inadvertent termination, BIG tax, state overlay, QSBS clock.
7. **Not checked:** state-by-state PTET or franchise tax if not provided.

## Red flags

- S-election with disproportionate distributions (second class of stock; fix via Rev. Proc. 2022-19 or PLR).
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

- IRC §§1361, 1362, 1363(d), 1374, 1375, 351, 357(c), 1202; Treas. Reg. §§1.1361-1(l), 301.7701-3; Rev. Rul. 2004-59; Rev. Proc. 2013-30; Rev. Proc. 2022-19.
- `references/rates-2026.md` for all rates; OBBBA P.L. 119-21.
- Research corpus: `research/02-tax.md` §2.10. Verify current as of 2026-12-07.
