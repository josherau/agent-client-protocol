---
name: codex-review
description: Send the current implementation plan to OpenAI Codex CLI for iterative adversarial review. Claude revises, Codex re-reviews, until Codex returns VERDICT APPROVED (max 5 rounds). Use for plans touching auth, data models, concurrency, protocol/schema changes, or anything that takes days to implement. Skip for small fixes.
disable-model-invocation: true
---

# Codex Review: iterative plan review loop

Run an adversarial review loop between you (Claude) and the Codex CLI. Codex reads the codebase read-only, critiques the plan, and you revise until it approves.

## Prerequisites

- `codex` on PATH (`npm install -g @openai/codex`) and logged in. Check with `command -v codex`. If missing, stop and tell the user.
- A plan exists in this conversation (or the user passed one as an argument). If not, ask for it. Do not invent one.

## Procedure

1. **Setup.** Generate a run id: `RID=$(uuidgen 2>/dev/null || cat /proc/sys/kernel/random/uuid)`. Use `/tmp/claude-plan-$RID.md` for the plan and `/tmp/claude-review-$RID.txt` for Codex output. Never use `--last` for resume: it is not concurrency-safe.

2. **Round 1.** Write the full plan to the plan file. Run from the repo root:

   ```bash
   codex exec -m gpt-5.3-codex -s read-only \
     "$(cat <<'EOF'
   You are a senior reviewer. Review the implementation plan in /tmp/claude-plan-RID.md against this codebase (read-only; inspect files as needed).
   Look for: missing auth/authorization, schema or state conflicts, concurrency and atomicity gaps, broken shell/quoting, unspecified error handling, migration and compatibility risks, untestable steps, scope creep.
   For each issue give: severity (high/med/low), the plan section or file:line, and a concrete fix.
   Do not rewrite the plan. End with exactly one final line: `VERDICT: APPROVED` or `VERDICT: REVISE`.
   EOF
   )" 2>&1 | tee /tmp/claude-review-$RID.txt
   ```

   (Substitute the real run id for `RID` in the prompt.) Extract the session id from the output header: `grep -m1 -i 'session id' /tmp/claude-review-$RID.txt`. Keep it.

3. **Parse.** Take the last `VERDICT:` line. If absent, resume once asking Codex to restate its verdict in that format.

4. **If REVISE.** Address every finding: update the plan file. Where you disagree, say why in a short "Responses to review" section at the top of the plan rather than silently ignoring it. Then resume the same session (no `-o` on resume; capture stdout):

   ```bash
   codex exec resume <SESSION_ID> \
     "I revised the plan at /tmp/claude-plan-$RID.md. Verify each previous finding is actually fixed, flag anything newly broken, and end with exactly one line: VERDICT: APPROVED or VERDICT: REVISE." \
     2>&1 | tee -a /tmp/claude-review-$RID.txt
   ```

5. **Loop** steps 3-4 until `VERDICT: APPROVED` or 5 rounds. At the cap, stop and surface the unresolved items to the user instead of continuing.

6. **Finish.** Show the user: rounds used, issues found per round (table), the final plan, and any findings you rejected and why. Delete both temp files. Do not start implementing; wait for the user's go-ahead.

## Rules

- Codex runs read-only (`-s read-only`). Never change the sandbox flag.
- Do not weaken the plan to get approval; fix the issue or argue it.
- Pass the plan by file path, not inline, to avoid shell quoting damage.
- Each run uses its own UUID and explicit session id so parallel reviews do not collide.
