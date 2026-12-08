# Cost of capital: input sources and verification status

## Contents
1. Input register
2. Size premium handling
3. Verification log
4. Tax parameters touching project cash flows

## 1. Input register

| Input | Primary source | Vintage rule | Status at 2026-12-07 |
|---|---|---|---|
| ERP 5.0% | Kroll recommended US ERP page | As of valuation date | Reaffirmed 2 Sep 2026; 5.0% since 5 Jun 2024 [unverified at primary source: kroll.com blocked automated access] |
| Normalized Rf | Kroll: higher of 3.5% or spot 20-yr | Valuation date | No 2026 change to 3.5% floor found [unverified at primary source: kroll.com blocked automated access] |
| Spot 20-yr Treasury | Treasury.gov daily par yield curve / FRED DGS20 | Valuation date | Pull live; not fetched here |
| Industry beta | Damodaran "Betas by Sector (US)" | January vintage | Pull live |
| Size premium | Kroll CRSP Deciles Size Study via Navigator | Annual | Not verified; `[Est]` 4–6% decile 10, 8–12% sub-decile 10z (research 04 §2.14 `[U]`) |
| SOFR / spread | Lender quote | Quote date | Pull live |
| LMM buyer IRR 20–30% levered, 12–18% unlevered | Practitioner range | n/a | `[Est]` |

## 2. Size premium handling
- Pick the decile from market value of common equity. Show the equity value and the decile boundary used.
- If Navigator access is absent: use the `[Est]` range, show WACC at the low and high end, and list "size premium not pulled" under Not checked.
- Do not mix a Kroll size premium with a Duff & Phelps legacy ERP of 5.5% without disclosing it. Premiums are conditional on the ERP they were measured against.

## 3. Verification log
- Kroll ERP and Rf: web search 2026-12-07 (kroll.com, bvresources.com articles dated Sep 2026). Result: not confirmed at the publisher (kroll.com blocked automated access).
- Constellation-style acquisition hurdles are not used as an input to this skill.

## 4. Tax parameters touching project cash flows
- Bonus depreciation 100% for qualified property acquired after 19 Jan 2025 (OBBBA, P.L. 119-21).
- §179: 2026 limit USD 2.56M, phase-out starts USD 4.09M (IRC §179(b)(1)-(2); Rev. Proc. 2025-32 §4.24, verified).
- §174A domestic R&E currently deductible for tax years beginning after 31 Dec 2024 (IRC §174A(a); OBBBA §70302).
- Check state decoupling from federal bonus before crediting the tax shield.
