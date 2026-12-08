---
name: saas-spend-audit
description: >-
  Audits software subscriptions: builds the SaaS register from AP, card, expense and SSO data, measures license
  utilization, finds shelfware, duplicate tools and shadow IT, sizes savings (rightsizing, consolidation, annual
  conversion, offboarding leaks), and builds the renewal calendar with notice-window alerts. Use when a user says
  "SaaS spend", "software audit", "shelfware", "unused licenses", "too many tools", "renewal calendar", "auto-renew",
  "AI tool sprawl", or "cut software costs". Not for contract legal terms (commercial-legal:saas-msa-review),
  non-software vendors (spend-and-vendor-optimization), or sales tax on SaaS (sales-use-tax-compliance).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, spend-and-vendor-optimization, commercial-legal:renewal-tracker, commercial-legal:saas-msa-review]
  feeds: [spend-and-vendor-optimization, annual-budget, zero-based-budget-review, finance-stack-selector, internal-controls-design, board-pack-builder]
---

# SaaS Spend Audit

Produces the SaaS register (every app, owner, cost, renewal date, notice period, licenses bought vs active), the rightsizing and consolidation recommendations in USD, the renewal calendar with alert dates, and the offboarding control. Audience: CFO, IT/ops head, department heads who own tools, and the auditor (hosting-arrangement costs, access control).

The governing principle: **measure utilization on active users in the last 60-90 days against licenses bought, then act before the notice window closes.** A saving found 30 days after an auto-renew is a saving for next year.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to SaaS spend. Lenses firing by default: cash, value (vendor pricing), people (app owners), risk. No tax bullet: the capitalization and prepaid hooks route to `technical-accounting-memo`.

- **Count only avoided spend as savings.** Removing 40 inactive seats at renewal is a saving; a negotiated uplift that stays below the vendor's ask is cost avoidance. Report the two lines separately against last year's actual invoice, never against list. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#savings-baseline-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#eight-moves-for-tech-and-ai-spend))
- **True-down rights set when the cash arrives.** Seats can usually be cut only at renewal, so a finding made today pays out up to a full contract year later; show the cash month for each action next to the annual saving, and weigh any annual-prepay discount against holding that cash. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#supplier-terms-and-ap-as-a-cash-symptom); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker))
- **Consolidation has downstream costs.** Cancelling a duplicate tool brings migration labor, export fees, broken integrations and, below a tier, the loss of single sign-on and audit logs; net those against the saving, and expect a cancelled tool to return as shadow IT on a card. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#scale-up-guardrails-and-the-purchase-order-firebreak))
- **Charge licenses to the owner's budget.** A department that loses the budget it does not use has no reason to release seats; allocate each app's cost to the named owner so utilization shows in their line, and have that owner sign the keep, downgrade or cancel decision at 90 days. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#owned-versus-on-loan-budgets-proper-zbb); [FW](../../resources/secret-cfo/FRAMEWORKS.md#local-versus-central-cost-accountability))
- **Put precision where the dollars and the notice date meet.** Rank apps by annual cost times days to the notice deadline and work the top of that list individually; the long tail is handled by an approval limit and card controls, not by one project per tool. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#leanest-effective-control-principles-over-rules); [FW](../../resources/secret-cfo/FRAMEWORKS.md#procure-to-pay-discipline))
- **Value lens: a multi-year discount is a one-way door.** A longer term buys a lower unit price but removes the option to cut seats if headcount falls or an AI tool replaces the app; take it only where usage has been stable, with true-down rights, an uplift cap and a termination path written in. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#ai-dark-debt-and-contract-flexibility); [FW](../../resources/secret-cfo/FRAMEWORKS.md#buying-professional-services-on-outcomes-not-hours))

## When to use / when not

| Use | Route instead |
|---|---|
| Software cost reduction; "what are we paying for?" | Non-software vendor categories → `spend-and-vendor-optimization` |
| Shelfware, duplicate tools, shadow IT, AI tool sprawl | Redlining the order form or MSA → `commercial-legal:saas-msa-review` |
| Renewal calendar with notice deadlines | Tracking renewals contractually across all vendors → `commercial-legal:renewal-tracker` |
| Offboarding license removal control | Access control and SoD design → `internal-controls-design` |
| Selecting the finance stack | `finance-stack-selector` |
| Sales/use tax on subscriptions | `sales-use-tax-compliance` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| 12 months of AP, card and expense lines for software vendors (software MCCs, e.g., 5734, 7372, 7379, plus known vendor names) | ERP/QBO, Ramp/Brex/Mercury, expense tool | Yes | STOP. |
| SSO/IdP app list and last-login by user (Okta, Google Workspace, Entra) | IdP admin export | Yes for utilization | Use per-app admin consoles; if none, flag utilization as "Not measured" and do not estimate waste. |
| Per-app admin exports: seats, assigned users, last active date | App admin consoles | Yes for top-20 apps by spend | List apps with no export; those get no waste claim. |
| Contracts/order forms: term, renewal date, notice days, auto-renew, uplift clause, price per seat | Contracts, `commercial-legal:renewal-tracker` | Yes | List vendors above USD 5K/yr with no contract on file. |
| HRIS roster with termination dates | Gusto, Rippling, HRIS | Yes for the offboarding test | STOP the offboarding test. |
| OAuth grants and browser-extension/app lists | IdP, Google Admin | Preferred | Shadow-IT count flagged as a floor. |
| App owner and business purpose | Department heads | Yes | Assign owner = approver of the last invoice; confirm. |

## Procedure

**Model routing:** Steps 1-3 (extraction, matching, utilization math) and step 8 (alert scheduling) are mechanical: Haiku subagent or script. Steps 4-7 and 9 (classification, consolidation choices, negotiation, recommendations) need the top model.

1. **Discover.** Union software lines from AP, card and expense with the IdP app list and OAuth grants. Normalize vendor names; dedupe by vendor. Build the register: app, vendor, owner, purpose, annual cost, billing cadence (monthly/annual), renewal date, notice period, auto-renew flag, licenses bought, active users at 30/60/90 days. *Check:* register total ties to software spend in the GL (account list stated) within 2%; unmatched lines listed.
2. **Match licenses to people.** For each app: assigned seats, active in the last 60-90 days (60 for daily-use tools, 90 for periodic tools such as BI and design), never-logged-in, inactive. *Check:* active + inactive + never = assigned; assigned ≤ bought.
3. **Compute waste:** Waste USD = (licenses bought − active last 60-90 days) × price per license (annualized). Do not claim waste on apps with no usage export (Inputs rule). *Check:* each line shows the usage date range and the export source.
4. **Classify** each app: essential; useful; duplicate (≥2 tools with the same function, e.g., three project-management apps); unused (zero logins 90 days); shadow IT (bought on a card without finance/IT approval). *Check:* every app has exactly one class.
5. **Rightsize and consolidate:** remove inactive users at the next permitted true-down date; downgrade tiers (paying enterprise tier for 5 users is a red flag); consolidate duplicates (net of migration and retraining one-time cost); convert monthly to annual where usage is stable (10-20% discount typical `[Est]`, but annual prepay reduces flexibility and creates a prepaid asset); push usage-based or pooled plans. *Check:* each saving shows the contractual date it can take effect (true-down dates are often renewal-only).
6. **Security and compliance screen** for shadow IT and AI tools: data classification, SOC 2 or equivalent, DPA, SSO support, training-on-customer-data terms. Route findings to `internal-controls-design`; do not block tools unilaterally. [unverified at primary source: AICPA standard text (aicpa-cima.com) not reachable from this environment]
7. **Negotiate renewals** (playbook in `spend-and-vendor-optimization` references): start 120 days before the notice deadline; target price, uplift cap ≤ CPI or 3-5%, true-down rights ±10-20%, co-terming, removal of auto-renew, multi-year only with termination rights. SaaS vendors discount most at their quarter- and year-end. Contract text → `commercial-legal:saas-msa-review`. *Check:* no renewal is signed inside the notice window without a logged decision.
8. **Renewal calendar** with alerts at 120/90/60 days before the notice deadline (not the renewal date); owner and decision recorded at 90 days. Approval rule: new SaaS above USD 2-5K/yr `[Est]` needs finance approval.
9. **Offboarding control.** HRIS termination triggers license removal within 5 business days; test: terminated employees with active licenses (count and USD). Quarterly access review for apps holding financial or customer data. *Check:* zero terminated users with active seats at test date, or the exceptions listed.
10. **Accounting hooks** (route to `technical-accounting-memo` where non-trivial): annual prepaid subscriptions amortize over the term; implementation costs of a cloud-computing service contract are capitalized and amortized under ASC 350-40 (ASU 2018-15) with the hosting fee presentation rules. Sales/use tax on SaaS is state-specific → `sales-use-tax-compliance`. Stage everything as `proposed`; cancel nothing without owner and approver sign-off. [unverified at primary source: fasb.org not reachable from this environment]

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Utilization < 70% of seats active in 90 days | Rightsize at next true-down date |
| Zero logins in 90 days | Cancel at the next exit window; confirm owner |
| ≥2 apps, same function | Consolidate; pick on utilization, integration and TCO |
| Renewal notice deadline inside 90 days | Decision meeting this month |
| Auto-renew with notice ≥60 days and no calendar entry | Emergency calendar entry; email vendor for written renewal terms |
| Uplift clause > 7% or uncapped | Negotiate a cap or move vendors |
| App bought on a card with no owner | Shadow IT; owner and security review within 30 days |
| Terminated employee with active seat | Remove now; count toward leak |
| SaaS spend > 3% of revenue for a non-software company `[Est]` | Full audit; board-level cost review |
| Annual conversion discount < 8% | Stay monthly unless cash and usage are stable |
| Vendor financial distress signals | No multi-year prepay |

Benchmarks in `references/saas-benchmarks.md` (Zylo 2025 and 2026 indices, with source, year and conflicts). Zylo samples are large enterprises: use the percentages for SMB, not the USD figures.

### Secret CFO playbook additions
- **AI consumption spend.** Seat utilisation no longer covers the cost: meter AI usage by employee, team, model and product; route tasks to the cheapest adequate model; set hard token limits; name one owner of total AI cost; capture benefits only when they show in the P&L (a 10% productivity gain is not one fewer head in ten). Agentic workflows can use 5-30x the tokens of simple prompts (Gartner, as cited). (Secret CFO playbook; see resources/secret-cfo/FRAMEWORKS.md#ai-economics-cost-buckets-moonshot-pot-token-spend)

## Formulas

- **License waste USD** = (licenses bought − active users in last 60-90 days) × annual price per license.
- **Utilization %** = active users ÷ licenses bought.
- **SaaS % of revenue** = annual SaaS spend ÷ annual revenue. **SaaS spend per employee** = annual SaaS spend ÷ FTEs.
- **Annual-conversion saving** = monthly-billed annual spend × discount % (prepay cash timing: the full year is paid up front; compute the cash cost at the cost of capital).
- **Consolidation saving (year 1)** = eliminated tool cost − one-time migration cost; year 2+ = eliminated tool cost.
- **Offboarding leak** = Σ(terminated users × seat price × months active after termination ÷ 12).

**Worked example** (USD/yr, FY26; total SaaS spend 600,000; revenue 30,000,000) [Calc]:

| Finding | Calculation | Annual saving |
|---|---|---|
| CRM: 150 seats, 108 active in 90 days, USD 1,200/seat | (150 − 108) × 1,200 | **50,400** |
| Design suite: 40 seats, 22 active, USD 600/seat | (40 − 22) × 600 | **10,800** |
| Duplicate PM tools B (USD 18,000) and C (USD 9,000); keep tool A | 18,000 + 9,000 (year-1 net of USD 6,000 migration = 21,000) | **27,000** run-rate |
| USD 60,000 billed monthly, stable use; annual-prepay discount 12% [Est] | 60,000 × 12% | **7,200** (annual prepay of USD 52,800 requires cash up front) |
| **Total run-rate** | 50,400 + 10,800 + 27,000 + 7,200 | **USD 95,400 = 15.9% of USD 600,000** |

SaaS spend = 600,000 ÷ 30,000,000 = 2.0% of revenue, inside the 1-3% non-software rule of thumb `[Est]`. The 15.9% first-pass saving sits inside the 10-20% first-pass target `[Est]`. Year-1 cash saving is USD 89,400 after the USD 6,000 migration cost.

## Deliverable

1. **Verdict line first:**
   > `SaaS spend USD 600K/yr (2.0% of USD 30.0M revenue). USD 95.4K/yr (15.9%) run-rate savings identified; USD 89.4K in year 1 after USD 6K migration. Next hard date: 120-day alert on the CRM renewal.`
2. **SaaS register** (live formulas): all fields in step 1, utilization %, class, owner.
3. **Savings table:** finding, USD, effective date (contract date), one-time cost, owner, status (proposed/approved/executed), evidence.
4. **Renewal calendar:** app, renewal date, notice deadline, alerts at 120/90/60, owner, decision, negotiation targets.
5. **Offboarding test result** and control proposal.
6. **Shadow-IT and AI-tool list** with security-screen outcome.
7. **Not checked:** e.g., "No usage export for 11 apps; no waste claimed", "Contracts not read; notice periods from vendor portals".
Files: `SaaS-Register.xlsx`, `Renewal-Calendar.ics` (staged, not sent). Labeled `proposed`. House style applies.

## Red flags

- Auto-renew with a 60-90 day notice window missed.
- Enterprise tier paid for a handful of users; same user in multiple overlapping tools.
- AI tool sprawl on personal or team cards; shadow IT with customer data.
- Terminated employees with active licenses.
- Uplift clauses of 7-10% per year; usage-based overages uncapped.
- Annual prepay with a vendor of questionable solvency.
- Register total does not tie to the GL (spend off the books or on personal cards reimbursed through expenses).

## Common mistakes

- Measuring "assigned" rather than "active" users.
- Reporting USD savings with no contractual effective date (many contracts allow reductions only at renewal).
- Using Zylo's USD waste (large-enterprise samples) as an SMB estimate.
- Cancelling a tool whose data is the system of record without an export and retention plan.
- Counting a duplicate-tool saving gross of migration and retraining cost.
- Setting the alert on the renewal date instead of the notice deadline.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Continuous | Renewal alerts at 120/90/60 days | Finance ops |
| Monthly | New-app review (card and AP feed); offboarding exceptions | Controller + IT |
| Quarterly | Utilization refresh on top-20 apps; access review | IT head; CFO reviews |
| Annual | Full audit and register rebuild; budget input to `annual-budget` | CFO |

## Sources

- Zylo, 2025 SaaS Management Index (16 Jan 2025): https://zylo.com/news/2025-saas-management-index [unverified at primary source: zylo.com not reachable from this environment]
- Zylo, 2026 SaaS Management Index (29 Jan 2026): https://zylo.com/news/2026-saas-management-index (details and conflicts in `references/saas-benchmarks.md`) [unverified at primary source: zylo.com not reachable from this environment]
- FASB ASU 2018-15 / ASC 350-40 (implementation costs of a hosting arrangement that is a service contract): https://www.fasb.org — verify current. [unverified at primary source: fasb.org not reachable from this environment]
- Research corpus: `research/05-pricing-profit-wc.md` §2.16. Savings percentages tagged `[Est]` are practitioner estimates, not independently verified.
