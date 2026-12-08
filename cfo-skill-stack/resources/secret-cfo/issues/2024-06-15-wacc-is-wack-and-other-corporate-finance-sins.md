# WACC is wack (and other corporate finance sins) (Capital allocation series, Part 3)

- Date: 2024-06-15
- Newsletter: Secret CFO
- Gmail display_url: https://mail.google.com/mail/u/0/#inbox/1901beee1c38b31f
- Tags: WACC and discount rates, marginal cost of capital, IRR limits, intrinsic value, dividends vs buybacks, shareholder mix, strategic economics
- Issue character: framework (discount-rate rules and returns policy) with a war story (an 11.3% WACC used on a business paying over 20% on mezzanine debt) and a Meta example, plus a reader Q&A (UK Big 4 consultant on the CFO's strategic role). Sponsor: Ledge, omitted.

## Core argument
Textbook WACC is a poor practical discount rate: capital is not available at a single blended price and is constrained. For project decisions use the higher of the marginal cost of capital and a post-raise WACC. Return surplus cash to shareholders unless investing beats that alternative. Understand the shareholder base, because mismatched investment decisions can force sales. Maintain an intrinsic value model to inform buyback and equity-issuance decisions.

## Playbook / framework
**Problems with IRR and WACC in practice**
- Return estimates are forecasts with probability distributions, not single numbers. IRR works on absolute values.
- IRR ignores the dollar size of investments.
- WACC is hard to measure in practice and assumes unlimited capital at one blended rate. Capital comes as a small number of discrete options at specific rates.

**Discount rate rule**
- Use the HIGHER of (a) marginal cost of capital (often SOFR plus a margin) and (b) WACC on a post-raise basis.
- Example: WACC of 11.3% but marginal funding at over 20% (mezzanine): the project should be discounted at about 20%.
- A good CFO minimises blended cost of capital, but not at all costs. Raising more expensive money can be right if the business case justifies it. Art, not science.

**Returns policy**
- Surplus should go back to shareholders unless investing improves shareholder returns.
- Dividends: set a payout guardrail on post-tax profit (illustrative: 20% to 50%, targeting 50% and never below 20%). Change guardrails in a controlled, well-communicated way.
- Buybacks: one-off or a series of transactions; flexible on timing and size (Apple could have paused its buyback to fund a large acquisition).
- Choice depends on stock price versus intrinsic value, tax treatment (dividends usually taxed as income, buybacks usually as capital gains, but not everywhere or always), strategy and shareholder expectations. Dividends please income investors and reduce reinvestment room; buybacks suit long-term growth investors and accept lumpiness.
- "Buffett thinking": buy back stock when it trades below intrinsic value; issue equity when it trades above (cheap capital); use it as currency for M&A.
- Intrinsic value = NPV of future cash flows, using scenarios from the long-range plan. Update a light-touch model quarterly and a full review annually.

**Shareholder mix**: know your investors' guardrails (credit ratings, dividend policy, leverage, ESG). A surprise against their thesis can make them forced sellers.

**Meta example**: late 2022 announcement of a large metaverse investment; the stock fell from about $130 to $90 in under two weeks. The author suspects the equity cost of capital was underestimated; investors wanted to make venture-style bets themselves, not have dividends replaced. Meta reversed course within weeks, cut headcount, and the share price later rose sharply. Lesson: understand the shareholder base and its expectations.

**War story (Common sense)**: a WACC of 11.3% in an NPV model, built correctly (betas from comparable companies, debt cost from the last coupon, reasonable weights), but ignoring that the business had burned $100 million of free cash in a year and was borrowing mezzanine debt above 20%. "Common sense overrules corporate finance theory."

**Bottom line**
1. WACC is too technical for most purposes. Understand your marginal cost of capital.
2. Maintain an intrinsic value model to inform capital-allocation decisions.
3. Know your investors. No (negative) surprises.

**Reader Q&A (London, UK, Big 4 management consultant)**: the CFO's role in strategy, following a piece urging CFOs to master "strategic economics". Answer: the CFO must guard long-term strategic economics, but also be the "no" force on micro-level spend. The skill is telling an Apple iPhone investment from an Apple Newton. Keep costs of doing business as lean as possible; then choices between R&D, marketing, M&A or dividends become capital-allocation decisions. Maximise long-term maintainable free cash flow per share. Warned against "WeWork 2018" (too little challenge).

**UK-specific items**: the reader is UK-based; no UK tax, IFRS or regulatory items in this issue. Dividend and buyback tax points are described generally ("most jurisdictions") and should be checked for the jurisdiction in question.

## Questions he asks / tests he applies
- What is my marginal cost of capital, and is my discount rate at least that?
- Is the WACC a usable number, or an Excel salad of assumptions?
- Who are my shareholders, and what are their guardrails and expectations?
- What is the intrinsic value of my stock, and is it above or below the market price?
- Is the dividend or buyback choice based on stock price versus intrinsic value, tax and expectations?
- Are my long-range plan scenarios feeding the intrinsic value model?

## US fractional CFO application
- Carries over: the higher-of rule for discount rates (marginal versus WACC), the intrinsic value model as a practical tool for owner-led and PE-backed clients, and the shareholder-mix diagnostic for dividend or distribution policy.
- US-specific: the dividend and buyback tax treatment (qualified dividends and long-term capital gains rates, and S-corp distribution rules) differs from the general statement here. Repurchase rules (e.g. private company redemptions) and lender restricted-payment covenants need checking before any buyback.
- For private companies the intrinsic value is usually a valuation exercise; use the `lmm-valuation-and-normalization` or `cost-of-capital` skills rather than a public-market approach.

## Maps to skills
`cost-of-capital`, `holdco-capital-allocation`, `distributions-and-payout-policy`, `lmm-valuation-and-normalization`, `business-case-evaluator`, `equity-round-economics`, `kpi-architecture`
