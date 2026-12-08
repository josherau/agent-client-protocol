---
name: cfo-benchmarking
description: >-
  Runs the strategic benchmarking program: what to benchmark (financial ratios, working capital days, finance-function
  cost and speed, pricing realization, labor cost, SaaS economics, valuation multiples), against whom (primary
  government sources first, licensed sources labeled, then the firm's own client book), what the gap is worth in USD
  (gap x base), and which lever skill closes it. advisory:benchmark retrieves and renders. Use for "how do we compare",
  "are our margins normal", "benchmark DSO", "what is the gap worth", "peer comparison", "industry ratios". Not for
  valuation models (lmm-valuation-and-normalization), SaaS cohort math (private-equity:unit-economics) or the HTML render
  itself (advisory:benchmark).
metadata:
  as_of: 2026-12-08
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, advisory:benchmark, advisory:dashboard, working-capital-diagnostic, gross-margin-bridge, lmm-valuation-and-normalization, private-equity:unit-economics, quality-of-earnings, accounting-foundation-setup, kpi-architecture]
  feeds: [reporting-package-system, working-capital-diagnostic, pricing-economics, price-increase-playbook, spend-and-vendor-optimization, headcount-cost-modeling, finance-org-design, board-pack-builder, strategic-plan-3yr]
---

# CFO Benchmarking

Produces the benchmarking program for a client: which metrics to benchmark, which source answers each one and at what vintage, the normalization that makes the client comparable, the quartile position, the USD value of each gap, and a ranked action plan that routes to the lever skills. Audience: owner/CEO and board (where to focus), lender or buyer (context), and the fractional CFO (the program). `advisory:benchmark` is the retrieval and rendering engine; this skill decides what is worth asking, enforces the source hierarchy and turns a gap into dollars and an owner.

Governing rule: **a benchmark is a sourced comparison, never an opinion.** Every external figure shows its source, scope and vintage on its face. No source produces a figure means the answer is "no citable comparison", never an estimate. Sources are never blended.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to benchmarking. Lenses firing by default: value, cash, people. No tax bullet: this skill compares and sizes gaps, it does not set a tax position.

- **Choose metrics by the lever the owner can pull this year.** A benchmark program of forty metrics is wallpaper; keep the few where a gap converts to a dollar value and a named owner, and park the rest in the radar. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#four-information-buckets-head-fingertips-radar-bin))
- **Label one-time cash releases apart from annual profit.** A days-working-capital gap releases cash once; a margin gap recurs every year. Show them in separate columns with the shape of the client's working capital next to the benchmark, since the median of a different shape misleads. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#marginal-working-capital-per-1-of-sales); [FW](../../resources/secret-cfo/FRAMEWORKS.md#five-working-capital-shapes))
- **Owner pay and cash basis are definition gaps, not performance gaps.** Normalize them first; a labor or margin gap sized on an unnormalized figure is a policy difference, and the plan should say so before anyone acts on it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#adjusted-ebitda-bridge-review-and-mfcf-build); [FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check))
- **Value lens: a margin gap is a diagnosis, not a price increase.** Decide whether the gap is price, mix, cost-to-serve or a deliberate premium strategy before routing to `price-increase-playbook`; a below-median margin on a differentiated offer may be the right answer, and blanket cuts destroy value. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium); [FW](../../resources/secret-cfo/FRAMEWORKS.md#value-leakage-case-against-blanket-cuts))
- **Fix the source hierarchy before reading the results.** Whoever picks the peer set or the tier can make a gap look larger or smaller; set the order of sources and the size band first, show every tier that has a figure, and name who asked for the comparison and what they hope it shows. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#intent-hierarchy-and-the-eight-political-faces); [FW](../../resources/secret-cfo/FRAMEWORKS.md#outside-in-company-analysis-10-k-method))

## When to use / when not

| Use | Route instead |
|---|---|
| "Are our margins / DSO / labor cost normal?" | Compare the business to its own history → `advisory:dashboard`, `advisory:flux` |
| Sizing what a gap to peers is worth in USD | Valuation models, comps, DCF → `financial-analysis:comps-analysis`, `financial-analysis:dcf-model` |
| Choosing which benchmarks matter for a board or lender conversation | Valuation multiples, normalization, add-back defense → `lmm-valuation-and-normalization` |
| Turning gaps into a prioritized plan | SaaS ARR, cohorts, LTV:CAC → `private-equity:unit-economics` |
| Annual refresh of the benchmark set | Rendering the HTML comparison → `advisory:benchmark` (then `advisory:brand`) |
| Finance-function cost and close speed | Close design → `close-process-design`; org design → `finance-org-design` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Client context: entity type, FYE, basis, NAICS if known, `CLIENT.md` | `client-context-setup` | Yes | STOP; run it. |
| Primary business description and TTM revenue (to resolve NAICS and size band) | Ledger, user | Yes | STOP. No classification means no peer group; do not use a looser one. |
| Closed financials TTM (P&L, balance sheet) on a stated basis | `close:close`, QBO / NetSuite / Xero | Yes | STOP and list missing months. |
| Basis of books (cash or accrual) and owner compensation paid, plus owner's role | Ledger, payroll (Gusto) | Yes for margin and labor metrics | Mark margin and labor comparisons "not normalized" and do not size them in USD. |
| One-time items with support | `quality-of-earnings` workpapers, GL | Optional | Compare unadjusted and label "not normalized for one-offs". |
| User-supplied benchmarks (lender sheet, trade survey, licensed RMA, BizMiner, Abrigo/Sageworks pages) | User | Optional | Skipped; say so. |
| Firm client book (anonymized peers by NAICS and band) | Firm data | Optional | Skipped silently below 5 comparable clients. |
| Lever baselines: DSO/DIO/DPO inputs, price realization, headcount and comp | Subledgers, `working-capital-diagnostic`, `headcount-cost-modeling` | For the metric benchmarked | Do not benchmark that metric. |

## Procedure

**Model routing:** Pulling client figures, computing ratios from the dictionary, fetching public tables and frames, calendarization and the label-coverage check are mechanical (script or Haiku writing to disk). Classification judgment, source selection, normalization decisions, quartile interpretation, gap sizing assumptions, prioritization and every recommendation are judgment (top model).

1. **Define the question.** State the decision the benchmark informs (price increase, working-capital program, hiring, lender discussion, sale readiness). Choose families from the table below; benchmark 5 to 8 metrics, not 40. *Check:* each metric names the decision it supports and the lever skill that acts on it.
2. **Resolve and confirm classification.** Map the business to a NAICS code (finest level the client's activity supports) and a size band by revenue or receipts. Play both back in one line and wait for confirmation, as `advisory:benchmark` requires. A business that does not classify cleanly (conglomerate, pre-revenue, hybrid models) stops here. *Check:* the confirmed code, its level (2 to 6 digits), the NAICS vintage in the source, and band appear on every output.
3. **Compute the client's metrics** from the closed books using one stated convention (ending vs average balances, day basis, TTM). Show operands. Where `advisory:dashboard` already computed a margin, take it, so one figure never reads two ways. *Check:* each metric's formula is on the page and re-derives from the TB within USD 1.
4. **Source by hierarchy, per metric** (below). Headline from the first tier that fits the client's industry and size; show every other tier that has a figure beside it, labeled. Record exact table name, publisher, tax year or period, access route and the date you accessed it. Fetch live; never recall a figure from memory. *Check:* every external value matches the citation grammar `value (source, scope, vintage)`; a bare figure fails the run.
5. **Normalize** the client to the benchmark's definition (below). *Check:* a normalization bridge lists each adjustment, amount, support and the resulting comparable metric; unsupported adjustments are excluded and flagged.
6. **Position in the distribution.** Use quartiles when the source gives a distribution (firm book at 5 or more clients, licensed sources that publish quartiles, a peer set computed from EDGAR frames with 5 or more filers). A government aggregate gives one ratio, not a distribution; report "above/below the industry aggregate", never a quartile. *Check:* positions use the metric's direction (lower is better for DSO, labor cost %, cost of finance).
7. **Size the gap in USD** with gap x base (Formulas). Size to the median by default and to the top quartile as a stretch where quartiles exist. Never add a one-time cash release to an annual profit gap. De-duplicate overlapping gaps (gross margin and labor in COGS). *Check:* each gap shows formula, operands, base period, basis and the target used.
8. **Prioritize** into an action plan: annual USD value (or cash release), confidence from source type, time to value, owner, and the lever skill. *Check:* top three gaps each have an owner, a first action within 30 days and a lever skill; gaps below the materiality line are listed, not planned.
9. **Interpret as a question, not a verdict.** A gap may be a strategy (premium pricing, owner-operator labor model), a measurement difference (cash vs accrual, owner pay) or a real inefficiency. Name the most likely non-performance explanation before recommending action. *Check:* each finding carries one "what would make this gap legitimate" test.
10. **Render and tie out.** Hand the reference set to `advisory:benchmark` (reference set carries primary, licensed and firm-book figures only; EDGAR peer figures stay in the standalone report as directional), then `advisory:brand` last. Run `deliverable-tieout-review` before a benchmark goes to a board, lender or buyer. *Check:* label coverage is 100%; verdict recorded.

### Benchmark families

| Family | Metrics | Sources (see register) | Lever / route |
|---|---|---|---|
| Financial ratios | Gross margin equivalent, operating and net margin equivalents, current ratio, quick ratio, debt to equity, interest burden, asset turnover | IRS SOI Pub 16 tables; QFR (larger corporations); AIES; EDGAR peers; licensed RMA, BizMiner, Abrigo/Sageworks | `gross-margin-bridge`, `pricing-economics`, `debt-financing-selector`, `cost-of-capital` |
| Working capital days | DSO, DIO, DPO, cash conversion cycle, working capital % revenue | SOI Table 5.1 balances and flows (year-end basis); EDGAR frames; QFR; licensed | `working-capital-diagnostic`, `ar-credit-collections`, `ap-terms-and-early-pay`, `inventory-optimization` |
| Finance function | Cost of finance % revenue, days to close, finance FTE per USD 100M revenue, post-close adjustments | No government source. Firm book; APQC, Hackett, Gartner are paywalled/licensed; existing labeled data in `close-process-design` and `finance-org-design` | `close-process-design`, `finance-org-design` |
| SaaS and unit economics | ARR growth, NRR, gross margin, CAC payback, LTV:CAC, Rule of 40 | Route the math to `private-equity:unit-economics`; peer data from EDGAR frames (public SaaS) labeled directional; licensed SaaS surveys if the user holds them | `private-equity:unit-economics`, `pricing-economics` |
| Pricing realization | Pocket price vs list, discount depth, price realization %, rate realization (services) | Firm book; user-supplied trade data; no government source | `pocket-price-waterfall`, `discount-governance-deal-desk`, `services-rate-card-realization`, `price-increase-playbook` |
| Labor cost and comp | Payroll % revenue, officer compensation, revenue per employee, wage by occupation and area | SOI salaries and wages and officer compensation lines; BLS OEWS wages [access route unverified]; BLS QCEW industry wages [access route unverified]; AIES payroll and employment | `headcount-cost-modeling`, `s-corp-owner-compensation`, `sales-comp-margin-design` |
| Valuation multiples | EV/EBITDA, EV/revenue, SDE multiples by size band | Not available from government aggregates. Route entirely to `lmm-valuation-and-normalization`; public multiples need market prices (outside this skill) | `lmm-valuation-and-normalization`, `financial-analysis:comps-analysis` |

### Source hierarchy

Primary sources first. Each metric gets a headline source from the first tier that fits its industry and size, and any other tier that has a figure appears beside it in its own labeled column, never averaged.

1. **Primary government and regulator data** (register in `references/source-register.md`): IRS SOI Pub 16 (tax-basis aggregates), Census AIES and QFR, SEC EDGAR XBRL (public peers, directional), BLS QCEW and OEWS and the Fed Small Business Credit Survey (both `[access route unverified]`). Each is cited by exact table name, publisher, tax year or period, and access date.
2. **Licensed sources** the firm holds: RMA eStatement Studies, BizMiner, Abrigo/Sageworks. Labeled "licensed" with edition and scope, kept inside the engagement, and used where primary data does not reach the client's NAICS level or size band.
3. **The firm's own client book:** same NAICS and band, anonymized, at least 5 comparable clients, medians and quartiles only, nothing reverse-readable, stale after one quarter. Often the sharpest peer set for a small business, and the only tier that yields quartiles from a government-free source.

A benchmark the user or a lender supplies (covenant sheet, trade survey) is its own labeled column, cited as printed with its edition and date; it is not re-ranked and not blended. `advisory:benchmark` retrieves in its own order (user-supplied, firm book, then public government data); because sources are shown side by side, that order changes the column order, not which sources are shown. Blogs, press articles and unnamed "industry data" are never cited.

### Normalization

| Item | Rule | Authority / skill |
|---|---|---|
| NAICS match | Match at the finest level the source carries; state the level. SOI Pub 16 reports industry by "minor industry"; in the TY2023 workbooks checked, the size tables (3.x) carry no industry split and the industry table (5.x) carries all sizes combined | Source note; confirm per release |
| Size band | Use the source's own band. SOI size tables use total assets (2.x) or business receipts (3.x); QFR covers manufacturers with domestic assets of at least USD 5M and other sectors at USD 50M or more | census.gov QFR About page |
| Cash vs accrual | Convert cash-basis client books to accrual before ratios; tax-return sources reflect each filer's tax method | `accounting-foundation-setup` (cash-to-accrual conversion) |
| Owner compensation | Replace owner pay with market compensation for the role. SOI separates "compensation of officers" from "salaries and wages"; compare total labor (both lines) | `s-corp-owner-compensation`, `quality-of-earnings` |
| One-offs | Remove only supported items (litigation, relocation, deal costs); unsupported items stay in | `quality-of-earnings` |
| Calendarization | Convert fiscal years to the source's calendar basis by summing closed months. Approximation when months are unavailable: CY = (m1 / 12) x FY(n) + (m2 / 12) x FY(n+1), with m1 + m2 = 12 | Seasonal businesses require months |
| Entity form | SOI corporate tables cover C and S corporations; partnerships and sole proprietors file differently. State the comparison set | IRS SOI |
| Period convention | Day counts use stated convention; SOI balances are year-end, flows annual, so DSO equivalent = trade receivables / business receipts x 365 | `working-capital-diagnostic` |

### Quartile positioning

| Direction | Top quartile | Second | Third | Bottom |
|---|---|---|---|---|
| Higher is better (gross margin, current ratio) | at or above P75 | median to P75 | P25 to median | below P25 |
| Lower is better (DSO, labor cost %, cost of finance) | at or below P25 | P25 to median | median to P75 | above P75 |

State the distribution's source, count (n), and vintage with each position. With fewer than 5 observations, do not state quartiles.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| NAICS or size band not confirmed | STOP; no pull |
| Fewer than 5 comparable firm-book clients | Firm-book source skipped silently; footnote only |
| Source is an aggregate (SOI, QFR) | Report above/below aggregate; no quartile |
| Distribution with n below 5 | No quartile; show the observations' range only if non-identifying |
| Two tiers return a figure for the same metric | Show side by side, each labeled; never average |
| Figure has no source or no vintage | Not shown; "no citable comparison available" |
| Client not normalized (owner pay, cash basis, one-offs) | Margin and labor gaps shown unsized; flag normalization as the first action |
| Gap below 0.5% of revenue (annual) or below 1 day on a working-capital day metric | List only; no action plan `[Est screen]` |
| Gap at or above 1.0% of revenue or at or above 10% of EBITDA | Priority A candidate; owner and 30-day first action |
| Public-company (EDGAR) peers used for a business below USD 100M revenue | Label "public-company peer set, directional"; never the headline benchmark |
| Source vintage older than the latest published | Refetch; state both only if the older one is deliberately used |
| Government table lag over 24 months | State the lag on the figure; do not describe it as current |
| Gap looks implausibly large (above 25% of revenue) | Treat as classification or normalization error until disproved |
| Benchmark to be sent to board, lender or buyer | `deliverable-tieout-review` mandatory |

## Formulas

- **Gap (pts)** for a margin or ratio: client - benchmark; sign by direction (favorable or unfavorable).
- **Annual profit value of a margin or cost-ratio gap** = |gap pts| / 100 x base revenue (TTM, normalized). Annual, recurring.
- **One-time cash release of a day-count gap** = days gap x daily flow. DSO: revenue / 365. DIO and DPO: COGS / 365. One-time; not additive to profit.
- **Annual carrying value of released cash** = cash released x client's marginal borrowing rate or yield (user-stated, `[Est]`).
- **Labor wage gap** = (client wage - benchmark wage) x hours per FTE x FTE count (hourly benchmarks from OEWS; annual wage = hourly x 2,080 for full time).
- **Value as % of EBITDA** = annual profit value / normalized TTM EBITDA.
- **Stretch value** = same formula using P75 (higher better) or P25 (lower better) as target.
- **Cost of finance %** = (finance payroll + software + outside accounting and audit) / TTM revenue.
- **SOI gross margin equivalent** = (business receipts - cost of goods sold) / business receipts, from the same table row group.
- **Calendarized year** = sum of 12 closed months ending on the source's period end; fallback weights above.
- **Priority score `[Est house convention]`** = annual USD value x confidence / months to value, with confidence 1.0 (distribution from n of 5 or more firm-book clients or a licensed source with quartiles), 0.7 (government aggregate), 0.5 (EDGAR public-peer, directional). Set with the owner; the score orders, it does not decide.

**Worked example** (all benchmark values are hypothetical inputs for the arithmetic, not published statistics; USD, TTM Q3 FY26, normalized, accrual) [Calc]:

| Metric | Client | Hypothetical median | Gap | Base | Value |
|---|---|---|---|---|---|
| Gross margin | 34.0% | 37.0% | 3.0 pts | revenue USD 12.0M | 0.030 x 12.0M = **USD 360,000 per year** |
| DSO | 58 days | 45 days | 13 days | revenue / 365 = USD 32,877 per day | 13 x 32,877 = **USD 427,397 one-time cash** |
| Cost of finance | 3.2% | 2.5% | 0.7 pts | revenue USD 12.0M | 0.007 x 12.0M = **USD 84,000 per year** |

Carrying value of the DSO release at a user-stated 8.0% rate `[Est]`: 427,397 x 0.08 = USD 34,192 per year. Normalized EBITDA USD 0.96M: gross margin gap = 360,000 / 960,000 = 37.5% of EBITDA; finance cost gap = 8.75%. Quartile example (hypothetical firm book, n = 7; P25 38, median 45, P75 54 days; lower is better): DSO 58 is above P75, so bottom quartile. Ranking: (1) gross margin, USD 360K per year, route `gross-margin-bridge` then `price-increase-playbook`; (2) DSO, USD 427K cash, `working-capital-diagnostic` and `ar-credit-collections`; (3) cost of finance, USD 84K per year, `finance-org-design`. The USD 360K and USD 84K add to USD 444K per year only if no overlap is found; the USD 427K cash is reported separately.

## Deliverable

1. **Verdict first:** `Benchmarked 6 metrics vs NAICS [code] at [level], USD 12.0M band. Largest gap: gross margin 3.0 pts below median, USD 360K per year (37.5% of EBITDA, TTM Q3 FY26, [Est] pending normalization sign-off). Sources: IRS SOI Pub 16 TY2023; firm book n = 7 (Q3 2026).`
2. **Classification and normalization bridge** (what was adjusted and what was not).
3. **Comparison table:** metric | client | each source in its own column headed with source, scope, vintage | position | direction. No blended column; `null` where a source had nothing.
4. **Gap sizing table:** formula, operands, base, target, annual vs one-time, USD, % EBITDA.
5. **Prioritized action plan:** gap, lever skill, owner, first action within 30 days, time to value, confidence by tier.
6. **Findings as questions**, at most five, each with the legitimate-gap test.
7. **Source log:** table name, publisher, URL, access date, vintage, access route status (`references/source-register.md`).
8. **Not checked:** metrics with no citable comparison; unverified access routes; unnormalized items.

Labeled `proposed`. External figures carry source and vintage on their face. House style applies.

## Red flags

- A benchmark with no source, no vintage, or a source named only as "industry data".
- An invented range, or a range recalled from memory and presented as sourced.
- Two sources averaged into one figure; a benchmark column whose header names no single source.
- A small business compared with public-company peers or large-corporation aggregates (QFR) without the label.
- Gross margin compared before owner compensation, cash-to-accrual and one-offs are normalized.
- A quartile claimed from an aggregate ratio.
- A tax-basis benchmark applied to book-basis margins without stating the basis.
- Stale vintage presented as current; gap sizes that add one-time cash to annual profit.
- A confident NAICS the user never confirmed.
- Firm-book figures from fewer than 5 clients, or any peer identifiable.
- Gaps summed across overlapping levers (price and gross margin).

## Common mistakes

- Benchmarking everything instead of the 5 to 8 metrics tied to a decision.
- Treating a gap as an inefficiency when it is a strategy (premium positioning, owner-operator model).
- Comparing DSO computed on ending balances to a benchmark on average balances, or mixing day bases.
- Using the top quartile as the target instead of the median.
- Reading SOI "salaries and wages" without the separate "compensation of officers" line.
- Using the latest data point without checking its release lag.
- Carrying an EDGAR public-peer figure into a reference set that other reports reuse.
- Forgetting that NAICS is being revised (a 2027 update is proposed), so a crosswalk is needed when vintages straddle versions.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Annual, within 60 days of the new SOI Pub 16 release and each January | Refresh sources and vintages; rerun the program | CFO |
| Quarterly | Refresh firm-book tier; refresh QFR or EDGAR figures used | Controller prepares; CFO reviews |
| Per decision (price move, WC program, hiring plan, lender or board meeting) | Targeted benchmark of the relevant family | CFO; owner approves actions |
| Before any external use | Label coverage and tie-out | Reviewer is not the preparer |
| On NAICS revision or client reclassification | Reconfirm classification and crosswalk | CFO |

## Sources

Accessed 2026-12-08 unless marked. Full register with tables, vintage and routes: `references/source-register.md`.

- IRS SOI, Corporation Income Tax Returns Complete Report (Publication 16): https://www.irs.gov/statistics/soi-tax-stats-corporation-income-tax-returns-complete-report-publication-16 (tax years 2014 to 2023 listed; TY2023 tables dated September 2026).
- IRS SOI, Corporation Source Book (Publication 1053): https://www.irs.gov/statistics/soi-tax-stats-corporation-source-book-publication-1053 (years 2000 to 2013 only; superseded for current years by Pub 16).
- Census Bureau, Quarterly Financial Report: https://www.census.gov/econ/qfr/ ; About: https://www.census.gov/econ/qfr/about.html ; Release schedule: https://www.census.gov/econ/qfr/release_schedule.html.
- Census Bureau, Annual Integrated Economic Survey: https://www.census.gov/programs-surveys/aies.html ; Annual Business Survey: https://www.census.gov/programs-surveys/abs.html.
- SEC EDGAR APIs (XBRL companyconcept, companyfacts, frames; 10 requests per second; declared User-Agent): https://www.sec.gov/search-filings/edgar-application-programming-interfaces .
- Federal Register, OMB Statistical Policy Directive No. 8, NAICS proposed updates for 2027 (2026-07-13), document 2026-14086: https://www.federalregister.gov/documents/2026/07/13/2026-14086/statistical-policy-directive-no-8-north-american-industry-classification-system-naics-request-for
- BLS QCEW and OEWS; Fed Small Business Credit Survey: names listed in the register, `[access route unverified]` (hosts blocked from the drafting environment).
- Licensed (not verified, labeled as licensed): RMA eStatement Studies, BizMiner, Abrigo/Sageworks.
- Method: `advisory:benchmark` provenance contract and citation grammar; `quality-of-earnings`, `s-corp-owner-compensation`, `working-capital-diagnostic` for normalization and day conventions.
