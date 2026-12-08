# Healthcare AI pricing and reimbursement: ECG and AI-read services

Prepared 2026-12-08. Tiers: **PRIMARY** = read in the publisher's own document this session; **SECONDARY** = trade/aggregator/search excerpt; **VENDOR-CLAIM** = company statement. CMS (cms.gov), AMA, FDA, AHCA and Florida legislative hosts were NOT reachable from this sandbox, so code-level payment amounts could not be read at the CMS files. Federal Register and eCFR were reachable. Nothing below should be used in a rate decision without the CMS file check listed at the end.

## 1. Fees and codes

### 1.1 Medicare conversion factor (PRIMARY)
CY2026 PFS final rule, 90 FR 49266 (Nov. 5, 2025), FR Doc 2025-19787 (govinfo html: https://www.govinfo.gov/content/pkg/FR-2025-11-05/html/2025-19787.htm). Two conversion factors from 2026:
- Qualifying APM CF estimated **$33.5675**; non-qualifying APM CF estimated **$33.4009**; CY2025 single CF was $32.3465. Updates: 0.75% (qualifying), 0.25% (non-qualifying), plus a one-year 2.50% statutory increase, plus budget-neutrality adjustment (+0.49% in the qualifying calc) (at pp. 49960-61).
- Corrections were published Nov. 28, 2025 (FR Doc 2025-21458) and Mar. 12, 2026 (FR Doc 2026-04797); not read, so the final CF should be re-checked against the CMS RVU26 files.
- The CY2027 PFS final rule is already out (FR Doc 2026-22743, Nov. 9, 2026). It governs payment from Jan. 1, 2027, so a rate card set now should be tested against CY2027, not only CY2026. Not read in this pass.

### 1.2 ECG codes 93000 / 93005 / 93010
- Descriptors (PRIMARY, CMS text in the CY2026 PFS rule PE-methodology section): 93010 = "Electrocardiogram, routine ECG with at least 12 leads; interpretation and report only"; 93000 = the global service "with interpretation and report". 93005 is the tracing-only (technical) component [descriptor from CPT, not quoted by CMS in the text read].
- **National payment amounts for CY2026: NOT obtained at primary source** (RVU26 files / Addendum B on cms.gov blocked; the Federal Register text does not tabulate code-level payment). Secondary data points, dated:
  - 93000 national amount $15.36 in 2026 (non-facility and facility), $13.91 in 2025: payerprice.com aggregator, https://payerprice.com/medicare-fee-schedule/codes/CPT/93000 (SECONDARY, accessed via search excerpt 2026-12-08).
  - 93010 $7.05 Medicare: FCAAP ECG reimbursement guide, https://www.fcaap.org/wp-content/uploads/2026/08/FCAAP-PPT-ECG-Reimbursement-Guide.pdf (SECONDARY; year basis not confirmed).
  - 93005 not found.
- Implication: the Medicare professional interpretation of a routine ECG is single-digit dollars. Any per-read price you charge for human interpretation sits against a payer ceiling of roughly $7 (93010, secondary) for the clinician who bills it, and a global of roughly $15. The CY2026 final rule applies an efficiency adjustment to work RVUs of non-time-based services (90 FR 49266, PFS section on efficiency adjustment); whether it touches 93010 and by how much was not checked.

### 1.3 AI-related codes
- **0764T / 0765T** (Category III, "assistive algorithmic electrocardiogram risk-based assessment for cardiac dysfunction"; 0764T is an add-on reported with 93000/93010 per concurrently performed tracing; 0765T for analysis of a previously recorded ECG): per the AAPC and Tempus coding guide excerpts; exact CPT descriptor text NOT read (AMA copyrighted, host unreachable). SECONDARY. Appendix S of CPT classifies them as "assistive" AI (SECONDARY, AMA page excerpt).
- OPPS placement: reported as APC 5734, status S, effective Jan. 1, 2025 (SECONDARY, search excerpt). A reported national rate of **$128.90** for these codes comes from a Viz.ai announcement relayed by Medical Economics, July 29, 2025 (VENDOR-CLAIM via trade press). APC 5734 rate for CY2026 in OPPS final rule text was reported as $135.93 for 3D-printing codes assigned to the same APC (SECONDARY; I did not find 0764T/0765T in the CY2026 OPPS or PFS final-rule text, grep count 0, so their payment is set in addenda/quarterly updates not in the preamble). Another vendor: AliveCor Kardia 12L AI received $59.40 hospital outpatient (VENDOR-CLAIM press release).
- **92229** (CPT descriptor, PRIMARY via CMS text): "Imaging of retina for detection or monitoring of disease; point-of-care autonomous analysis and report, unilateral or bilateral". Precedent history (SECONDARY): contractor-priced CY2021; CY2022 PFS national price by crosswalk to 92325 (a PE-only code); OPPS 2022 APC 5733, $57.12. CY2026 national non-facility reported ~$46.76 (payerprice aggregator and MedCity piece; SECONDARY, unverified at CMS file).
- Why it matters: the 92229 precedent is a *separately billable, autonomous, point-of-care* service with its own work-free payment. The 0764T add-on is *assistive* and paid on top of a physician-read ECG, so it is an add-on to the clinician, not a replacement for the read.

## 2. AI payment policy (PRIMARY)
- **PFS:** CMS says SaaS/AI "are not well accounted for in our PE methodology" because the practice-expense survey data predate such technologies; since Heartflow FFR-CT (CY2022 PFS final rule, 86 FR 65041) CMS has made "service-specific policies" to pay SaaS/AI in some cases; the CY2026 final rule contains a **comment solicitation** on how to pay for SaaS and AI under the PFS (90 FR 49266 at 49477-78). No general payment policy was adopted. CMS also notes it considers "most computer software and associated analysis and licensing fees" indirect costs tied to hardware (citing 83 FR 59557).
- **OPPS:** SaaS CPT add-on codes are assigned to the same APC and status indicator as the standalone SaaS code (SaaS add-on codes policy, 87 FR 72032-72033); CY2026 OPPS final (90 FR 53448, FR Doc 2025-20907) assigned several SaaS services to New Technology APCs, repeated a comment solicitation, and said it hopes to propose "a more stable payment method for SaaS technologies" in future rulemaking.
- **Forward look:** a trade piece says the CY2027 OPPS proposal would put dozens of software tools in a new payment category (SECONDARY, not verified). The CY2027 OPPS final rule is FR Doc 2026-22739 (Nov. 6, 2026); not read. **Action: read it before finalising any price that assumes OPPS add-on revenue.**
- **NTAP (inpatient):** statutory mechanism at 42 USC 1395ww(d)(5)(K)(i)-(ii): additional payment for a new medical service or technology when the DRG rate is inadequate, with 2-3 years of cost data, in an amount that "adequately reflects the estimated average cost". It applies to IPPS hospital discharges, not to outpatient or office ECG reads, so it is largely irrelevant to a routine ECG read service. Specific AI NTAP awards not researched.

## 3. Medicaid
- Florida Medicaid practitioner fee schedule (AHCA) lists an updated file effective Jan. 1, 2026, but the 93000/93010 line items were not reachable. Rule 59G-4.002 (Fla. Admin. Code) incorporates the schedules. Third-party estimate only: Florida Medicaid pays ~71-78% of Medicare non-facility for 93000, i.e. about $10.90-$13.10 (my arithmetic on a payerprice aggregator figure; SECONDARY, not a published rate). UNVERIFIED at primary source.

## 4. How AI-device companies price (all non-primary)
| Vendor | What is public | Tier | Date |
|---|---|---|---|
| Anumana | Subscription to institutions; says price set against value via reimbursement and reduced resource use; no public figures | SECONDARY (TCTMD) / VENDOR-CLAIM | 2023-2024 |
| Viz.ai (HCM ECG module) | Annual subscription; deployment financially supported by a pharma partner | SECONDARY (TCTMD) | 2023-2025 |
| Eko | Individual plans free and $119.99/yr; health-system plans "Contact Sales" | VENDOR (public pricing page excerpt) | 2026 |
| Powerful Medical (PMcardio) | Quota-based: e.g. 10 users, 1,000 ECGs/month, EUR 2,610/yr (about EUR 0.22 per ECG at full quota) | VENDOR (pricing page excerpt; my arithmetic) | 2026 |
| AliveCor Kardia 12L | CMS hospital-outpatient rate $59.40 announced; 39 FDA determinations (Jan. 2026) | VENDOR-CLAIM | 2026 |
| Cardiologs (Philips), Idoven, HeartSciences, Ultromics, iRhythm | No public per-use price found in this pass | n/a | n/a |
- Pattern: enterprise subscription or licence negotiated against value; per-ECG quotas only in small-practice plans; reimbursement codes used as the value anchor. Revenue share and per-use models are not evidenced in public sources found.
- Cost-effectiveness study assumption of US$100 per AI-ECG analysis (Singapore review PDF) is a modelling assumption, not a market price (SECONDARY).

## 5. Tele-ECG / overread market rates (SECONDARY, UK-heavy, dated)
- NICE Medtech innovation briefing MIB152 (2018): remote ECG interpretation services priced from about GBP 3 (technician report) to GBP 195 per report; 12-lead cardiologist reads roughly GBP 8-30. https://www.nice.org.uk/advice/mib152 . Dated 2018, UK, vendor-influenced.
- Powerful Medical marketing: GP practices pay "as much as GBP 25" per remote report (VENDOR-CLAIM, 2023).
- AliveCor cardiologist review $12 per read (consumer, ~2016 coverage; not representative).
- No current US institutional per-read benchmark found; get quotes from telecardiology groups.

## 6. FDA status and pricing power
- Pathways seen: Anumana low-EF algorithm cleared by 510(k) in Oct. 2023 (DI Cardiology); Viz.ai HCM module first ECG algorithm in a de novo (513(f)(2)) SaMD pathway (TCTMD). Both are positioned as clinician aids (assistive).
- Mechanism: a de novo creates a predicate and product code, which lets later entrants use 510(k); first-mover pricing power exists until clones clear. Autonomous (no clinician review) claims need stronger evidence and are the basis of the 92229 precedent (IDx-DR/LumineticsCore, de novo 2018 [KNOWLEDGE, not fetched]). Payment follows coding, not clearance: FDA status does not itself create payment (CPT/CMS do).
- Pricing implication: an assistive tool is priced as an add-on to a human read (codes 0764T style) and must be justified by workflow value; an autonomous tool can displace the clinician's work and charge a standalone fee, but shifts malpractice and liability onto the vendor. FDA documents themselves (accessdata.fda.gov) were not reachable.

## What to verify before using this file
1. CMS RVU26 files / PFS Addendum B for 93000, 93005, 93010 (national and Florida localities) and CY2027 equivalents.
2. OPPS Addendum B for 0764T/0765T for CY2026 and CY2027.
3. AHCA practitioner fee schedule (Jan. 1, 2026) 93000/93010.
4. AMA CPT descriptors for 0764T/0765T.
5. CY2027 PFS (2026-22743) and OPPS (2026-22739) final rules on SaaS/AI.
