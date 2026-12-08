# Rates, SBA rules and market ranges (swap each January and each October 1)

## Contents
1. Reference rates (as of 2026-12-07)
2. SBA 7(a) rule table (SOP 50 10 8 vs 8.1)
3. SBA fees and maximum rates
4. SBA combined limit
5. Leverage and pricing bands by size
6. Venture debt and RBF
7. Verification log

## 1. Reference rates (as of 2026-12-07)

| Item | Value | Status |
|---|---|---|
| Fed funds target range | 3.75-4.00% (held at FOMC 2026-10-28; raised 25 bps in Sept 2026) | [Data] federalreserve.gov press release 2026-10-28 |
| WSJ Prime | 7.00% (top of range + 3.00% convention); NerdWallet Nov 2026 also uses 7.00% | [Est] derived; confirm live on WSJ or Fed H.15 |
| SOFR / Term SOFR | Not retrieved. Overnight SOFR trades near the middle of the fed funds range | Not verified. Pull CME Term SOFR and the swap curve at runtime |
| Next FOMC | December 2026; Prime moves the next business day after a change | Re-pull before quoting |

Rule: every quote in a deliverable shows index, spread, all-in rate, and "as of" date. Never carry a rate from this file into a client document without the live pull.

## 2. SBA 7(a) rule table

| Topic | SOP 50 10 8 (eff. 2025-06-01; loans numbered before 2026-10-01) | SOP 50 10 8.1 (loans numbered on/after 2026-10-01) | Effective dates VERIFIED at sba.gov SOP 50 10 page: "Version 8" … "Effective: June 1, 2025"; "Version 8.1 with Technical Updates" … "Effective: October 1, 2026" (checked 2026-12-08)
|---|---|---|
| Source of authority | SOP 50 10 8; Procedural Notice 5000-872764 (Sept 2025) | Information Notice 5000-880695 (effective 2026-10-01, updated 2026-08-14) [V sba.gov listing] |
| Equity injection, change of ownership and startup | 10% of total project cost [V secondary: Live Oak, Whiteford, Chambers] | 10% for initial acquisitions, not reducible [secondary; read SOP] |
| Seller note as injection | Full standby for the life of the loan, subordinated, SBA Form 155 or lender equivalent; capped at 50% of the required injection [V secondary] | Same concept; cap shared with other "limited" sources (minority investors <20%, etc.) [secondary]; one source cites a USD 125K cap, unconfirmed |
| Seller note not on standby | Counts in debt service | Counts in debt service; 10-year max amortization [secondary] |
| DSCR | 1.15x minimum; projections could support [secondary] | 1.25x for initial acquisitions on historical or adjusted historical results; 1.15x for expansions [secondary] |
| Other 8.1 acquisition items | n/a | New Appendix 15; QoE for deals ≥USD 3M; debt capped at business value; no 7(a) Small for change of ownership; refinance seasoning 36 months vs 24 (sources differ) [secondary] |
| Ownership | 100% US citizen/LPR ownership required; 20%+ owners guarantee | Same [secondary] |
| Term | 10 yrs acquisition/working capital; 25 yrs with real estate | Same |
| Guaranty | 85% (≤USD 150K); 75% (>USD 150K); max guaranteed USD 3.75M on USD 5M | Same |
| Affiliation | 2023 final rule: affiliation and size standards matter for multi-business holdcos (Procedural Notice 5000-846607) | Same |

Status: SOP 50 10 8.1 text was not read (sba.gov document pages redirect to legacy.sba.gov, blocked by the egress proxy) [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, which the egress proxy blocks]. Treat every 8.1 and SOP 8 cell above (equity injection, seller-note cap, DSCR, Appendix 15, QoE threshold, seasoning, 10-year seller-note amortization) as `[Est]` until the SOP is read. Verified at primary source (eCFR, 13 CFR part 120, as of 2026-12-01): 20% owners generally must guarantee (§120.160(a)); max 7(a) loan USD 5,000,000 and aggregate SBA guaranty USD 3,750,000 per borrower and affiliates (§120.151); guaranty 85% for loans of USD 150,000 or less, 75% above (§120.210); max term 10 years unless real estate or long-lived equipment, 25 years cap (§120.212). The covenant-compliance-tracker sources note says to verify the SOP before quoting an SBA threshold; this file is the update: 1.15x vs 1.25x depends on loan-number date and transaction type.

## 3. SBA fees and maximum rates

Upfront guaranty fee, loans with maturity >12 months, applied to the guaranteed portion (FY2026, Information Notice 5000-872051, effective 2025-10-01 to 2026-09-30) [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, which the egress proxy blocks]. Statutory ceilings, verified at 15 U.S.C. §636(a)(18)(A): 2% (loans of USD 150,000 or less), 3% (USD 150,001-700,000), 3.5% (above USD 700,000) of the deferred participation share, plus 0.25% of any portion of the share above USD 1,000,000 (so 3.75% above USD 1M). The SBA-set annual schedule below is at or below those ceilings:

| Gross loan | Fee |
|---|---|
| ≤USD 150,000 | 2.0% |
| USD 150,001-700,000 | 3.0% |
| USD 700,001-5,000,000 | 3.5% of guaranteed portion up to USD 1M + 3.75% of guaranteed portion above USD 1M |
| Maturity ≤12 months | 0.25% |
| Manufacturers, loans ≤USD 950K | 0% (FY2026 waiver; news release 25-80) |

- Annual servicing fee: statutory ceiling 0.55% per year of the outstanding deferred participation share, set annually by SBA (15 U.S.C. §636(a)(23)(A)); the current-year rate and the no-pass-through rule are in SBA notices [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, which the egress proxy blocks].
- Loans approved within 90 days to the same borrower or affiliates aggregate for guaranty percentage and fee tier [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, which the egress proxy blocks].
- **As of 2026-12-07 the fiscal year is FY2027 (from 2026-10-01). The FY2027 fee notice was not retrieved. Treat the table above as the last verified schedule, mark `[Est]`, and pull the FY2027 information notice before quoting.**

Maximum variable rate (base rate + spread; base may be Prime, the Optional Peg Rate or an SBA-permitted alternative base rate) [Verified: 13 CFR 120.214(c)-(d), eCFR 2026-12-01; alternative base rates, final rule "7(a) Alternative Base Rate Options", Federal Register 2026-02-10, doc. 2026-02660]:

| Loan size | Max spread | At Prime 7.00% [Est] |
|---|---|---|
| ≤USD 50,000 | Prime + 6.5% | 13.50% |
| USD 50,001-250,000 | Prime + 6.0% | 13.00% |
| USD 250,001-350,000 | Prime + 4.5% | 11.50% |
| >USD 350,000 | Prime + 3.0% | 10.00% |

## 4. SBA combined limit

Policy Notice 5000-879058 (dated 2026-05-18, effective 2026-07-04): cumulative 7(a) + 504 up to USD 10M (7(a) ≤USD 5M plus 504 debenture ≤USD 5M). Applies to loans numbered on/after 2026-07-04 and covers affiliates [unverified at primary source: sba.gov SOP/notice pages redirect to legacy.sba.gov, which the egress proxy blocks]; the USD 10M combined figure appears in neither 13 CFR 120.151 nor 120.931 (eCFR 2026-12-01). Individual program caps verified: 7(a) USD 5,000,000 (13 CFR 120.151; 15 U.S.C. §636(a)(3)(A)); 504 USD 5,000,000, or USD 5,500,000 for small manufacturers and energy projects (13 CFR 120.931; 15 U.S.C. §696(2)(A)).

## 5. Leverage and pricing bands by size (practitioner, [Est])

| TTM EBITDA | Senior | Total | Instrument |
|---|---|---|---|
| <USD 3M | 2.0-3.0x | to ~3.5x | Bank / SBA / ABL |
| USD 3-10M | 2.5-3.5x | to 4.0x with sub/mezz | Bank + mezz |
| USD 10-25M | n/a | 3.5-4.5x | Unitranche |
| >USD 25M | n/a | 4.5-5.5x | Unitranche |

McKinsey reports private-credit average leverage of 4.9x EBITDA in 2025 (5.0x in 2024) [unverified at primary source: McKinsey report not retrieved]; that is upper-middle-market and must not be applied to LMM. GF Data LMM senior ~2x and total ~3x is unverified here.

Pricing `[Est]`: bank cash-flow loan SOFR+3.0-4.5%; unitranche SOFR+5.5-8.0% LMM; mezz 12-16% all-in; SBA see §3.

## 6. Venture debt and RBF

Not verified against a current lender survey. Search on 2026-12-07 returned: loan size 20-50% of the prior equity round (one lender guide), venture banks to ~USD 30M and private credit at USD 40M+ (2026 interview), term 24-48 months, interest 10-15% with ~2% closing fee in one table, >18% flagged as a red flag. No source confirmed Prime-plus pricing, warrant coverage or end-of-term fee levels. Keep research ranges as `[Est]`: Prime+2-6% with floor, warrants 5-15% of loan, end-of-term fee 4-8%, 6-12 months interest-only. Refresh with a lender survey or two live term sheets before client use.

## 7. Verification log

| Item | Result | Source | Date |
|---|---|---|---|
| SOP 50 10 8.1 effective date | 2026-10-01 for loans numbered on/after; VERIFIED at sba.gov SOP 50 10 page: "Version 8.1 with Technical Updates" … "Effective: October 1, 2026" | SBA Information Notice 5000-880695 | 2026-12-08 |
| SOP 8.1 DSCR 1.25x, injection, seller note | Secondary only | Lenders Cooperative, Piliero Mazza, others | 2026-12-07 |
| USD 10M combined limit | Unverified at primary source (notice not opened) | Policy Notice 5000-879058; SBA releases 26-52, 26-69 | 2026-12-08 |
| FY2026 fees | Statutory ceilings verified (15 U.S.C. §636(a)(18)); SBA-set schedule and FY2027 not retrieved | Info Notice 5000-872051 | 2026-12-08 |
| Max spreads | Verified at primary source | 13 CFR 120.214(d) (eCFR 2026-12-01) | 2026-12-08 |
| Prime / SOFR | Fed funds verified; Prime derived; SOFR not retrieved | Fed 2026-10-28 | 2026-12-07 |
| Venture debt terms | Not verified | n/a | 2026-12-07 |
