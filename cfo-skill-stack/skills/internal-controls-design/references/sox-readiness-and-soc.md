# SOX-readiness path and SOC report reliance

## Contents
1. When SOX readiness applies
2. What applies after an IPO
3. Readiness roadmap
4. Deficiency classification
5. Readiness scoring and cost anchors
6. SOC report types and review procedure

## 1. When SOX readiness applies
IPO, reverse merger or SPAC within 12-36 months, or a PE exit to a public buyer. SOX is not mandatory for private companies; lender and PE "SOX-lite" is common.

## 2. What applies after an IPO [M, verify thresholds]
SOX 302/906: CEO and CFO certify each periodic report; disclosure controls effective from the first periodic report. SOX 404(a): newly public companies are exempt from management's ICFR report in the first annual report; required from the second. 404(b) auditor attestation only for accelerated and large accelerated filers; emerging growth companies (revenue below USD 1.235B, SEC adjusts) exempt up to 5 years; since the 2020 SEC amendments, smaller reporting companies with annual revenue below USD 100M and a public float below USD 700M are not accelerated filers. S-1 audit by a PCAOB-registered firm under PCAOB standards: 2 years (EGC) or 3 years. Audit committee of independent directors with a financial expert; whistleblower procedures (Rule 10A-3); internal audit function expected. Private-company exemptions (ASC 280 segments, 260 EPS, 820 detail, ASU 2024-03 expense disaggregation) disappear for a PBE. [unverified at primary source: fasb.org not reachable from this environment]

## 3. Readiness roadmap [H, from Big 4 IPO readiness playbooks]
| Phase | Months before IPO | Actions |
|---|---|---|
| Diagnose | −24 to −18 | GAAP gap assessment (PBE standards, segments, EPS, cheap stock, cut-off, 842, 326); PCAOB re-audit plan; hire controller/VP Finance/technical accounting/SEC reporting; select PCAOB-experienced auditor; ICFR scoping |
| Build | −18 to −12 | RCM for key processes; ITGC design; entity-level controls; close hardening (BD5-8); SOC reports from vendors; revenue memos; stock comp valuations; segment and EPS drafts; committee charters |
| Test | −12 to −6 | Dry-run SOX testing; remediate; classify deficiencies; SOX PMO; mock quarter close with disclosure committee; sub-certifications |
| Pre-file | −6 to 0 | Complete PCAOB audits; MD&A; S-1 financials; comfort-letter-ready numbers; remediate MWs |
| Public | 0 to +12 | Quarterly 302 cycles; 404(a) in the second annual report; internal audit plan |

## 4. Deficiency classification
Control deficiency; significant deficiency; material weakness (reasonable possibility that a material misstatement of annual or interim statements will not be prevented or detected timely). Evaluate likelihood, magnitude, compensating controls, aggregation. Indicators: fraud by senior management, restatement, auditor-found material misstatement not caught, ineffective audit-committee oversight. Frequent first-time MWs: insufficient US GAAP/SEC personnel, weak JE controls and segregation, ITGC (access, change), no formal close and review, revenue errors, equity and stock comp accounting.

## 5. Readiness scoring and cost anchors
Score 8 areas 0-3: finance organization, GAAP/SEC reporting, close, ICFR, ITGC, governance, audit readiness, systems (max 24). Cost anchors [H, ?]: first-year small-IPO 404 compliance USD 0.5-2M+ incremental; ongoing USD 0.5-1.5M a year. GRC and compliance tools: AuditBoard, Workiva, Diligent, Hyperproof; Vanta/Drata for SOC 2. Process: readiness score, gap list with owner, cost and timeline, hire plan (CFO, controller, SEC reporting, technical accounting, internal audit), tool plan, budget, board reporting monthly. Red flags: founders not separating personal expenses, undocumented related parties, naive revenue policy, multiple ERPs, spreadsheets without version control, past restatements. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]

## 6. SOC report types and review procedure
SOC 1 (SSAE 18, AT-C 320): controls relevant to user-entity ICFR (payroll, payments, billing, 3PL, fund admin, ERP hosting); Type 1 design at a date; Type 2 design and operating effectiveness over a period (6-12 months; first year can be 3-6). SOC 2: Trust Services Criteria (security mandatory; availability, processing integrity, confidentiality, privacy). SOC 3 public summary. Subservice organizations: carve-out vs inclusive. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
Per vendor, annually: (1) inventory vendors touching financial reporting or data and rank criticality; (2) obtain latest Type 2 and a bridge letter (NDA often); (3) check period vs your fiscal year (gap over 3 months needs bridge or alternate evidence), opinion type (qualified means controls did not operate), scope includes your system and locations, tests and exceptions with management responses, subservice handling, **complementary user entity controls (CUECs)** mapped to your controls (an unimplemented CUEC is your gap), auditor credibility; (4) conclude rely, partially rely (add controls), or do not rely (alternative procedures); (5) provide the auditor with SOC reports for key systems (SAS 145). Register columns: vendor, report type, period, opinion, exceptions, CUEC mapping status, conclusion, next review. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
Red flags: report period ended over 12 months ago; carve-out of a critical subservice; qualified opinion; CUECs ignored; Type 1 only for a critical vendor; "SOC 2" claimed on a website but no report. Cost anchors for a client SaaS selling to enterprise [H]: SOC 2 Type 1 readiness plus audit USD 15,000-40,000; Type 2 USD 25,000-80,000 a year; automation tools USD 10,000-30,000 a year; 3-6 months to the first Type 2 observation window. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
