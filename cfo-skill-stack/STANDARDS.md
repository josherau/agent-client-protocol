# CFO Skill Stack — Authoring Standard

Every skill in `skills/` follows this standard. Drafting agents and reviewers check against it.

## File layout

```
skills/<skill-name>/
  SKILL.md              # 150-450 lines (hard cap 500, per Anthropic guidance). The procedure.
  references/*.md       # Deep tables, law excerpts, templates, benchmarks, worked cases. ONE level deep.
                        # Any reference file >100 lines starts with a table of contents.
                        # Law/rate-dependent values live in references/rates-2026.md (swapped each January).
  evals/evals.json      # 3 scenarios minimum: {query, files, expected_behavior[], answer_key (numeric where possible)}
```

Per-client context: every skill first reads `clients/<client>/CLIENT.md` if present (entity type, tax classification,
fiscal year-end, accounting basis, systems, materiality, approvers, CoA mapping, lenders/covenants). If absent, ask the
≤5 intake questions the skill lists, then offer to create it. Client data never lives in this repo.

## Frontmatter

```yaml
---
name: kebab-case-name            # matches folder name
description: >-                  # 200-1024 chars (hard max 1024). Third person. Says WHAT it does, WHEN to use it
  (trigger phrases a CFO would actually type), and what it does NOT cover (route-to).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [skills it calls]   # including the user's existing skills
  feeds: [skills that consume its output]
---
```

Name rules (Anthropic): ≤64 chars, lowercase/digits/hyphens, never contains "anthropic" or "claude".

## Required SKILL.md sections (in this order)

1. **`# Title`** + one-paragraph purpose: the decision or deliverable this skill produces, and for whom (board, lender, auditor, CPA, exec team, buyer).
2. **`## When to use / when not`** — trigger phrases; adjacent skills to route to instead (use exact skill names from `CATALOG.md` or the user's existing skills).
3. **`## Inputs`** — table: input, source system (QBO, NetSuite, Xero, Mercury, Ramp, Gusto, Carta, bank, CRM, contracts), required/optional, what to do if missing. Rule: if a required input is missing, STOP and list what is missing. Never fill the gap with a plausible number.
4. **`## Procedure`** — numbered steps. Each step: action, the specific rule/threshold/formula, and the check that proves it was done. This is where the world-class process lives. Name the standard (ASC, IRC §, AICPA, COSO, AFP) the step rests on.
5. **`## Decision rules & thresholds`** — table of if/then rules with numbers (materiality, benchmarks, triggers). Every benchmark carries source + year.
6. **`## Formulas`** — every derived metric with its formula, so the output can show the calculation.
7. **`## Deliverable`** — the exact output format. Must follow House Style below.
8. **`## Red flags`** — specific, quantified where possible. What a skeptical auditor/buyer/IRS agent/board member would catch.
9. **`## Common mistakes`** — what practitioners get wrong.
10. **`## Cadence & ownership`** — when it runs (weekly/monthly/quarterly/annual/event) and who signs off.
11. **`## Sources`** — primary sources with URLs. Mark anything law-dependent with "verify current as of" date.

## House style (applies to every deliverable — non-negotiable)

- **Conclusion first.** Lead with the number and the driver. Support second, caveats last (one line if material).
- **Every figure carries currency, units, and period.** `USD 1.24M revenue, Q3 FY26` — never `1.24M`.
- **Show derived calculations** so the reader can check them.
- **Label provenance:** `[Data]` read from source, `[Calc]` derived, `[Est]` estimate with stated assumption. Estimates are always labeled.
- **Variance thinking:** what changed, by how much, why. Separate volume, price, mix, FX. Flag when a result comes from an accounting policy choice or timing effect vs underlying performance.
- **Tables** for >3 comparable figures.
- **No hedging** of a calculated figure. State it, then name the assumption it rests on.
- **Challenge the framing** when the data does not support the user's premise.
- **No** filler, praise, motivational framing, generic best-practice lists, or advisor disclaimers. Tax/legal positions: state the position, the authority, and the risk level (e.g. "should" / "more likely than not" / "substantial authority") — not a disclaimer.

## Cross-cutting guardrails (every skill inherits these)

Adopted from the OpenAI `accounting-workflows` skill (`research/benchmarks/`), which we beat on specificity but which has sound operating hygiene:

- **Authorization gate.** Never post entries, change live records, file returns, or initiate payments without explicit approval. Label every change as `proposed` or `completed`. Never describe a proposed change as done.
- **Missing ≠ zero.** A blank field is missing data. It is not a zero.
- **No plugs.** Never force a tie-out or reconciliation with an unsupported plug. Show the unreconciled difference with dates, amounts, and the next step.
- **Never over-allocate.** A payment, credit, or cost allocation never exceeds the available balance.
- **Validate the standard before calling something an error.** Cite the ASC, IRC section, or policy, and give both the observed and the expected value.
- **Finding record schema.** Every material finding carries: ID, severity rationale, reference (account/txn/doc/cell), observed vs expected treatment, evidence for both, quantified impact, proposed correction (JE/formula), owner, approval status.
- **Change log** for anything modified: timestamp + timezone, record ID, action, reason, prior state, new state, approval status.
- **Spreadsheet integrity.** Use formulas, not hardcoded totals. Preserve existing sheet structure. Recalculate and spot-check after edits.
- **Drill-down path.** Every aggregate figure traces to the underlying records.
- **Context per entity.** Do not assume a prior client's or prior period's workflow applies to a new entity or period. Re-confirm entity type, basis, framework, and jurisdiction.

## Quality bar

- A skill is not done unless a Big-4 senior manager in that domain would find nothing generic in it.
- Every procedure step must be specific enough that a competent staff accountant could execute it without asking a follow-up question.
- Law-dependent content (tax rates, thresholds, ASU effective dates) carries the year and source, and a "verify current" instruction for the executing agent.

## Model routing (credit conservation)

Each skill's procedure notes which steps are mechanical (data pulls, extraction, tagging, formatting → delegate to a Haiku subagent or a script) and which require judgment (synthesis, positions, recommendations → top model).
