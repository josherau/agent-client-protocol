---
name: equity-fundraising-playbook
description: >-
  Runs the finance side of an equity raise: readiness audit at T-90 days, raise sizing from burn and milestones,
  instrument choice (SAFE, convertible note, priced round, minority growth equity, preferred equity), data room,
  investor pipeline and funnel math, compressed process timeline, confirmatory diligence, closing mechanics,
  securities-law hygiene (Reg D, Form D, bad-actor) and post-close investor reporting. Use when a user says "raise
  money", "fundraise", "Series A", "seed round", "data room", "investor pipeline", "how much should we raise",
  "runway", "burn multiple", or "bring in an investor". Not for conversion math, dilution, waterfall or term-sheet
  economics (equity-round-economics), debt (debt-financing-selector), or ongoing investor letters (investor-update-writer).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, fpa-analyst, kpi-architecture, equity-round-economics, cash-flow-model-builder, qsbs-1202-planning, entity-governance-calendar]
  feeds: [equity-round-economics, investor-update-writer, board-pack-builder, equity-incentive-design, cost-of-capital]
---

# Equity Fundraising Playbook

Produces the plan and the artifacts to run a raise: a readiness scorecard with gaps and owners, a justified raise amount and instrument, a numbered data room, an investor pipeline with funnel targets, a dated process calendar, and a closing and post-close checklist. Audience: CEO/founder, board, prospective investors (their diligence team), securities counsel, and the CPA.

Principle: **raise what the plan needs to hit the next milestone with 18-24 months of runway, in a compressed window, with a clean data room before the first meeting.** Economics of the offers (conversion, dilution, waterfall) are computed in `equity-round-economics`; this skill gets you to the term sheets and through closing.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to a raise. Lenses firing by default: cash and capital, tax, value (revenue quality), people, stakeholders.

- **Size the raise on the downside burn, not the plan.** Amount follows burn to the next milestone, but run burn at the plan's reasonable worst case and ask whether runway still reaches the milestone; a raise sized on a plan that holds only half the time buys a second raise on worse terms. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor); [FW](../../resources/secret-cfo/FRAMEWORKS.md#unfunded-model-and-conditional-triggers))
- **Equity is the dearest money; test the cheaper instrument first.** Fast-cycling working-capital needs belong on short debt and receivables lines, and equity should fund the structural, uncertain part of the plan; show which slice of the amount is which before the deck is built. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#duration-matched-funding-and-the-eight-instruments); [FW](../../resources/secret-cfo/FRAMEWORKS.md#capital-raise-game-plan))
- **Tax lens: the instrument and the entity decide the owner's position.** Ask whether the entity can take a preferred class or a non-conforming SAFE without losing its S status, whether the new shares start a QSBS holding period, and whether any grants need an election within days; route to `entity-selection-conversion` and `qsbs-1202-planning`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Value lens: revenue quality sets the price you can ask.** Investors price recurring share, concentration, gross-margin consistency and customer cohorts before they price growth; fixing a top-customer share or a discount habit during readiness moves the valuation more than a better negotiation. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#real-earnings-versus-exit-optics))
- **Split the founder's pitch from the CFO's numbers.** The founder sells the vision while the CFO owns the model, the data room and the single set of figures investors see; a number that differs between the deck and the data room ends a process faster than a weak market view. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#founder-cfo-split-in-fundraising-make-the-founder-dangerous))
- **Every term in this round is the next round's baseline.** Preferences, pro-rata rights and a pool top-up set the floor the next investor will ask for; model the next round's cap table on today's terms before signing. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#equity-class-anatomy-and-archetypes); [FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))

## When to use / when not

| Use | Route instead |
|---|---|
| Deciding whether, when and how much to raise | Computing SAFE/note conversion, pro forma cap table, waterfall → `equity-round-economics` |
| Building the data room and investor tracker | Debt, venture debt, SBA → `debt-financing-selector` |
| Running outreach, diligence and closing | Post-close monthly/quarterly update letters → `investor-update-writer` |
| LMM minority growth equity or preferred equity | Option pool and grants → `equity-incentive-design` |
| S-corp / LLC structure effects of taking equity | `entity-selection-conversion`, `qsbs-1202-planning` |
| Hurdle rate and cost of equity | → `cost-of-capital` |
| Selling the company | → `acquisition-strategy-and-sourcing` and M&A skills |
| Non-dilutive funding (SBIR/STTR, NIH, ARPA-H, grants) as an alternative or complement to equity; spin-out from a nonprofit | → `grants-and-federal-awards-finance`, `government-contracts-pricing`, `nonprofit-finance-and-compliance` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Cap table reconciled to the stock ledger (shares by class, options granted/available, SAFEs and notes with terms) | Carta, Pulley, Excel; board minutes | Yes | STOP. A raise on an unreconciled cap table is the most common deal-killer. |
| 3 years of financials on accrual basis (audited or reviewed if available) plus monthly TTM | `close:*`, accounting system | Yes | STOP and list periods. |
| 5-year driver-based model with base/upside/downside and use of funds | `fpa-analyst`, `cash-flow-model-builder` | Yes | STOP the sizing; offer a screen labeled `[Est]`. |
| KPIs: ARR/MRR bridge, net and logo retention cohorts, CAC payback, burn multiple, gross margin by product, customer concentration | `kpi-architecture`, CRM, billing | Yes (SaaS/recurring); relevant analogs otherwise | List the gaps; do not estimate retention. |
| Entity type, charter, prior financing documents, 409A report, option plan, IP assignments, litigation | Counsel, data room | Yes | STOP for the data room; flag each gap. |
| Target investor profile and warm-intro map | Founder, board, advisors | Yes for pipeline | Build with the founder; do not purchase lists without approval. |
| Tax profile of holders (S-corp status, QSBS posture, foreign investors) | `qsbs-1202-planning`, CPA | Yes | Ask; S-corp status blocks preferred stock. |

## Procedure

**Model routing:** steps 2 (calculations), 3 (index build), 5 (tracker updates) and 9 (formatting of updates) are mechanical: Haiku subagent or script. Steps 1, 4, 6, 7, 8 (readiness judgment, instrument choice, negotiation strategy, diligence responses) need judgment and stay with the top model.

1. **Readiness audit at T-90 days.** Score each area Red/Amber/Green with owner and date: financials (accrual, monthly close within BD10, revenue recognition per ASC 606 consistent [unverified at primary source: ASC codification login-only; fasb.org unreachable], no cash-vs-accrual mixing); model; KPIs defined and reconcilable to the GL; cap table and legal (board consents, 83(b) elections, PIIAs, 409A current, no promised-but-ungranted equity); tax filings; data room; reference list. QoE-lite for raises >USD 10M. *Check:* any Red item on cap table, revenue recognition or unsupported ARR is fixed before outreach; scorecard dated.
2. **Size the raise.** Amount = planned monthly net burn × months to the next milestone + 20-25% buffer, targeting 18-24 months of runway after close. Test with the model's downside. Compute burn multiple = net burn ÷ net new ARR as a quality check. *Check:* two numbers (base, downside) and the milestone the money buys; the raise is not sized from a target valuation or ownership percentage alone.
3. **Prepare materials.** Deck (12-15 slides), 1-page financial summary, model, KPI pack, memo, reference list, and the data room (index in `references/data-room-index.md`, 11 numbered folders, permissioned viewer such as Carta Data Room, Dropbox or DocSend, watermarking, Q&A log, index with last-updated dates). *Check:* every KPI in the deck traces to a source file; the data room is populated before the first meeting, not at term sheet.
4. **Choose the instrument** (judgment). Compare on cost of dilution, speed, legal cost, control, and holder constraints:
   - SAFE (post-money): fastest; avoid stacking SAFEs with different caps or pre-/post-money forms; total SAFEs above 25-30% ownership is a flag.
   - Convertible note: interest 4-8% simple, 18-24 months maturity, discount 15-25%; debt on the balance sheet.
   - Priced preferred (NVCA model documents): clarity, full terms; legal cost higher.
   - LMM minority growth equity/family office: 20-40% stake, preferred with 1.0x participating or 8-12% PIK; preferred equity at 10-14% coupon with redemption; mezz as alternative (`debt-financing-selector`).
   - **S-corp limit:** only one class of stock (Treas. Reg. §1.1361-1(l)); preferred stock, many SAFEs and some convertible notes can terminate S status. Convert to C-corp/LLC or use debt-like structures first (`entity-selection-conversion`).
   *Check:* a decision table with the owner's constraints; the S-corp test is explicit.
5. **Build the investor pipeline and funnel.** Staged target list with fit criteria (stage, check size, sector, lead/follow, reserve ratio), warm-intro path, CRM tracker (stage, last contact, next step, indicated interest, diligence status). Funnel targets `[Est]`: 20-30 first meetings → 8-12 second meetings → 3-5 term sheets. Venture conversion from outreach to term sheet is about 1-3% (practitioner, `[Est]`); with 40-60 warm-targeted investors expect 1-2 term sheets, so plan 150-300 outreaches for 3-5 offers if introductions are cold. *Check:* funnel math shows the number of outreaches needed for the term-sheet target at the stated conversion.
6. **Run a compressed process.** 4-8 week window; first meetings in parallel; second meetings and data-room access in week 3-5; deadline for term sheets set in advance. Maintain competitive tension, one narrative, consistent numbers (one source of truth: the model and KPI pack). *Check:* calendar with dated gates; every investor request logged with response within 24-48 hours.
7. **Evaluate term sheets** by running `equity-round-economics` on each: price, option pool in pre-money, liquidation preference and participation, anti-dilution, control terms, waterfall at exits of USD 15M/30M/60M/100M/250M. Negotiate; sign with a no-shop of 30-45 days. *Check:* a comparison of founder proceeds at each exit across term sheets; control terms (board, protective provisions, drag) compared line by line.
8. **Confirmatory diligence and closing.**
   - Diligence: answer within 24-48 hours; disclosure schedule drafted from the Q&A log; no new facts after term sheet without telling the lead.
   - Definitive documents: NVCA model documents (stock purchase agreement, certificate of incorporation, investors' rights, voting, ROFR/co-sale, management rights letter) from nvca.org; a fall 2026 update (reported release 2026-11-16, seven documents, market-practice changes) follows the October 2025 tranched-financing update and an April 2026 ROFR refresh; confirm the version counsel is using.
   - Closing: checklist, funds-flow memo, wire instructions verified by callback (`payment-fraud-controls`), board and stockholder approvals.
   - **Securities compliance:** Rule 506(b) allows up to 35 non-accredited sophisticated purchasers in any 90-calendar-day period with no general solicitation (17 CFR 230.506(b)(2)(i)); Rule 506(c) allows general solicitation only with verified accredited investors (230.506(c)(2)(ii)); bad-actor (Rule 506(d)) questionnaires for covered persons; Form D within 15 calendar days after the first sale (17 CFR 230.503(a)(1); next business day if the 15th falls on a weekend or holiday); state notice filings (blue sky); no promises of returns.
   - Post-closing: update cap table and stock ledger, issue shares or book-entry, new 409A within 30-45 days of a priced round, adopt pool increase, D&O insurance update, board cadence set.
   *Check:* each closing item has owner and date; the Form D and state-filing clock starts on the date of first sale (first binding commitment per the Form D instructions [unverified at primary source: Form D instruction text not retrieved; 17 CFR 230.503 itself does not define it]); never file, wire or sign from this skill.
9. **Post-close investor reporting.** Monthly (early-stage/VC) or quarterly (LMM/growth) update by BD10-15: TL;DR, metrics table (revenue, ARR, gross margin, burn, runway, headcount, cash), highlights, lowlights, specific asks, next quarter priorities; annual meeting and audited financials within 120-180 days. Route drafting to `investor-update-writer`. *Check:* first update sent within 30 days of closing.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Runway after close | Target 18-24 months; <12 months post-close means the raise is too small or the plan too costly |
| Raise amount | Burn × months to milestone + 20-25% buffer |
| Burn multiple (net burn ÷ net new ARR) | <1.5x strong; 1.5-3x watch; >3x poor `[Est]` (Craft Ventures convention, 2020) |
| Pipeline | 20-30 first meetings, 8-12 second meetings, 3-5 term sheets; 1-3% outreach-to-term-sheet conversion `[Est]` |
| Process window | 4-8 weeks; time to close 60-120 days total |
| SAFE stack | Total SAFE ownership >25-30% or mixed forms: restructure before the priced round |
| Option pool | Post-money 10-15% at Series A; pool shuffle in pre-money >15% is a negotiation point |
| Dilution typical | Seed 15-25%, Series A 18-25% (Carta, verify current `[Est]`) [unverified at primary source: carta.com benchmark data not retrieved] |
| Entity | S-corp: no preferred, no non-conforming SAFE/note without counsel sign-off |
| 409A | New valuation within 30-45 days after a priced round; freeze grants from term sheet to new 409A |
| Securities | General solicitation only under 506(c) with verification; Form D within 15 days of first sale |
| Cap table errors | Any unreconciled share: stop outreach |
| Refinance/debt trigger | If the plan relies on venture debt alongside equity, test with `debt-financing-selector` and keep covenant cushions per `covenant-compliance-tracker` |

## Formulas

- Raise = (net burn per month × months to milestone) × (1 + buffer 20-25%).
- Runway (months) = cash ÷ net burn, using the next 6 months' forecast burn, not trailing.
- Burn multiple = net burn ÷ net new ARR (same period).
- Post-money = pre-money + new money; investor % = new money ÷ post-money.
- Funnel: outreach needed = target term sheets ÷ conversion rate.
- Pool top-up shares sit in the pre-money (see `equity-round-economics`).

**Worked example** [Calc]:

| Item | Value |
|---|---|
| Net burn, next 18 months (plan) | USD 400,000/month |
| Months to Series B milestone | 18 |
| Spend to milestone | 400,000 × 18 = USD 7.20M |
| Raise with 20% / 25% buffer | USD 8.64M / USD 9.00M |
| Runway on USD 9.0M at USD 400K/month | 22.5 months (in the 18-24 band) |
| Annual net burn USD 4.8M; net new ARR USD 2.4M | Burn multiple **2.0x** (watch band) |
| Target 3 term sheets at 1.5% outreach-to-term-sheet | 3 ÷ 0.015 = **200 outreaches**; 40-60 warm targets yield only ~1 |
| Pre-money USD 36M, raise USD 9.0M | Post USD 45M; new investor 20.0% |

Conclusion: raise USD 9.0M, not the USD 7.2M the plan spends, and widen the list to ~200 or secure warm intros; a burn multiple of 2.0x means investors will probe efficiency.

## Deliverable

1. **One-line verdict first:**
   > `Raise USD 9.0M (22.5 months runway at USD 400K/month) via priced preferred; readiness: 2 Red (cap table reconciliation, ARR definition), fix by 2027-01-31; target 3 term sheets from ~200 outreaches in an 8-week window.`
2. **Readiness scorecard** (area | status | gap | owner | date).
3. **Raise sizing** (base and downside) and instrument decision table with the S-corp test.
4. **Data room index** with last-updated dates and Q&A log template.
5. **Investor pipeline** tracker and funnel math.
6. **Process calendar** with gates (materials ready, launch, second meetings, term-sheet deadline, no-shop, signing, close).
7. **Closing and post-closing checklist**, including Form D and state filings clock; labeled `proposed`.
8. **Investor update template** (hand-off to `investor-update-writer`).
9. **Not checked:** e.g. "NVCA fall 2026 documents not reviewed; counsel to confirm versions".

House style applies: currency, units, period on every figure; [Data]/[Calc]/[Est]; conclusion first.

## Red flags

- Cap table not reconciled to the ledger; promised equity not granted; SAFE stack with different caps or forms.
- Messy 409A; options granted after a term sheet without a new valuation.
- ARR unsupported or defined differently across deck, model and billing; cash vs accrual inconsistency.
- Hidden liabilities (unpaid payroll taxes, sales tax exposure, contingent leases).
- Empty or disorganized data room at term sheet; slow diligence responses.
- Raise sized to a target valuation; runway under 12 months post-close.
- General solicitation without 506(c) verification; no bad-actor check.
- S-corp issuing preferred or SAFEs without counsel analysis.
- Customer concentration >20-30% undisclosed; undisclosed related-party deals.

## Common mistakes

- Starting outreach before the data room and KPI definitions are ready.
- Running a long, serial process with no deadline; no competitive tension.
- Using different numbers in the deck and the model.
- Pricing on headline valuation and ignoring preference terms (see `equity-round-economics`).
- Forgetting 83(b) (30-day deadline) and Form D (15 days) clocks.
- Treating post-close reporting as optional; the next raise starts with the last update.
- Quoting dilution and conversion benchmarks without source and year.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| T-90 days | Readiness audit | CFO; CEO |
| T-60 to T-30 | Materials, data room, pipeline | CFO and CEO; counsel for legal folders |
| Launch to close (60-120 days) | Process, diligence, closing | CEO leads; CFO runs data room; counsel closes |
| Close + 15 days | Form D and state notices | Counsel files; CFO tracks |
| Close + 30-45 days | New 409A; cap table update; first investor update | CFO |
| Monthly or quarterly | Investor reporting | CFO prepares; CEO sends |
| Annual | Audited financials to investors within 120-180 days | CFO |

## Sources

- SEC Regulation D, 17 CFR 230.503, 230.506(b)-(d) (eCFR current to 2026-12-01). Verified 2026-12-08.
- NVCA Model Legal Documents: nvca.org/model-legal-documents. Fall 2026 update (reported 2026-11-16, seven documents) per Baker Donelson alert, secondary [unverified at primary source: nvca.org not reachable]; October 2025 update per Foley; confirm on nvca.org.
- Treas. Reg. §1.1361-1(l) (second class of stock); IRC §409A; IRC §83(b); IRC §1202 (see `qsbs-1202-planning`).
- Y Combinator SAFE documents; Carta State of Private Markets (dilution benchmarks; verify current year).
- Craft Ventures, "The Burn Multiple" (2020) `[Est]` thresholds.
- Research: `research/04-treasury-capital-risk.md` §2.10-2.11. Detail: `references/data-room-index.md`.
