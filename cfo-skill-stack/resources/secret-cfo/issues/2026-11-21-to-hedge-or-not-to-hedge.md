# To hedge, or not to hedge... (Corporate Treasury Playbook, Part III)

- **Date:** 2026-11-21 (Saturday edition)
- **Sender / newsletter:** Secret CFO (The Secret CFO's Playbook)
- **Gmail viewUrl:** https://mail.google.com/mail/#all/thread-f:1882475756475758792 (thread 1a1fe5ba0b05b8c8; account-selector parameter removed)
- **Tags:** hedging, interest rate risk, FX, commodities, treasury, collateral, forecast quality
- **Issue character:** Full Playbook with worked examples and an airline case study. Some tables and the homework questions were images and are not in the text. Sponsor block omitted.

## Core argument
Market risk (interest rates, FX, commodities) is managed by understanding exposure first, then choosing instruments. Placing a hedge is easy; the work is making sure Treasury hears about the supplier switch or timing change early enough to adjust. Exposure is spread across the business, and "fixed is a position too".

## Playbook / framework
**Case: Southwest Airlines 2008 (his figures, USD):** oil about $90 a barrel at start of 2008 to nearly $150 in July, then about $35 in December; fuel and oil spend roughly a third of revenue; net margin 1.6%, so a 5% unhedged move in that line would wipe out net income. More than 70% of expected fuel was hedged at about $51 a barrel (crude equivalent) entering 2008; $1.3bn of cash settlement gains; $2.5bn cash collateral held from counterparties at end of September; then it had to post $230 million of collateral on demand (estimated more than $800 million without maneuvers: sold zero-cost collars and fixed-price swaps, cutting net hedge coverage to about 10% of expected consumption in each year 2009-2013; one counterparty accepted a pledge of 20 Boeing 737s instead of cash within a range). Lesson: hedges create liquidity (collateral) risk; jet fuel hedged via proxy contracts (crude, heating oil, unleaded gasoline).

**Interest rates**
- Do not pick fixed vs floating first; the product choice drives rate structure. Keep both columns of debt products open while working out what financing is needed.
- Measure: how much is floating and drawn, what a rate move does to interest, relative to earnings (gross leverage, interest cover). Include floating-rate cash (fixed-term deposits do not reprice until maturity).
- Roll debt and cash forward with the forecast, since exposure changes. His example: debt mix goes from 80% fixed today to 80% floating by year 3, so a one-point SOFR rise goes from costing $10,000 a year to $900,000.
- At each refinancing, decide how much to fix; may want certainty for the next year (e.g. a production line launch) and more floating further out.
- "Fixed is a position too": if rates fall, a fully floating competitor gets a cheaper war chest.
- Look for a natural hedge in the P&L: rising rates imply inflation; can pricing move faster than costs? Stress-test interest bill and operating plan in the same scenario.
- Rule of thumb: swaps start to make economic sense around $10m to $20m of debt; at $50m or more getting a quote is compelling.

**FX**
- Worked example (US pump manufacturer): budget expects to pay €1m to €3m more than received each month; six monthly forwards to buy euros at $1.10. Euro falls to $1.00 by June; then a European distributor accelerates orders and a supplier switch moves purchases to dollar billing, so the business needs to sell euros. In Q2 planned to buy €8m but had €4.5m to sell; forwards still delivered €8m so Treasury sold €12.5m at spot. Six-month result: $655k worse off than converting actual flows at spot. Alternative: rerun the forecast before April settlement, lock sales of €12.5m at $1.07, cutting the hit to $55k.
- Hard part: knowing exposure, timing and forecast reliability; needs good reporting, reliable cash forecast and Sales/Procurement telling Treasury about changes. Indirect exposure exists even if you invoice in your own currency (supplier price changes, customers' purchasing power).
- Instruments: forwards (lock rate; still a deal if the order disappears), options (premium; can walk away), collars (floor and ceiling; lower premium, give up some upside). Prefers simple (his "flipchart test" from a prior issue).

**Commodities (aluminum cans example)**
- Exposure is buried in purchase prices; Procurement already manages it; the hedge may be in the contract (fixed component, index-linked customer surcharge); market hedge may track a different price (basis risk); usage can change when sales do not (line outage, product mix); customers want price protection too.
- Treasury, Procurement and Sales must work together; hedge decisions are business-specific.

## Questions he asks / tests he applies
- How much floating debt is drawn, what does +1 point cost today and in year 3, relative to earnings?
- Where is the natural hedge in pricing and costs?
- What will Treasury know and when? Would we hear about the supplier switch in time?
- Is the hedge instrument matched to the actual exposure (basis risk)? What collateral can be demanded and how fast?

## How to use it as a US fractional CFO
- SOFR examples are US-relevant. Swap-size rule of thumb ($10-20m) is mostly irrelevant for most small clients; use caps or fixed-rate bank terms.
- US accounting overlay: ASC 815 hedge accounting; private companies can use the simplified method for certain swaps; documentation at inception. His example ignores hedge accounting and tax.
- Commodity hedging for small clients is mostly contractual (fixed-price supply, surcharges) rather than exchange-traded.
- No UK-specific content except general.

## Maps to skills
`interest-rate-hedging`, `fx-risk-policy`, `treasury-investment-policy`, `debt-financing-selector`, `scenario-stress-test`, `covenant-compliance-tracker`, `spend-and-vendor-optimization`, `erm-risk-register`, `price-increase-playbook` (cost pass-through).

## Gaps or disagreements
- `fx-risk-policy` already says natural hedges first, forwards for the residual layered only on exposure more than 70% likely, and options only for uncertain exposure; consistent with his message. His distinct add: **over-hedge / reversed-direction exposure example (forwards delivering the wrong way), re-forecast trigger before settlement, and hedge collateral/liquidity risk**.
- `interest-rate-hedging` was not read in full; adds the "floating share rolls forward" exposure table, "fixed is a position too", combined stress of rates and operating plan, and a swap-size rule of thumb.
- Commodity hedging has no matching skill (candidate: add a commodity/input-cost section to `fx-risk-policy` or `spend-and-vendor-optimization`).
- No contradictions.
