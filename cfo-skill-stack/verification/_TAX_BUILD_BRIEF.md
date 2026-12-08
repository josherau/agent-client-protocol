# Brief: build the new tax compliance & prep skills

Working directory: /home/user/agent-client-protocol/cfo-skill-stack. The user wants "tax" covered completely, not only strategy. The stack is being split into 4A Tax compliance & prep and 4B Tax strategy. You are building the missing 4A skills, plus one 4B skill.

## Format (mandatory)
- Copy the structure of an existing skill exactly. Read skills/year-end-tax-close/ and skills/payroll-tax-compliance/ first: frontmatter, metadata (as_of 2026-12, jurisdiction US, depends_on, feeds), section order, *Check:* lines, references/, evals/evals.json with 3 cases.
- SKILL.md must be 150–450 lines. Put long tables in references/.
- Show every figure with currency, units and period. Use USD.
- Do not duplicate existing skills. Grep skills/ first, then route to them (for example tax-compliance-calendar, year-end-tax-close, payroll-tax-compliance, s-corp-owner-compensation, qbi-199a-planning, ptet-salt-planning).

## Legal accuracy (mandatory, the user's top requirement)
- Read verification/_VERIFY_BRIEF.md for the primary-source hierarchy and the local cache:
  - US Code at release point 119-154, under the scratchpad src/usc/t26.
  - eCFR via `curl --compressed`.
  - IRS Rev. Proc. 2025-32 for 2026 inflation amounts.
  - The Federal Register API.
- Every due date, threshold, penalty amount, rate and form rule in the skill needs a pinpoint cite (IRC §, Treas. Reg. §, Rev. Proc. section, or the IRS form instructions for that year).
  - Check each one against the primary text before writing it.
  - IRS form instructions on irs.gov are acceptable primary sources for filing mechanics. Fetch the PDF from https://www.irs.gov/pub/irs-pdf/i<form>.pdf and save it under the scratchpad src/irs/.
- Watch for figures changed by P.L. 119-21 (OBBBA). Its text is at scratchpad/plaw119-21.html.
  - One example: the 1099-NEC/MISC reporting threshold changes for payments after 2025 (§6041(a) and §6041A as amended).
  - Verify every such change in the amended statute text. Do not rely on memory.
- If a figure cannot be reached at a primary source, either leave it out or tag it ` [unverified at primary source: <reason>]`.
- Log every legal claim to verification/taxbuild-results-<N>.jsonl with keys: skill, line_text, status, primary_cite, quote (≤40 verbatim words). Use the VERIFIED / UNVERIFIABLE statuses.
- A claim is VERIFIED only if it has a quote.

## Skills to build
N=1:
1. `business-return-prep-package`: the 1120 / 1120-S / 1065 prep workflow.
   - Trial balance to return mapping.
   - K-1 production and review: basis, at-risk, §465/§469 flags, 199A statements, K-2/K-3 applicability and the domestic filing exception.
   - Extensions: Form 7004, and §6081.
   - Corporate estimated tax: §6655, Form 2220.
   - Late-filing penalties: §6698 for partnerships, §6699 for S corporations, per-partner per-month amounts for 2026 returns from Rev. Proc. 2025-32.
   - CPA handoff and review checklist.
2. `information-returns-1099-w2`:
   - The 1099-NEC / MISC / INT / DIV / K / 1042-S decision tree and post-OBBBA thresholds.
   - W-9/TIN collection and backup withholding (§3406, at the rate set by the statute).
   - W-2/W-3 and the SSA deadline.
   - E-file mandate: 10 or more returns, Reg. §301.6011-2.
   - Penalties §6721/§6722, using the amounts for returns due in 2027 per Rev. Proc. 2025-32.
   - Corrections, and the safe harbor for de minimis errors under §6721(c)(3).
3. `owner-1040-integration`:
   - How the business flows to the owner's 1040: K-1 to Schedule E; SE tax vs S-corp; §1411 NIIT; Form 8995/8995-A; excess business loss §461(l).
   - Individual estimated tax §6654 safe harbors (100%/110%), and annualized installments.
   - Owner basis records.
   - The PTET credit on state returns, routed to ptet-salt-planning.
   - Year-end cash timing decisions.

N=2:
4. `property-tax-and-unclaimed-property`:
   - Business personal property tax: rendition/assessment workflow, appeals calendar, exemption thresholds by state as examples, tagged unverified unless a state statute is fetched.
   - Unclaimed property / escheat: dormancy periods, the holder report process, Delaware VDA/audit risk (12 Del. C. ch. 11, cite sections from the Delaware Code site), and the priority rules from Texas v. New Jersey (1965).
4. `international-tax-compliance-basics`:
   - Forms 5471 / 5472 / 8865 / 8858 / 926 triggers and penalties (§6038 USD 10,000; §6038A USD 25,000, as amended).
   - FBAR (31 USC 5314; 31 CFR 1010.350; USD 10,000 aggregate).
   - Withholding on payments to foreign persons (§1441/§1442, Forms W-8, 1042/1042-S).
   - §1446(f) on partnership interests.
   - A high-level GILTI/FDII post-OBBBA note: verify the renamed provisions and rates in the amended §250 / §951A text.
6. `tax-credits-and-incentives` (4B strategy):
   - The credit screen: WOTC §51 (verify current authorization status in the statute), §45S paid family leave (as amended by OBBBA), §45E startup plan credit (route to retirement-plan-tax-design), §41 (route to rd-expensing-and-credit), §45B FICA tip credit, energy credits still available post-OBBBA (§179D and §45L termination dates per OBBBA; verify), state/local incentives and clawback terms.
   - A capture workflow and documentation file.

## Finish
- Run `python3 scripts/lint_skills.py` and `python3 scripts/check_canonical_facts.py`. Both must pass.
- Do not edit CATALOG.md, cfo-router, scripts or any rates-2026.md file.
- Do not run git.
- Report in under 200 words: the skills built, their line counts, VERIFIED and UNVERIFIABLE counts, and any statutory change you found that contradicts common practice or an existing skill (name the skill and line).
