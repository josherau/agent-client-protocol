---
name: acquisition-strategy-and-sourcing
description: >-
  Builds an acquisition thesis, buy box, kill criteria and weighted target scorecard for a holdco or searcher, and
  designs the proprietary sourcing funnel with stage conversions, cadence and pass-log. Use when a user says "buy box",
  "acquisition criteria", "what should we acquire", "score this target", "add-on strategy", "sourcing", "outreach to
  owners", "deal flow", "funnel metrics", or "broker relationships". Not for valuing a target (lmm-valuation-and-normalization),
  diligence (quality-of-earnings), allocating capital across portfolio companies (holdco-capital-allocation), or
  financing (debt-financing-selector).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, cost-of-capital, holdco-capital-allocation, vpai:vibe-prospecting]
  feeds: [lmm-valuation-and-normalization, loi-term-sheet-builder, quality-of-earnings, finance-integration-100-day, private-equity:source]
---

# Acquisition Strategy and Sourcing

Produces a one-page thesis, a numeric buy box, a weighted scorecard with pass/pursue thresholds, kill criteria, and a sourcing funnel dashboard with the client's own conversion rates. Audience: holdco CEO, investment committee, partners and lenders. The goal is a fast, consistent yes or no on every inbound deal and a funnel that produces enough LOIs to close.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to acquisition strategy and sourcing. Lenses firing by default: cash and capital, tax, value, people, risk.

- **Underwrite the lever, not the multiple.** Value-creation levers in the thesis (price, mix, procurement, cross-sell) need a named owner and a base-case size; add-on multiple arbitrage is the weakest because it disappears when sellers see what the platform pays. Score a target on the grounded case, with sponsor-case upside shown separately. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#value-creation-plan-dependency-exposure-sponsor-case-vs-grounded-case); [FW](../../resources/secret-cfo/FRAMEWORKS.md#ma-readiness-and-build-versus-buy))
- **Rank on maintainable free cash flow.** The 48-hour screen uses adjusted EBITDA, but payback is decided on EBITDA less maintenance capex and cash taxes; a target with large owner add-backs or catch-up capex falls out of the box at that step, not in diligence. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#valuation-with-maintenance-capex-adjusted-cash-flow); [FW](../../resources/secret-cfo/FRAMEWORKS.md#adjusted-ebitda-bridge-review-and-mfcf-build))
- **Do not buy your way out of a weak core.** An acquisition is a one-way door and cannot repair an underperforming platform; check that the holdco's own cash conversion and team bandwidth can absorb a deal before opening the funnel wider. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#strategy-fit-and-the-team-stage-gap); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **Tax lens: structure decides which targets are buyable.** Ask whether the target's entity type allows a basis step-up, what the seller nets after tax at the offered price, whether a rollover or QSBS position changes their ask, and whether new state nexus follows; route to `ma-tax-structuring` and `qsbs-1202-planning` (and `tax-strategy-lens`, in build). ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Pay origination on what closes well.** Funnel metrics (contacts, NDAs, LOIs) are gamed by whoever is paid on them; tie origination pay to closed deals that match the box and to year-one results, and log every pass-reason so the quarterly buy-box retune uses evidence. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#four-stage-buy-side-process))

## When to use / when not

| Use | Route instead |
|---|---|
| "What should we buy?" | Valuing a specific target → `lmm-valuation-and-normalization` |
| Scoring an inbound CIM | Portfolio-level capital allocation and hurdle across entities → `holdco-capital-allocation` |
| Designing owner outreach, broker cadence, CRM funnel | Prospect discovery and founder outreach drafting → `private-equity:source` |
| Setting the return hurdle | `cost-of-capital`; returns tables → `private-equity:returns` |
| Post-deal "did it deliver" | `finance-integration-100-day` (synergy scorecard) |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Client holdco: equity available, leverage ceiling, existing platforms, operating bench | `CLIENT.md`, CEO | Yes | STOP: a buy box without capacity is a wish list. |
| Right to win: why this owner beats alternatives | CEO | Yes | Ask; a thesis of "growth" without a lever is rejected. |
| Target verticals (2-3), geography | CEO | Yes | Ask. |
| Hurdle rate and hold period | CEO, `cost-of-capital` | Yes | Use 20-25% levered IRR and 2.5-3.0x MOIC over 5 years [Est] and label it. |
| Historical deal log (contacts, replies, passes) | CRM | Optional | Use priors in `references/buy-box-and-funnel.md` and mark them [Est]. |
| Financing availability | `debt-financing-selector` | Yes for the scorecard | Score the financing line 0 and flag. |

## Procedure

**Model routing:** Steps 4 and 6 (universe pulls, CRM logging, funnel arithmetic) are mechanical: Haiku subagent or script. Steps 1-3, 5, 7-8 (thesis, criteria, scoring judgment, pass reasons) need the top model.

1. **Write the thesis (one page).** Right to win (capital, operating capability, platform synergies); 2-3 verticals; value-creation levers underwritten (price, mix, procurement, cross-sell, add-on multiple arbitrage). Learn from serial acquirers: a written hurdle and standard post-close playbook (Constellation), an operating system applied after close (Danaher), published simple criteria (Berkshire); see references. *Check:* every lever has a quantified contribution to the return case; "growth" alone fails.
2. **Set the buy box with numbers.** Revenue, EBITDA band, gross margin, concentration, recurring share, margin, history, owner dependence, geography. *Check:* each field has a number and a source or rationale; the EBITDA floor reflects owner-replacement cost.
3. **Define kill criteria.** Any single hit disqualifies: customer > 30% revenue with no contract; no proof of cash within two requests; owner refuses transition or non-compete; cash-backed EBITDA below 70%; litigation or regulatory exposure above 25% of EV; non-transferable licenses. *Check:* each kill criterion is testable from the first data package.
4. **Build the target universe.** 300-1,000 names per vertical by NAICS and geography (PitchBook, Grata, SourceScrub, state registries, `vpai:vibe-prospecting`). Rank on proxies: employees 15-150, owner age 55+, tenure 15+ years, no PE ownership. *Check:* every name has a rank score and a source.
5. **Score each target** 0-5 per line, weights summing to 100: strategic fit 15, customer quality 15, recurring revenue 10, margin and cash conversion 15, management depth 15, market growth 10, price vs criteria 10, integration complexity (inverse) 5, financing availability 5. Score = Σ(weight × score) ÷ 5. Thresholds: ≥ 75 pursue to LOI; 60-74 pursue only with structural protection (earnout, seller note, retention); < 60 pass. *Check:* two reviewers score independently; spread > 10 points is discussed.
6. **Run the sourcing funnel.**
   - Multi-touch: letter (wk 1), email (wk 2), phone (wk 3), LinkedIn (wk 4), repeat quarterly, 8-12 touches over 12 months.
   - Intermediaries: 25-50 relationships, quarterly calls, one-page buy box, respond to CIMs within 48 hours.
   - Weekly counts: contacts, replies, first calls, NDAs, financials received, IOIs, LOIs, closes; cost per LOI; days in stage.
   - If reply rate < 2%, change the message. If NDA-to-IOI < 20%, the buy box is mis-specified.
   *Check:* the dashboard recomputes from the CRM export.
7. **Apply the 48-hour screen** on five numbers: revenue, adjusted EBITDA, top-customer %, gross margin, owner role. Reject fast; log the reason. Never lead with price; ask for 3 years P&L and TTM. *Check:* every pass has a written reason in the pass-log.
8. **Underwriting minimums and cash payback.** Payback = EV ÷ (EBITDA − maintenance capex − cash taxes) ≤ 6-7 years for services; unlevered IRR above cost of capital plus a premium; single-deal exposure ≤ 25% of holdco equity; consolidated debt ≤ 3.0-3.5x EBITDA at all times; add-on multiple at least 1.5-2.5x below the platform multiple [Est]. *Check:* each limit is tested in the scorecard.
9. **Governance.** Weekly deal meeting; stage gates Screen → NDA/CIM → management meeting → IOI → LOI → confirmatory diligence → close; quarterly review of pass-reasons to retune the box. Post-deal reviews at 12 and 24 months feed back into priors.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Score ≥ 75, no kill criteria | Move to IOI/LOI; run `lmm-valuation-and-normalization` |
| Score 60-74 | Proceed only with earnout, seller note or retention structure |
| Score < 60 or any kill criterion | Pass with written reason |
| Reply rate < 2% after 100 contacts | Rewrite message and test two variants |
| NDA→IOI conversion < 20% | Buy box mis-specified; revisit |
| Payback > 7 years (services) | Reprice or pass |
| Target EBITDA < USD 0.75-1.0M | Individual-buyer territory; SDE market, owner replacement consumes earnings |
| Broker CIM only, no proprietary source for 12 months | Adverse-selection risk; add direct channel |

### Secret CFO playbook additions
- **Buy-side process and deal team.** Stages: longlist, EOI, conditional LOI, diligence with final LOI, negotiation and close. Indicative timing: EOI 2-4 weeks, LOI 4-6, diligence 6-12, exclusivity 4-6; usually 2-3 bidders reach diligence. Tier the buyer or target universe Gold / Silver / Bronze. Map principals and advisers before the LOI; buy only the advice you need, set milestones that limit abort-fee exposure (legal and diligence fees can reach 1-2% of deal value), and shield target management. (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#four-stage-buy-side-process), (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#deal-team-model-and-advisor-management)

## Formulas

- Weighted score = Σ(weight_i × score_i) ÷ 5, where weights sum to 100
- Reply rate = replies ÷ contacts; stage conversion = next-stage count ÷ stage count
- Cost per LOI = outreach spend ÷ LOIs
- Cash payback (years) = EV ÷ (EBITDA − maintenance capex − cash taxes)
- Implied IRR from MOIC = MOIC^(1 ÷ years) − 1

**Worked example** (USD K, target screen, TTM Q3 FY26) [Calc]. Scores 0-5 against weights: strategic fit 4 (15), customer quality 3 (15), recurring 5 (10), margin and cash 4 (15), management 2 (15), market 3 (10), price 3 (10), integration 4 (5), financing 4 (5). Σ = 60 + 45 + 50 + 60 + 30 + 30 + 30 + 20 + 20 = 345; ÷ 5 = **69.0**: pursue only with protection. Management depth (score 2) is the gap: require retention pool and 12-month transition. Price USD 6,000K, EBITDA 1,000, maintenance capex 80, cash taxes 190: payback 6,000 ÷ 730 = **8.2 years**, above the 7-year limit, so the price must fall below 7 × 730 = USD 5,110K or structure must shift. Funnel: 1,000 contacts × 4% reply = 40; × 40% first calls = 16; × 30% NDA = 4.8; × 30% LOI = 1.4; × 50% close = **0.7 closes** per 1,000 contacts [Est priors]. A 2.75x MOIC over 5 years is a 22.4% IRR.

## Deliverable

1. **Headline:** `Target X scores 69.0/100 (pursue with protection); payback 8.2 years at USD 6.0M exceeds the 7-year limit; price ceiling USD 5.1M.`
2. Thesis memo (one page), buy-box sheet, kill list.
3. Scorecard workbook with two-reviewer columns and rationale per score.
4. Funnel dashboard (weekly) and CRM pipeline stage report; intermediary list with last-touch dates.
5. Pass-log with reasons, reviewed quarterly.
6. House style applies: figures carry currency, units, period; priors tagged [Est]. Status `proposed` until the investment committee adopts the box.

## Red flags

- Buy box stretched on every deal ("scope creep") or no written pass reasons.
- Hurdle rate unstated; thesis is "growth" without a lever.
- Over-reliance on broker CIMs; no follow-up past touch 3; no conversion data.
- Single deal > 25% of holdco equity; consolidated leverage drifting above 3.5x.
- Scoring done by one person who also sourced the deal.

## Common mistakes

- Treating folklore funnel ratios as client data after 50+ contacts exist.
- Letting an enthusiastic seller story override a kill criterion.
- Setting the EBITDA floor below owner-replacement cost.
- Quoting search-fund returns (Stanford aggregate IRR 33.9% at 12/31/2025 [unverified at primary source: gsb.stanford.edu not reachable]) as expected holdco returns; they are survivorship-weighted and equity-only.

## Cadence & ownership

| When | What | Owner |
|---|---|---|
| Weekly | Funnel counts, deal meeting | Deal lead; CFO attends |
| Monthly | Funnel metrics review, message test | Deal lead |
| Quarterly | Pass-log review, buy-box retune | CEO and CFO |
| Annual | Thesis refresh, hurdle check | CEO; investment committee |
| 12 and 24 months post-close | Post-deal review vs underwriting | CFO |

## Sources

- Stanford GSB search fund study update (12/31/2025): https://www.gsb.stanford.edu/insights/search-funds-keep-offering-proven-path-ownership ; IESE search funds (2025); Yale SOM recurring-revenue paper (2025, title verified).
- Constellation Software shareholder letters; Berkshire Hathaway shareholder letters; Danaher annual reports (practitioner knowledge; cite before quoting).
- Research: `research/03-mna.md` §2.1-2.2. Funnel ratios are unaudited practitioner priors [Est].
