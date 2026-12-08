# Willingness-to-pay question templates

Contents: 1. Method choice · 2. Value interview guide · 3. Van Westendorp · 4. Gabor-Granger · 5. Conjoint-lite · 6. Analysis and haircuts.

Methods are as described by Conjointly (vendor explainers) and Ramanujam and Tacke, *Monetizing Innovation* (2016); see `resources/pricing-research/ai-usage-pricing-literature.md` §12. Sample sizes and haircuts are practitioner heuristics `[Est]`.

## 1. Method choice

| Situation | Method | n per segment | Output |
|---|---|---|---|
| Concept stage, tens of buyers | Value interviews (section 2) + Van Westendorp | 8-12 interviews | Value drivers in USD, acceptable range |
| One offer, price band known | Gabor-Granger | 30+ B2B, 150+ SMB | Demand curve, revenue-maximising point |
| Several features/tiers to trade off | Conjoint-lite | 100+ qualified | Part-worths, share simulation |
| Feature ranking before conjoint | MaxDiff | 50+ | Feature priority (no prices) |

Interview the economic buyer, not only the user. In B2B, the procurement or finance approver is a separate respondent.

## 2. Value interview guide (30-45 minutes)

1. "Walk me through how you handle [unit] today, start to finish. Who does it, and how long does it take?"
2. "What does one [unit] cost you today, including staff time, outsourced fees, delay and rework?"
3. "When it goes wrong (late, wrong, missed), what does that cost you? How often does it happen?"
4. "If [unit] were done in [turnaround] with [accuracy], what would change for you? What would you stop paying for?"
5. "Which budget would this come from? Who signs?"
6. "How would you want to be charged: per [unit], per site, per month, a prepaid block? Why?"
7. "What would make you distrust a vendor's price for this?" (probes the "too cheap" signal)
8. "What would a competing offer have to look like for you to switch?"

Record each value driver as USD per unit, with the evidence and a confidence tag.

## 3. Van Westendorp (price sensitivity meter)

Show the offer description and unit definition first. Then ask, in this order:
1. "At what price per [unit] would you consider it so cheap that you would doubt its quality?" (too cheap)
2. "At what price would you consider it a bargain, a great buy for the money?" (cheap)
3. "At what price would it start to seem expensive, though you would still consider it?" (expensive)
4. "At what price would it be so expensive that you would not consider it?" (too expensive)

Analysis: plot cumulative curves. Point of marginal cheapness (PMC) = "too cheap" × "not cheap" crossing. Point of marginal expensiveness (PME) = "too expensive" × "not expensive" crossing. Optimal price point (OPP) = "too cheap" × "too expensive" crossing. The acceptable range is PMC to PME. Drop answers that violate the order (too cheap > cheap, and so on). Limitation: it ignores competitors and gives a range, not volume.

For rails + reads, ask the series twice: once for the per-unit read, once for the monthly platform fee at the buyer's stated volume.

## 4. Gabor-Granger

1. Start at a price in the middle of the Van Westendorp range: "Would you buy [offer] at USD P per [unit]?" (definitely / probably / not sure / probably not / definitely not).
2. If yes, raise P by one step; if no, lower it. Use 5-7 steps, randomised starting point.
3. Purchase intent at each price = definitely + 0.5 × probably `[Est]`.
4. Apply a 30-50% haircut to stated intent `[Est]`.
5. Revenue index = P × haircut intent; contribution index = (P − variable cost at p90) × haircut intent. Choose on contribution, not revenue.

## 5. Conjoint-lite

- Attributes (4-6): price per unit; platform fee; turnaround SLA; human overread included (yes/no); integration depth; contract term.
- 3-4 levels each; 8-12 choice tasks of 3 profiles plus "none".
- Estimate part-worths (a hierarchical Bayes tool, or a multinomial logit for small n). WTP for an attribute = Δ utility ÷ price coefficient.
- Use the market simulator to test the rails + reads mix against a bundled single price.

## 6. Analysis and haircuts

- Stated WTP overstates revealed WTP. Haircut intent by 30-50% `[Est]` and confirm with pilot conversion.
- Report by segment. Never pool hospitals with small clinics, or OEMs with direct buyers.
- Revealed checks: pilot conversion at the stated price; win/loss logs with the quoted price; realised vs list after 2 quarters.
- If more than 20% of respondents name a "too cheap" price above your planned price, you are signalling low quality: raise the price or add a proof point before launch.
