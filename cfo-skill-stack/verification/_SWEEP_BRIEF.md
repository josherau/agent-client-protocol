# Sweep brief: close every remaining legal citation

Read `verification/_VERIFY_BRIEF.md` first. It sets the primary-source rules, where to find sources, and what counts as evidence. Those rules apply unchanged.

Your input is `verification/sweep-input-N.txt`. Each entry is two lines: the locations (file:line; …), then the line's text. These lines cite a law, regulation, IRS guidance, standard or rule, but carry no pinpoint cite or status tag. Line numbers may have shifted by a few lines; find each line by its text.

For EACH entry:
1. Decide whether it makes a checkable assertion: a rule, threshold, amount, date, effective date, or what a cited section says. A bare cross-reference with no assertion, such as "see §179 planning", still needs its cite to point to the right section; check that.
2. If a result for the same claim already exists in `verification/results-*.jsonl` (search by key words), reuse it: status DUPLICATE, plus the prior status.
3. Otherwise verify it at the primary source. Record VERIFIED, CORRECTED (fix the file), CITE-FIXED (fix the file) or UNVERIFIABLE (append ` [unverified at primary source: <reason>]` in the file).
4. Upgrade a vague cite to a pinpoint where you confirmed it, e.g. "§1202" → "IRC §1202(b)(1)". For VERIFIED lines, do not add bracket tags. The ledger is the record.
5. Apply the same fix at every location listed for the entry.

Write one JSON object per entry to `verification/sweep-results-N.jsonl`, with fields: locations, claim, status, primary_cite, quote (≤25 words), old, new, note.

Keep the shared `references/rates-2026.md` files identical where they are identical now. If you edit one, apply the identical edit to every copy with the same content: check with md5sum first. Don't edit `scripts/`. Don't run git. At the end, run `python3 scripts/lint_skills.py` and `python3 scripts/check_canonical_facts.py`. Both must pass.

Final reply: under 200 words. Give counts by status, plus every CORRECTED item on one line (old → new, cite).
