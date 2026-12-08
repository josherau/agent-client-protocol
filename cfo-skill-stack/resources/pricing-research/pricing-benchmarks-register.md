# Pricing benchmarks register

Compiled 2026-12-08; PFS, OPPS and Florida Medicaid rows upgraded to PRIMARY in a second pass the same day. Tier: PRIMARY (publisher's own document read), SECONDARY (aggregator/trade/search excerpt), VENDOR-CLAIM. "Excerpt" means seen in a web-search result, publisher page not fetched.

| Metric | Value | Unit | Period | Source | Date | Tier | Caveat |
|---|---|---|---|---|---|---|---|
| Medicare PFS conversion factor, non-qualifying APM (estimated) | 33.4009 | USD per RVU | CY2026 | 90 FR 49266, FR Doc 2025-19787 | 2025-11-05 | PRIMARY | Rule says "estimate"; corrections 2025-11-28 and 2026-03-12 not read; check CMS file |
| Medicare PFS conversion factor, qualifying APM (estimated) | 33.5675 | USD per RVU | CY2026 | same | 2025-11-05 | PRIMARY | same |
| Medicare PFS conversion factor, non-qualifying APM / qualifying APM | 32.6286 / 32.9548 | USD per RVU | CY2027 | 91 FR 70992, FR Doc 2026-22743, at 71653 | 2026-11-09 | PRIMARY | Estimated per rule; -2.31% vs 33.4009 non-qualifying |
| Medicare PFS conversion factor | 32.3465 | USD per RVU | CY2025 | same | 2025-11-05 | PRIMARY | single CF |
| CY2026 updates | 0.75 / 0.25 | % (qualifying / non-qualifying) plus 2.50% one-year increase | CY2026 | same | 2025-11-05 | PRIMARY | |
| Medicare national payment CPT 93000 (non-fac = fac RVU 0.46 x 33.4009) | 15.36 | USD | CY2026 | CMS RVU26A PPRRVU2026_Jan_nonQPP.csv (updated 12-29-2025) | 2025-12-29 | PRIMARY | Computed, GPCI 1.0; facility NA in file |
| Medicare national payment CPT 93000 (0.45 x 32.6286) | 14.68 | USD | CY2027 | CMS RVU27A PPRRVU2027_Jan.csv (released 2026-11-10); CF 91 FR 71653 | 2026-11-10 | PRIMARY | Computed, GPCI 1.0; nonqualifying CF; qualifying 32.9548 gives 14.83. CY2025 13.91 aggregator figure dropped |
| Medicare national payment CPT 93010 (0.25 x 33.4009 / 0.25 x 32.6286) | 8.35 / 8.16 | USD | CY2026 / CY2027 | RVU26A / RVU27A | 2025-12-29 / 2026-11-10 | PRIMARY | Same in facility and non-facility; supersedes FCAAP 7.05 (SECONDARY, not the national amount) |
| Medicare national payment CPT 93005 (0.21 x 33.4009 / 0.20 x 32.6286) | 7.01 / 6.53 | USD | CY2026 / CY2027 | RVU26A / RVU27A | 2025-12-29 / 2026-11-10 | PRIMARY | Facility NA in file; OPPS 93005 Q1 APC 5733 $60.27 (CY2026), $65.60 (CY2027) |
| OPPS payment 0764T/0765T, APC 5734, status S | 135.93 | USD | CY2026 | CMS OPPS Addendum B (2026 NFRM Addendum B.12.11.2025) | 2025-12-11 | PRIMARY | Supersedes 128.90 Viz.ai CY2025 vendor figure |
| OPPS payment 0764T/0765T, APC 1503, status O1 (SaMS) | 150.50 | USD | CY2027 | CMS-1850-FC Addendum B (2027 FR Addendum B.11.10.26); 91 FR 70284 | 2026-11-10 | PRIMARY | Min. copayment 30.10; comment indicator CH |
| OPPS APC 5734 rate (0962T, CY2027) | 149.81 | USD | CY2027 | CMS Addendum B 2027 FR | 2026-11-10 | PRIMARY | APC 5734 was 135.93 in CY2026 |
| AliveCor Kardia 12L AI hospital-outpatient rate | 59.40 | USD | 2024-2026 | AliveCor press release | n/d | VENDOR-CLAIM | |
| Medicare 92229 national non-facility (1.40 x 33.4009 / 1.33 x 32.6286) | 46.76 / 43.40 | USD | CY2026 / CY2027 | RVU26A / RVU27A | 2025-12-29 / 2026-11-10 | PRIMARY | Facility NA in file; PE RVU 1.39 -> 1.32 |
| Medicare 92229 OPPS (APC 5733) | 57.12 | USD | CY2022 | OPPS 2022 per search excerpt | 2021 | SECONDARY | Historic |
| Medicare 92229 OPPS | 60.27 / 75.50 | USD | CY2026 (APC 5733, S) / CY2027 (APC 1502, O1) | CMS Addendum B | 2025-12-11 / 2026-11-10 | PRIMARY | SaMS designation in CY2027 |
| Florida Medicaid practitioner rate 93000 / 93005 / 93010 / 92229 (FSI) | 11.95 / 5.34 / 6.49 / 36.37 | USD | 2026 (eff. 2026-01-01) | AHCA 2026 Practitioner Fee Schedule.xlsx, Rule 59G-4.002 | 2026 | PRIMARY | FSI includes 4% increase for certain provider types; about 76-78% of CY2026 Medicare national non-facility (my arithmetic); pediatric add-ons apply |
| AI company use of hybrid pricing | 56 | % of respondents | 2025 | Stripe survey | n/d | SECONDARY | Vendor survey; n not captured |
| AI company use of pure usage pricing | 38 | % | 2025 | Stripe survey | n/d | SECONDARY | |
| Hybrid pricing prevalence | 27 to 41 | % of 240+ companies, 12 months | survey Apr-May 2025 | Poyar, 2025 State of B2B Monetization | 2025 | SECONDARY | Typical respondent $1-20M ARR |
| Seat-based pricing prevalence | 21 to 15 | % | same | same | 2025 | SECONDARY | |
| Flat-fee subscription prevalence | 29 to 22 | % | same | same | 2025 | SECONDARY | |
| Outcome-based primary model today / expected 2028 | 5 / 25 | % | same | same | 2025 | SECONDARY | |
| Credit models growth among top-500 AI/SaaS | 126 | % y/y | 2025 | PricingSaaS via HubSpot | 2025 | SECONDARY | Second-hand |
| Outcome-based share of AI/hybrid meters | ~10 | % | 2025 | Bain | 2025 | SECONDARY | Excerpt |
| Intercom Fin price per resolution | 0.99 (voice 1.99) | USD | 2026 | fin.ai/pricing | 2026 | VENDOR-CLAIM (publisher's own price) | Earlier $1.90 claim is a Sacra secondary |
| Gross margin at $0.99/outcome, 1 attempt/success | ~45 | % | n/d | CRV | n/d | SECONDARY | Illustrative arithmetic |
| AI company gross margin range | 50-60 | % | 2020; 2023 | a16z | 2020, 2023 | SECONDARY | Dated; inference cost falling |
| Classic SaaS gross margin | 60-80+ (a16z); 80-90 (Bessemer) | % | 2020; 2026 | a16z; Bessemer | | SECONDARY | |
| Revenue left unrealised by weak pricing process | 11-17 | % | 2025 | Simon-Kucher software study | 2025 | SECONDARY | Firm's own survey |
| SaaS firms using annual escalators | 35 | % | 2025 | Simon-Kucher | 2025 | SECONDARY | |
| Operating profit per 1% price increase | 8 (S&P 1500); 8.7 (Global 1200) | % | 2003; later | McKinsey | 2003 | SECONDARY | Assumes constant volume; not retrieved at mckinsey.com |
| Eko individual plan | 119.99 | USD per year | 2026 | ekohealth.com excerpt | 2026 | VENDOR-CLAIM | Consumer tier |
| PMcardio plan, 10 users / 1,000 ECGs per month | 2,610 | EUR per year | 2026 | powerfulmedical.com excerpt | 2026 | VENDOR-CLAIM | About EUR 0.22 per ECG at full quota (my arithmetic) |
| Remote ECG interpretation, UK | 3-195 (typ. 8-30 for cardiologist 12-lead) | GBP per report | 2018 | NICE MIB152 | 2018 | SECONDARY | UK, dated |
| Remote ECG report price quoted by AI vendor | up to 25 | GBP per report | 2023 | Powerful Medical | 2023 | VENDOR-CLAIM | Competitor framing |
| AliveCor cardiologist review | 12 | USD per read | ~2016 | MobiHealthNews | 2016 | SECONDARY | Consumer, dated |
| Assumed AI-ECG analysis cost in HTA model | 100 | USD per analysis | n/d | Singapore review PDF | n/d | SECONDARY | Model assumption |
| AKS penalty | 100,000 / 10 years | USD / years | statute | 42 USC 1320a-7b(b) | release pt 119-154 | PRIMARY | |
| AKS CMP | 100,000 per act + 3x remuneration | USD | statute | 42 USC 1320a-7a(a)(7) | release pt 119-154 | PRIMARY | Face amounts; inflation adjustments not checked |
| IRC 4958 taxes | 25 / 10 / 200 | % of excess benefit | statute | 26 USC 4958 | release pt 119-154 | PRIMARY | |
| 4958 small-org threshold | 1,000,000 | USD gross receipts | reg | 26 CFR 53.4958-6(c)(2)(ii) | eCFR 2026-12-01 | PRIMARY | Applies to compensation arrangements |
| 4958 documentation deadline | 60 | days | reg | 26 CFR 53.4958-6(c)(3)(ii) | eCFR 2026-12-01 | PRIMARY | |
| AKS equipment rental minimum term | 1 | year | reg | 42 CFR 1001.952(c)(4) | eCFR 2026-12-01 | PRIMARY | |
