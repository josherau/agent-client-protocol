---
name: distributions-and-payout-policy
description: >-
  Computes and stages owner, tax and special distributions, dividends and redemptions across S-corps,
  LLCs taxed as partnerships and C-corps, running every distribution through four gates: liquidity, covenant
  restricted-payment test (calls covenant-compliance-tracker), state-law solvency, and tax (basis, AAA, single class
  of stock). Use when a user says "tax distribution", "can we pay a distribution", "shareholder distribution",
  "dividend", "redemption", "payout ratio", "distribution in excess of basis", or "disproportionate distribution".
  Not for owner salary (s-corp-owner-compensation), PTET election planning (ptet-salt-planning), the covenant
  calculation itself (covenant-compliance-tracker), or choosing entity type (entity-selection-conversion).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, covenant-compliance-tracker, cash-flow-model-builder, s-corp-owner-compensation, holdco-capital-allocation]
  feeds: [holdco-capital-allocation, board-pack-builder, tax-planning-meeting, scenario-stress-test, year-end-tax-close]
---

# Distributions and Payout Policy

Produces an approval-ready distribution package for a quarter or event: the amount by owner, the proof that it passes liquidity, covenant, legal and tax gates, the entries to stage, and the basis/AAA update. Audience: the board or managers who must approve in writing, the lender (restricted-payments certificate), the CPA (basis and K-1 tie-out), and owners who expect cash on the estimated-tax dates.

Principle: **a distribution is four tests, not one number.** Failing any gate stops the payment; passing three of four is a stop.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to owner distributions. Lenses firing by default: cash and capital, tax (gate 4), risk, people. No pricing bullet: this skill moves cash to owners, it does not set price.

- **Pay from earned cash after the reserve, not from the revolver.** A distribution is deployment, decided after maintenance spend and the growth envelope; paying out while drawing the line, or in the quarter before a capex or covenant squeeze, moves the problem to the next quarter's liquidity test. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#maintainable-free-cash-flow-mfcf-earn-vs-deploy); [FW](../../resources/secret-cfo/FRAMEWORKS.md#owner-distributions-that-outrun-cash))
- **Run the downside through the liquidity gate.** The 13-week test passes in a good quarter; add the 18-month downside and the covenant breakpoint, since the payment that fails nothing today can be the cause of a squeeze two quarters on. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#liquidity-sizing-the-18--95-rule-and-armageddon-buffer); [FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))
- **Tax lens: the tax distribution is a fixed obligation, the rest is discretionary.** Owners owe tax on allocated income whether or not the entity pays out, on dates they cannot move; compute the tax distribution from allocated income net of any PTET paid by the entity, protect it first, and treat everything above it as the board's choice. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Disproportionate payment is an S-corporation one-way door.** Paying owners off ratio can put the election at risk and needs a catch-up cure, so check the share-class and ratio before wires, not in the cure memo. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#owner-distributions-that-outrun-cash))
- **Owner signals must match the ask.** Large distributions taken while the team is asked to cut spend or defer pay damage credibility and retention; test the package against what the owners are asking of managers, and sequence it after the planned cost actions. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#founder-pay-versus-runway-signal-test))
- **The lender gets the same numbers first.** A restricted-payments certificate shows pro forma FCCR and cushion after the distribution; send it with the approval package so the lender does not meet the payment in the next compliance report. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#seven-lessons-on-managing-banks))

## When to use / when not

| Use | Route instead |
|---|---|
| Quarterly tax distribution to pass-through owners | Owner W-2 salary level → `s-corp-owner-compensation` |
| Special distribution, dividend, redemption request | PTET election and payment dates → `ptet-salt-planning` |
| "Do we pass the distribution covenant?" | The full covenant calculation → `covenant-compliance-tracker` (this skill calls its distribution test) |
| Distribution capacity across a holdco | Entity choice or conversion → `entity-selection-conversion` |
| Fixing disproportionate S-corp distributions | Allocation policy across all uses → `holdco-capital-allocation` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Entity type, tax classification, owners with % and share classes | CLIENT.md, cap table (Carta) | Yes | STOP. |
| Governing documents: operating agreement (tax-distribution clause, waterfall) or bylaws; S-corp governing provisions | Legal | Yes | STOP. Do not assume pro rata. |
| YTD book P&L and book-to-tax adjustments (bonus depreciation, §174A, §163(j), inventory, prepaids) | `tax-planning-meeting`, CPA | Yes | STOP, or compute at book income and label `[Est]` with the missing adjustments listed. |
| Owner tax profile: state, assumed rate agreed in documents, PTET elections and payments | CPA, `ptet-salt-planning` | Yes | Use the agreement's "assumed rate"; STOP if none. |
| Stock/debt basis (Form 7203), capital accounts, AAA, E&P | CPA basis schedules | Yes for S/partnership | STOP for any owner without a basis figure. Never assume basis is sufficient. |
| Credit agreement restricted-payments article and latest covenant model | `covenant-compliance-tracker` | If any debt | STOP. |
| 13-week cash forecast with the distribution included | `cash-flow-model-builder` | Yes | STOP. |
| Prior distributions this year by owner and date | Distribution register | Yes | STOP. |

## Procedure

**Model routing:** the YTD roll-up, rate math, pro rata schedule, basis roll and register entries are mechanical (script or Haiku). Reading the governing provisions, the covenant interpretation, the solvency judgment and any recharacterization are judgment (top model).

1. **Identify the distribution type and the entity.**
   - S-corp (IRC §§1361, 1366-1368): single class of stock; distributions follow the governing provisions.
   - LLC taxed as partnership (§§704(b), 731): distributions per the agreement; tax distributions are advances against future distributions.
   - C-corp: dividend from E&P; board declaration; §302 redemptions.
   *Check:* type and clause reference recorded.
2. **Gate 1: liquidity.** Run the 13-week forecast with the distribution; Tier 1 + Tier 2 liquidity per the treasury policy remain above the minimum **at the forecast low point**, not month-end. Do not fund a tax distribution from the revolver when availability is at the borrowing limit. *Check:* post-distribution minimum balance ≥ policy minimum, weekly.
3. **Gate 2: covenant.** Call `covenant-compliance-tracker` and run its **distribution test** with the proposed amount included as a deduction: no Default exists, pro forma FCCR (distributions in the numerator deduction) ≥ the agreement's threshold (commonly 1.25x `[Est]`), availability/liquidity condition, and any basket usage. S-corp/LLC tax distributions are usually carved out or have a separate basket; **confirm the clause**. Also test every borrower in the group (opco lenders for upstreams). *Check:* the test result (pass/fail, cushion in USD and %) is attached; no distribution if cushion < 10% or a Default exists, except a carved-out tax distribution documented in the agreement.
4. **Gate 3: state law solvency.** Delaware: DGCL §170(a) (dividends from surplus or, absent surplus, net profits of the current or preceding fiscal year), §160 (redemptions may not impair capital), DLLCA §18-607 (no distribution if liabilities exceed fair value of assets; a member who knew is liable, with the claim expiring 3 years after the distribution, §18-607(b)-(c)). All states: fraudulent or voidable transfer law (UFTA or UVTA; Delaware: 6 Del. C. §§1304-1305, a transfer without reasonably equivalent value that leaves the business insolvent or with unreasonably small remaining assets). Document a short solvency memo for special distributions. *Check:* assets at fair value > liabilities after the distribution; board/manager resolution cites the test.
5. **Gate 4: tax.**
   - **S-corp single class of stock.** Treas. Reg. §1.1361-1(l)(1)-(2): governing provisions (charter, bylaws, binding agreements, state law) must give identical distribution and liquidation rights. Actual distributions that are non-pro-rata or mistimed do **not** by themselves create a second class if the governing provisions are identical (Treas. Reg. §1.1361-1(l)(2)(i)), but they have tax effect (recharacterized as compensation, loans, or gifts) and must be cured with catch-up distributions. Rev. Proc. 2022-19 §3.06 (IRB 2022-41, p. 282; retroactive correction of non-identical governing provisions) gives relief where no disproportionate distribution has occurred, per its conditions. Differences in voting rights are allowed; any shareholder agreement altering distribution or liquidation rights, or a distribution-timing agreement for state-tax withholding that is not a governing provision, requires counsel review.
   - **Basis limit.** S-corp: distributions up to stock basis are tax-free; excess is capital gain (§1368(b)(2)); if C-corp E&P exists, distributions beyond AAA are dividends (§1368(c)). Track Form 7203 stock and debt basis. Partnership: cash distributions in excess of outside basis are gain (§731(a)); watch disguised sale (§707(a)(2)(B)) for distributions soon after contributions.
   - **C-corp:** qualified dividend 20% (IRC §1(h)(1)(D)) + 3.8% NIIT (§1411(a)(1)); redemption treatment under §302; QSBS redemption rules (§1202(c)(3)). The 1% buyback excise tax (§4501) applies to publicly traded covered corporations, not private companies.
   *Check:* each owner shows basis before, distribution, basis after ≥ 0; a negative result stops the payment or flags capital gain.
6. **Compute the tax distribution.** `Allocated YTD taxable income × assumed rate − prior tax distributions this year`. Assumed rate is the **contractual** rate: typically highest federal individual rate plus state; QBI deduction (§199A, 20%, permanent under OBBBA) is included only if the agreement says so. Standard installment pattern: cumulative 25% / 50% / 75% / 100% of annual estimated liability by 15 Apr, 15 Jun, 15 Sep, 15 Jan (owners may annualize). Taxable income is the **tax** figure, not book. True up in Q1 after the return. *Check:* the sum of owner distributions equals the entity-level computation within USD 1.
7. **Pro rata schedule.** By share class and the governing provisions; wire details verified by call-back to a known number (`payment-fraud-controls`). *Check:* owner amounts sum to the total; percentages equal ownership unless the agreement specifies a waterfall.
8. **Special distributions, dividends, buybacks.** Payout rule: total distributions ≤ 50-60% of free cash flow after debt service `[Est]`, retaining growth capital (higher for harvest opcos per `holdco-capital-allocation`). Buyback only if leverage after redemption ≤ covenant − 0.5x and price < intrinsic value less a margin of safety.
9. **Approval package.** Written consent of the board/managers with: amount, owners, date, gates passed with figures, solvency finding, and the exact clause relied on. *Check:* a signature block exists; the skill never signs or releases.
10. **Staged entries and records.** Dr distributions (equity) / Cr cash by owner; distribution register; basis/AAA/capital-account update; K-1 tie-out at year-end. Post via `close:je` only after approval. *Check:* register total = GL equity activity = bank wires.
11. **Cure path for a breach.** If a disproportionate distribution occurred: compute catch-up amounts by owner to restore the ratio, document under the S-corp governing provisions, and refer to counsel; if governing provisions were nonidentical, evaluate Rev. Proc. 2022-19 or a PLR. If a distribution exceeded basis: report the gain to the CPA.

## Decision rules & thresholds

| Condition | Rule | Action |
|---|---|---|
| Default exists | No distribution except a carved-out tax distribution | Gate 2 fail |
| Pro forma FCCR < agreement threshold | Fail | Reduce or defer |
| Covenant cushion after distribution < 10% | Do not pay discretionary distribution | Hold; tax-only if carved out |
| Post-distribution 13-week low < policy minimum | Reduce or phase | Do not draw revolver at max availability |
| Owner basis after distribution < 0 | Capital gain to owner | Notify CPA; consider loan or lower amount |
| S-corp: ratio of paid ≠ ownership ratio | Cure with catch-up | Counsel review |
| Total distributions > 60% of FCF after debt service | Challenge | Board decision |
| Liabilities > fair value of assets after payment | Illegal | Stop |
| PTET paid by entity | Include in cash plan | Reduce owner distribution |

## Formulas

- `Tax distribution_q = (cumulative annual taxable income estimate × installment % × assumed rate) − prior tax distributions`
- `Assumed rate (S-corp example) = 37% × (1 − 20% QBI) + state = 29.6% + state` if QBI is allowed by the agreement; otherwise `37% + state`.
- `Pro forma FCCR = (EBITDA − unfinanced capex − cash taxes − distributions) ÷ (cash interest + scheduled principal)`; the agreement's definition overrides.
- `EBITDA cushion = 1 − (EBITDA at breach ÷ covenant EBITDA)`, `EBITDA at breach = required FCCR × fixed charges + capex + taxes + distributions`.
- `Ending stock basis = beginning + income items + contributions + loans (debt basis separate) − distributions − nondeductible expenses − losses`.
- `Payout ratio = total distributions ÷ (EBITDA − capex − cash taxes − debt service)`.

**Worked example** (USD; 60/40 S-corp, FY26; annual taxable income estimate 2,400,000 = EBITDA 4,000,000 − interest 600,000 − tax depreciation 1,000,000; assumed rate 29.6% federal after QBI + 5.0% state = 34.6% `[Est]`):

| Item | Value |
|---|---|
| Annual tax distribution | 2,400,000 × 34.6% = **830,400** [Calc] |
| Apr 15 installment (25%) | 207,600 |
| Jun 15 installment (cumulative 50% = 415,200 − 207,600 paid) | **207,600** → 60% = **124,560**; 40% = **83,040** |
| Covenant (exemplar model): EBITDA 4.00M, capex 0.50M, cash taxes 0 (S-corp), fixed charges 1.40M | |
| Pro forma FCCR with full-year tax distribution | (4.00 − 0.50 − 0 − 0.83) ÷ 1.40 = **1.91x** vs 1.25x min |
| EBITDA at breach | 1.25 × 1.40 + 0.50 + 0.83 = 3.08M → cushion **23.0%** |
| Payout ratio | 0.83 ÷ (4.00 − 0.50 − 1.40) = **39.5%** of FCF after debt service |
| Basis check: shareholder B (40%) stock basis 250,000 + allocated income 960,000 | Distribution 332,160 for the year < basis → no gain |

Gate result: pass on all four. If B's basis were 100,000 with no loan basis, a 332,160 distribution would create capital gain, and the package flags it.

## Deliverable

1. **One-line verdict first:** `Q2 FY26 tax distribution USD 207,600 (A 124,560 / B 83,040) passes all four gates. Pro forma FCCR 1.91x vs 1.25x (EBITDA cushion 23.0%); post-distribution 13-week low USD 410k vs USD 300k minimum.`
2. Distribution schedule by owner (percent, amount, basis before/after).
3. Gate table: liquidity, covenant (attach the `covenant-compliance-tracker` distribution test output), solvency, tax, each with the figure and source.
4. Draft written consent (`proposed`), the staged JE, and register update.
5. Estimated-tax calendar by owner and PTET cash plan.
6. **Not checked:** e.g. "State partnership withholding not tested", "Owner B outside basis from CPA 2025 draft, not final".

House style applies; nothing is approved, signed, wired or posted by this skill.

## Red flags

- Distributions in excess of basis with no tracking; negative AAA with positive distributions.
- Disproportionate distributions in an S-corp (second-class-of-stock risk).
- Distributions paid during a covenant Default, or while cushion < 10%.
- Tax distributions funded by a maxed revolver.
- PTET paid without cash planning; distributions booked as compensation or loans with no documents.
- Tax distribution based on book income without book-to-tax adjustments.
- Wire instructions changed within 30 days of a payment.

## Common mistakes

- Assuming a tax distribution is always carved out of the restricted-payments covenant.
- Applying the QBI deduction to the assumed rate when the agreement states a flat top rate.
- Paying all owners the same dollars rather than pro rata to ownership.
- Forgetting loans from shareholders add debt basis only, and repaid loans can trigger gain.
- Treating the 1% buyback excise tax as relevant to a private company.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Quarterly, 10 days before 15 Apr / Jun / Sep / Jan | Compute tax distribution and run four gates | Controller prepares; CFO reviews |
| Monthly | Rolling distribution capacity in the covenant model | CFO |
| Each special distribution | Full package and written consent | Board/managers approve |
| Year-end / Q1 | True-up to the return; basis, AAA, K-1 tie-out | CPA; CFO |

## Sources

- IRC §§1361-1368, 731, 707, 199A, 302, 1202(c)(3), 4501; Treas. Reg. §1.1361-1(l) (second class of stock); Rev. Proc. 2022-19 (S-corporation relief procedures; IRB 2022-41, p. 282, read at irs.gov); IRS Form 7203 instructions; IRS Pub. 535.
- DGCL §§160, 170, 173; Delaware LLC Act §18-607; 6 Del. C. §§1304-1305 (Delaware fraudulent transfer act; other states enact UFTA or UVTA).
- OBBBA (P.L. 119-21) on §199A and the SALT cap; SALT cap for tax years beginning in 2026: USD 40,400 (IRC §164(b)(7)); §199A made permanent by P.L. 119-21 §70105.
- Research corpus: `research/04-treasury-capital-risk.md` §2.15-2.16; `research/02-tax.md` §2.10, §2.12. Verify current as of 2026-12-07.
