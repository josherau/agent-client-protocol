# Inside the Black Box: AI for CFOs II (Playbook, "The No BS Guide to AI for CFOs")

- **Date:** 2026-04-11
- **Newsletter:** Secret CFO (The Secret CFO's Playbook, April AI series, part II)
- **Gmail display_url:** https://mail.google.com/mail/u/0/#inbox/19d7c9a1d4329dc4
- **Tags:** AI hallucination, deterministic versus probabilistic work, automation versus AI, prompt design, projects and skills, governed workflows, AI culture
- **Issue character:** Framework and how-to (hallucination model, automation-versus-AI split, prompt components, governed-workflow homework). Sponsors: Campfire (AI-native accounting), block omitted; a SupERPower Hour promo, omitted. Includes a personal experiment with a ChatGPT prompt. The author references his own SimCFO module, so note it as self-promotion.

## Core argument
Most finance work is deterministic, so AI should be used to build or call deterministic tools, and reserve AI reasoning for judgement, synthesis and inference. Hallucination is the core risk: a confident, wrong output. Reduce it by choosing the right tool (calculator, formula, automation), giving precise context, and designing governed workflows with projects and skills. The CFO's job is to embed quality prompting and auditable architecture across the team, not to build a prompt library.

## Playbook / framework
**Experiment:** an arithmetic prompt answered by reasoning in one chat, and by "calculate" in front of it, which made the model use its calculator. Lesson: prefer deterministic tools where the answer must be exact.

**Ramp culture points (as summarised):** leadership demands AI use; treat proficiency as a learning curve; expect rapid obsolescence; a hub-and-spoke model (a small central team builds the AI plumbing, functional teams build on it); celebrate wins competitively; reach an "aha" moment quickly; do not micromanage ROI at the micro level.

**Automation versus AI:**
- Automation: fixed rules, same steps every time.
- AI: reasons through context and decides the next step.
- Golden rule: default to deterministic wherever the work allows; use automation for the cycle; reserve AI for judgement, inference or a human in the loop.
- Using AI to build deterministic tools is safer than using AI to do the work directly.

**Training-data sources (four buckets):** public internet; licensed datasets; human feedback (including specialist data from finance professionals); user interactions (consumer tiers may feed training; enterprise contracts usually exclude this).
- Models handle standard accounting policy well (public GAAP material) and poorly on company-specific judgement such as transfer pricing incentives.

**Prompt components:** a good prompt must be precise, complete and clear, like an instruction to an employee. The article lists six components (shown in a graphic not reproduced in the text).

**Projects and skills:**
- Projects: define shared background once (a reference library behind the prompt).
- Skills: define how a task is done (logic, sequencing, tone, output format); "job descriptions for AI agents".
- Together they reduce variability in what the model knows and does.

**Homework (governed workflow):**
1. Break a multi-person process into atomic units (the author's covenant review example: extract metrics; calculate headroom; flag tight or breached positions; draft the lender narrative).
2. For each unit, decide: what it needs to know (Project), what it needs to do (Skill), and whether it is a rule (automate) or judgement (AI).
3. Build a Claude Project with the context and skills, using no real data at first. The author suggests Claude Pro for one month at $20.

## Questions he asks / tests he applies
- Is this step deterministic? If so, why is AI doing it?
- Where does the model's information come from, and is it company-specific?
- What context and skills must be fixed so the output is repeatable?
- Where does the human stay in the loop?

## US fractional CFO application
- The automation-versus-AI split and the atomic-unit homework are a practical design method for US covenant compliance, close and reporting workflows.
- The hallucination point is a strong argument for reconciling AI-prepared numbers before any lender or board use.
- The "$20 Claude Pro" suggestion is not a control; any client-data use needs enterprise terms and a data review first.

## Maps to skills
`deliverable-tieout-review` (check AI-prepared numbers), `covenant-compliance-tracker` (the covenant review example), `close-process-design` (deterministic close steps), `reporting-package-system` (governed reporting), `internal-controls-design` (review and access controls for AI workflows), `cfo-router` (route tasks to deterministic skills where possible).

## Gaps or disagreements
- The author promotes his own SimCFO module. Treat that as self-promotion.
- The six prompt components appear only in a graphic, which is not in the text; no list is reproduced here.
- No stack skill covers AI workflow design; `internal-controls-design` and `deliverable-tieout-review` are the nearest fits.
