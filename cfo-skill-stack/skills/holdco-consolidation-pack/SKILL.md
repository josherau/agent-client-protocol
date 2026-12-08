---
name: holdco-consolidation-pack
description: >-
  Builds the monthly multi-entity consolidation for a holdco: scope decision (voting model, VIE, ASU 2018-17
  common-control alternative), entity-to-reporting COA mapping, intercompany matrix, ordered eliminations, unrealized
  intercompany profit, noncontrolling interest (ASC 810) rollforward, consolidating schedules and an entity-to-owner
  bridge. Use when a user says "consolidate the entities", "intercompany eliminations", "VIE", "common control",
  "noncontrolling interest", "consolidating schedule", "IC doesn't tie", or "holdco financials". Not for the monthly
  close in each entity (close:close), the ASC 810 position memo (technical-accounting-memo), or fees and loan design
  (holdco-operating-model).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, close:close, close:reconcile, accounting-foundation-setup, holdco-operating-model]
  feeds: [holdco-capital-allocation, covenant-compliance-tracker, board-pack-builder, audit-readiness, lender-reporting-package, deliverable-tieout-review]
---

# Holdco Consolidation Pack

Produces the consolidated financial statements and consolidating schedules for a holdco and its entities, with the intercompany matrix, eliminations, NCI rollforward and a bridge from consolidated results to what each owner reports. Audience: CFO, auditor, lender (covenants are usually measured on the consolidated group), board, and the CPA preparing returns.

Principle: **consolidate what you control, eliminate everything that is not with a third party, and never plug.** An elimination column that does not net to zero is a finding, not a rounding item.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to consolidation. No tax or pricing bullet: this skill produces statements and schedules, not commercial terms; tax enters only through the entity-to-owner bridge it already contains.

- **Balance sheet first.** Reconcile cash, debt and intercompany by entity to external evidence before any P&L consolidation; an elimination column that nets to zero only because a plug sits in a suspense account is a finding, not a tie-out. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accountant-in-chief-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#year-end-as-a-bigger-month-end))
- **Consolidated numbers hide usable cash.** The lender reads the consolidated group; the allocator needs cash by entity net of restricted, trapped and minimum-operating balances. Add a usable-cash line by entity under the consolidated cash total. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash))
- **Materiality sets the elimination effort.** Spend reconciliation time on intercompany flows that move a covenant ratio or NCI; accept the rounding policy below the stated threshold, but escalate any balance that ages past a quarter, since it signals a control gap rather than noise. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target))
- **Show acquisition and one-off effects apart from performance.** A part-year entity, a purchase-accounting step-up or a common-control restatement changes comparability; give a like-for-like column so the board reads organic movement separately. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check))
- **Each entity has a named preparer and an approver.** The entity controller owns the trial balance and the intercompany confirmation; the consolidating accountant owns the pack, and neither signs the other's work. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-control-environment))
- **Pre-wire the lender and auditor on policy.** A change in scope, basis or VIE conclusion moves covenant metrics; tell them before the pack lands, with the same numbers at the same time. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bad-news-protocol-timing-owner-facts-opening-line))

## When to use / when not

| Use | Route instead |
|---|---|
| Monthly or quarterly multi-entity consolidation | Closing each entity's books → `close:close`, `close:reconcile` |
| Deciding whether an entity is consolidated (voting, VIE, common-control election) | Formal position memo for the auditor → `technical-accounting-memo` (ASC 810 reference) |
| Intercompany matrix and elimination entries | Pricing the fees and loans → `holdco-operating-model` |
| NCI attribution | Minority buyout economics → `holdco-capital-allocation` |
| Covenant EBITDA on a consolidated basis | `covenant-compliance-tracker` |
| Tax consolidated return mechanics | `intercompany-transfer-pricing`, `year-end-tax-close` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Entity list: ownership %, legal form, tax classification, functional currency, fiscal year-end, consolidation method | CLIENT.md, operating agreements | Yes | STOP and list entities missing. |
| Closed trial balance per entity for the same period | QBO / NetSuite / Xero / Intacct | Yes | STOP. Do not estimate an entity. |
| Consolidation COA mapping (entity account → reporting account) | `accounting-foundation-setup` | Yes | Build map; flag unmapped accounts; STOP on any with balance. |
| Intercompany detail: fees, loans, interest, rent, shared payroll, dividends, contributions | GL IC accounts, agreements | Yes | Run matrix from GL; list undocumented balances. |
| Governing documents for variable interests (leases, guarantees, management agreements, voting rights) | Legal | For scope decision | Do not conclude; list documents required. |
| Prior period consolidated TB, NCI balances | Prior pack | Yes after period 1 | STOP if opening equity does not tie. |
| Acquisition accounting (ASC 805) for acquired subs | `purchase-price-allocation` | If acquired | Mark goodwill/intangibles "pending PPA". |

## Procedure

**Model routing:** TB pulls, COA mapping, matrix generation, elimination posting and tie-outs are mechanical (script or Haiku; write to disk). Scope conclusions, VIE/primary-beneficiary judgments, attribution of unrealized profit and every reconciling-item decision are judgment (top model).

1. **Scope decision for each legal entity** (ASC 810-10) [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]. Order matters:
   1. VIE test (810-10-15-14): equity at risk insufficient; holders lack power, loss absorption or residual rights; or voting rights disproportionate to economics with substantially all activity for the investor.
   2. If VIE: consolidate only if primary beneficiary (power over most significant activities **and** significant losses/benefits; related-party/de facto agent tie-breaker).
   3. If not VIE: voting model (majority voting interest; GP control; kick-out rights).
   4. **Private-company alternative (ASU 2018-17; 810-10-15-17AD ff.):** a private company (not a PBE) may elect not to apply VIE guidance to a legal entity under common control when all hold: (a) reporting entity and legal entity are under common control, (b) neither is under common control of a PBE, (c) the legal entity is not a PBE, (d) the reporting entity does not directly or indirectly have a controlling financial interest in the legal entity under the general (voting) model. [unverified at primary source: fasb.org returned 403; ASC text is login-only] Elected as a policy for all qualifying entities; disclosures required (nature, carrying amounts, exposure). Typical use: owner-controlled real estate LLC leasing to the operating company; the operating company's lease accounting still follows ASC 842 (ASU 2023-01 allows written terms).
   5. < 50% with significant influence: equity method (ASC 323); otherwise cost/fair value. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
   *Check:* each entity has a one-line conclusion citing the paragraph, and the election register shows whether ASU 2018-17 is elected. Verify ASU 2025-03 (acquirer in a VIE business acquisition; FY beginning after 15 Dec 2026) [unverified at primary source: fasb.org returned 403; ASC text is login-only] before adopting.
2. **Align the basis.** Uniform accounting policies across entities; same period end (a subsidiary lag > 3 months is not permitted, 810-10-45-12 [unverified at primary source: ASC login-only; fasb.org 403]; intervening events disclosed or recorded); same currency (ASC 830 translation to CTA). *Check:* policy-difference list is empty or each item adjusted in a "GAAP conformity" column.
3. **Map each entity TB to the consolidation COA** with the mapping column. *Check:* sum of mapped debits = sum of credits per entity; unmapped balance = 0.
4. **Build the intercompany matrix.** Rows = seller/lender, columns = buyer/borrower; cells = IC AR/AP, IC revenue/expense, loans, interest, management fee, rent, dividends, contributions. Both sides must agree. Tolerance: differences > USD 1,000 or 0.1% of the IC balance (greater) are resolved before close `[Est]`; FX differences to CTA/FX gain-loss. *Check:* the matrix is symmetric within tolerance; the unresolved list has owner and date.
5. **Post eliminations in this order** (ASC 810-10-45-1, 45-18 [unverified at primary source: ASC login-only; fasb.org 403]):
   a. Investment in subsidiary vs subsidiary equity (at acquisition; then NCI share of earnings);
   b. IC receivables/payables;
   c. IC revenue and COGS or expense and income (fees, rent, interest);
   d. IC loans and accrued interest;
   e. **Unrealized IC profit** in inventory or fixed assets: eliminate profit not yet realized with third parties; reverse via depreciation or when sold. Downstream (parent to NCI-bearing sub): 100% against parent. Upstream (NCI-bearing sub sells): allocated between parent and NCI in proportion to ownership;
   f. Dividends from subsidiaries;
   g. NCI rollforward.
   *Check:* elimination column nets to zero; all IC accounts net to zero in the consolidated column.
6. **Noncontrolling interest (ASC 810-10-45).** Present NCI as a separate component of **equity**, outside parent equity (45-16). Attribute net income and OCI to parent and NCI on the face of the income statement (50-1A), based on the subsidiary's income **after** intercompany charges and ownership %. Losses are attributed to NCI even if it creates a deficit (45-21). Changes in ownership without loss of control are equity transactions with no gain or loss (45-23). Loss of control: deconsolidate and remeasure retained interest (40-5). [unverified at primary source: ASC login-only; fasb.org 403] Redeemable NCI (put rights) goes to temporary equity (ASC 480-10-S99). *Check:* NCI rollforward = opening + share of NI + contributions − distributions = closing.
7. **Out-of-balance checks.** Consolidated debits = credits; cash by entity ties to bank; debt by entity ties to the lender schedule; consolidated equity (parent + NCI) rollforward ties to prior period. *Check:* each tie has a source figure and a zero difference, or the difference is listed with dates and amounts.
8. **Consolidated statements and consolidating schedules.** Present consolidated BS/IS/CF plus consolidating columns (opco-sum, holdco, eliminations, consolidated). Show **both** "opco-sum EBITDA" and "consolidated including holdco costs" and the holdco cost drag %. *Check:* consolidated EBITDA bridge from opco-sum is footed; covenant EBITDA recomputed via `covenant-compliance-tracker` where the agreement uses the consolidated group.
9. **Entity-to-owner bridge.** For pass-through owners: consolidated GAAP net income → book-to-tax adjustments (bonus depreciation, §174A, §163(j), inventory method, meals) → taxable income by entity → K-1 allocation by owner → owner's cash received (distributions) and basis movement. For a C-corp group: GAAP income → consolidated taxable income (§1501 group; ELA, intercompany deferral). *Check:* bridge reconciles to the entity returns or the CPA workpapers; unreconciled items listed.
10. **Common-control combinations.** A merger or transfer between entities under common control is recorded at carryover basis, retrospectively combined as if on the same date (ASC 805-50 [unverified at primary source: ASC login-only; fasb.org 403]). *Check:* no step-up booked.
11. **Hand to tie-out.** Run `deliverable-tieout-review` on the pack before it goes to the lender or auditor. Label everything `proposed` until the controller approves.

## Decision rules & thresholds

| Condition | Rule | Action |
|---|---|---|
| IC difference ≤ USD 1,000 or 0.1% | Book to FX/rounding with note | Else investigate |
| IC balance unreconciled ≥ 3 months | Finding; suspense accumulating | Escalate to CFO |
| Sub FYE differs > 3 months | Not permitted | Align or conform |
| Entity under common control, ASU 2018-17 criteria met | Election available; apply to all qualifying | Disclose |
| VIE conclusion undocumented | Finding | Document before audit |
| Unmapped account with balance | STOP | Map first |
| Intercompany loan with no note or interest | Tax finding (§7872/§482) | `holdco-operating-model` |
| Consolidating column ≠ sum of entities | Pack not issuable | Fix before release |

## Formulas

- `NCI NI = subsidiary NI after IC charges × NCI %` (adjusted for upstream unrealized profit attributable to NCI)
- `NI to parent = consolidated NI − NCI NI`
- `NCI closing = NCI opening + NCI NI + NCI contributions − NCI distributions ± OCI`
- `Unrealized profit eliminated = IC sale price − cost, × % still in ending inventory`
- `Consolidated EBITDA = Σ opco EBITDA − holdco net cost − non-recurring per agreement` (IC fees net to zero)
- `Holdco cost drag % = holdco net cost ÷ Σ opco EBITDA`

**Worked example** (USD, FY26; Holdco owns 80% of Sub A; fee 100,000 and 2,000,000 loan at 4.00% = interest 80,000 between Holdco and Sub A):

| Item | Value |
|---|---|
| Sub A NI before IC charges | 1,200,000 |
| Less management fee to Holdco / interest to Holdco | (100,000) / (80,000) |
| **Sub A reported NI** | **1,020,000** |
| Holdco standalone NI before sub income | fee 100,000 + interest 80,000 − own costs 150,000 = **30,000** |
| Eliminate IC fee, interest (both sides) | −180,000 revenue/income; +180,000 expense reduction |
| **Consolidated NI** (third-party only) | 1,200,000 − 150,000 = **1,050,000** [Calc] |
| NCI 20% × 1,020,000 | **204,000** |
| NI to parent | 1,050,000 − 204,000 = **846,000** |
| Proof | Parent share of Sub A 816,000 + Holdco standalone 30,000 = 846,000 ✓ |

The fee reduces NCI's income by 20% × 100,000 = 20,000. Minority holders can contest an uncharged-for or excessive fee; this is why fee design belongs in `holdco-operating-model`.

## Deliverable

1. **One-line verdict first:** `Consolidated NI USD 1.05M, FY26 (USD 0.85M to parent, USD 0.20M to NCI). Eliminations net to zero; 1 IC difference USD 450 (within tolerance); 1 undocumented IC loan USD 450k.`
2. `Holdco-Consolidation-Workbook.xlsx`: entity list, mapped TBs, IC matrix, elimination journal (each with reference and reversal flag), consolidating schedule, NCI rollforward, checks tab (all zero).
3. Consolidated BS/IS/CF and consolidating columns; EBITDA bridge opco-sum → consolidated.
4. Entity-to-owner bridge by owner.
5. Scope memo stub: entity-by-entity conclusion and the ASU 2018-17 election register (for `technical-accounting-memo`).
6. **Not checked:** e.g. "Sub C lags by 30 days; intervening events not reviewed", "VIE documents for the real estate LLC not provided".

Change log on any adjustment: timestamp, entity, account, action, reason, prior and new state, approval status. All entries `proposed` until approved; post via `close:je`.

## Red flags

- IC balances not eliminated for 3+ months; suspense or "plug" accounts.
- IC loans with no note or interest; fees that do not match the opco's deduction.
- Sub with a different year-end; mismatched policies not conformed.
- VIE conclusion never documented; common-control election applied selectively.
- NCI computed on pre-IC-charge income.
- Consolidated cash not tying to the sum of bank balances.
- Covenant EBITDA computed on a different perimeter from the consolidated pack.

## Common mistakes

- Eliminating only revenue/expense and forgetting the receivable/payable, loan interest accrual or unrealized profit in inventory.
- Booking IC differences to "other income".
- Treating NCI as a liability or as part of parent equity.
- Applying the ASU 2018-17 election to an entity where the reporting entity holds a controlling financial interest (criterion (d) fails).
- Forgetting that eliminating a fee does not eliminate its state sales-tax or income-tax effect.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Monthly, BD12-15 | IC matrix, eliminations, consolidated pack | Controller; CFO reviews |
| Quarterly | NCI rollforward, scope re-check on new agreements | CFO |
| Annual | Scope memo, election register, owner bridge to CPA | CFO; auditor concurrence |
| Event: acquisition, new lease or guarantee, ownership change | Re-run scope decision | CFO |

## Sources

- FASB ASC 810-10 (consolidation: 15-14 VIE, 15-17AD private-company common-control alternative, 45-1, 45-12, 45-15 to 45-23, 40-5, 50-1A); ASU 2018-17; ASC 805-50 (common control); ASC 323; ASC 830; ASC 480-10-S99. fasb.org; verify paragraph numbering in the current Codification. [unverified at primary source: fasb.org returned 403; ASC text is login-only]
- ASU 2023-01 (common-control leases); ASU 2025-03 (acquirer in a VIE acquisition) `[verify current]`.
- IRC §§1501-1504 (§1504(a)(2): 80% of voting power and value); Treas. Reg. §1.1502 series (consolidated returns).
- Research corpus: `research/01-accounting-audit-controls.md` §2.9, §2.14; `research/06-strategic-cfo-holdco.md` §2.13.
