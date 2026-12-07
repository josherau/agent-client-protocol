# Drafting brief (shared by all skill-drafting agents)

You are drafting production skills for a US fractional CFO/COO and holdco CEO. Their output reaches boards, lenders, investors, auditors and the IRS. The bar: a Big-4 senior manager or top-decile practitioner in the domain finds nothing generic.

## Read first (in this order)
1. `/home/user/agent-client-protocol/cfo-skill-stack/STANDARDS.md`. This is binding: required sections, house style, guardrails, file layout, evals.
2. `/home/user/agent-client-protocol/cfo-skill-stack/CATALOG.md`. Your skills' scope, what was merged into each, and the exact names of neighbor skills for routing. Use only names that appear in the catalog or in its "Routing to existing skills" table.
3. `/home/user/agent-client-protocol/cfo-skill-stack/skills/covenant-compliance-tracker/SKILL.md`. **The exemplar.** Match its density, specificity, worked example, decision ladder and deliverable format.
4. The research sections for your skills (paths given in your task). Read only the sections you need: use `grep -n '^##' file` and then `sed -n 'a,bp'`. Do not read whole 100KB files.

## For each skill you own
- Create `skills/<name>/SKILL.md` (150–450 lines), `skills/<name>/evals/evals.json` (3 scenarios with numeric answer keys where possible; at least 1 must test the "missing input → STOP" rule), and `skills/<name>/references/*.md` when the depth exceeds the 450-line budget. Typical reference files: law/rate tables (`rates-2026.md`), benchmark tables with source and year per row, templates, worked cases. Any reference over 100 lines starts with a table of contents.
- Frontmatter: `name` = folder name; `description` ≤1024 chars, third person, what + when (trigger phrases) + not-for (route to); `metadata` with as_of 2026-12-07, jurisdiction US, depends_on, feeds.
- Each procedure step: action, plus the specific rule/threshold/formula, plus the check that proves it was done. Name the authority (ASC paragraph, IRC section, Treas. Reg., Rev. Proc., AICPA standard, COSO principle, AFP, agreement clause).
- Include at least one **worked numeric example**, and verify its arithmetic yourself (run python if helpful).
- Include a **Model routing** line saying which steps are mechanical (Haiku/script) and which need judgment (top model).
- Never invent statistics. Every benchmark has source and year. If the research tags a figure `[?]`/`[U]`/unverified, either verify it with WebSearch or present it as `[Est]` / "verify current". For tax and law items, budget up to ~10 targeted WebSearch calls per agent to verify the most consequential unverified items (prefer irs.gov, fasb.org, sba.gov, state DOR sites, and Big-4 summaries). Record what you verified.
- Do not duplicate existing skills. Route to them by name (e.g. `cash-flow-model-builder`, `close:je`, `advisory:flux`, `private-equity:dd-checklist`).
- Guardrails: stage, never post, file, sign or pay. Missing input means STOP and list what is missing. Label everything proposed vs completed.

## Done means
Every skill folder exists with SKILL.md and evals. Then run this check and fix any failures:
```
cd /home/user/agent-client-protocol/cfo-skill-stack && python3 scripts/lint_skills.py <your skill names...>
```
Return to the caller ONLY: the skills written, line count of each, the items you verified via web (with source), and the items left as "verify current". Do not paste skill content back.
