# 15 Drivers of Working Capital (cashflow season, week 6 of 8: working capital part 2)

- **Date:** 2023-12-09
- **Newsletter:** Secret CFO (CFO Secrets, weekly Saturday issue)
- **Gmail display_url:** https://mail.google.com/mail/u/0/#inbox/18c4eda955eed15a
- **Tags:** cash conversion cycle, DSO, DIO, DPO, working capital drivers, order-to-cash, payment terms, inventory management
- **Issue character:** framework. Fifteen-driver model with an AR-ledger horror story ($20m trapped) and an ERP outage story ($500m accrued income). Sponsor: NetSuite, block omitted. Social, feedback and "work with" blocks omitted.

## Core argument
Working capital outcomes come from many small business-process decisions. Organise them into fifteen drivers, each owned by a named person and linked to the order-to-cash, forecast-to-fulfil or procure-to-pay cycle, then drive each one. The cash conversion cycle (CCC) is the common language for measuring the result, though the author personally does not use it.

## Playbook / framework
**Measures:**
- CCC = DSO + DIO - DPO.
- DSO maps to order-to-cash (O2C), DIO to forecast-to-fulfil (F2F), DPO to procure-to-pay (P2P).
- Cash is usually the last step of each process; any failed step (wrong product number, short delivery, faulty goods, rounding error in price) delays cash.

**The 15 drivers:**

*Business fundamentals (set the range for CCC):*
1. Business model: design unit economics with working capital in mind (see prior week).
2. Supply chain or service model design: manufacture vs resell, location of manufacturer, direct ship vs warehouse.

*Effective payment terms:*
3. Payment term policy: target and minimum terms; always take deposits where the model allows.
4. Payment term negotiations: sales and procurement teams negotiate to policy and are incentivised and managed on delivery.
5. Payment term incentives: trade-offs between gross margin and working capital (deposit discounts, early-settlement discounts, higher item cost for longer payables).
6. Rebate structures: retrospective rebates paid after an agreed period on the sales side, reversed on the purchasing side.
7. Working capital lending facilities: off-balance-sheet receivables and payables finance. Expensive; he does not recommend for mature businesses, but can be cheaper than VC for rapid growth. "It's a helluva drug."
- Compliance: you control when you pay (be a slow but reliable payer; take the longest terms and keep them); you can only influence when you are paid (through collections).

*Transaction processing:*
8. Source document accuracy: get sales invoices and purchase orders right first time.
9. Discrepancy resolution: fast identification and fixing of invoice disputes both ways.
10. Speed to ledger: process transactions quickly onto AR or AP. Automation once saved a day or two; now "table stakes". He says a three-day sales invoice cycle will "get crushed".
11. Collections and credit management: credit policy for creditworthy customers, and a standard routine for overdue debts.

*Inventory management:*
12. Range complexity: Costco holds a maximum of about 4,000 products, under 10% of a typical supermarket; a smaller range means more concentrated supplier leverage and better DPO.
13. Forecasting and planning: MOQs, safety stock, lead times, demand patterns by product and season. Amazon manages about 12 million products with a negative CCC.
14. Speed of sales cycle: fast cycles (fresh food) need a responsive supply chain; slow cycles (aerospace) must manage WIP billing and payment.
15. Inventory controls: security, regular counts, rotation. A system stock figure that does not exist physically is a CCC leak.

**Numbers and stories:**
- Receivables: about 10% of the AR ledger was over 90 days old, caused by a wrong price file on invoices; about "$20m" of working capital trapped; disputes had to be fixed at source, then worked invoice by invoice.
- ERP outage: a large public company could not invoice for six weeks and built over "$500m" of accrued income.
- Rule of thumb: a good versus bad collections process = roughly plus or minus 5 days of CCC (his homework example, rough).

**Homework:**
1. Break each of the 15 drivers down for your business using the table.
2. Quantify each driver's effect on CCC (rough is fine).
3. Grade effectiveness 1 (terrible) to 5 (perfect).
4. Plot influence against effectiveness on a 2x2; high influence and low effectiveness is the lowest-hanging fruit.
5. Improve and measure CCC movement.

## Questions he asks / tests he applies
- Who owns each driver, and what is the escalation level?
- Is the invoice right first time (product number, price file, delivery)?
- How many days from order to invoice, and from invoice to ledger?
- Is there a standard overdue-debt routine, with the business treated as a creditor that must pay?
- Does the range match the supplier leverage available?
- Is the physical stock the same as the system stock?

## US fractional CFO application
- **Carries over:** the fifteen-driver grid and the 2x2 prioritisation are practical for US mid-market clients in a working-capital diagnostic. Map drivers to owners in the first engagement phase.
- **Does not carry over directly:** the scale examples (Costco, Amazon, an ERP outage at a large public company) are illustrative. Working capital financing products (driver 7) differ in the US (e.g. ABL, invoice factoring, supply-chain finance); see `abl-borrowing-base` and `debt-financing-selector`.
- **Jurisdiction:** none flagged.

## Maps to skills
`working-capital-diagnostic`, `ar-credit-collections`, `ap-terms-and-early-pay`, `inventory-optimization`, `spend-and-vendor-optimization`, `debt-financing-selector`, `abl-borrowing-base`.

## Gaps or disagreements
- `working-capital-diagnostic` covers CCC decomposition and cash-unlock sizing; the fifteen-driver grid is a natural extension for its owner-mapping step. Candidate addition.
- `ar-credit-collections` and `ap-terms-and-early-pay` cover drivers 4, 5, 11 and 3. No conflict.
- `inventory-optimization` covers drivers 12-15 in part (ABC/XYZ, EOQ, safety stock); consistent.
- The author does not use CCC personally; the catalog treats it as the default metric. Note this in the diagnostic, but keep CCC as the common language.
