# Map brief: frameworks + integration extraction

Input: the issue notes listed in your batch file (`resources/secret-cfo/_work/batchN.txt`). They are files in `resources/secret-cfo/issues/`. Read every one in full.

Output 1, `_work/frameworks-N.md`: every distinct framework, model, checklist, decision rule, heuristic or rule of thumb in your batch.
- Merge duplicates within your batch.
- Format per entry, under `## <Theme>` headings, using exactly these themes:
  - CFO role & operating system
  - Strategy & capital allocation
  - Cash, liquidity & treasury
  - Forecasting & budgeting
  - Reporting, board & storytelling
  - Performance management & KPIs
  - Cost management & efficiency
  - Pricing, customers & revenue
  - Working capital
  - Financing & capital structure
  - M&A, PE & valuation
  - Accounting, close & controls
  - Crisis & turnaround
  - People, team & comp
  - AI, systems & data
  - Career & leadership
- Each entry looks like:
  `### <Framework name>`, then:
  - **What:** 1-3 sentences, restated in your own words.
  - **Numbers/thresholds:** keep every figure, its context and its currency; write "none" if there are none.
  - **When to use:** one line.
  - **Sources:** issue filenames.
  - **US note:** only if UK-specific.

Output 2, `_work/integration-N.md`, which proposes changes to the skill stack:
- A table: target skill folder (check that it exists with `ls /home/user/agent-client-protocol/cfo-skill-stack/skills`) | what to add (specific: a rule, a checklist item, a threshold, a red flag, a worked example) | source issues | value (H/M/L).
- A list of new-skill ideas his content supports that no existing skill covers, each with the evidence issues.
- Read the target SKILL.md before proposing, so you don't propose what's already there.

Rules: no copying of newsletter prose; restate it. Don't edit anything outside `_work/`. Don't run git.

Final reply: under 100 words. Give the counts of frameworks and of proposals.
