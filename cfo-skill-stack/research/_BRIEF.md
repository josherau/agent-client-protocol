# Research brief (shared by all research agents)

Client: a US fractional CFO/COO serving multiple SMB / lower-middle-market clients (roughly $2M-$100M revenue, mixed entity types: C-corp, S-corp, LLC/partnership, multi-entity holdcos) and CEO of their own portfolio holdco. Output goes to boards, exec teams, investors, auditors.

Goal: build a Claude "skill stack" (SKILL.md files: YAML frontmatter name+description, then a procedural playbook) covering every CFO lever. Your job is RESEARCH for one domain: find the world's best, most specific, operationally precise processes, so the skill can encode them.

Research standards:
- Today is 2026-12-07. Tax/accounting law must be CURRENT. Verify post-2025 changes (One Big Beautiful Bill Act, signed July 4 2025: 100% bonus depreciation restored, domestic R&E expensing via new 174A, 199A permanence, SALT cap, QSBS 1202 expansion, etc.). Cite the source of each rule. Flag anything you could not verify.
- Prefer primary/authoritative sources: FASB ASC, IRS (irs.gov, IRC sections), AICPA, PCAOB, COSO, AFP (Association for Financial Professionals), APQC benchmarks, Big 4 / McKinsey / BCG / Simon-Kucher guides, well-regarded practitioners (e.g. CFO newsletters, Mostly Metrics, The CFO Show), textbooks (McKinsey Valuation, Damodaran, Bruner on M&A).
- Also scan GitHub (use `gh api -X GET search/repositories -f q='...'` and `search/code`) and skills.sh / tessl / skillsdirectory for existing Claude/agent skills in your domain; note what's good and what's missing. Read the best 2-4 SKILL.md files (gh api repos/OWNER/REPO/contents/PATH -q .content | base64 -d).
- Capture SPECIFICS: step sequences, checklists, decision rules, thresholds, formulas, benchmark numbers (with source + year), document templates, red flags, common mistakes, cadence (daily/weekly/monthly/quarterly/annual), inputs required, outputs produced, and who signs off.
- No generic best-practice fluff. If a point has no number, rule, or step attached, drop it.

Output: write ONE markdown file to the path given in your task. Structure:
1. Proposed skills for this domain (name in kebab-case, one-line purpose, trigger phrases) — be exhaustive but non-overlapping.
2. For EACH proposed skill: best-in-class process (numbered steps), decision rules/thresholds, formulas, benchmarks, deliverable format, red flags, data inputs, sources (URLs).
3. Existing skills/repos found (URL, what's worth borrowing, gaps).
4. Open questions / things you could not verify.
Aim for depth: 6,000-12,000 words. Return to the caller ONLY a 10-line summary (file path, skill list, top 3 insights). Do not paste the file content back.
