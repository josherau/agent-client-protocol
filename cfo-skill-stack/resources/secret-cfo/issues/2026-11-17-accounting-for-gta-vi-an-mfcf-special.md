# Accounting for GTA VI (An MFCF Special) (Mailbag)

- **Date:** 2026-11-17
- **Sender / newsletter:** Secret CFO
- **Gmail viewUrl:** https://mail.google.com/mail/#all/thread-f:1882115256493030528 (thread 1a1e9dda999c3c80; account-selector parameter removed)
- **Tags:** maintainable free cash flow, capex classification, cash reserves, liquidity sizing, receivables financing, working capital
- **Issue character:** Reader Q&A special following a live MFCF workshop. Three answers. Sponsor, news, social items omitted.

## Core argument
Classify spend by economics (maintenance vs growth), not by accounting treatment. Size cash reserves by forecast-based downside testing, not a generic months-of-opex rule. And never let receivables financing hide the underlying working-capital economics: report working capital before financing.

## Playbook / framework
**1. Maintenance vs growth capex (video game development)**
- GAAP capitalise-vs-expense debate is secondary to the cash question: how much is required to maintain existing earnings power vs create new earnings potential.
- Annual-release franchises: most development is maintenance (skipping a release damages earnings pattern). Pipelines of overlapping releases are needed "to stand still" even for a developer of entirely different games.
- A once-in-a-decade mega title is better treated as a standalone capital-allocation decision with its own funding, like an infrastructure project; some of it is replacing earnings of the old title, some is new, some is platform for a decade. Maintenance on a very long cycle is still maintenance. His data points: 13 years since the previous title, outside estimates of $1bn to $2bn development, forecasts of $3-5bn first-week sales (all his cited estimates).
- Underlying concept: **Maintainable Free Cash Flow (MFCF)** (cash after spending needed to sustain the competitive position).

**2. Right-sizing cash reserves**
- Rule of thumb he has seen: 3-6 months of fixed operating expenses in cash. He calls it not terrible but too simplistic.
- Drivers of minimum cash: (1) available credit facilities and whether they are genuinely usable (covenants, restrictions); (2) revenue quality and predictability; (3) working capital intensity (profitable growing firms can run out of cash); (4) annual seasonality; (5) intramonth volatility (daily retail receipts vs B2B paying wages through the month while customers pay at month-end); (6) operating leverage (how fast can costs shut off).
- **"18 & 95 rule"** for a reasonably mature business: size the liquidity cushion to survive a reasonable downside scenario over the next 18 months with about 95% confidence of not running out of available liquidity (about a 1-in-20 tail). Requires base case, credible downside, realistic management actions, debt repayments, covenant constraints and cash timing. Growth businesses: focus on funding environment and how lean you could run if funding disappeared.
- **Armageddon survival buffer:** assume all sales stop tomorrow, take every cash-preserving action; how long can you survive (days, weeks, months) and how sick does that make you feel?

**3. Factoring / receivables financing and MFCF (food wholesaler, Netherlands)**
- Off-balance-sheet receivables financing can flatter working capital. His numbers: gross receivables $5m, of which $3m financed and derecognised, reported $2m. Growth of 20% takes gross book to $6m; financing increases by $1.5m; reported receivables fall to $1.5m, a seeming $500k working capital inflow, when the economic reality is a $1m investment in receivables funded by $1.5m extra financing.
- Accounting depends on transfer of risk, rewards and control (tests differ under US GAAP, IFRS, UK GAAP). Regardless, report working capital before financing internally; financing manages liquidity and must not substitute for working-capital discipline (warning against loose terms, poor inventory control).
- Split working capital: **core** (needed to sustain current business, including normal seasonal movement and structural changes to maintain earnings) belongs in MFCF; **growth** working capital is treated like growth capex, financed separately.
- Bridge: EBITDA +/- core working-capital movement - cash interest, taxes, maintenance capex = **MFCF**; minus growth working capital and growth capex = **free cash flow before financing**; +/- movement in receivables-financing debt = net cash flow. Show financing movements separately even if statutory accounts do not. For seasonal firms track annual movement and peak funding need.

## Questions he asks / tests he applies
- How much of this spend is needed to keep existing earnings power?
- What is our downside over 18 months at 95% confidence, and what can management actually do?
- If sales stopped tomorrow, how many days of survival?
- Is the credit line really available when needed (covenants)?
- What is the working-capital movement before the financing effect?

## How to use it as a US fractional CFO
- Receivables sales: ASC 860 sale-accounting criteria (legal isolation, transferee's right to pledge/exchange, no effective control) govern whether it is a sale or a secured borrowing; many small-business factoring deals with recourse are borrowings. Always present internal "gross" receivables and gross DSO.
- 3-6 months cash rule: treat as a screening heuristic; use 18-month downside and covenant tests for lender-bound clients.
- MFCF is not a GAAP/non-GAAP metric; label it as management metric. Useful in valuation (normalising cash flow for buyers).
- Currency in his examples is not specified beyond $; treat as USD. The Dutch/Polish context is not relevant to US treatment.

## Maps to skills
`working-capital-diagnostic`, `treasury-investment-policy`, `scenario-stress-test`, `ar-credit-collections`, `debt-financing-selector`, `abl-borrowing-base`, `lmm-valuation-and-normalization`, `technical-accounting-memo`, `business-case-evaluator`. Existing: `cash-flow-model-builder`.

## Gaps or disagreements
- `treasury-investment-policy` sizes Tiers 1+2 at about 3 months of operating disbursements (4-6 months for cyclical/concentrated/burn-funded) with a downside-trough overlay (13-week trough x 1.20). His 18 & 95 rule sizes by 18-month downside probability; he explicitly says 3-6 months fixed opex is too simplistic. Mild tension: the skill's heuristic is acceptable as a floor, but should add his drivers list and the 18 & 95 test (see SKILL-INTEGRATION.md).
- Adds MFCF, core vs growth working capital split, and "working capital before financing" reporting rule (none of `working-capital-diagnostic`, `abl-borrowing-base` or `ar-credit-collections` was found to define MFCF in a grep for "maintainable").
- No hard contradiction.
