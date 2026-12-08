---
name: holdco-operating-model
description: >-
  Designs the holdco layer for a portfolio of 2-15 operating companies: legal structure, decision-rights matrix,
  shared-services catalog, management fee design, the intercompany agreement set, intercompany loans priced to
  AFR (IRC 7872, 1274(d), Reg. 1.482-2), cash pooling and upstream-dividend rules. Use when a user says "set up our
  holdco", "management fee", "intercompany loan", "cash sweep", "shared services", "upstream cash", "decision rights",
  or "intercompany agreement". Not for consolidating the books (holdco-consolidation-pack), tax-only transfer
  pricing analysis (intercompany-transfer-pricing), or distribution approval (distributions-and-payout-policy).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, covenant-compliance-tracker, entity-selection-conversion, intercompany-transfer-pricing, debt-financing-selector]
  feeds: [holdco-consolidation-pack, distributions-and-payout-policy, holdco-capital-allocation, lender-reporting-package, finance-integration-100-day]
---

# Holdco Operating Model

Produces the one-page holdco charter and the document set that makes the parent layer enforceable: decision-rights matrix, service catalog with SLAs, management services agreements (MSAs), intercompany notes at or above AFR, cash-pool policy, standard monthly reporting pack, and upstreaming limits. Audience: holdco CEO/CFO, opco GMs, lenders (affiliate-payment covenants), tax counsel, and buyers who will normalize fees in diligence.

Governing rule: **every intercompany flow has a written agreement, an arm's-length price, a lender-covenant check, and a monthly reconciliation.** Missing any one of the four is a finding.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the parent layer. Lenses firing by default: cash and capital, tax (intercompany pricing), value (normalizable fees), risk, people.

- **The business owns cashflow; the center owns allocation.** Opcos earn and sweep; capex above the matrix limit, M&A and distributions are decided only in the holdco forum. A matrix that lets opcos spend sweep cash on growth recreates a hidden second budget. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#group-controls-cash-the-business-owns-cashflow); [FW](../../resources/secret-cfo/FRAMEWORKS.md#maintainable-free-cash-flow-mfcf-earn-vs-deploy))
- **Pooling and upstreaming move usable cash, so test each at the lender.** A sweep that mixes lenders' collateral or a dividend that fails a restricted-payments test turns cash that looks free into a default; check the covenant at the opco before each upstream, and keep an opco in default out of the pool. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))
- **Management fees are cash with second-order effects.** A fee that drains an opco's cushion below its covenant or starves its reinvestment lowers the opco's value; buyers also normalize fees in diligence, so a fee that props up holdco cost recovery is added back and gives no value. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#real-earnings-versus-exit-optics); [FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda))
- **Tax lens: who pays on each flow.** Fee deductibility at the opco, income at the holdco, interest rate on notes and the character of an upstream (distribution, loan repayment, fee) each change where tax lands, especially when owners are taxed on pass-through income. Route to `tax-strategy-lens` (in build), `distributions-and-payout-policy`, `intercompany-transfer-pricing`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Central standards, local execution.** Centralize treasury, the close calendar, policies and delegation limits; leave pricing and customer relationships with the opco GM. Re-test the shared-service list after a few close cycles. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#post-acquisition-control-relationship-led-central-standards-local-execution))
- **Fee and service SLAs need an owner on both sides.** The holdco service lead owns delivery against the SLA, and the opco GM owns the fee line; without both, shared services become an unpriced cost center. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid))

## When to use / when not

| Use | Route instead |
|---|---|
| New holdco, or adding the 3rd+ opco | Entity type choice C/S/LLC → `entity-selection-conversion` |
| Setting management fee or cost allocation | Transfer-pricing benchmarking, §482 memo → `intercompany-transfer-pricing` |
| Intercompany loan documentation and AFR rate | Consolidation and eliminations → `holdco-consolidation-pack` |
| Cash sweeps, target balances, upstream rules | Sweep vs lender cash dominion conflict → `covenant-compliance-tracker` |
| Shared-services business case | New bank/debt facility → `debt-financing-selector` |
| Post-acquisition integration | `finance-integration-100-day` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Org chart with ownership %, tax classification and state of each entity | CLIENT.md, formation docs | Yes | STOP. Run `client-context-setup`. |
| Credit agreements for every borrower (affiliate payments, restricted payments, cash dominion, guarantees) | Data room | Yes | STOP. Fees and sweeps cannot be set without them. |
| Opco P&Ls and cost by function (to size shared services) | Consolidating TB | Yes | STOP. |
| Minority holders and their agreements | Operating agreements | Yes if any | STOP; minority fee fairness is a legal issue. |
| Current month AFR table (short ≤3 yrs, mid >3-9, long >9) | IRS monthly Rev. Rul. (irs.gov) | For loans | STOP. Never use a remembered rate. |
| Existing intercompany balances and agreements | GL due-to/due-from | Yes | List as "undocumented" and stage papering. |
| Bank structure and signatories | Mercury, bank portals | For pooling | Design only; mark sweeps "not configured". |

## Procedure

**Model routing:** pulling AFR, computing imputed interest, allocation arithmetic and sweep simulations are mechanical (script or Haiku). Structure choice, fee level, decision rights, loan-vs-equity classification and covenant interpretation are judgment (top model).

1. **Holdco charter (one page).** Record legal structure, owner tax profile, exit plan, lender requirements, state taxes. Structure options:
   - LLC taxed as partnership: flow-through, step-up flexibility.
   - S-corp: one class of stock, ≤ 100 shareholders, all individuals except estates, qualifying trusts and §1361(c)(6) organizations (§1361(b)(1)); QSub (§1361(b)(3), Form 8869) makes 100%-owned subs disregarded. A partnership cannot own S-corp stock.
   - C-corp: consolidated return under §§1501-1504 at 80% vote and value (Forms 1122/851); QSBS potential on original-issue stock.
   Tax counsel signs off. *Check:* charter names the sign-off and date.
2. **Opco ownership and ring-fencing.** One legal entity per business; avoid holdco guarantees of opco debt unless priced (guarantee fee) and approved by the holdco lender. *Check:* guarantee register lists every guarantee, beneficiary, fee.
3. **Decision-rights matrix.** Opco GM: operations, hiring below VP, pricing within bands, capex < USD X. Holdco CEO/CFO: budget, capex > X, debt, M&A, executive comp, auditor, banking, entity actions, dividends. Written, reviewed annually. *Check:* each decision has exactly one decider and one required consultee.
4. **Shared services sizing.** Centralize a function only when the same process runs in ≥ 3 opcos **and** total opco cost > holdco cost to deliver it. Candidates: close/AP/AR, payroll, treasury, tax, insurance/benefits, legal templates, HR, IT/security, FP&A, M&A/integration. Keep local: sales, operations, customer relationships. Service catalog with SLAs (close by BD8, weekly AP runs, 1-BD response). *Check:* cost-to-serve per opco vs standalone quote.
5. **Management fee design.** Pick one basis and document why:
   - **Services cost method** (Reg. 1.482-9(b)): cost with no markup, available only for covered services: specified covered services listed by IRS revenue procedure, or low margin covered services (median comparable markup on total services costs of 7% or less, Reg. §1.482-9(b)(3)); excluded activities (manufacturing, R&D, financial transactions, etc., §1.482-9(b)(4)) and services that contribute significantly to key competitive advantages or fundamental risks (business judgment rule, §1.482-9(b)(5)) are ineligible; adequate books and records required (§1.482-9(b)(6)).
   - **Cost-plus** 5-10% markup `[Est]` for non-routine services.
   - **% of revenue** 1-5% `[Est]` or % of EBITDA; **fixed fee** by catalog; per-unit charges.
   Constraints to test **before** setting the number: (a) lender affiliate-payment cap (often 2-5% of revenue, or blocked/subordinated on Default), (b) minority holders (fair charge), (c) state tax (sales tax on services; combined reporting add-backs), (d) S-corp/owner issues (reasonable compensation), (e) QoE: buyers normalize real fees out of EBITDA and deduct real replacement cost. *Check:* fee vs covenant cap shown as a ratio; never set fees to extract cash from a distressed opco.
6. **Intercompany agreement set** (see `references/intercompany-agreements.md`): MSA, loan notes, shared real-estate lease at market rent, PEO/shared-employee agreement, IP/brand license, cost-sharing, tax-sharing agreement (consolidated groups), guarantee agreement, distribution policy, indemnification. *Check:* every nonzero intercompany GL balance maps to a signed agreement.
7. **Intercompany loans: pricing and tax.**
   - Written note: principal, rate, maturity, repayment schedule, board/manager approval, subordination to senior debt if the lender requires.
   - **Rate:** stated interest ≥ the applicable federal rate for the term, compounding per the AFR table in force on the day the loan is made (term loans use the AFR in effect on the day the loan is made, §7872(f)(2)(A); demand loans use the Federal short-term rate for the period, §7872(f)(2)(B), or the §7872(e)(2) blended annual rate the IRS publishes each July, Rev. Rul. 2026-12 Table 6). IRC §7872 imputes interest on below-market loans (gift, compensation-related, corporation-shareholder, tax-avoidance and other loans per Reg.). Seller-financed sales use §1274(d). For loans between related entities that are not within §7872, Reg. 1.482-2(a)(2)(iii)(B) provides a safe-haven range of 100%-130% of AFR; it does not apply when the lender regularly lends to unrelated parties (§1.482-2(a)(2)(iii)(D)).
   - **De minimis:** §7872(c)(3) exception (USD 10,000 for compensation-related and corporation-shareholder loans; §7872(c)(2) is the gift-loan exception) are narrow and fail with a tax-avoidance principal purpose; do not rely on them for portfolio loans.
   - **Debt vs equity:** apply the §385(b) factors (written unconditional promise to pay a sum certain on a fixed date with fixed interest, subordination, debt-to-equity ratio, convertibility, proportionality of debt to stock) plus the case-law factors of ability to repay and intent. Intercompany balances that never settle risk recharacterization.
   - Book interest income and expense monthly; eliminate on consolidation.
   *Check:* AFR table month and term bucket recorded on the note; computed imputed interest at 0% shown in the file as the exposure avoided.
8. **Cash pooling and sweeps.** Choose: (1) zero-balance accounts to a master holdco account with each sweep recorded as an intercompany loan or distribution; (2) target-balance sweeps (opco keeps 5 days of disbursements; excess above 1.5× target swept weekly); (3) holdco revolver funding opcos; notional pooling is rare for US domestic. Rules: opco minimum operating cash (1 payroll + 1 week AP) and maximum; do not mix cash across opcos with different lenders without consent; blocked-account and cash-dominion terms override the sweep design; ring-fence restricted cash (trust, customer deposits, taxes). *Check:* every sweep type is mapped to a loan/distribution classification in the policy and a dual-approval control.
9. **Upstreaming limits.** Before any dividend/distribution up: (a) opco lender restricted-payments test (no Default, pro forma FCCR ≥ threshold, liquidity ≥ USD X) via `covenant-compliance-tracker`; (b) state solvency (DGCL §§170/173, DLLCA §18-607) and fraudulent-transfer law (6 Del. C. §§1304-1305; UFTA/UVTA elsewhere); (c) minority holders; (d) pass-through tax distributions (estimated tax dates 15 Apr, 15 Jun, 15 Sep, 15 Jan). Never upstream from an opco in default or insolvent. *Check:* each upstream has a signed test sheet.
10. **Standard monthly reporting pack.** 12-line P&L, balance sheet, cash and debt, KPI scorecard, backlog/pipeline, headcount, covenants, one-paragraph GM commentary; due BD10; holdco consolidates by BD15; opco-to-holdco CoA mapping table maintained. *Check:* pack received by BD10 for 100% of opcos; late packs escalate.
11. **Holdco metrics.** Portfolio EBITDA, holdco cost % of opco EBITDA (target ≤ 10-15% `[Est]` for a small holdco), net debt/EBITDA (consolidated and holdco-only), cash at holdco vs opcos, distribution yield on invested capital, weighted ROIC, fee collection rate, opcos below hurdle.
12. **Stage only.** Agreements, notes and sweep configurations are drafts for counsel/CPA and bank execution. Never sign, fund or configure.

## Decision rules & thresholds

| Condition | Rule | Action |
|---|---|---|
| Same process in ≥ 3 opcos and opco total cost > holdco cost | Centralize | Add to service catalog |
| Fee > lender cap (e.g. 3% of revenue) | Reduce or subordinate | Never set above cap |
| Opco covenant cushion < 15% | Fee accrues but is paid only per the subordination | Hold cash fee |
| Intercompany note rate < AFR for term | Reprice or document §7872 consequence | Fix before year-end |
| Intercompany balance unsettled > 12 months | Settle, capitalize or paper as note | Board consent |
| Matrix difference > USD 1,000 or 0.1% of IC balance (greater) | Resolve before close | `holdco-consolidation-pack` |
| Two opcos, two lenders | No cash mixing | Lender consent |
| Opco insolvent or in default | No upstream | UVTA risk |
| Holdco cost drag > 15% of opco EBITDA | Review services scope | Report quarterly |

## Formulas

- `Fee (% of revenue) = holdco allocated cost × (1 + markup) ÷ Σ opco revenue`
- `Cost-plus fee_i = allocation key_i × pool cost × (1 + markup)`, key = revenue, headcount, or time.
- `Imputed interest (below-market loan) = principal × (AFR − stated rate) × days/365`, §7872 term loan simplified.
- `Holdco cost drag = holdco net cost ÷ Σ opco EBITDA`
- `Target balance = 5 days of disbursements`; sweep trigger = balance > 1.5 × target.
- `Fee cap headroom = lender cap % × revenue − fee charged`

**Worked example** (USD; FY27 budget; AFR placeholder, replace with the IRS table for the month of origination):

| Item | Value |
|---|---|
| Holdco shared-service cost pool | 600,000 |
| Σ opco revenue (A 12M, B 8M, C 5M = 25M) | 25,000,000 |
| Cost-plus markup | 8% → fee pool 648,000 [Calc] |
| Fee as % of revenue | 648,000 ÷ 25,000,000 = **2.59%** |
| Opco A share (12/25) | 311,040 per year; 25,920 per month |
| Lender cap for A: 3% × 12M = 360,000 | headroom 48,960 → compliant |
| Loan: holdco → opco B, 2,000,000, 5 yrs, mid-term AFR `[Est]` 4.00% | Stated rate 4.00% → no imputation |
| Same loan at 0% | Foregone interest 2,000,000 × 4.00% = **80,000 / yr**, imputed under §7872 or reallocated under §482 |

## Deliverable

1. **One-line verdict first:** `Holdco model staged for 3 opcos: fee pool USD 648k (2.59% of revenue, within every lender cap), 1 undocumented intercompany balance (USD 450k, Opco C), 1 note below AFR (imputed interest USD 80k/yr).`
2. Holdco charter (1 page); decision-rights matrix; service catalog with SLA and cost-to-serve.
3. Fee schedule by opco with lender-cap headroom and basis memo.
4. Agreement tracker: agreement, parties, GL balance, status (draft/signed), rate vs AFR, owner.
5. Cash-pool and upstream policy; weekly holdco liquidity dashboard spec (cash by entity, 13-week by entity, IC balances, covenants by borrower group).
6. Monthly pack template and CoA mapping table.
7. **Not checked:** e.g. "State sales tax on management fees not reviewed for TX/CA"; all drafts labelled `proposed`.

## Red flags

- Fees set to extract cash from an opco in distress.
- Undocumented intercompany balances; notes with 0% or below-AFR rates.
- Holdco guaranteeing opco debt with no fee, consent or priority analysis.
- A sweep that trips an opco lender's cash-dominion or affiliate-payment covenant.
- Commingled bank accounts; "plug" accounts in consolidation.
- Holdco paying compensation for opco work with no allocation.
- Management fee flowing to an owner's other entity with no services.
- Intercompany balances that never settle (recharacterization to equity).

## Common mistakes

- Setting the fee first and testing covenants second.
- Treating AFR as a single number: it varies by month and by term bucket; wrong bucket is a finding.
- Assuming §7872 is the only rule: related-party loans fall under §482 and state rules too.
- Forgetting buyers normalize fees: embedding a 5% fee that is not a real cost depresses add-back credibility.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Daily/weekly | Consolidated cash position; sweep exceptions | Treasury analyst; CFO weekly review |
| Monthly BD10/BD15 | Opco packs; IC matrix and reconciliations | Controller |
| Quarterly | Fee true-up; holdco cost drag; agreement tracker | CFO |
| Annually | Decision-rights review; agreements; IC settle/capitalize with board consent; year-end signed confirmations | CFO; tax counsel |
| Event: new opco, new lender | Rebuild charter and covenant map | CFO |

## Sources

- IRC §§482, 385, 1274(d), 7872, 243, 1361(b)(3), 1501-1504; Treas. Reg. §1.482-1, §1.482-2(a), §1.482-9(b). AFR tables: IRS monthly Revenue Rulings (irs.gov, search "applicable federal rates"). Verify current as of 2026-12-07; the AFR for the month of origination must be pulled live.
- Delaware General Corporation Law §§170, 173; Delaware LLC Act §18-607; 6 Del. C. §§1304-1305 (Delaware fraudulent transfer act; other states enact UFTA or UVTA).
- ASC 810 (eliminations; see `holdco-consolidation-pack`).
- Research corpus: `research/06-strategic-cfo-holdco.md` §2.13; `research/04-treasury-capital-risk.md` §2.16; `research/02-tax.md` §2.18.
