# Capital Structure Design IV: From Angels to IPO

- **Date:** 2025-08-23
- **Newsletter:** Secret CFO (Playbook, Capital Structure Design series, part 4 of 5)
- **Gmail display_url:** https://mail.google.com/mail/u/0/#inbox/198d731fc0fec1b5
- **Tags:** equity classes, valuation and dilution, liquidation preferences, control rights, drag-along and tag-along, share classes, cap table archetypes, PE versus VC equity
- **Issue character:** Playbook, dense and technical, with a FanDuel case study and worked numerical examples (described, not reproduced). Sponsor blocks omitted (Tipalti AP automation; OnlyExperts). Peloton and Meta references kept as brief illustrations.

## Core argument
"Equity" is not one thing. Each class is a bundle of pricing, sizing, economic, control and exit terms, and the combination decides who is paid and who controls the outcome. Late rounds with heavy preferences and drag-along rights can leave common holders with little, even when the headline exit looks good. Avoid unnecessary share-class proliferation. Equity availability depends on risk profile, scarcity, story quality, management reputation, stage and negotiating leverage.

## Playbook / framework
**Five characteristics of an equity class:**
1. Pricing (valuation): pre-money is the value before new capital; post-money is after. Example: $100M pre-money plus $25M raised gives $125M post-money; the $25M buys 20% ($25M / $125M), not 25%. Valuation drives dilution, return models and control.
2. Sizing (ownership and dilution): the raise size sets the percentage sold. Driven by capital need, dilution tolerance and investor appetite. Dilution tolerance sets the control provisions. In the US, blocking rights come from negotiated protective provisions. In the UK, statutory thresholds apply: over 25% can block special resolutions; over 50% controls ordinary resolutions; over 75% can pass special resolutions.
3. Economic rights:
   - Dividends: default pro rata; classes can carry preferred dividends.
   - Liquidation preference multiple: 1x (money back first), 1.5x (money plus 50%), 2x (twice the investment).
   - Participation: non-participating (take the better of preference or pro-rata share; standard in VC and growth equity) versus participating ("double dip"; more common in distressed, late-stage or investor-friendly deals).
   - Caps on participation (example: capped at 2x total return).
   - Worked illustration: $75M for 25% and a $250M sale, across five scenarios.
   - Anti-dilution and conversion rights also change future share counts.
4. Control rights: board seats (formal vote) and observers (influence without a vote); protective provisions (veto over fundraising, M&A, debt; too many vetoes risk deadlock); special voting thresholds (a middle ground).
5. Exit rights: drag-along (majority forces minority sale on the same terms; buyers usually want 100%); tag-along (minority can join a majority sale on the same terms); IPO lock-up (typically 180 days).

**FanDuel case study:** sold for $465M in 2018 after raising $416M of venture funding. Investors had the first $559M of any exit through liquidation preferences, so founders and employees, who held about 40% of equity (about $50M on the headline), were wiped out. Drag-along rights, with a 60% majority, forced the sale. Two years later, inside Flutter, the business was valued at $4.2bn. Lesson: each round added heavier preferences, more board seats and stronger drag-along rights.

**Share classes:**
- A small change in one right can justify a new class. Keep the menu short and clean ("not a Cheesecake Factory menu").
- The combination of rights matters more than any one term.

**Six archetypes:**
1. Common stock: no preferences; one share one vote; last in the waterfall and most dilution-exposed.
2. Super-voting shares: same economics with enhanced votes (example: 10 votes per share); preserves founder control after economic ownership shrinks; often criticised by institutions.
3. Preferred stock (VC and growth standard): 1x non-participating preference, weighted-average anti-dilution, board seat and protective provisions. Protective provisions can cause gridlock; aggressive anti-dilution hurts founders in down rounds.
4. Participating preferred: preference plus participation. A 25% investor can take 50 to 70% or more of exit value.
5. Convertible notes and SAFEs: convert at the next round with a discount and/or valuation cap; few governance rights. Low caps create hidden dilution.
6. Redeemable or PIK preferred (structured equity): mandatory redemption and/or accruing PIK dividends; behaves like debt and can force a sale or drain liquidity.

**Cap table archetypes:**
- VC-backed: the most complex; all six archetypes can appear. Zuckerberg's 10:1 super-voting shares give majority board control with under 15% economic interest. Complexity often simplifies only at IPO.
- PE-backed: two classes. Investor class is preferred with a 1x to 2x liquidation preference, often with a coupon or accruing dividend to hit an 8% hurdle, with full drag-along and board control. Management is common stock, receiving what remains after the preference and compounding dividend. Example: $180M exit after a 5-year hold on a $61M purchase price, with management contributing $1M.
- Public: largely one class of common, one vote per share; variations include dual-class (Meta, Alphabet, Snap) and convertibles.
- Private or family: no typical structure; economic rights often pass down faster than control rights.

**What determines what equity is available:** risk profile; capital versus deal scarcity ("if capital is scarce you take investor terms; if deals are scarce you dictate terms"); quality of the story; management reputation; stage; negotiating leverage. "Swim with the tide": when capital floods a sector (the author cites AI), terms loosen and valuations run hotter.

**Numbers in this issue:** FanDuel $465M sale, $416M raised, $559M preference stack, about 40% founder and employee stake, 60% majority for drag-along, $4.2bn later valuation; 20% for $25M into $125M post-money; UK thresholds 25%, 50%, 75%; 1x, 1.5x, 2x preferences; 2x cap example; $75M for 25% and $250M sale; 180-day lock-up; 10:1 super-voting; under 15% economic interest; 50 to 70% participating-preferred take; $180M exit, $61M purchase price, $1M management contribution, 8% hurdle, 5-year hold; $100M waterfall example (illustration). Currency USD unless marked (UK thresholds are percentage-based).

## Questions he asks / tests he applies
- What is the post-money and what percentage does the new money actually buy?
- What is the preference multiple, participation and cap, and what does the waterfall look like at my realistic exit?
- Do the drag-along and tag-along terms protect or trap the minority?
- How many share classes am I creating, and is each one necessary?
- Does the control provision risk deadlock?
- Is capital or the deal scarce here, and which side sets the terms?

## US fractional CFO application
- The preference, participation and drag-along analysis is directly applicable to US venture and growth-equity clients. The FanDuel lesson (stacked preferences wiping out common) is a useful warning in term-sheet reviews.
- The UK percentage thresholds are not US; US blocking rights are negotiated in the charter.
- PE-backed cap table and the 8% hurdle structure are standard US sponsor practice.
- Fractional CFOs should model the waterfall for their clients before signing, not after.

## Maps to skills
- `equity-round-economics`: pre- and post-money, SAFE and note conversion, dilution, cap table pro forma and waterfall. The core skill for this issue.
- `equity-fundraising-playbook`: raise readiness and process, with term negotiation.
- `equity-incentive-design`: common stock, options and management equity in cap tables.
- `loi-term-sheet-builder`: where the economic and control terms are set in a deal.
- `cost-of-capital`: investor return expectations and hurdle rates.
- `exit-readiness-program`: drag-along, tag-along and IPO lock-up readiness.

## Gaps or disagreements
- `equity-round-economics` covers the waterfall; the control-rights and exit-rights analysis is not explicit. Consider adding to `equity-fundraising-playbook`.
- The UK statutory thresholds are not relevant to the US-focused stack; keep as reference only.
- No contradictions with the stack.
