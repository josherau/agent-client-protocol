# Translating research into a price book

Contents: 1. Evidence ladder · 2. Triangulation table · 3. Fences from feature value · 4. Approval rule · 5. Triggers.

Inputs: the outputs of `SKILL.md` Steps 3-10. Output: a one-page price book the deal desk can apply without judgment.

## 1. Evidence ladder

| Rank | Evidence | Weight | Use |
|---|---|---|---|
| 1 | Paid pilot or contract conversion at a stated price | Highest | Replaces the haircut |
| 2 | Quote win/loss by price band (n of 60+) | High | Confirms or rejects the range |
| 3 | Buyer-documented value (invoices, time studies) | High | EVC and ceiling |
| 4 | Gabor-Granger with haircut, Van Westendorp with interval | Medium | Range and level |
| 5 | Buyer-estimated value, conjoint at n under 100 | Low | Direction only |
| 6 | Seller-estimated value, competitor list prices | Lowest | Sanity check |

A recommended price must be supported by at least one item from ranks 1-3 and one from rank 4.

## 2. Triangulation table (USD per unit)

| Marker | Worked example | Rule for use |
|---|---|---|
| Floor = p90 cost / (1 - min CM%) | 11.67 | Hard lower bound; below it, change scope, not price |
| PMC | 10.75 | Quality-doubt zone starts below it; informational |
| OPP | 14.00 | Point of least resistance; not a profit price |
| Gabor-Granger contribution-max | 16.00 | Commit-tier price |
| Target price from EVC (s = 40%) | 17.80 | Upper bound for list |
| EVC | 19.00 | Ceiling |
| PME | 19.40 | Survey ceiling; expect near EVC |
| Recommended list / commit tier | 17.00 / 16.00 | List inside floor-to-EVC; tier at contribution-max |

## 3. Fences from feature value

Fence only with something the segment values and that costs little to withhold. Value each candidate feature in USD per unit (conjoint part-worth, or interview-stated value with an evidence tier); fence it if value per unit exceeds its cost of delivery plus the price gap between tiers.

| Fence | Test | Example rule |
|---|---|---|
| Turnaround SLA | Buyer-stated value of faster turnaround, USD per unit | Premium tier at list + 10% for the faster SLA |
| Committed volume | Quantity fence; reward committed units, not referrals | 2,000+ units per year at the commit price, overage at or above the commit price |
| Integration depth | Cost-to-serve differs by integration effort | Integration fee billed separately |
| Term | Multi-year with written escalator | Fixed % at signing |

## 4. Approval rule

| Request | Who approves | Condition |
|---|---|---|
| Quote at list or committed tier | Rep | Eligibility rule met |
| Quote above floor, below tier | Deal desk | Written reason; expires at renewal |
| Quote below floor | CFO | Written scope or cost-to-serve change; never a bare discount |

## 5. Triggers (write into the memo)

| Trigger | Threshold | Owner | Action |
|---|---|---|---|
| List-quote win rate | below 25% or above 60% over 20+ quotes | Deal desk | Re-open price |
| Realised vs list price | below 90% | CFO | Review exceptions log |
| p90 cost drift | above 15% | FP&A | Recompute floor |
| Pilot conversions | 10 reached | CFO | Replace haircut |
| Age | 12 months | CFO | Re-run interviews |
