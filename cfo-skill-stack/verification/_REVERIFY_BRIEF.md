# Re-verification brief (quote-backed)

Context: the sweep ledgers marked some lines VERIFIED, CORRECTED or CITE-FIXED without a primary-source quote. Some batch-3 cites were assigned by keyword rather than checked. The user's standard is: every legal claim is checked against the actual statute, regulation or official text. A citation from memory, or the mere fact that a citation exists, does not count.

Read verification/_VERIFY_BRIEF.md for the source hierarchy and cache paths. That includes the US Code cache in the scratchpad, eCFR via `curl --compressed`, the IRS Rev. Procs, the Federal Register API and the Delaware Code.

Input: verification/reverify-input-N.jsonl. Each row is a ledger entry; `_src` is its origin. For each row:
1. Open the skill line(s) in `locations` and identify every checkable legal assertion: number, date, threshold, rule or cite.
2. Fetch the primary text for the pinpoint cite. Use the cache first; fetch when the text is not cached.
3. Assign the outcome:
   - Assertion matches the text: VERIFIED, with `quote` = a verbatim excerpt of 40 words or fewer that proves it, and `primary_cite` = the exact pinpoint.
   - Assertion is wrong: fix the skill line in EVERY location (grep the whole skills/ tree for the same claim), then status CORRECTED with old/new and a quote.
   - Pinpoint is wrong but the substance is right: fix the cite, status CITE-FIXED, with a quote.
   - Line has no legal assertion (a heading, or pure process advice): status NO-ASSERTION, with a one-line note.
   - Primary text is unreachable (FASB, a state site, paid data): append ` [unverified at primary source: <reason>]` to the skill line, status UNVERIFIABLE.
4. Never mark VERIFIED without a non-empty verbatim quote.

Rules:
- Keep all identical copies of rates-2026.md identical. Check with: `md5sum skills/*/references/rates-2026.md`.
- Do not edit scripts. Do not run git.
- Edit only the specific lines. Do not restructure files.

Output: write verification/reverify-results-N.jsonl, one line per input row, with the same keys plus `_src`.

Finish:
- Run `python3 scripts/lint_skills.py` and `python3 scripts/check_canonical_facts.py`. Both must pass.
- Run a script that confirms every row has a result, and that every VERIFIED, CORRECTED or CITE-FIXED row has a non-empty quote.
- Report status counts and every CORRECTED item (old → new, cite), in under 250 words.

Work in chunks of about 25 rows, appending results to the output file after each chunk. If your context resets, resume from the last row written.
