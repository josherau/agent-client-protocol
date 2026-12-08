# Clause library: escalators, CPI, surcharge and pass-through

Contents: escalator elements, CPI mechanics, tariff pass-through clause elements, notice mechanics, benchmarks table. Drafting aid only; contract language goes to `commercial-legal:review` and counsel.

## 1. Escalator / CPI clause elements

| Element | Options | Guidance |
|---|---|---|
| Index | CPI-U All Items, US city average (BLS; NSA series CUUR0000SA0 [unverified at primary source: bls.gov not reachable from this environment]), a PPI series, ECI for labor-heavy services | Match the index to the cost base. Verify the series code on bls.gov at signing. |
| Measurement window | 12 months ending a named month, or average of 3 months | Name the months; state which published value controls and that later revisions are ignored (CPI-U NSA is not revised). |
| Floor / cap | Floor 0-2%, cap 5-6% are common starting points `[Est]` | A floor protects the seller against deflation; a cap is the price of customer acceptance. |
| Effective date and notice | Anniversary, with 30-60 days written notice of the adjustment | State whether a missed notice waives the increase or carries it forward. |
| Compounding | Compounds on the adjusted price vs on the original | Say so; a silent clause is read against the drafter. |
| Termination right | Customer may terminate if adjustment > X% | If offered, cap exposure by pairing with a minimum term. |
| Carry-forward | Unused cap room carries to next year | Rarely given; price it. |

Formula: New price = Base × (1 + clamp(CPI_t ÷ CPI_base − 1, floor, cap)).

## 2. Tariff / duty pass-through clause elements

| Element | Guidance |
|---|---|
| Trigger | Change in duty, tariff or tax on the goods after the quote or contract date, by HTS code and country of origin; state the baseline rate at signing. |
| Mechanism | Per-unit surcharge equal to actual incremental duty paid, or a % of invoice; itemized as a separate line. |
| Evidence | Seller provides entry summaries (CBP Form 7501 or broker statement) on request, redacted. |
| Cap and shared band | Cap the pass-through, or split increases above a threshold (for example 50/50 above X%). A shared band is easier to enforce. |
| Reduction and refund | Surcharge falls when duty falls; refunds of duties paid are shared or credited. State the rule before it is needed. |
| Review and sunset | Review every 90 days; sunset at 12 months unless renewed or rolled into base price. |
| Who bears it | The contract must say which party bears duty. A price "inclusive of all costs" generally leaves the seller bearing it (Eversheds Sutherland). |
| Force majeure | Do not rely on force majeure for cost increases; most clauses require impossibility, not hardship (Foley, FAQ Mar 2025). Verify per contract. |

## 3. Notice mechanics

Delivery per the notice clause (certified mail, courier, named email); calendar the clock from deemed receipt; keep proof. Auto-renew windows commonly 30-90 days: a notice that misses the window defers the increase a full term.

## 4. Starting-range table (all `[Est]` unless a source is shown)

| Item | Range | Source / status |
|---|---|---|
| B2B services and distribution inflation increase | 3-8% | Practitioner heuristic |
| Value step-up, under-priced segments | 8-15% | Practitioner heuristic |
| SaaS average annual increase | 8-12% | Monetizely 2025 (103 companies, vendor blog; unverified primary) |
| SaaS median YoY | 7.8% | Stripo 2026 (secondary, loose sourcing) |
| Buyers seeing a renewal increase | 79% | Zylo 2026 SaaS Management Index (frequency only) |
| Added churn, 5% increase | ~0-3% | OpenView ranges via secondary blogs; verify |
| Added churn, 30%+ increase | ~10-25% | same |
