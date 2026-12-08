# Reimbursement anchors, CY2026 and CY2027 (swap each January)

Contents: 1. Conversion factors · 2. PFS national amounts with calculation · 3. OPPS status and payment for ECG and AI codes · 4. Florida Medicaid 2026 · 5. Payment policy for AI/SaaS · 6. FDA classification · 7. Unverified items (do not use) · 8. Annual refresh.

Every figure is a VERIFIED row in `resources/pricing-research/_claims.jsonl` ("row N" = line N of that file), read at the publisher on 2026-12-08. Arithmetic marked `[Calc]` is ours. Verify current as of 2026-12-08: CMS final rules each November and correction notices can change these.

## 1. Conversion factors (PFS)

| Year | Non-qualifying APM CF | Qualifying APM CF | Cite |
|---|---|---|---|
| CY2025 | 32.3465 (single CF) | n/a | 90 FR 49266 (row 40) |
| CY2026 | 33.4009 | 33.5675 | 90 FR 49266 at 49960-61 (row 38) |
| CY2027 | 32.6286 | 32.9548 | 91 FR 70992 at 71653 (rows 51-52) |

CY2026 updates: 0.75% (qualifying) and 0.25% (non-qualifying), plus a one-year 2.50% statutory increase (row 39). CY2027 non-qualifying CF is a projected decrease of USD 0.77 (−2.31%) from USD 33.4009 (row 53).

## 2. PFS national amounts (GPCI 1.0, non-qualifying CF)

Source: CMS RVU26A PPRRVU2026_Jan_nonQPP.csv (updated 12-29-2025) and RVU27A PPRRVU2027_Jan.csv (released 11-10-2026).

| Code | Short descriptor (file) | Work | PE non-fac | MP | Total | CY2026 = total × 33.4009 | Total | CY2027 = total × 32.6286 | Rows |
|---|---|---|---|---|---|---|---|---|---|
| 93000 | Electrocardiogram complete | 0.17 | 0.27 / 0.26 | 0.02 | 0.46 | **15.36** | 0.45 | **14.68** | 54, 58 |
| 93005 | Electrocardiogram tracing | 0.00 | 0.20 / 0.19 | 0.01 | 0.21 | **7.01** | 0.20 | **6.53** | 55, 59 |
| 93010 | Electrocardiogram report | 0.17 | 0.07 | 0.01 | 0.25 | **8.35** | 0.25 | **8.16** | 56, 60 |
| 92229 | Img rta detc/mntr ds poc aly | 0.00 | 1.39 / 1.32 | 0.01 | 1.40 | **46.76** | 1.33 | **43.40** | 57, 61 |

`[Calc]` changes CY2026 → CY2027: 93000 −4.4%; 93005 −6.8%; 93010 −2.3%; 92229 −7.2%. 93005 + 93010 = 7.01 + 8.35 = 15.36 = 93000 (CY2026). 93010 facility total RVU equals non-facility (0.25) in the file (row 56 quote). The FCAAP figure of USD 7.05 for 93010 is not the CY2026 national amount (row 62). Qualifying-APM example `[Calc]`: 93000 CY2027 = 0.45 × 32.9548 = 14.83.

CMS descriptors: 93010 = "Electrocardiogram, routine ECG with at least 12 leads; interpretation and report only"; 93000 is the global service with interpretation and report (row 45). 92229 = "Imaging of retina for detection or monitoring of disease; point-of-care autonomous analysis and report, unilateral or bilateral" (row 44).

## 3. OPPS (hospital outpatient), national unadjusted

| Code | CY2026 status / APC / USD | CY2027 status / APC / USD | Rows |
|---|---|---|---|
| 0764T (AI ECG risk assessment, concurrent ECG) | S / 5734 / 135.93 | O1 / 1503 / 150.50 (min. copay 30.10) | 65, 63 |
| 0765T (AI ECG risk assessment, prior ECG) | S / 5734 / 135.93 | O1 / 1503 / 150.50 (min. copay 30.10) | 66, 64 |
| 92229 (autonomous retina AI) | S / 5733 / 60.27 | O1 / 1502 / 75.50 | 68, 67 |
| 93005 (tracing) | not in verified set | Q1 / 5733 / 65.60 | 69 |
| 93000, 93010 | not in verified set | M (not billable to MAC under OPPS) | 69 |

`[Calc]` 0764T/0765T +10.7%; 92229 +25.3%. 0764T descriptor as quoted by CMS: "Assistive algorithmic electrocardiogram risk-based assessment for cardiac dysfunction (e.g., low ejection fraction, pulmonary hypertension, hypertrophic cardiomyopathy); related to concurrently performed electrocardiogram" (row 73; AMA CPT book not read).

## 4. Florida Medicaid 2026 (effective 2026-01-01)

AHCA 2026 Practitioner Fee Schedule, FSI column (base rate including a 4% increase for certain provider types), row 82: 93000 USD 11.95; 93005 USD 5.34; 93010 USD 6.49; 92229 USD 36.37. No Facility, PCI or TCI amounts for these codes; no 0764T/0765T line. `[Calc]` as a share of CY2026 Medicare national: 77.8%, 76.2%, 77.7%, 77.8%. A 2027 schedule was not found as of 2026-12-08.

## 5. Payment policy for AI/SaaS

- PFS: CMS says SaaS/AI "are not well accounted for in our PE methodology", has made service-specific policies since CY2022, and solicited comment in CY2026; there is no general policy (row 42).
- OPPS: SaaS add-on codes are assigned to the same APC as the standalone code (87 FR 72032-72033), with a comment solicitation in CY2026 (row 43).
- CY2027 OPPS: new status indicator O1, "Software as a Medical Service, Paid under OPPS; separate APC payment" (row 70). SaMS services were moved to New Technology APCs, including 0764T, 0765T and 92229, and finalised without modification (row 71). CMS calls it "an interim first step to a broader payment policy for SaMS" (row 72).
- NTAP: inpatient add-on for new technology under 42 USC 1395ww(d)(5)(K) (row 48). Not relevant to office or outpatient ECG reads.

## 6. FDA classification (pricing power context)

- 21 CFR 886.1100 retinal diagnostic software device: Class II (row 83).
- 21 CFR 870.2380 cardiovascular machine learning-based notification software: Class II (row 84). Which cleared low-EF product sits under it was not confirmed.
- Payment follows coding, not clearance: FDA status does not itself create a payment.

## 7. Unverified items (do not use as figures)

- Whether 93000/93010 are on the CMS DHS code list (row 18).
- Specific AI-ECG 510(k) and De Novo DEN180001 listings (rows 85-86).
- PFS payment for 0764T/0765T: no verified row.
- Commercial payer rates, locality GPCIs, inflation-adjusted penalty amounts.
- Vendor rate claims (for example, a USD 59.40 hospital-outpatient figure): VENDOR-CLAIM only.

## 8. Annual refresh (each November-January)

1. Read the PFS final rule CF and the RVU file (Jan release) for each code; recompute the table.
2. Read OPPS Addendum B for each code; record status, APC and rate.
3. Read the state Medicaid fee schedule for each state sold into.
4. Log each figure to `_claims.jsonl` as VERIFIED with the quote, then update this file.
5. Reprice books whose anchor moved by more than 5% `[Est]`, at the contract repricing date.
