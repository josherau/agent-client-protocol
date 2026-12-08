# Brief: the always-on CFO operating doctrine

## What the user asked for
"The Secret CFO ideas are really around process, how he operates, and how he thinks about problems as a CFO. I want that knowledge set, approach and strategic way of thinking integrated into ALL of the CFO skills. It should just be part of our process, not something that has to be invoked." The user also wants a strategic tax lens and a value / pricing lens to be present whenever strategy is discussed.

## Inputs
Read these files:
- resources/secret-cfo/FRAMEWORKS.md: the philosophy section, the TOC, and enough of each theme to extract his thinking moves.
- resources/secret-cfo/SKILL-INTEGRATION.md.
- STANDARDS.md (the user's house style).
- CATALOG.md.
- skills/cfo-router/SKILL.md.
- skills/client-context-setup/SKILL.md.
- Two or three representative skills.

## Phase 1: you write these (top-model judgement work)
1. `skills/cfo-operating-doctrine/` is a foundation skill (dept 0) in the same format as the other skills (frontmatter, metadata, evals with 3 cases, 150–450 lines). Its content is how this practice thinks and operates:
   - (a) **The problem-solving sequence.** Applied to every ask: frame the decision and who decides; the number and the driver; cash before profit; timing vs performance; materiality; second-order effects; incentives and behaviour; the "what would make this wrong" pre-mortem; reversibility (one-way vs two-way doors); the recommendation with confidence and the trigger to revisit.
   - (b) **His operating philosophy and process habits.** Operating rhythm, how he runs a finance function, how he deals with boards, banks and operators.
   - (c) **Standing lenses** that fire on any strategic question. Each is 5–10 pointed questions with a routing skill:
     - **Tax lens.** What is the after-tax answer? Which entity pays? Does timing or character change? Is there an election or deadline? Is there an exit consequence? Is state tax a factor? It routes to a reserved skill name, `tax-strategy-lens`, being built separately; write the reference anyway and register the name in the router as "(in build)".
     - **Value / pricing lens.**
     - **Cash and capital lens.**
     - **Risk and controls lens.**
     - **People and incentive lens.**
     - **Stakeholder and communication lens.**
   - (d) **Anti-patterns he warns against.**
   Every principle cites FRAMEWORKS.md anchors. Paraphrase only. The newsletter is copyrighted: quotes of 15 words or fewer, and rare.
2. `DOCTRINE.md` at the repo root (cfo-skill-stack/DOCTRINE.md): a condensed version of 60 lines or fewer. It is written to be pasted into Claude project instructions or user preferences, and it is the text the hook injects.
3. **Always-on mechanism:**
   - (a) **A Claude Code plugin hook.** Add a SessionStart hook to the plugin that injects DOCTRINE.md into context:
     - put it in `.claude-plugin/` or `hooks/hooks.json`, whichever the current Claude Code plugin spec uses;
     - use `${CLAUDE_PLUGIN_ROOT}`;
     - check the spec at https://code.claude.com/docs/en/plugins-reference (or /hooks) if it is reachable;
     - keep the hook a trivial `cat`, with no network access.
   - (b) **cfo-router.** Add a mandatory step 0: apply cfo-operating-doctrine. Add the lens triggers.
   - (c) **client-context-setup.** If relevant, have it capture the inputs the lenses need: tax profile, pricing model, owners' objectives.
4. `resources/secret-cfo/LENS-SPEC.md`: the spec Phase 2 agents will follow to add a tailored "## Operating lens" section to every skill.
   - Placement: right after the purpose / "Produces" section.
   - Length: 4–7 bullets.
   - Content must be domain-specific, NOT boilerplate. Each bullet is a thinking move from the doctrine or Secret CFO, applied to that skill's decisions, with an anchor link where one exists.
   - Include a tax-lens bullet and a value / pricing bullet only where the skill makes or informs a strategic or commercial decision.
   - Add `cfo-operating-doctrine` to depends_on.
   - Keep each SKILL.md at 450 lines or fewer; move overflow to references/.
   - Give 3 worked examples:
     - one accounting skill, e.g. close-process-design;
     - one strategy skill, e.g. holdco-capital-allocation;
     - one pricing skill, e.g. value-pricing-and-packaging.
   - Apply those 3 yourself as the reference implementations.
5. Add `cfo-operating-doctrine` to CATALOG.md dept 0 and to the router.

## Constraints
- Run `python3 scripts/lint_skills.py` and `python3 scripts/check_canonical_facts.py`. Both must pass.
- Do not touch rates-2026.md files, legal figures, resources/tax-strategy-atlas/ or resources/pricing-research/; other agents are writing there.
- Do not run git.

## Report (under 250 words)
- The doctrine's sequence and lenses, in one line each.
- How the hook works, and the hook file path.
- The files changed.
- Anything in the Secret CFO material that conflicts with STANDARDS.md, and how you resolved it.
