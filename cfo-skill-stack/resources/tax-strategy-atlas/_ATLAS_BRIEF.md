# Brief: tax strategy atlas (IRC building blocks + strategy literature)

Goal (user's words): "From the IRS code, identify what all of the different things are, whether it's the Augusta Rule, Section 179, or everything else that tax strategies are built on", plus "the tax strategies in the literature for mitigation, planning and structuring that businesses should be aware of and leveraging". It must be exhaustive, US federal-first, current as of Dec 2026 (post-OBBBA, P.L. 119-21), and legally exact.

## Source rules (mandatory)
- Read /home/user/agent-client-protocol/cfo-skill-stack/verification/_VERIFY_BRIEF.md for the source hierarchy and the local cache:
  - US Code at release point 119-154, under scratchpad src/usc/t26.
  - P.L. 119-21 text.
  - eCFR, fetched with `curl --compressed`.
  - Rev. Proc. 2025-32 for 2026 amounts.
  - The Federal Register API.
  - irs.gov pages and PDFs, which are primary for IRS positions: notices, Dirty Dozen lists, listed-transaction lists.
- Every figure, threshold, phase-out, date and rule needs a pinpoint cite. Check it in the primary text before writing it.
  - A claim is VERIFIED only with a verbatim quote of 40 words or fewer.
  - Otherwise tag the claim ` [unverified at primary source: <reason>]`.
- Case law: give the citation. Mark it unverified unless you fetched the opinion text (ustaxcourt.gov and courtlistener.com are allowed if reachable).
- Secondary literature can establish only that a strategy exists or is commonly marketed. It can never establish a figure. Sources: AICPA Tax Adviser, Journal of Accountancy, Big 4 and law-firm OBBBA summaries, IRS publications.
- Log every legal claim to resources/tax-strategy-atlas/_work/claims-<N>.jsonl with keys: entry, claim, status, primary_cite, quote.
- Never put client names or the user's details into any web request.

## Output (your domain only)
Write resources/tax-strategy-atlas/<file>.md. For each code provision or strategy, write one entry:

```
### <Plain name> — IRC §x (e.g. "Augusta Rule — §280A(g)")
- What it does (1–2 lines) | Who can use it (entity types: C, S, partnership, sole prop, individual)
- 2026 limits / rates / phase-outs with cites
- Mechanics & required elections/forms/deadlines
- Worked example in USD showing tax saved (state the assumed marginal rate)
- Substantiation file (what an examiner asks for)
- Risk tier: CORE (routine, statute-explicit) | PLANNING (legitimate, needs facts and documentation) | AGGRESSIVE (litigated or contested positions) | AVOID (listed transaction, transaction of interest, Dirty Dozen, or abusive)
- IRS position / key cases / traps (e.g. Augusta in S corps → Sinopoli, T.C. Memo. 2023-105)
- Interactions (what it turns off or changes elsewhere) | OBBBA change, if any
- Stack skill that executes it (grep skills/ for the right one; write "gap" if none)
```

## Domain split
N=1 → file `building-blocks-operations-comp.md`. Cover:
- Deductions & timing: §162, §263(a) repair/de minimis/BOC regs, §179, §168(k), cost segregation (§168, Rev. Proc. 87-56 class lives), §280F, vehicles over 6,000 lb, §274 meals/entertainment, §280A(c) home office, §280A(g) Augusta, accountable plans §62(c), §461(h) recurring item, §404(a)(5) and the 2½-month bonus rule, §451(c) advance payments, §448(c) small-business exemptions (§263A/§471(c)/§460/cash method), §174A, §163(j), §172 NOL, §461(l), §469 (passive, real-estate professional, the short-term-rental 7-day rule under Reg. §1.469-1T(e)(3)(ii)(A)), §1411, §199A, §164(b)(6) and PTET (Notice 2020-75), §1402 / §3121 reasonable compensation and S-corp distributions, family employment §3121(b)(3).
- Compensation & benefits: §105/§106, ICHRA/QSEHRA §9831(d), §125, §223 HSA, §127, §129, §132, §162(l), §401(k)/§402(g)/§415 2026 limits, §404 deduction limits, SEP/SIMPLE, cash balance/§412, §401(a)(17), §83/§83(b), §409A, §422/§423, §280G golden parachutes, §162(m), NQDC, split-dollar, the §45E startup credit.
- Credits: §41 and the §41(h) payroll offset, WOTC §51, §45S, §45B, §45F, surviving energy credits (§179D, §45L, §48E/§45Y post-OBBBA dates).

N=2 → file `building-blocks-capital-exit-wealth.md`. Cover:
- Capital & exit: §1202 and §1045, §1031, §1033, §453/§453A/§453B, the QOF regime §1400Z-1/-2 (OZ 2.0), §1221/§1231/§1245/§1250, §1244, §165(g), §121.
- Entity & structuring: §351, §368 reorganizations, §355, §338(h)(10)/§336(e)/§338(g), F-reorg (Rev. Rul. 2008-18), §1060/§197, partnerships §704(b)/(c), §707 disguised sales, §721/§731/§751, §743(b)/§754, profits interests (Rev. Proc. 93-27, 2001-43), §1061, §7704 PTP traps, management-company/entity stacking (§482, §269, assignment of income), §1239, §267.
- International: §250 FDDEI, §951A NCTI (post-OBBBA names and rates), §245A, IC-DISC §§991-997, §59A BEAT, §864(c)(8).
- Wealth / estate / gift / charitable: §2010 basic exclusion (OBBBA), the §2503(b) annual exclusion, §2702 GRATs, IDGTs (§§671-679), sales to IDGT, §7872 intra-family loans and AFRs, §2036/§2038 risk, valuation discounts and the §2704 status, §2032A, §6166, §664 CRT/CRUT/CRAT, §170 (OBBBA floors, contribution limits), DAFs §4966, private foundations §4940-4945, QCDs §408(d)(8), §529 (OBBBA changes), §530A Trump accounts if enacted (verify).
- Anti-abuse & AVOID list:
  - Economic substance §7701(o) and §6662(b)(6)/(i).
  - §6707A and the current listed transactions and transactions of interest: syndicated conservation easements (Notice 2017-10 and §170(h)(7)), micro-captives (final regs; check the Federal Register for T.D. numbers), Malta pension plans, monetized installment sales, and others on the irs.gov listed-transaction page.
  - The IRS Dirty Dozen (latest year), step transaction, substance over form.
  - ERC claims (closed).

## Also (both N)
Append a section "## Strategy literature map" to your file. List every named strategy practitioners market in your domain: "hire your kids", "Augusta rule", "cost seg + STR loophole", "QSBS stacking with non-grantor trusts", "PTET", "cash balance + 401(k) stack", "IC-DISC", "management company", "1031 into DST", "installment sale to IDGT", "GRAT rolling", "CRT for exit", "DAF bunching", "captive insurance", "conservation easement", "Opportunity Zone", and so on. For each:
- the code sections it rests on;
- the risk tier;
- one line on when it is worth it, with a USD materiality threshold labeled as an estimate.

## Process
- Work in chunks of about 10 entries.
- Append to the file after each chunk, so a context reset resumes cleanly.
- Do not edit skills/, scripts/ or CATALOG.md. Do not run git.
- Finish by reporting in under 200 words: entries written, VERIFIED/UNVERIFIABLE counts, the 5 most important OBBBA changes in your domain, and any existing skill line that contradicts the statute (file:line).
