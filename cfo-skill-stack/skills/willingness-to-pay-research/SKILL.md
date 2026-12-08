---
name: willingness-to-pay-research
description: >-
  Measures what buyers will pay before a price is set or moved: value-driver interviews with the economic buyer
  (cost avoided, revenue gained, risk reduced), Van Westendorp price sensitivity meter, Gabor-Granger demand curve and
  revenue- or contribution-maximising price, conjoint and MaxDiff for feature value, win/loss and quote-level analysis,
  competitor price intelligence, sample size and bootstrap intervals, stated-versus-revealed bias and haircuts, then
  translation into a price book, floor, tiers and fences with revisit triggers. Use when a user says "what will buyers
  pay", "run a pricing survey", "Van Westendorp", "Gabor-Granger", "conjoint or MaxDiff", "how many interviews do we
  need", "win/loss price analysis", "set the price for a new service". Not for the build of the cost floor or rate card
  (ai-and-usage-based-pricing), changing an installed-base price (price-increase-playbook, pricing-economics), or
  hospital and payer contract terms (health-system-contracting-and-value-based-pricing).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, value-pricing-and-packaging, pricing-economics, ai-and-usage-based-pricing, discount-governance-deal-desk, client-context-setup]
  feeds: [value-pricing-and-packaging, ai-and-usage-based-pricing, price-increase-playbook, discount-governance-deal-desk, health-system-contracting-and-value-based-pricing, board-pack-builder]
---

# Willingness-to-Pay Research

Produces the evidence base for a price: a quantified buyer-value range from economic-buyer interviews, an acceptable price range and a demand curve with sampling error shown, feature value where tiers are being designed, a revealed-price check from quotes won and lost, a competitor price map, the haircut applied to stated intent, and the translation into list price, floor, volume tier and fences with revisit triggers. Audience: the CEO or founder who sets the price, the CFO who owns the rate card, the deal desk, and the board when the price moves revenue by more than 5%.

Governing rule: **stated willingness to pay is a range-finder, revealed behaviour is the verdict.** Use survey methods to bound the price, value interviews to explain it, and quotes, pilots and conversions to confirm it. Never publish a price from one method.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to price research. Lenses firing by default: value/pricing, risk and controls (evidence quality), people and incentives (who supplies the data), stakeholders (customers and sales).

- **Buy research in proportion to the price at stake.** A 5% price error on USD 4,000,000 of annual revenue is about USD 200,000 a year at constant volume `[Calc]`. Spend at most about 10% of that swing on research `[Est]`, and stop when a further method would not move the price by more than materiality. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium))
- **Value is the ceiling, cost is the floor, research finds where between.** If the survey range sits below the p90 cost floor, the answer is a cost or value problem, not a lower price. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium))
- **Haircut stated intent, then test it.** Stated intent overstates purchase; carry a 30-50% haircut `[Est]` and replace it with the pilot or quote conversion as soon as the first 10 conversions exist. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **The next customer sees the price.** Any research price that leaks into a quote becomes a reference price; ask what the largest buyer would do if it saw the smallest buyer's price. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Sales owns the quotes, finance owns the log.** If reps record only won prices, the lost-quote curve disappears; make the quote log a finance-owned system of record, and test for reps who anchor interviewees low to win. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Write the trigger with the price.** A researched price carries its reopen condition: win rate below 25% or above 60% on list-price quotes `[Est]`, or realised price below 90% of list. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#unfunded-model-and-conditional-triggers))

## When to use / when not

| Use | Route instead |
|---|---|
| New service or tier, no price history: find the range | Cost floor, rails and reads, rate card → `ai-and-usage-based-pricing` |
| Existing price, doubt it is right, quotes on file | Raising an installed-base price → `price-increase-playbook`; break-even volume loss → `pricing-economics` |
| Tier and feature design: which features to fence | Tiers, good-better-best, value metric → `value-pricing-and-packaging` |
| Interviews with economic buyers to quantify value | Concession rules and approvals → `discount-governance-deal-desk` |
| Hospital, health-system or payer buyer | Add `health-system-contracting-and-value-based-pricing`; legal gates → `healthcare-pricing-and-reimbursement` |
| Realised price below list | Where the leakage sits → `pocket-price-waterfall` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| The unit being priced and its definition (per study, per site-month, per seat) | Product, contract draft | Yes | STOP. No unit, no question to ask. |
| The decision and decider: new price, tier, floor or increase | User | Yes | Ask: "what will you do differently if the answer is 10% higher or lower?" |
| Variable cost per unit at p90 and fixed cost-to-serve | `ai-and-usage-based-pricing` or GL | Yes for the floor | Research proceeds, but no price is recommended below an unknown floor. |
| Buyer list by segment with economic buyer and user named | CRM | Yes | Build the frame first: 30-60 qualified buyers per segment, not a convenience list. |
| Current buyer cost for the same job (in-house, outsourced, do nothing) | Interviews, quotes | Yes for EVC | Treat the value ceiling as unknown; deliver range and floor only. |
| Quote log: date, buyer, units, quoted USD per unit, outcome, reason lost | CRM, finance | If any quotes exist | Start the log now; revealed analysis waits. |
| Competitor price points and what they bundle | Public rate cards, buyer-shared quotes, procurement awards | Optional | Mark the competitor map `[Est]`; never ask a competitor. |
| Does any buyer bill a federal health programme? | Legal, sales | Yes | Assume yes; run `healthcare-pricing-and-reimbursement` before quoting. |

## Procedure

**Model routing:** Steps 4, 5, 8 and 9 (curve counts, interpolation, bootstrap, sample-size tables) are mechanical: script or a Haiku subagent, using `references/worked-example-data.md`. Steps 1-3, 6, 7 and 10-12 (method choice, value quantification, bias judgement, translation to fences) need the top model.

1. **Frame the decision and the value of information.** Write the options (publish a price, test two, price deal by deal, do nothing). Compute the profit swing of a 5% price error: 5% × annual units × price at constant volume `[Calc]`. Cap research spend at about 10% of it `[Est]`. *Check:* one line names the decision, decider, deadline and research budget.
2. **Choose methods from the decision table** (Decision rules). One range method (Van Westendorp), one level method (Gabor-Granger), one explanation method (value interviews), one revealed check (quotes or pilot). Add conjoint or MaxDiff only when features are being fenced and n is large enough. *Check:* each method names n, the decision it informs and its main bias.
3. **Run economic-buyer value interviews (8-12 per segment).** Interview the person who signs the budget, not only the user. Quantify three value drivers in USD per unit: cost avoided (staff minutes × loaded cost, outsourced fees, rework), revenue gained (throughput, retention, new volume at contribution margin) and risk reduced (probability × loss avoided). Record the evidence tier of each: buyer-documented, buyer-estimated, seller-estimated. Question set: [wtp-question-templates](../ai-and-usage-based-pricing/references/wtp-question-templates.md). *Check:* each driver has USD per unit, a source and a tier; EVC = reference cost + differentiation − switching cost.
4. **Run Van Westendorp.** Ask the four questions in order (too cheap, cheap, expensive, too expensive); drop respondents whose answers are not ascending. Compute cumulative shares on a USD 1 grid and interpolate linearly where two curves cross. Report PMC (too cheap × not cheap), PME (too expensive × not expensive), OPP (too cheap × too expensive) and IPP (cheap × expensive); state this convention, because implementations differ `[unverified at primary source: Van Westendorp 1976 not reachable]`. *Check:* the counts at the two grid points either side of each crossing are shown.
5. **Put sampling error on the range.** With n = 30, bootstrap the respondents (2,000 resamples, fixed seed) and report the 5th-95th percentile of PMC, PME and OPP. A proportion at n = 30 carries about ±17.9 points at 95% worst case (1.96 × √(0.25 ÷ 30)) `[Calc]`. Below n = 100 call the output a range-finder, not a demand curve. *Check:* every reported crossing has an interval.
6. **Run Gabor-Granger for the demand level.** Show 6-8 prices spanning the Van Westendorp range; record definitely yes, probably yes and no. Intent = (definitely + 0.5 × probably) ÷ n `[Est]`. Apply the haircut (default 40%, so × 0.60 `[Est]`). Compute revenue index = price × adjusted intent and contribution index = (price − p90 variable cost) × adjusted intent. Choose on contribution, not revenue. *Check:* revenue-max and contribution-max prices are both shown and differ by the cost term.
7. **Add conjoint or MaxDiff only for feature decisions.** MaxDiff ranks features (no prices); conjoint trades price against features and yields part-worths and WTP per feature (Δ utility ÷ price coefficient). Minimums: MaxDiff 50+ qualified respondents, conjoint 100+ `[Est]`. B2B with fewer than 100 buyers: use interviews plus a forced-ranking of 6-8 features instead. *Check:* a feature enters a fence only if its value in USD per unit exceeds the cost of withholding it.
8. **Analyse revealed prices from quotes (win/loss).** Group quotes into 3-4 price bands relative to list or reference; compute win rate per band and expected contribution per quote = win rate × (average price − p90 variable cost). A logit of win on price needs about 300-500 quotes with the lost price recorded `[Est]`; below that, banded win rates only. Flag confounding: big or complex deals are often quoted higher. *Check:* lost-deal price and reason are logged for at least 80% of lost quotes.
9. **Build the competitor price map.** Sources: published rate cards, procurement awards and public tenders, quotes buyers choose to share, win/loss debriefs. Normalise to USD per unit with the bundle stated (SLA, integration, support). Do not exchange non-public price information with a competitor, directly or through a trade body; route any such request to counsel `[unverified at primary source: antitrust principle, not researched here]`. *Check:* each competitor price names its source, date and what it includes.
10. **Triangulate.** Place on one scale: floor (p90 cost ÷ (1 − minimum CM%)), PMC-PME range, OPP, Gabor-Granger contribution-max, EVC, competitor range, quote win bands. The recommended list price sits where at least three overlap and below EVC; the commit-tier price sits at the contribution-max. *Check:* a one-line table shows each marker in USD per unit; no recommendation sits below the floor.
11. **Translate to the price book.** Output: list price, floor, one volume tier on committed units, the fences (turnaround SLA, integration depth, term) that justify any difference, and the quote-approval rule. Template: `references/price-book-translation.md`. *Check:* every price differs from list for a documented cost or value reason, not for who asked.
12. **Set triggers and expiry.** Re-run when win rate on list quotes leaves 25-60% `[Est]`, realised price falls below 90% of list, p90 cost drifts more than 15%, or 12 months pass. Replace the haircut with measured conversion after 10 pilot conversions. *Check:* each trigger has a metric, threshold, owner and date; status stays `proposed` until the CFO approves.

## Decision rules & thresholds

**Method choice**

| Situation | Method | n per segment | Output | Main bias |
|---|---|---|---|---|
| Concept stage, 30-60 reachable buyers | Value interviews + Van Westendorp | 8-12 interviews; 30 PSM | Value in USD per unit; range with interval | Social desirability; sample frame |
| One offer, price band known | Gabor-Granger | 30+ B2B, 150+ SMB | Demand curve, revenue and contribution max | Stated intent overstates purchase |
| Several features or tiers | MaxDiff then conjoint | 50+ then 100+ | Feature ranking, part-worth WTP | Cost; unrealistic profiles |
| Existing quotes on file | Win/loss bands; logit at 300+ quotes | 60+ quotes for bands | Revealed win rate by price | Confounding; lost price unrecorded |
| Pilot running | Conversion at the pre-agreed price | Every pilot | Revealed conversion, replaces haircut | Pilot buyers are not typical |
| Many small buyers, new cohorts | Controlled packaging test | Per arm sized to detect break-even loss | Causal response | Contamination between visible peers |

**Reading the outputs**

| Condition | Action |
|---|---|
| PMC below the p90 cost floor | Floor binds; the range lower bound is the floor, not PMC |
| PME within 5% of EVC | Two methods agree; high confidence in the ceiling |
| PME more than 25% above EVC | Survey is optimistic or value is unmeasured; trust EVC, retest value |
| Gabor-Granger revenue-max equals the lowest tested price | Grid too high; extend the grid downward and rerun |
| Contribution-max above PME | Reject the grid point; price inside the acceptable range |
| n below 30 | Interviews only; no curves |
| Win rate on list quotes above 60% | Price likely too low; test list +5% on new quotes `[Est]` |
| Win rate below 25% | Price above value for that segment, or the wrong buyer is quoted; check EVC and bundle |
| Stated intent and pilot conversion differ by more than 15 points | Replace the haircut with the pilot figure |
| Largest buyer says "USD 10 is nothing" | Test whether the price is below its internal cost of the task (under-pricing) |

## Formulas

- **Cumulative curves** on a USD 1 grid, n respondents: too cheap(p) = count(TC ≥ p) ÷ n; not cheap(p) = 1 − count(C ≥ p) ÷ n; not expensive(p) = 1 − count(E ≤ p) ÷ n; too expensive(p) = count(TE ≤ p) ÷ n.
- **Linear crossing** between grid prices p and p+1 for curves A (falling) and B (rising): p + dA ÷ (dA + |dB|), where dA = A − B at p and dB = A − B at p+1 (negative).
- **Gabor-Granger**: intent = (definitely + 0.5 × probably) ÷ n; adjusted intent = intent × (1 − haircut); revenue index per 100 buyers = price × adjusted intent × 100; contribution index = (price − p90 variable cost) × adjusted intent × 100.
- **Floor** = p90 variable cost ÷ (1 − minimum CM%).
- **EVC** = reference + positive differentiation − negative differentiation. **Target price** = reference + (1 − s) × (EVC − reference), s = buyer share of surplus (30-50% `[Est]`).
- **Margin of error** (proportion, 95%, worst case) = 1.96 × √(0.25 ÷ n): n = 30 gives ±17.9 points; n = 100 gives ±9.8; n = 385 gives ±5.0 `[Calc]`.
- **Value of information** = 5% × annual units × price (profit swing from a 5% error at constant volume).
- **Expected contribution per quote** = win rate × (average quoted price − p90 variable cost).

**Worked example** `[Calc]` (inputs hypothetical `[Est]`, not benchmarks; full data in `references/worked-example-data.md`). A B2B per-unit service, price in USD per completed unit. Unit p90 variable cost USD 7.00; minimum CM 40%. 30 economic-buyer interviews, each giving four Van Westendorp prices and a Gabor-Granger response at eight prices.

Van Westendorp counts out of 30 at the grid prices either side of each crossing:

| Price USD | Too cheap | Not cheap | Not expensive | Too expensive |
|---|---|---|---|---|
| 10 | 11 | 5 | 30 | 0 |
| 11 | 5 | 7 | 29 | 0 |
| 14 | 1 | 19 | 23 | 1 |
| 19 | 0 | 29 | 9 | 7 |
| 20 | 0 | 30 | 7 | 10 |

- PMC: at USD 10, too cheap 11 − not cheap 5 = +6; at USD 11, 5 − 7 = −2; crossing = 10 + 6 ÷ (6 + 2) = **USD 10.75**.
- PME: at USD 19, not expensive 9 − too expensive 7 = +2; at USD 20, 7 − 10 = −3; crossing = 19 + 2 ÷ (2 + 3) = **USD 19.40**.
- OPP: at USD 14, too cheap 1 and too expensive 1 cross exactly, **USD 14.00**. IPP (cheap × expensive) = **USD 14.57**.
- Bootstrap 90% intervals (2,000 resamples of the 30 buyers, seed 20261208): PMC 10.00-12.00, PME 17.44-20.75, OPP 13.00-15.00. At n = 30 the range is USD 10.75-19.40, with each edge uncertain by roughly USD 1 to 2 either way.
- Floor = 7.00 ÷ 0.60 = **USD 11.67**, above PMC, so the floor binds: the usable range is **USD 11.67-19.40**.

Gabor-Granger, 40% haircut (× 0.60), per 100 buyers:

| Price USD | Definitely | Probably | Intent % | Adjusted % | Revenue index USD | Contribution index USD |
|---|---|---|---|---|---|---|
| 12 | 29 | 1 | 98.3 | 59.0 | 708 | 295 |
| 14 | 25 | 4 | 90.0 | 54.0 | 756 | 378 |
| 16 | 20 | 5 | 75.0 | 45.0 | 720 | 405 |
| 18 | 14 | 6 | 56.7 | 34.0 | 612 | 374 |
| 20 | 9 | 5 | 38.3 | 23.0 | 460 | 299 |

Revenue-max is **USD 14** (90.0% × 0.60 × 14 × 100 = 756); contribution-max is **USD 16** (45.0% × (16 − 7) × 100 = 405). The difference is the USD 7.00 cost term.

Value interviews: median buyer reference cost USD 16.00 per unit; differentiation +USD 4.00 (turnaround, avoided rework), switching −USD 1.00; EVC = 16.00 + 4.00 − 1.00 = **USD 19.00**, within about 2% of PME USD 19.40. Target price with s = 40%: 16.00 + 0.60 × 3.00 = **USD 17.80**.

Quote check (60 quotes, trailing 6 months to 2026-11-30): at or below USD 16: 33 quotes, 20 won (60.6%), average USD 14.80, expected contribution 0.606 × (14.80 − 7.00) = USD 4.73 per quote-unit. Above USD 16: 27 quotes, 9 won (33.3%), average USD 18.40, 0.333 × 11.40 = USD 3.80. Higher bands win less often and earn less per quote-unit, with the caveat that larger deals sit in the upper band.

Triangulated recommendation: **list USD 17.00 per unit** (inside USD 11.67-19.40, below EVC USD 19.00, below target USD 17.80) and a **committed-volume tier of USD 16.00** (the contribution-max) for 2,000 or more units per year. Confidence 55% that realised price holds at 90% of list; reopen if win rate on list quotes leaves 25-60% or after 10 pilot conversions replace the 40% haircut.

## Deliverable

1. **Verdict first:** `List USD 17.00 per unit, committed tier USD 16.00; acceptable range USD 11.67-19.40 (PMC 10.75, PME 19.40, floor binds); contribution-max USD 16 at a 40% haircut; EVC USD 19.00 [Calc]. Confidence 55%; reopen if list-quote win rate leaves 25-60% or after 10 pilot conversions.`
2. **Method log:** method | n | sample frame | decision informed | bias and haircut.
3. **Value tree:** driver | USD per unit | evidence tier | source interview.
4. **Curve table and crossings** with interpolation arithmetic and bootstrap intervals.
5. **Gabor-Granger table** with revenue and contribution indices and the haircut.
6. **Quote analysis:** bands, win rates, expected contribution, confounders.
7. **Competitor map:** price, bundle, source, date.
8. **Price book:** list, floor, tiers, fences, approval rule (`references/price-book-translation.md`).
9. **Triggers and expiry**, owners and dates.
10. **Not checked:** competitor reaction, sales-tax treatment of the bundle (→ `sales-use-tax-compliance`), regulatory gates for health buyers if not run. Status `proposed`.

## Red flags

- A price taken from one method, or from the Van Westendorp OPP alone.
- Stated intent used without a haircut, or a haircut set after seeing the result.
- Interviewing users and not the economic buyer; asking only buyers the sales team picked.
- Curves reported with no n and no interval; n below 30 plotted as a demand curve.
- Revenue-max chosen when variable cost is material.
- Lost-quote prices missing; win rate computed on won deals only.
- A competitor price obtained from a competitor.
- A survey range that ends below the cost floor, and a recommendation inside it anyway.
- Research run on the installed base right before a price increase, tipping buyers off.

## Common mistakes

- Treating the Van Westendorp "optimal price point" as the profit-maximising price. It is a point of least resistance, not a margin calculation.
- Reading PMC as the minimum price. The floor is cost, not buyer perception, though "too cheap" signals a quality-doubt zone.
- Applying consumer sample sizes (150-300) to a B2B market of 40 buyers. Use interviews, intervals and revealed data instead.
- Forgetting that the price asked at the interview becomes the buyer's anchor in negotiation.
- Comparing the survey list price with a realised price that has discounts, commits and rebates stripped out (→ `pocket-price-waterfall`).
- Skipping the revisit: a price researched in 2026 is stale after a 12-month cost or competitor shift.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Before a first or new-tier price | Steps 1-12 | CFO; CEO approves; board if over 5% of revenue |
| Monthly | Win rate by band, realised vs list, quote-log completeness | FP&A; deal desk |
| Quarterly | Competitor map refresh, p90 cost drift | CFO; sales lead |
| After 10 pilot conversions, and annually | Replace haircut with measured conversion; re-run interviews | CFO; CEO |

## Sources

- Van Westendorp, P.H., "NSS Price Sensitivity Meter (PSM): a new approach to study consumer perception of price", ESOMAR 29th Congress, Venice, 1976 `[unverified at primary source: ESOMAR archive not reachable from this session]`.
- Gabor, A. and Granger, C.W.J., "Price as an indicator of quality: report on an enquiry", *Economica* 33(129), 1966, 43-70 `[unverified at primary source: journal host not reachable]`.
- Green, P.E. and Rao, V.R., "Conjoint measurement for quantifying judgmental data", *Journal of Marketing Research* 8(3), 1971, 355-363 `[unverified at primary source: journal host not reachable]`.
- Finn, A. and Louviere, J.J., *Journal of Public Policy and Marketing* 11(2), 1992, 12-25 (best-worst scaling, the basis of MaxDiff) `[unverified at primary source: journal host not reachable]`.
- Murphy, J.J., Allen, P.G., Stevens, T.H. and Weatherhead, D., "A meta-analysis of hypothetical bias in stated preference valuation", *Environmental and Resource Economics* 30(3), 2005, 313-325 `[unverified at primary source: journal host not reachable]`; Miller, K.M., Hofstetter, R., Krohmer, H. and Zhang, Z.J., *Journal of Marketing Research* 48(1), 2011, 172-184 `[unverified at primary source: journal host not reachable]`.
- Ramanujam, M. and Tacke, G., *Monetizing Innovation* (Wiley, 2016); Nagle, Müller and Gruyaert, *The Strategy and Tactics of Pricing*, 7th ed. (Routledge). SECONDARY.
- Corpus: `resources/pricing-research/ai-usage-pricing-literature.md` §12-13; method sample sizes and the 30-50% haircut are practitioner heuristics `[Est]`. Claims log: `verification/pricing-depth-results.jsonl`.

## Related

- `ai-and-usage-based-pricing`: the cost stack and floors this research is tested against; its [wtp-question-templates](../ai-and-usage-based-pricing/references/wtp-question-templates.md) holds the interview and survey wording.
- `value-pricing-and-packaging` and `pricing-economics`: tier design and break-even volume loss; [elasticity-methods](../pricing-economics/references/elasticity-methods.md) holds the consumer-scale sample rules this skill adapts for small-n B2B.
- `health-system-contracting-and-value-based-pricing`: pricing research for hospital, health-system and payer buyers, and the pilot-to-contract path.
