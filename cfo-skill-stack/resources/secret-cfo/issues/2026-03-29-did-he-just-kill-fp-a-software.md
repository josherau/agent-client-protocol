# Did he just kill FP&A software? (Joint venture interview with Datarails)

- **Date:** 2026-03-29
- **Newsletter:** Secret CFO (Joint venture feature: in-conversation interview with Datarails cofounder Didi Gurfinkel)
- **Gmail display_url:** https://mail.google.com/mail/u/0/#inbox/19d39e5965399039
- **Tags:** FP&A software, Excel, AI-native finance, governed data layer, agents, audit trail, vendor feature
- **Issue character:** Sponsored product feature (joint venture with Datarails; vendor's FinanceOS launch). Vendor tagline blocks omitted. Treat the product claims as vendor-supplied.

## Core argument
FP&A software spent 20 years trying to "kill Excel" and failed to replace what finance needs from it: a canvas for numbers and relationships. The vendor's thesis is to keep Excel as the front end and add a governed data layer and AI on top, so outputs are traceable and repeatable. The author's view: the gatekeeping role of FP&A is at risk, but the judgement-based analysis role is not. He also flags that "AI-native" is the most abused phrase in enterprise software, and tests the claim by asking "what is AI actually doing here?".

## Playbook / framework
**Vendor's architecture (as described, not independently verified):**
- Excel as the analysis canvas; a governed data layer that reads Excel files and ERP, payroll, CRM and budget sources.
- Six agents, each with one role: Orchestrator (coordinates); Executor (pulls data, first draft, commentary); Reviewer (sense-checks variances against history); Trust Agent (ties every figure back to GL and operational data before sign-off); Mechanic (logs process improvements with human approval); Co-worker (writes back to Excel).
- Claude queries the platform through a fixed formula taxonomy, not free-form prompts, so outputs are repeatable and auditable.

**Three jobs for AI, per the author's reading:**
1. Implementation: AI converts many small data-mapping problems (chart of accounts, dimensions, source quirks) into a short list of leadership-level decisions.
2. Governance: agents resolve reconciliation exceptions and bring back only the decisions needed, in plain language.
3. Interface: natural-language analysis over the governed database.

**Example stated by the vendor:** asking why February payroll was $150k over budget produces a head-by-head bridge in a new Excel tab, with validation in the background.

**Author's observation on FP&A's future:** analysis and judgement will always need people; gatekeeping of information does not have a long-term future.

**Vendor history (as told):** founded 2015 on compliance for financial institutions; pivots to spreadsheet management and collaboration; about five years with almost no sales; a final FP&A pivot in 2020 gave about $1m ARR within a year. Target of $100m ARR in 2027 (claimed).

## Questions he asks / tests he applies
- When a vendor says "AI-native", what is the AI doing that a person or a rule could not?
- Who does the work once the data is self-serve, and is that a loss?
- Does the output tie back to source every time?

## US fractional CFO application
- The "Excel as canvas with governance on top" pattern is relevant to US fractional clients who run FP&A in Excel and need version control and audit trail.
- Check vendor data-residency, access controls and SOC reports before pointing client ledgers at any AI layer.
- The article is vendor-sponsored. Use it as a product-category signal, not as evidence of outcomes.

## Maps to skills
`finance-stack-selector` (FP&A tool choice), `board-pack-builder` (board deck production), `gross-margin-bridge` (driver analysis in Excel), `deliverable-tieout-review` (check AI-produced numbers against source), `reporting-package-system` (governed reporting layer).

## Gaps or disagreements
- The article is a joint venture with the vendor. The product claims, the ARR figures and the agent architecture are unverified.
- The stack has no skill for vendor evaluation of AI-native FP&A tools; `finance-stack-selector` is the closest fit.
