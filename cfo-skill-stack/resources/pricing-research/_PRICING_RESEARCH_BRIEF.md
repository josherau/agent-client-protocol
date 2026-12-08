# Brief: pricing research corpus (AI / usage-based / platform + service, with healthcare)

Purpose: the user is a fractional CFO pricing a new AI service. They need to decide what is charged for the platform ("rails", infrastructure on every unit) vs the service ("reads", human or AI interpretation per unit), and they need world-class pricing judgement.

## Confidentiality
Never put client names, internal prices or volumes in any web query or request. Search generic topics only, e.g. "AI ECG interpretation pricing per read", "usage-based pricing platform fee".

## Deliverables (under resources/pricing-research/)
1. `ai-usage-pricing-literature.md`: what the best practitioners and researchers say, with sources (URL, author, date).
   - Value metric selection.
   - Hybrid platform fee + usage.
   - Credits / prepaid drawdown.
   - Outcome-based pricing: per resolution, per finding.
   - Seat to usage migration.
   - AI gross margin and inference cost-to-serve.
   - Price fences, good/better/best, minimum commits, overage, ramp deals.
   - Rate-card governance and no-discount policies.
   - Price as positioning ("$10 is nothing to us" signals under-pricing).
   - Two-sided / network ("interchange vs issuer") pricing.
   - Land-and-expand.
   - Willingness-to-pay research methods: Van Westendorp, Gabor-Granger, conjoint, MaxDiff.
   - Pricing pilots and A/B tests in B2B.
   - Price communication, and grandfathering.
   Cover Simon-Kucher, Ramanujam (Monetizing Innovation, Scaling Through Chaos), Kyle Poyar / OpenView / Growth Unhinged, Ibbaka, Bessemer, a16z, BCG, McKinsey (pricing; "1% price = x% profit"), Metronome/Orb/Stripe usage-pricing reports, the Professional Pricing Society, and Nagle (Strategy and Tactics of Pricing).
   Extract frameworks and decision rules, not marketing.
2. `healthcare-ai-pricing-and-reimbursement.md`:
   - **Fees and codes.** Medicare physician fee schedule for ECG CPT 93000/93005/93010, plus the AI-related codes: Category III codes for AI ECG analysis (identify the exact codes, e.g. 0764T/0765T, and their descriptors) and the autonomous-AI precedent 92229 (diabetic retinopathy). Give national payment amounts for CY2026 at a primary source where possible: Federal Register CY2026 PFS final rule addenda, or CMS PFS files. Note the conversion factor.
   - **AI payment policy.** CMS policy on paying for AI/SaaS (PFS and OPPS discussions), and NTAP for AI.
   - **Medicaid.** Florida Medicaid payment for ECG (if a primary fee schedule is reachable).
   - **Pricing models.** How AI-device companies price (per use, subscription, enterprise license, revenue share), and what is public on AI ECG vendors: Anumana, Eko, HeartSciences, Idoven / Philips, Cardiologs, AliveCor, Ultromics, iRhythm. Also teleradiology / tele-ECG overread market rates. Label secondary data as secondary, with dates.
   - **FDA.** How FDA status (510(k) / De Novo, autonomous vs assistive) affects pricing power and reimbursement.
3. `healthcare-pricing-legal-guardrails.md`: verify at PRIMARY sources (uscode cache, eCFR, Florida Statutes online if reachable; otherwise tag unverified):
   - **Anti-Kickback Statute** 42 USC 1320a-7b(b), and the safe harbors at 42 CFR 1001.952: equipment rental (c), personal services and management (d), and the value-based arrangements. Cover especially:
     - equipment supplied in exchange for a multi-year read contract;
     - free reads;
     - discounts, and the "free platform" problem.
   - **Fair market value and commercial reasonableness.**
   - **Stark** 42 USC 1395nn: applicability to diagnostic tests.
   - **Corporate practice of medicine / MSO–PC structures.** Florida, and fee-splitting at Fla. Stat. §458.331(1)(i).
   - **Beneficiary inducement CMP** 42 USC 1320a-7a(a)(5).
   - **Nonprofit related-party pricing.** IRC §4958 excess benefit transactions and the rebuttable presumption at Reg. §53.4958-6 (independent approval, comparability data, documentation); §501(c)(3) private benefit; Form 990 Schedule L.
   - **HIPAA business associate implications for pricing data.**
   For each: the rule, the pricing design implication, and a red-flag checklist.
4. `pricing-benchmarks-register.md`: every numeric benchmark you find, as a table:
   - metric, value, unit, period, source, date;
   - tier: PRIMARY / SECONDARY / VENDOR-CLAIM;
   - caveat.
5. `open-questions-for-ai-service-pricing.md`: the questions a 30-year healthcare/AI CFO would insist on answering before setting a rate card, grouped as:
   - cost-to-serve;
   - value / WTP by segment;
   - competition;
   - reimbursement;
   - legal;
   - contract structure;
   - governance.

## Rules
- Log legal and reimbursement claims to resources/pricing-research/_claims.jsonl with keys: claim, status, primary_cite, quote (≤40 words).
- Use the source hierarchy in /home/user/agent-client-protocol/cfo-skill-stack/verification/_VERIFY_BRIEF.md.
- Do not edit skills/ or scripts. Do not run git.
- Work in chunks and append, so a context reset can resume.
- Report in under 250 words:
  - files written;
  - the 10 most decision-relevant findings for platform-vs-service pricing of an AI diagnostic-read service;
  - which legal guardrails most constrain the design;
  - the VERIFIED/UNVERIFIABLE counts.
