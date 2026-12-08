# A $2.13bn treasury loss... (Corporate Treasury Playbook, Part II)

- **Date:** 2026-11-14 (Saturday edition)
- **Sender / newsletter:** Secret CFO (The Secret CFO's Playbook)
- **Gmail viewUrl:** https://mail.google.com/mail/#all/thread-f:1881841608389778068 (thread 1a1da4f8ef9f5a94; account-selector parameter removed)
- **Tags:** treasury policy, derivatives risk, FX, commodity risk, governance, tail risk, hedging philosophy
- **Issue character:** Full Playbook built on a case study. Two images (treasury policy layout and risk table) are not visible in text. Sponsor block omitted.

## Core argument
Treasury exists to protect the business you are actually in. Aracruz, a Brazilian pulp exporter, lost $2.13bn on leveraged, option-like currency derivatives in 2008, exceeding limits its board had approved. A treasury policy with enforced limits, clear definition of what is a treasury decision, and a "do no harm" test should prevent this. Buried risks in ordinary commercial deals are what cost CFOs their jobs.

## Playbook / framework
**Case (his figures):** Aracruz was a 95% export business with costs largely in reais and revenue in USD; global pulp market share about 26%; 2007 net revenue about $1.9bn and adjusted EBITDA just under $900m (almost 50% margin). Real moved from 1.59 per USD in July 2008 to 2.40 by December (about a third weaker), which should have helped an exporter. Instead, leveraged contracts with option-like features magnified tail risk; the company disclosed exposure that may have exceeded board-approved limits. The business survived through new ownership.

**Treasury policy**: must-have if you have any treasury complexity; even a two-person company needs payment rules. Review annually with board approval, or on any major risk-profile change. (Layout in an image: not captured.) Must specify what is and is not a treasury decision, including those buried in commercial deals, and the audience includes anyone in the business. Approval thresholds scale up to the board by size and risk; if a single call can move full-year gross margin by whole percentage points, it belongs with the CEO. Can be business-specific (e.g. procurement may decide commodity risk except fuel for an airline).

**Buried risk example:** EU euro-based business buys US commodity in dollars at €0.90 per $1. Procurement fixes a euro price implying €0.92; Sales signs dollar export deals that could have naturally covered dollar purchases; dollar weakens to €0.88, so dollar receipts fall in euro terms and purchases remain locked at €0.92: two-sided loss where no real exposure existed. A commodity decision is also an FX decision.

**Three sources of exposure:**
- Operating (recurring sales, purchases, payroll; can flip net direction; inputs change in markets and inside the business).
- Balance sheet (cash, debt, receivables; e.g. SVB in March 2023; floating-rate term loan chosen over fixed bond and left unswapped before rates rose in 2021).
- Event-driven (M&A, refinancing, capex; example: USD business buying a GBP business, 90% sure it closes, uncertain timing; hedge now risks a currency position without a deal; wait risks price running away; consider deal-contingent hedges and board-approved parameters).

**Approach to managing offsets:** do not route everything through Treasury (too slow); precise net-exposure models can be detailed but wrong; dashboards need structured data the business rarely provides. No neat answer: understand natural offsets, what must stay true, keep a watch list of currencies, commodities, yield curves and the business assumptions beneath them (volumes, purchasing, payment timing). AI may help over time.

**Principles:** mad things happen (tail risk; cites the pandemic and Leicester City at 5,000-1); default stance "do no harm": avoid actions that increase overall exposure to catastrophic loss, especially open-ended downside. **Flip-chart test:** if you cannot explain what you are doing, why and what can go wrong to the board on a single flip-chart page, back out.

## Questions he asks / tests he applies
- Is this a treasury decision hidden inside a commercial deal, and who has authority?
- Does this action have open-ended downside?
- Can I explain it on one flip-chart page?
- Is any approval limit linked to materiality (margin points)? Has the board approved parameters?

## How to use it as a US fractional CFO
- Policy structure applies to any client with FX/commodity/debt exposure; for small clients a one-page policy (who may sign, dual approval, hedge limits, counterparties).
- US overlay: ASC 815; lender covenants restricting derivatives; board/owner approval via governance docs. Aracruz is a Brazilian (IFRS/foreign filer) case; use as illustration only.
- Currency examples are USD/EUR/BRL as stated.

## Maps to skills
`fx-risk-policy`, `interest-rate-hedging`, `treasury-investment-policy`, `internal-controls-design`, `erm-risk-register`, `board-pack-builder`, `spend-and-vendor-optimization`.

## Gaps or disagreements
- `fx-risk-policy` states "never speculate" and layered hedging; his adds: **flip-chart test**, **hidden FX inside procurement contracts**, three-exposure taxonomy including event-driven (deal-contingent hedge) and escalation by margin-point materiality. Possibly add to `fx-risk-policy` and `erm-risk-register`.
- No contradictions.
