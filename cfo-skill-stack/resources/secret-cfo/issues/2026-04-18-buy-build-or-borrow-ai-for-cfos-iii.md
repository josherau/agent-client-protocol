# Buy, Build or Borrow: AI for CFOs III (Playbook, "The No BS Guide to AI for CFOs")

- **Date:** 2026-04-18
- **Newsletter:** Secret CFO (The Secret CFO's Playbook, April AI series, part III)
- **Gmail display_url:** https://mail.google.com/mail/u/0/#inbox/19da09ff30c8796e
- **Tags:** AI architecture, buy versus build, borrow, AI-native platforms, data sensitivity, vendor AI wrappers, data security, custom build risk
- **Issue character:** Framework (five categories of "AI" product, three architecture questions, buy/build/borrow, data-safety checklist). Sponsors: Campfire and an ERP survey, block omitted. Named products are examples only; no vendor scoring.

## Core argument
"AI" in a vendor pitch can mean five very different things. The architecture decision matters more than the tool decision. Choose the category by data sensitivity, by whether output feeds the books, and by the internal capability to build and maintain. Most finance stacks will land on a mix of buy (AI-native specialist tools as the spine) and borrow (custom apps built by a third party), with build kept for simple or low-risk layers. Data-safety is not solved by contract alone: the tools around the model, the supplier contracts and the team's own behaviour are all risk vectors.

## Playbook / framework
**Five categories of "AI" product:**
1. Foundation models used directly (chat interfaces): high user-error and inconsistency risk.
2. Foundation-model extensions (tools with a defined job, such as NotebookLM, Claude Code, Copilot, Deep Research): guardrails from the tool, but outcomes still depend on prompts and workflow design.
3. AI wrappers: thin layers on top of models (fragile to vendor releases) and chat layers on legacy ERPs ("AI cosplay" risk).
4. AI-native platforms: AI built into the workflow and data model from the start; domain-specific data reduces hallucination risk.
5. Custom-built: anything from a spreadsheet to a full ERP; high cockroach-like survival rate, but fragile.

**Three questions to match tool to problem:**
1. How sensitive is the data? More sensitive means more governed or embedded solutions.
2. Does the output feed the books and records? If yes, prefer deterministic tools, tighter guardrails, clearer audit trails and stronger human approval. Output that only reads from the system of record carries less risk.
3. What is your internal capability to build and maintain? Most businesses are at the "moon landing" end of the scale.

**Buy, build or borrow:**
- Buy: AI-native specialist software, forming the spine of the stack (accounting system of record, billing, procure-to-pay, inventory, data layer).
- Build: in-house models, dashboards and agents; great power and responsibility.
- Borrow: custom-built by a third party, with access controls, security and patching outsourced. The author's view: core stacks will be mainly buy and borrow, with build for simple, single-purpose use cases.

**Custom-build risk:** the volume of custom tools will grow, so total risk rises even as the cost of each falls. Sprawling, ungoverned estates of "stuff that sort of works" are the warning sign.

**Data-safety points (seven):**
1. Enterprise contracts usually exclude training on your data, but liability and remedy terms are often weak; read them.
2. Cloud computing raised the same concerns 15 years ago; that is a reason not to be paralysed.
3. The model is not the only risk: every extension, plug-in or connector is a vector. The author cites a Fortune 100 CDO who found most supplier contracts allowed use of client data to build the supplier's own models.
4. Sensitive data lives in board packs, spreadsheets, call recordings, minutes and images, not only in ERPs.
5. Your own team: a pasted board paper is the modern equivalent of leaving the redundancy list on the printer. Policy and training matter as much as the contract.
6. On-premises AI may return for regulated industries, especially with data-sovereignty pressures.
7. Protect ideas, not just data: differentiated thinking becomes more valuable as execution advantage falls.

## Questions he asks / tests he applies
- Which of the five categories is this product, really?
- How sensitive is the data, and does the output feed the books?
- Do we have the internal capability to build and maintain it, or should we borrow?
- Have we read the liability and remedy terms, and checked every extension and connector?
- Does the team know what not to paste into a prompt?

## US fractional CFO application
- The five-category test is a useful vendor-diligence checklist for US clients evaluating AI-branded features in ERP, AP or AR tools.
- The buy-and-borrow mix suits US mid-market clients without an engineering team.
- US state privacy laws and client contracts often restrict data use and sharing; check them before any AI use. The author refers to general "data sovereignty" and does not address US rules.

## Maps to skills
`finance-stack-selector` (buy, build or borrow by stage and TCO), `saas-spend-audit` (AI feature review of existing subscriptions), `internal-controls-design` (access, policy and team training), `payment-fraud-controls` (sensitive data and payment instructions), `erm-risk-register` (AI and data-security risk), `client-context-setup` (client data boundaries), `reporting-package-system` (reporting layer choice), `ar-credit-collections` and `ap-terms-and-early-pay` (AI-native AR and AP platforms).

## Gaps or disagreements
- The author names vendors as examples and does not score them. Treat them as examples only.
- The author does not give a rule for "adequate" data-protection terms.
- No stack skill covers AI product classification or AI vendor diligence directly; `finance-stack-selector` is the closest fit.
