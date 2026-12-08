# Going Rogue: AI for CFOs I (Playbook, opens "The No BS Guide to AI for CFOs")

- **Date:** 2026-04-04
- **Newsletter:** Secret CFO (The Secret CFO's Playbook, new April series, part I)
- **Gmail display_url:** https://mail.google.com/mail/u/0/#inbox/19d5886cd2944f69
- **Tags:** AI maturity, AI governance, agents, Walmart case, shadow AI, workflow redesign, architecture decisions
- **Issue character:** Framework (five-level AI maturity ladder) with a company case study (Walmart) and a series roadmap. Sponsor: Campfire (AI-native accounting), block omitted; also a promo for a free live "SupERPower Hour" series, omitted. The author discloses using Claude tools personally.

## Core argument
AI is now a finance-team question, not a personal-productivity one. Personal prompts save time but do not change the system. The CFO's job is to design the environment that lets AI scale under governance: architecture decisions first, then workflow redesign. Walmart is the model: it consolidated many agents into four domain "super agents" on a pre-existing ML platform with built-in guardrails. Moving slowly is also a risk, and "risk averse" is the riskiest position.

## Playbook / framework
**Five-level AI maturity ladder:**
1. AI you cannot see: staff use personal consumer accounts because there is no enterprise access. The data is "in the wild". Priority: get off this level fast.
2. AI for me: enterprise access to one or more foundation models; a use policy usually appears. Gains sit in individuals and vanish when they leave.
3. AI for us: AI redesigns cross-functional workflows (for example, the budget cycle falling from about six weeks to two).
4. AI doing the work: super-agents run high-volume processes end to end (for example, procure-to-pay with sub-agents), with humans handling exceptions. Controls matter more here.
5. AI is the system: a utopian end state; described as technically possible but far off.

**Walmart case (as cited):** AI coding tools saved about 4 million developer hours in 2024 (about 2,000 FTE). Multiple agents became "overwhelming and confusing", so four super agents were created (customer, partner, developer and associate). The WIBEY developer agent sits on about 200 sub-agents. Governance platform: Element, built in 2021, with safeguards, full observability and evaluation.

**Governance questions the author lists (CFO-grade):**
- Control and governance: a governance architecture for a 50-person team to build at scale; review framework for AI output; liability for AI-assisted regulatory filings; how clean data must be; who is accountable after a data leak (CFO, CIO or CISO).
- Architecture and systems: attacking seams between functions; unlocking the 40% of an under-used tech stack; consumer-facing layer first or deeper; where to buy, build or hire.
- Strategy and execution: getting legal and IT to act; ROI without a known unit cost; whether finance should move ahead alone.

**Anthropic leak (as reported by the author):** nearly 500,000 lines of Claude Code source were exposed through a packaging error. The author uses this to argue for independent governance rather than trusting vendor "enterprise" claims.

**Series roadmap:** post 2 on how AI works (hallucination, narrow context as a control, a prompting experiment); post 3 on AI architecture (four architecture choices, using AI on tech debt, people capability, data safety, no-regrets moves); post 4 on the ROI case (adoption economics, costing, the governance paradox).

## Questions he asks / tests he applies
- What AI maturity level is the business at, honestly?
- Is the team using consumer accounts with company data?
- Does the AI capability live in people or in the system?
- Who is accountable when an agent touches a process end to end?
- Is the next step an architecture decision or a personal prompt?

## US fractional CFO application
- The five-level ladder is a usable diagnostic for US clients, especially the Level 1 "shadow AI" check, which is common in US small businesses.
- US data-privacy and state AI rules (for example, Colorado's AI Act and state privacy laws) add governance points the article does not cover.
- The Walmart example is large-cap; the transferable point is governance built before scale.

## Maps to skills
`finance-health-diagnostic` (AI maturity as a domain score), `internal-controls-design` (access and AI use policy), `finance-stack-selector` (architecture and buy-versus-build), `operating-rhythm` (workflow redesign), `payment-fraud-controls` (data-leak and access controls), `erm-risk-register` (AI liability), `finance-org-design` (AI capability in the team).

## Gaps or disagreements
- The maturity levels are the author's model and are not benchmarked. The "Level 1 is you already adopted AI" claim is an assertion without data.
- Walmart figures are as cited in the article, not verified against company filings.
