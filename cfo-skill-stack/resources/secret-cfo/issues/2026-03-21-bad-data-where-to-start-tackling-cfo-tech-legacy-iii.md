# Bad Data? Where to Start... Tackling CFO Tech Legacy III (Playbook)

- **Date:** 2026-03-21
- **Newsletter:** Secret CFO (The Secret CFO's Playbook, "Tackling CFO Tech Debt", part III of four)
- **Gmail display_url:** https://mail.google.com/mail/u/0/#inbox/19d106dcc938b016
- **Tags:** data provenance, data fluidity, data lakes, AI and messy data, master data, buy-make-sell cycles, gross margin attribution
- **Issue character:** Framework (two-by-two diagnostic) with a quarry-business anecdote. Sponsor: Maximor, block omitted. Says a dedicated piece on a finance-facing AI data tool follows the next week.

## Core argument
Most CFO tech problems are data problems, and the first step is to diagnose which kind. Two questions decide the quadrant: how faithfully the financial reality is captured at source (provenance) and how well the data moves to where finance can use it (fluidity). AI makes messy data usable, so a data lake with a dump of imperfect data is now viable. But AI cannot work with no data: fixing data capture at source is a no-regrets move.

## Playbook / framework
**Data provenance:** how faithfully does a business event (an order, a hire, a sale) create a data record at source? Is capture batch or unit-level, and with what metadata? Software businesses get this almost automatically; a cash-only hot-dog vendor gets almost none.

**Data fluidity:** how well does captured data move to where finance can use it? Good example: a SaaS business where payments flow to the warehouse and reporting in near real time. Poor example: a mid-market manufacturer whose operations data sits in a module finance cannot query, needing an IT extract and three days of work.

**Two-by-two diagnostic:**
- Good provenance, good fluidity: "Data Dawg". No help needed.
- Good provenance, poor fluidity: "Tech Poverty". A technology problem; the data exists but cannot be reached.
- Good fluidity, poor provenance: "All The Gear But No Idea". A process problem; technology bought to fix a process gap.
- Poor provenance, poor fluidity: "Dark Ages". The biggest challenge is knowing where to start.

**Mix within the business:** most firms sit in several quadrants. Map the problem by business unit, geography, function, process or cycle to make it manageable.

**Complexity multiplier** (two factors):
1. Tech stack entrenchment: years of customisation, dependent integrations, processes designed around the system.
2. Business model complexity: revenue streams, milestone billing, multi-entity, cross-border, fast-changing product mix.

**Three business cycles:** what it buys, what it makes, what it sells. The sales cycle is usually well digitised; the make cycle is hardest and holds the margin insight. Gross margin can only be as granular as the cost can be traced through the make cycle (from operating location, to shift, batch, product, and eventually unit).

**AI and data lakes:** a data lake stores raw data; AI can impose structure on messy inputs without a full data-engineering project. The author predicts an era where "a single exhaustive dump of data, however messy, will trump a smaller set of perfect clean data". Databricks was given as an engineering-grade example.

**Net-net:** fixing data provenance is a no-regrets move. Start by capturing data where it originates.

## Questions he asks / tests he applies
- How faithfully does a real-world event create a record at source?
- Can finance reach the data it needs without a three-day extract?
- Is the gap a technology problem or a process problem?
- Which cycle (buy, make, sell) holds the margin insight, and how granular can cost traceability go?
- Is the entrenchment of the current stack making change expensive?

## US fractional CFO application
- The provenance-and-fluidity grid is a useful discovery tool for US mid-market manufacturers and distributors.
- The gross-margin traceability point applies directly to US product businesses that need job-costing or batch costing.
- AI data-lake tooling is evolving quickly; check the security and data-retention terms before pointing client ledgers at any external tool.

## Maps to skills
`customer-product-profitability` (margin traceability by product), `gross-margin-bridge` (margin drivers), `kpi-architecture` (metric definitions and owners), `finance-stack-selector` (data and reporting layer choice), `close-process-design` (exceptions fixed at process level), `inventory-optimization` (inventory data quality), `reporting-package-system` (data fluidity into reporting).

## Gaps or disagreements
- The two-by-two is an author's framework with no quantified thresholds for "good" or "poor".
- The stack has no master-data or data-governance skill. `kpi-architecture` and `finance-stack-selector` are partial fits.
