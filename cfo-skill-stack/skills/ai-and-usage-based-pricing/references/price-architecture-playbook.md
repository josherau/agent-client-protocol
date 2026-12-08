# Price architecture playbook (AI, platform, usage)

Contents: 1. Rails vs reads split · 2. Platform fee + usage · 3. Rails + service (interchange vs issuer) · 4. Credits · 5. Enterprise licence · 6. Outcome-based · 7. Automation-cannibalisation · 8. Price books vs discounts · 9. Contract term library.

Numbers marked SECONDARY come from `resources/pricing-research/pricing-benchmarks-register.md` (2026-12-08). They are context, not targets. Everything else is a rule or a hypothetical `[Est]`.

## 1. Rails vs reads split

| Question | Rails (platform) | Reads (service) |
|---|---|---|
| What cost does it carry? | Fixed per site: integration, uptime, security, monitoring, onboarding, compliance programme | Variable per unit: inference, human review, QA, support |
| What value does it deliver? | Capacity, connectivity, the always-on ability to send a unit | The delivered interpretation, decision or action |
| Metric | Site, device, environment, committed volume band | Delivered unit (read, resolution, document) |
| Payable at zero units? | Yes | No |
| Moves with automation? | Value grows (more AI on the rails) | Cost falls; price should hold |
| Floor | Fixed cost ÷ (1 − min rails CM%) | p90 variable ÷ (1 − min reads CM%) |

Test: if you cannot name the fixed cost the rails fee covers, there is no rails line, and you should use hybrid usage with a minimum commit instead.

## 2. Platform fee + usage (hybrid)

- **Use when** volume varies a lot between buyers and a predictable base matters to both sides. Hybrid is the most common AI model in the surveys: 56% of AI-company leaders (Stripe), and up from 27% to 41% in 12 months among 240+ B2B firms (Poyar 2025). Both SECONDARY.
- **Design.** Base fee sized so that a zero-usage customer still covers its allocated fixed cost. Usage priced at variable cost plus margin, with volume bands as a quantity fence. Optional included allowance: show it as units, never as "free".
- **Failure mode.** Pure usage without spend controls causes bill shock and renewal risk. Add spend alerts, caps or a committed band.

## 3. Rails + service ("interchange vs issuer")

- **Analogy.** A card network earns a small fee on every transaction for running the rails; the issuer earns on the relationship and the service. Two-sided market theory (Rochet and Tirole 2002) shows the optimal fee structure leans toward charging the less price-sensitive side and subsidising the side whose presence attracts the other.
- **Translation.** Rails = the integration and platform at each site, priced per site. Reads = interpretation per unit, priced on output. A clinician network, partner or OEM that supplies reads may be paid per read from the reads line (a wholesale read rate), so the platform keeps the rails margin.
- **Subsidy limit.** Pricing a side low is fine. Pricing it at zero, where that side bills a federal health programme or refers business, is the "free platform" problem → `healthcare-pricing-and-reimbursement`.
- **Use when** the AI share of the read will grow. AI value captured on the rails or platform line grows with automation, while the read price is fixed per output.

## 4. Credits (prepaid drawdown)

- **Use when** units come in different sizes: a standard unit = 1 credit, a complex unit = 3 credits. Credits pull cash forward and give one wallet across products. The HubSpot/PricingSaaS figure (+126% growth in credit models in 2025) is SECONDARY.
- **Design.** Publish a credit-to-unit table; fix the credit price per pack band; set expiry (12 months default `[Est]`); define rollover and top-up; set a breakage policy with a 606 note.
- **Failure mode.** Credits hide unit prices. That is useful for packaging, but harmful wherever a regulator or auditor needs per-unit FMV (healthcare). In those markets, publish the per-unit rate beside the credit table.

## 5. Enterprise licence

- **Use when** a large buyer with predictable volume wants budget certainty and procurement wants a cap.
- **Design.** Flat annual fee for a volume band (e.g. up to 50,000 units). True-up at the band rate when the band is breached, measured quarterly. Repricing clause tied to an inference-cost index or a date. Do not give "unlimited": unlimited use of a variable-cost product is an open-ended margin liability.

## 6. Outcome-based

- **Conditions (all required):** the outcome is defined in writing; measured from a log the seller cannot alter; attempts per success are stable and capped; the outcome is not a clinical finding or a referral.
- **Example (VENDOR-CLAIM):** Intercom Fin, USD 0.99 per resolved conversation. CRV's arithmetic (SECONDARY): about 45% gross margin at one attempt per success; two attempts can be underwater.
- **Prevalence:** outcome-based is the primary model at about 5% of firms today and expected at 25% by 2028 (Poyar 2025, SECONDARY). About 10% of AI meters are outcome-based (Bain, SECONDARY).
- **Healthcare:** never per positive finding. Price per completed read, whatever the result. Any outcome upside goes into a separate written arrangement that meets 42 CFR 1001.952(d)(2) → `healthcare-pricing-and-reimbursement`.

## 7. Automation-cannibalisation

The trap: a service line priced on labour (per human minute, per reviewer hour, or a human read with AI bundled free) loses revenue in proportion to automation. Buyers ask for the labour saving back, and the contract gives them the argument.

| Review rate | Labour-priced revenue per read (USD 4.00 per minute, 3 minutes) | Output-priced CM per read (USD 14.50 price) |
|---|---|---|
| 40% | 4.80 | 11.15 |
| 20% | 2.40 | 12.35 |
| 10% | 1.20 | 12.95 |
| 5% | 0.60 | 13.25 |

Hypothetical inputs from the SKILL.md worked example `[Calc]`. Moves: price on output; put the AI capability on the rails or platform line; sell human review as an optional premium tier; keep "efficiency pass-through" clauses out of the contract.

## 8. Price books vs discounts

| | Price book | Discount |
|---|---|---|
| Who sets it | CFO, published | Deal desk, per deal |
| Basis | Documented cost-to-serve or value difference by segment or channel | Negotiation |
| Applies to | Everyone who meets the eligibility rule | One customer |
| Duration | Until the book is revised | Expires at renewal |
| Reference-price risk | Contained by the eligibility rule | Leaks to the next customer |

Typical books: direct enterprise; small site (smaller rails tier); channel/OEM wholesale (end price × (1 − channel margin), with a resale floor); nonprofit or public sector (only where cost or value differs and the difference is documented).

## 9. Contract term library

- **Minimum commit:** "Customer commits to N units per month; shortfall billed at the committed rate monthly in arrears."
- **Ramp:** "Committed units: months 1-3: N1; months 4-6: N2; months 7-12: N3; list rate fixed for the term."
- **Overage:** "Units above commit billed at the committed rate (or the next band rate, whichever is higher)."
- **Escalator:** "Rates increase on each anniversary by the greater of X% and the CPI-U change, capped at Y%."
- **Repricing:** "If the published price of the model or compute input increases by more than Z% for more than 60 days, the parties will reset the read rate by the documented cost change on 30 days' notice."
- **Grandfathering:** "Current rates apply until the end of the current term; renewal at the then-current rate card."
- **Pilot:** "Term 90 days; rails fee USD A; reads at USD B; converts automatically to the 12-month agreement at rates C unless either party gives notice by day 75."
