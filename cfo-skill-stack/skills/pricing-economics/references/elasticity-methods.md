# Elasticity estimation methods

Contents: selection table, minimum samples, pitfalls, haircut rules.

| Method | Use when | How | Minimum data | Pitfalls |
|---|---|---|---|---|
| Historical log-log regression | 24+ months and price moved for reasons other than demand shocks | ln(Q) = a + ε ln(P) + controls (seasonality, promo, competitor price, macro) | 24 monthly points per segment | Endogeneity: prices rise when demand is hot, biasing ε toward zero. Instrument with input-cost shocks or use a controlled test. |
| Controlled price test | Many small buyers (SaaS, e-commerce, local services) | Hold-out by geography, cohort or new customers; 2-4 weeks or one sales cycle | Enough conversions per arm to detect the break-even volume loss | Contamination; valid only for new customers if existing are grandfathered. |
| Van Westendorp PSM | New product or no price history | 4 questions (too cheap, bargain, getting expensive, too expensive); intersections give PMC, PME, OPP, IPP | n of 150-300 per segment [unverified at primary source: practitioner sample-size rule, no primary source; labeled [Est]] | Gives a range, not volume; stated preference. |
| Gabor-Granger | One existing product, need demand curve | Sequential price points, purchase intent; revenue = price × % willing | n of 150+ | Intent overstates purchase; haircut 30-50% [Est, practitioner heuristic]. |
| Choice-based conjoint | Multi-feature packaging and tiers | Respondents choose among profiles; estimate part-worths; simulate share | n of 200-300 | Cost; specialist tool. |
| Win/loss logit | B2B quoting | Logit of win (0/1) on quoted price vs reference, by segment | 300-500 quotes with consistent lost-deal price logging | Lost-deal price often not recorded. |

Qualitative bound (no data): score switching cost, spend share of customer budget, mission-criticality, price gap to nearest substitute. Low scores on all four support a small |ε|; label `[Est]`.

Method definitions: Simon-Kucher, *Monetizing Innovation* (2016); Simon, *Confessions of the Pricing Man* (2015). Sample minimums and the intent haircut are practitioner heuristics, verify against the research vendor's guidance.
