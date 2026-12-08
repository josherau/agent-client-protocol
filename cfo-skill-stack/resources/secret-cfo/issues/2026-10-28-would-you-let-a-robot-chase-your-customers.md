# Would you let a robot chase your customers?

- **Date:** 2026-10-28
- **Sender / newsletter:** Secret CFO; Tim Cooper
- **Gmail viewUrl:** https://mail.google.com/mail/#all/thread-f:1880317725796418631 (thread 1a183b025ef74447; account-selector parameter removed)
- **Tags:** order-to-cash, collections, overdue receivables, DSO, credit terms, AI agents
- **Issue character:** SPONSORED feature (partnership with an AI collections vendor, which is also the interviewee). Product claims and call-to-action omitted. The operator experience and the credit-control reasoning are his own and are the useful part.

## Core argument
Overdue debt starts upstream in order management, pricing and master data, not in the collections call. Remove every reason a customer has not to pay, chase relentlessly and predictably, and measure agreed terms against conformance to them. AI agents suit the relentless part, but the diagnosis and fixes are still human and cross-functional.

## Playbook / framework
**Case (his own):** inherited a finance team with over USD 70m overdue; about USD 20m was industry-norm lateness, leaving about USD 50m to attack. Listening to credit controllers showed good process but customers' AP teams winning on disputes: price discrepancies, quality disputes, missing order numbers; one account received over 200 new dispute notices a day. Root cause: just four product master-data issues (one his, three the customer's). It took six months to get overdue below USD 20m, by making it a business issue for sales and operations as well as finance.

**Principles:**
- Assume customers will not pay until you have removed every reason not to. Controllable items: invoice accuracy, proof of delivery, dispute ownership, follow-up when a promised payment does not arrive.
- "Squeaky wheel gets the oil": customers pay the supplier who chases, so be boring, predictable and relentless.
- Debt is like concrete: the harder it gets the longer you leave it. Long terms breed complacency on invoice accuracy.
- Do not rely on DSO alone because it mixes the credit agreed with payment behavior. Track weighted average credit terms alongside conformance to terms, split by customer, channel, collections officer or sales rep.
- Tie sales commission partly to cash collection; sales (with an agent) could own collections, with finance on exceptions and P&L-vs-cash trade-offs.
- Aggregate observation he cites: US non-financial trade receivables about USD 7.2 trillion at end-2025 (vendor-sourced), with no visible tightening of terms despite rates rising in 2022-23.

**Worked number:** USD 500m sales, USD 100m net working capital; a 4-percentage-point rise in funding cost adds USD 4m a year, which is 8% of USD 50m operating profit at a 10% EBIT margin.

**AI angle (vendor-informed, treat as claims):** agents can email, text and call, see invoice/payment history in ERP/CRM, send missing invoices, take promises to pay within set limits, escalate to humans, flag recurring root causes (e.g. a bad price file). Typical implementation described as 2 to 3 weeks. Control point: set what the agent may agree to (promise-to-pay dates, size limits) and an escalation ladder (email, AI call, person).

## Questions he asks / tests he applies
- Why are we not being paid: our error, their process, or a dispute no one owns?
- Weighted average terms agreed vs actual conformance, by customer/channel/owner?
- How many dispute notices trace to a handful of root causes?
- What is the funding cost of the credit we extend?

## How to use it as a US fractional CFO
- Diagnose AR with a dispute-reason Pareto before recommending tools; fix price books, order and master data first.
- Use the funding-cost arithmetic to justify tighter terms or early-pay discounts; reflect it in pricing.
- If a client adopts AI collections: TCPA/FDCPA-style rules on automated calls and texts (consumer vs commercial differences), data access and audit trail, approval limits for payment plans, and revenue-recognition/bad-debt (CECL under ASC 326) implications of settlements.
- Commission cash-collection components need care with ASC 606 and sales-comp design.

## Maps to skills
`ar-credit-collections`, `working-capital-diagnostic`, `sales-comp-margin-design`, `internal-controls-design`, `kpi-architecture`, `discount-governance-deal-desk`, `pricing-economics`.

## Gaps or disagreements
- Sponsored content: vendor claims not independently checked; do not rely on stated implementation times or product capabilities.
- I did not open `ar-credit-collections` for this issue; his "terms vs conformance" metric and "dispute root-cause Pareto" are candidate additions to compare against its DSO guidance.
