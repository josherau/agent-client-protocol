# Unbundling the ERP: Tackling CFO Tech Legacy IV (Playbook)

- **Date:** 2026-03-28
- **Newsletter:** Secret CFO (The Secret CFO's Playbook, "Tackling CFO Tech Debt", part IV of four, final)
- **Gmail display_url:** https://mail.google.com/mail/u/0/#inbox/19d347a46599fe53
- **Tags:** ERP unbundling, system of record, data integration layer, spreadsheets, finance tech stack, switching cost, tech debt prioritisation
- **Issue character:** Framework (five-step unbundling exercise, four-layer future stack) closing the series. Sponsor: Maximor, block omitted.

## Core argument
Tech debt traces to two chokepoints: an ERP doing too many jobs poorly, and a data layer too technical and selective to feed the planning and intelligence layers. Unbundle the ERP so it does only what it is best at (GL and sub-ledgers as the system of record), keep specialist tools around it, and build a governed data integration layer under a single analysis canvas. Start with a no-regrets step: get data stored in one place. Do not over-invest in structuring it yet, because the tools to do that are arriving quickly.

## Playbook / framework
**Conscious unbundling, five steps (applied per ERP role):**
1. Eliminate: strike roles that do not apply to the business (for example, no MRP for a services firm; no intercompany for a single entity).
2. Map: for each remaining role, identify what serves it today: the ERP, a point solution, or manual (usually Excel).
3. RAG it: green (fit for purpose), amber (working but flawed), red (broken and costing money).
4. Grade the data-provenance impact of that function: high, medium or low.
5. Grade the switching cost: high, medium or low.

**Sequencing:** the author prefers unbundling around the existing accounting system first, so the eventual replacement moves something smaller. The exception is an archaic ERP with no usable APIs, where a fresh system of record may be needed first.

**Four-layer future stack (author's view, March 2026):**
1. Transaction layer: best-of-breed tools per domain.
2. Accounting system of record: GL, sub-ledgers, controls, consolidation; AI organises metadata as transactions arrive.
3. Data integration layer: ingests accounted and raw transactions; fixed taxonomy and query language; reconciliation agents run continuously.
4. Intelligence canvas: planning, analysis, board packs, with access controlled and natural-language queries translated into auditable queries.
- Agents are workers inside the layers, not a layer. AI is embedded throughout, not a floor of its own. A separate reporting layer was deliberately left out because the trusted data layer below is the real constraint.

**Practical rule:** get data into one place, however messy, first. Structuring and labelling can wait.

**Closing appeal:** CFOs who accept career risk on transformational technology change will define the next five years. The author regrets not moving faster in his last role.

## Questions he asks / tests he applies
- What jobs is the ERP doing today, and is it the best place for each?
- How expensive, in money, time and focus, would it be to move each function to a specialist?
- Does the function have high or low provenance impact, and high or low switching cost?
- Is the data in one place, even if messy?
- Is an agent doing a job the architecture should do?

## US fractional CFO application
- The five-step RAG-and-grade exercise is a practical systems-roadmap workshop for US clients (NetSuite, Sage Intacct, QuickBooks, Bill.com, Ramp-type spend tools).
- Unbundling-first sequencing reduces blast radius and suits US mid-market clients who cannot afford a full ERP replacement.
- The four-layer model is a vendor-neutral way to present a roadmap to a US board.

## Maps to skills
`finance-stack-selector` (system choice and TCO), `finance-health-diagnostic` (tech domain scoring), `reporting-package-system` (presentation layer), `kpi-architecture` (taxonomy and metric definitions), `close-process-design` (system of record controls), `internal-controls-design` (controls on integrated data), `saas-spend-audit` (point-solution review), `strategic-plan-3yr` (multi-year systems roadmap).

## Gaps or disagreements
- The four-layer stack and the "AI is not a layer" view are the author's opinion as of March 2026. The author himself notes that the view will change.
- No stack skill covers ERP unbundling or a RAG-and-switching-cost exercise directly. `finance-stack-selector` is the closest fit.
