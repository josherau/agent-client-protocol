# Benchmark source register

## Contents
1. How to read this register
2. Primary government and regulator sources
3. Sources whose access route was not verified
4. Licensed sources
5. Firm client book rules
6. Metric-to-table map
7. Retrieval recipes
8. Citation grammar and examples
9. Access verification log (2026-12-08)
10. Vintage and lag summary

## 1. How to read this register

- Every row was checked against the official host on 2026-12-08 unless the row says `[access route unverified]`. Those hosts could not be reached from the drafting environment; the dataset names are stated from general knowledge and must be confirmed live before any figure is quoted.
- Lag is the gap between the period measured and the release observed. Re-measure at each use; the register is a starting point, and the live page controls.
- No figure from any source is stored in this file. Fetch live, stamp the vintage on the figure.
- Blogs and press restatements are never cited.

## 2. Primary government and regulator sources

### 2.1 IRS SOI, Corporation Income Tax Returns Complete Report (Publication 16)

| Field | Detail |
|---|---|
| Publisher | Internal Revenue Service, Statistics of Income (SOI) Division |
| Landing page | https://www.irs.gov/statistics/soi-tax-stats-corporation-income-tax-returns-complete-report-publication-16 |
| What it is | Aggregate statistics for corporation income tax returns, sorted by industry, size of total assets, and size of business receipts (page text) |
| Vintage observed | Tax years 2014 to 2023 listed; TY2023 workbook footnote reads "2023 Publication 16, September 2026". TY2024 not listed on 2026-12-08 |
| Lag | About 33 months from tax-year end (December 2023 to September 2026) |
| Access | Free XLSX per table, pattern `https://www.irs.gov/pub/irs-soi/{yy}co{nn}ccr.xlsx` (for example `23co51ccr.xlsx` is Table 5.1, TY2023; `23co31ccr.xlsx` is Table 3.1). Downloaded and read 2026-12-08 |
| Basis | Tax return data; sample-based estimates (coefficient-of-variation workbook `23co01cvccr.xlsx` accompanies Table 1); money amounts in thousands |
| Population | Active corporations (C and S); partnerships and sole proprietors are separate |
| Caveats | Aggregates, so a ratio is an aggregate-weighted figure, not a median and not a quartile. Industry is "minor industry" level. In the TY2023 workbooks read, Table 3.1 (size of business receipts) has no industry dimension and Table 5.1 (minor industry) combines all sizes. Size of total receipts is used instead of business receipts for Finance and Insurance and Management of Companies. Cells marked `d` are suppressed; `*` means use with caution (small sample) |

Tables most used:

| Table | Title (TY2023) | Classified by | Use |
|---|---|---|---|
| 1 | Returns of Active Corporations, Selected Income Statement, Balance Sheet, and Tax Items | Minor industry | Orientation; receipts, COGS, net income, total assets |
| 2.1 | Balance Sheet, Income Statement, and Selected Other Items | Size of total assets | Size effects, all industries |
| 3.1 | Selected Balance Sheet, Income Statement, and Tax Items | Size of business receipts | Size effects, all industries; bands include USD 1M under 5M |
| 3.3 | As 3.1, excluding 1120S, REIT, RIC | Size of business receipts | C-corporation-only size effects |
| 5.1 to 5.4 | Balance Sheet, Income Statement, Tax, and Selected Other Items | Minor industry | Core ratio source: cash, trade notes and accounts receivable, inventories, accounts payable, cost of goods sold, compensation of officers, salaries and wages, interest paid, total assets, net worth |
| 6.1 | Form 1120S balance sheet and income statement items | Major industry | S-corporation clients [unverified at primary source: IRS SOI table numbering not retrieved] |
| 12 | Form 1125-A, Cost of Goods Sold | Sector | COGS composition [unverified at primary source: IRS SOI table numbering not retrieved] |

### 2.2 IRS SOI, Corporation Source Book (Publication 1053)

| Field | Detail |
|---|---|
| Landing page | https://www.irs.gov/statistics/soi-tax-stats-corporation-source-book-publication-1053 |
| Status | Page states data are available for years 2000 to 2013; TY2014 offered only as a preliminary release of three all-industry tables. Not a source for current years |
| Use | Long historical trend only, labeled with its tax year; a current benchmark uses Pub 16 |
| Note | The older URL slug `soi-tax-stats-corporation-source-book-us-corporation-income-tax-returns` returns 404; use the slug above |

### 2.3 Census Bureau, Quarterly Financial Report (QFR)

| Field | Detail |
|---|---|
| Publisher | U.S. Census Bureau, Economic Indicators Division, Quarterly Financial Branch |
| Landing | https://www.census.gov/econ/qfr/ ; About: https://www.census.gov/econ/qfr/about.html ; current release: https://www.census.gov/econ/qfr/mmws/current/index.html ; schedule: https://www.census.gov/econ/qfr/release_schedule.html |
| What it is | Quarterly estimated income statements, retained earnings, balance sheets, and financial and operating ratios for U.S. corporations, since 1947; sample survey |
| Coverage (NAICS) | Mining 211-213; Manufacturing 311-316, 321-327, 331-337, 339; Wholesale 423-425; Retail 441, 444-445, 449, 455-459; Selected services 512-513, 516-519, 541 except 5411 |
| Scope thresholds | Manufacturing in scope at domestic assets of USD 5M or more; other sectors USD 50M or more |
| Vintage observed | Q3 2026 released 2026-12-07; Q4 2026 scheduled 2027-03-22 |
| Lag | About 75 days after Q1 to Q3; about 90 days after Q4 (About page) |
| Caveat | Large-corporation universe; not a small-business benchmark except for manufacturers at USD 5M+ assets. Seasonally adjusted and unadjusted tables differ; cite which |

### 2.4 Census Bureau, Annual Integrated Economic Survey (AIES)

| Field | Detail |
|---|---|
| Landing | https://www.census.gov/programs-surveys/aies.html |
| What it is | Replaced and integrated seven annual business surveys; page describes it as providing national and subnational data on business revenues, expenses, payroll and employment annually |
| Vintage observed | 2024 estimates referenced by a "2024 AIES Summary of Changes" dated 2026-09-03 |
| Lag | About 20 months from reference year-end `[Est from the dated summary; confirm in the data release]` |
| Status of detail | Tables and line items by NAICS and size were not enumerated in this session; confirm on the page's "View AIES Data" link before relying on any ratio |
| Use | Survey-based revenue, expense and payroll structure by industry, as a cross-check on SOI tax-basis aggregates |

### 2.5 Census Bureau, Annual Business Survey (ABS)

| Field | Detail |
|---|---|
| Landing | https://www.census.gov/programs-surveys/abs.html (page revised 2026-06-03) |
| What it is | Measures business owner demographics, research and development, innovation, and other topics; joint with the National Center for Science and Engineering Statistics (NSF); combined with the Business Enterprise R&D survey |
| Use | Context (owner demographics, innovation) only. It is not the source for margins or working-capital days |

### 2.6 SEC EDGAR XBRL APIs

| Field | Detail |
|---|---|
| Publisher | U.S. Securities and Exchange Commission |
| Documentation | https://www.sec.gov/search-filings/edgar-application-programming-interfaces |
| Endpoints | `https://data.sec.gov/api/xbrl/companyconcept/CIK##########/us-gaap/{Tag}.json`; `https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json`; `https://data.sec.gov/api/xbrl/frames/us-gaap/{Tag}/{Unit}/{Period}.json` |
| Frames period format | `CY####` annual (duration 365 days +/- 30), `CY####Q#` quarterly (91 +/- 30), `CY####Q#I` instantaneous (balance sheet) |
| Frames semantics | One fact per reporting entity, the last filed that most closely fits the calendar period; fiscal calendars differ, so reporting start and end dates vary within a frame |
| Access rules | No API key. Declare a User-Agent (company name and contact). Maximum 10 requests per second. Bulk ZIPs (`companyfacts.zip`) rebuilt nightly about 3:00 a.m. ET |
| Freshness | Updated as filings are disseminated (documentation: submissions API in under a second, XBRL APIs in under a minute typically) |
| Status in this session | Documentation page fetched; the `data.sec.gov` endpoints were not reachable from the drafting environment, so endpoint behavior is as documented, not exercised |
| Caveat | Public companies, larger than most private clients; peer set label "public-company peer set, directional". Tag names vary by filer (revenue may be `Revenues` or `RevenueFromContractWithCustomerExcludingAssessedTax`); `GrossProfit` is often absent and is derived from revenue less cost of revenue with operands shown |
| Peers | Select by SIC code (EDGAR predates NAICS); 5 to 10 peers minimum for a median or quartiles; one filer is an anecdote |

### 2.7 Federal Register, NAICS revision notice

| Field | Detail |
|---|---|
| Document | OMB, Statistical Policy Directive No. 8: North American Industry Classification System (NAICS), Request for Comments on Proposed Updates for 2027, published 2026-07-13, document 2026-14086 |
| URL | https://www.federalregister.gov/documents/2026/07/13/2026-14086/statistical-policy-directive-no-8-north-american-industry-classification-system-naics-request-for |
| Relevance | Proposed updates, not a final revision. Until final and adopted by the source, published data keep their existing NAICS vintage. Record the NAICS vintage in each source's notes and plan a crosswalk when vintages straddle versions |

## 3. Sources whose access route was not verified

`[access route unverified]`: the hosts returned a proxy block (HTTP 403 on CONNECT) from the drafting environment on 2026-12-08. Names are given for orientation. Confirm host, table names, release calendar and vintage on first live access.

| Source | Publisher | Intended use | Status |
|---|---|---|---|
| Quarterly Census of Employment and Wages (QCEW) | Bureau of Labor Statistics | Employment and wages by industry and geography; labor cost per employee context | `[access route unverified]` bls.gov/cew |
| Occupational Employment and Wage Statistics (OEWS) | Bureau of Labor Statistics | Wage estimates by occupation, area and industry for compensation benchmarks | `[access route unverified]` bls.gov/oes |
| Small Business Credit Survey (SBCS) | Federal Reserve Banks | Financing needs, credit access and applicant outcomes for small employer firms; financing-condition context, not financial ratios | `[access route unverified]` fedsmallbusiness.org |
| Census NAICS landing page | U.S. Census Bureau | NAICS code lookup | census.gov/naics returned HTTP 403 to a scripted client on 2026-12-08; use the NAICS manual PDF or the code shown in each source's own table |

Lag for these sources: `[Est, unverified]`. Do not state a lag until the release calendar is read.

## 4. Licensed sources

Label every figure "licensed". Record edition, scope (NAICS level, size bands, statement type) and the licence holder. Licensed data stays inside the engagement; never carry one client's licensed pull into another client's deliverable unless the licence permits.

| Source | Typical content (confirm against the edition held) | Handling |
|---|---|---|
| RMA eStatement Studies | Industry financial ratios by NAICS and size, typically with quartiles | Cite edition year and band; quartiles only if the edition publishes them |
| BizMiner | Industry financial profiles by NAICS and size | Cite report date and scope |
| Abrigo / Sageworks | Aggregated small-business financial data and peer ratios | Cite extract date and peer count |

None of these three was accessed or verified in this session.

## 5. Firm client book rules

- Same NAICS code and size band as the confirmed classification.
- At least 5 comparable clients; below 5, skip the source silently and footnote.
- Medians and quartiles only. A maximum is one client's number; never ship it.
- No peer named; no figure specific enough to identify a peer.
- Vintage = the period the peer figures were pulled for ("firm book, 7 comparable clients, Q3 2026"); stale after one quarter.
- Peers must use the same basis (accrual) and the same metric definitions from `kpi-architecture`.
- Where the connected system exposes only the current client, this source is unavailable.

## 6. Metric-to-table map

| Metric | SOI Pub 16 derivation (TY-level, year-end balances, annual flows) | Other primary source | Note |
|---|---|---|---|
| Gross margin equivalent | (business receipts - cost of goods sold) / business receipts, Table 5.1 | AIES; EDGAR (GrossProfit or revenue less CostOfRevenue) | Label as "equivalent"; COGS definition differs from book COGS |
| Net margin equivalent | net income / total receipts, Table 5.1 | QFR after-tax profit ratios (large) | Tax net income, pass-through distortion |
| Labor cost % | (salaries and wages + compensation of officers) / business receipts, Table 5.1 | AIES payroll | Excludes labor inside COGS; compare total labor |
| DSO equivalent | trade notes and accounts receivable / business receipts x 365, Table 5.1 | EDGAR frames (AccountsReceivableNetCurrent, instantaneous) | Year-end balance, so seasonal businesses distort |
| DIO equivalent | inventories / cost of goods sold x 365 | EDGAR frames (InventoryNet) | |
| DPO equivalent | accounts payable / cost of goods sold x 365 | EDGAR frames (AccountsPayableCurrent) | COGS excludes some purchases; label as equivalent |
| Current ratio | not directly in the lines read; use total current assets and liabilities only if the table carries them | QFR (large), EDGAR | Confirm rows in the table before use |
| Interest burden | interest paid / business receipts | EDGAR | |
| Wage by occupation | n/a | BLS OEWS `[access route unverified]` | Hourly x 2,080 for annual full time |
| Cost of finance, days to close, FTE ratios | n/a | None; firm book; licensed or members-only APQC and similar | See `close-process-design` and `finance-org-design` for labeled data and caveats |
| Pricing realization | n/a | None; firm book; user-supplied trade data | |
| Valuation multiples | n/a | Route to `lmm-valuation-and-normalization` | |

## 7. Retrieval recipes

### 7.1 SOI industry ratio (Table 5.1)

1. Confirm NAICS and the closest "minor industry" label in Table 5.1 (state the level used).
2. Download the workbook for the latest tax year listed on the Pub 16 page; record the workbook name and the "Publication 16, month year" footnote.
3. Read the row for the minor industry; take business receipts, COGS, salaries and wages, compensation of officers, trade notes and accounts receivable, inventories, accounts payable, interest paid (all in USD thousands). Check the asterisk flag and the CV workbook.
4. Compute the ratios with the formulas in section 6, showing operands.
5. Label: `29.0% gross margin equivalent (IRS SOI Pub 16 Table 5.1, [minor industry], all sizes, tax year 2023, tax basis)`. Percent shown here is a format example, not a statistic.
6. Size context: read Table 3.1 for the client's receipts band, all industries, and state that it is not industry-specific.

### 7.2 QFR (larger corporations)

1. Check scope: manufacturer with domestic assets of USD 5M or more, or other covered sector at USD 50M or more. If not in scope, do not use.
2. Open the current release page; use "QFR Financial Data Tables" or "Summary Data Tables"; record the quarter and release date.
3. Cite seasonally adjusted vs not adjusted.

### 7.3 EDGAR peer set

1. Choose SIC peers (5 to 10 filers, smallest in the industry preferred); list them.
2. For each: companyconcept or frames call with a declared User-Agent, at most 10 requests per second.
3. Derive ratios from reported tags and show operands; use `CY####` for flows and `CY####Q#I` for balances.
4. Report median and range with n. Label: `public-company peer set, directional`.

### 7.4 Firm book

1. Query clients with the same NAICS and band; count; if fewer than 5 stop.
2. Pull the same metric definitions; compute the median and quartiles; discard names.

## 8. Citation grammar and examples

Format: `{value} ({source}, {scope}, {vintage})`. Values below are placeholders showing the shape, not statistics.

| Source type | Example label |
|---|---|
| IRS SOI | `X% (IRS SOI Pub 16 Table 5.1, minor industry [name], all sizes, tax year 2023, tax basis)` |
| QFR | `X% (Census QFR, manufacturing, seasonally adjusted, Q3 2026, released 2026-12-07)` |
| EDGAR | `X% (SEC EDGAR XBRL, median of n public filers, SIC [code], CY2025, public-company peer set, directional)` |
| Licensed | `X% (RMA eStatement Studies, NAICS [code], [year] edition, licensed)` |
| Firm book | `X% (firm book, n comparable clients, [quarter])` |
| User-supplied | `X% (lender covenant sheet dated [date], user-supplied)` |
| No source | `no citable comparison available` |

## 9. Access verification log (2026-12-08)

| Host or URL | Result |
|---|---|
| www.irs.gov Pub 16 landing | HTTP 200; tax years 2014 to 2023 listed |
| www.irs.gov Source Book (old slug) | HTTP 404; corrected slug returns 200 |
| www.irs.gov `pub/irs-soi/23co31ccr.xlsx`, `23co51ccr.xlsx`, `23co01ccr.xlsx` | HTTP 200; workbooks read |
| www.census.gov QFR main, About, current release, release schedule | HTTP 200 |
| www.census.gov AIES, ABS | HTTP 200 |
| www.census.gov/naics | HTTP 403 to scripted client |
| www.sec.gov EDGAR APIs documentation | HTTP 403 without a declared User-Agent; HTTP 200 with one |
| data.sec.gov frames endpoint | No response through the proxy; not exercised |
| www.federalregister.gov API (NAICS notice search) | HTTP 200 |
| www.bls.gov, www.fedsmallbusiness.org | Proxy blocked (CONNECT 403); `[access route unverified]` |

## 10. Vintage and lag summary

| Source | Latest observed vintage | Observed or estimated lag |
|---|---|---|
| IRS SOI Pub 16 | TY2023, published September 2026 | About 33 months (observed) |
| Census QFR | Q3 2026, released 2026-12-07 | About 75 days (stated); 90 for Q4 |
| Census AIES | 2024 estimates, change summary 2026-09-03 | About 20 months `[Est]` |
| SEC EDGAR XBRL | Real time as filed | Filer-dependent; annual reports follow fiscal year-end |
| BLS QCEW, OEWS | Not read | `[Est, unverified]` |
| Fed SBCS | Not read | `[Est, unverified]` |
