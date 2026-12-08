# Drilling for Insight: The Storytelling CFO IV (Playbook, final part)

- **Date:** 2026-02-28
- **Newsletter:** Secret CFO (The Secret CFO's Playbook, "Storytelling for CFOs" series, week 4 of 4)
- **Gmail display_url:** https://mail.google.com/mail/u/0/#inbox/19ca47f5592f7fd1
- **Tags:** storytelling, variance analysis, root cause, board narrative, rule of three, non-linear variance, MFCF valuation
- **Issue character:** Framework with an illustrative worked board narrative (fictional manufacturer). Sponsor: Aleph block omitted; show-preview announcement omitted.

## Core argument
Financial storytelling needs the right level of detail. Top-down "what" stories (executive summary) and bottom-up "wallpaper" both fail. Drill to the root cause (the "oil"), keep only the few drivers that matter (the Rule of Three), then rebuild the narrative around them. Classify variances by recurring versus one-off, structural versus timing, and growing versus shrinking, because that determines what the story says about future cash and enterprise value.

## Playbook / framework
**Opening example (Walmart, as cited):** John Furner's 2023 comment that "people on these drugs are buying less food" reflected Walmart's own matched-cohort analysis of GLP-1 prescription customers versus comparable non-users. Walmart does about $650bn revenue a year with about 140,000 SKUs; GLP-1 was invisible in the financials at that point. The author cites Morgan Stanley finding GLP-1 users cut grocery spend by 8 to 9%. Market reaction: Coca-Cola fell 4.8%, PepsiCo 5.2%, Nestlé 3.4%. Lesson: the signal was in the units and mix at basket level, and was a trend, not an anomaly.

**Three traps:**
1. **Executive summary trap:** "what" without "why" (revenue down $10m year over year; gross margin up 1 point against budget; OpEx worse against forecast as a percentage of sales).
2. **Wallpaper trap:** bottom-up disaggregation with no answer; bridges, dashboards and heatmaps by every dimension.
3. **No-man's land:** one or two levels deeper, but still not the why (for example, "gross margin missed by 200bps driven by a 500bps miss in the domestic market").

**Drilling for oil:** go down to shop-floor reality far enough to find the few things that moved the outcome, then bring them back up and rebuild the narrative around them.

**Rule of Three:** build the story around the three pieces of oil that matter most (sometimes four or five). His board pack: ten pages, seven fixed, three pages reserved for the month's three causal drivers; most meeting time went to those three.

**"5 Whys" example:** three variances making roughly 80% of an EBIT miss turned out to come from one operational issue. It had hit gross margin, revenue, OpEx and inventory across locations; it accounted for over 200% of that quarter's cashflow variance, with offsets elsewhere.

**Worked board narrative (illustrative, fictional global manufacturer, USD):**
- EBITDA for the month $22m below plan, from: resin supply disruption in APAC $28m adverse; delayed North America price increase $9m adverse; accelerated sales versus plan $15m favourable timing.
- Cause: primary supplier of resin PX-417 (for a Vietnam injection-moulding line) had a factory fire and declared force majeure. Spot purchases at 38% above contract drove a $19m raw material impact. Secondary effects $9m (scrap, expedited logistics, overtime).
- Ongoing: spot prices about 50% above expected cost; expected impact about $25m versus plan over the next three months (assumes spot prices persist and supplier restart timeline holds). Further $100m+ EBITDA risk over three to six months.
- Price increase slower in Automotive (soft supply): $9m a month impact for two more months.
- Volume benefit of $15m is timing (pulled forward ahead of price increases).
- Mitigation $75m identified: Vietnam production shift $10m (high probability, COO); overhead reduction $5m (high probability, CFO); pass-through to APAC customers $20m (up to 30% risk, CRO); alternative resin $40m (dependent on customer approvals, COO). Gap to plan about $50m, with a plan promised within two weeks.
- Structure used: What, Why, So What, Now What; separate timing from continuing impact; expose masking effects such as volume timing offsetting operational damage.

**Not all dollars are equal:** a recurring $1 matters more than a one-off $1; a structural shift in unit economics matters more; a variance growing from $1 to $2 next month matters more. Variance classification shapes the story and the actions, and says something about future cash generation and enterprise value.

**Net-net:** combine analytical rigour with storytelling clarity to move the audience to act. Boards, lenders and investors like operational detail because it shows you understand what sits beneath the numbers.

## Questions he asks / tests he applies
- Have we asked "why" until we hit a root cause, or stopped at the first explanation?
- Which three drivers explain this period's performance, and are they really independent?
- Is this variance recurring, structural, growing, timing or one-off?
- Does one operational issue sit behind several variances across the P&L and cash?
- Does each driver have a named owner, value, probability and timing?

## US fractional CFO application
- Carries over directly. The Rule of Three and the what-why-so-what-now-what structure fit US board and lender reporting.
- Classifying variances by recurring versus one-off and timing versus structural is a practical retainer-reporting standard.
- The Walmart example is a large-cap illustration; use the method, not the scale.
- Reg FD and disclosure rules apply to any public-company use of operational detail.

## Maps to skills
`flux` is not in the stack: use `gross-margin-bridge` (price, volume, mix, cost and FX bridge), `kpi-architecture` (driver tree and KPI owners), `board-pack-builder` (three-driver board pack), `deliverable-tieout-review` (number checks behind the narrative), `scenario-stress-test` (risk ranges such as the $100m+ exposure), `pocket-price-waterfall` (price leakage drivers), `lender-reporting-package` (variance commentary to lenders).

## Gaps or disagreements
- The stack has no standalone variance-classification skill (recurring, one-off, timing, structural). The existing `finance:variance-analysis` skill (from the existing finance set, not in this stack) could cover it; `gross-margin-bridge` covers only margin drivers.
