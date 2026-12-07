# Seed Risk Library (LMM)

Contents
1. How to use the library
2. Seed risks with starter statements, KRIs and routing
3. KRI threshold bank
4. Appetite statement bank
5. Calibration checks

## 1. How to use the library
Pick 10 to 20 risks, rewrite each as cause, event, consequence with client numbers, and delete the rest. Thresholds are [Est] conventions to be replaced by client appetite. Route the mitigation to the named skill.

## 2. Seed risks
| # | Risk | Starter statement | Starter KRI (amber / red) | Route |
|---|---|---|---|---|
| 1 | Customer concentration | Because [x]% of revenue is one customer, non-renewal would remove USD [y] of EBITDA | Top-1 customer % (20% / 25%); top-5 (50% / 60%) | `pricing-economics`, `strategic-plan-3yr` |
| 2 | Key person | If [owner/CFO/lead engineer] is unavailable, [process] stops and EBITDA falls | Single-person processes without backup (count >2 / >4) | `insurance-program-review` (key person), `exit-readiness-program` |
| 3 | Single-source supplier | Because [vendor] supplies [x]% of COGS with no qualified alternate, a 6-week disruption cuts shipments | Critical vendor % of COGS (30% / 40%) | `spend-and-vendor-optimization` |
| 4 | Cyber / ransomware | Phishing leading to ransomware causes [n] weeks downtime | MFA coverage (<98% / <90%); backup restore test age (>90 d / >180 d) | `insurance-program-review` |
| 5 | Payment fraud / BEC | A fake vendor bank change redirects a USD [x] payment | Bank changes with callback evidence (<100% / <95%) | `payment-fraud-controls` |
| 6 | Bank counterparty | Uninsured cash at a weak bank is impaired or frozen | Uninsured % of liquidity (20% / 25%) | `bank-counterparty-risk` |
| 7 | Covenant breach / refinancing | A covenant breach triggers default and re-pricing | EBITDA cushion (<15% / <8%) | `covenant-compliance-tracker`, `debt-financing-selector` |
| 8 | Interest rate | Floating-rate debt of USD [x] with a 100 bp move costs USD [y] | Unhedged floating debt % (50% / 75%) | `interest-rate-hedging` |
| 9 | FX | Net foreign exposure of USD [x]; a 10% move cuts EBITDA by [y]% | 10% sensitivity % of EBITDA (3% / 5%) | `fx-risk-policy` |
| 10 | Labor cost / turnover | Wage inflation or turnover exceeds plan | Voluntary turnover (15% / 25%) | `headcount-cost-modeling` |
| 11 | Regulatory / licensing | A license lapse stops sales in [state/product] | Overdue filings (>0 / >1) | `tax-compliance-calendar`, `entity-governance-calendar` |
| 12 | Data privacy | A breach of customer data triggers notification and fines | Unpatched critical vulns >30 days | `insurance-program-review` |
| 13 | Product liability / recall | A defect leads to recall and claims | Complaint rate trend (+25% / +50%) | `insurance-program-review` |
| 14 | Business interruption | Fire, flood or outage at the main site stops operations for [n] weeks | BI limit vs 12-month gross earnings (<100% / <50%) | `insurance-program-review` |
| 15 | Litigation | A contract or employment claim of USD [x] | Open claims vs retention | `insurance-program-review` |
| 16 | Sales-tax nexus | Unregistered states create back-tax liability | States over economic nexus threshold unregistered (>0) | `sales-use-tax-compliance`, `state-income-tax-nexus` |
| 17 | Insurance gaps | Coverage ratio <50% on a plausible loss | Coverage ratio (<75% / <50%) | `insurance-program-review` |
| 18 | Succession | Owner exit or incapacity without a plan | Documented successor and buy-sell (no / no) | `exit-readiness-program` |
| 19 | Technology obsolescence | Core system unsupported or end-of-life | Systems past vendor support date | `finance-stack-selector` |
| 20 | Lender ESG or reporting | A lender reporting covenant is missed | Days late on last package | `lender-reporting-package` |
| 21 | M&A reps and warranties | Post-close claim against seller indemnity | Escrow vs exposure | `closing-funds-flow-and-true-up` |
| 22 | Liquidity | Cash trough falls below Tier 1 | Liquidity months (<3 / <2) | `treasury-investment-policy`, `cash-flow-model-builder` |

## 3. KRI threshold bank
AR over 60 days % of AR (15% / 25%); DSO vs 3-quarter average (+5 days / +10); gross margin vs plan (−1 pt / −2 pt); phishing click rate (5% / 10%); patch compliance (<95% / <85%); open audit findings past due (>0 / >3); customer churn vs plan (+2 pt / +5 pt); payments above threshold with dual approval (<100% / <98%); uninsured cash % (20% / 25%).

## 4. Appetite statement bank
- Covenant EBITDA cushion at or above 15% at all test dates.
- Liquidity at or above 3 months of operating disbursements.
- No customer above 25% of revenue; top 5 below 60%.
- No critical vendor above 40% of COGS without a qualified alternate.
- No uninsured single-event loss above 8% of EBITDA.
- Cyber recovery time objective 24 hours; recovery point objective 24 hours.
- Zero tolerance for payments released without the callback control.

## 5. Calibration checks
- No more than 40% of risks share one score.
- At least two risks rated 15 or above in concentrated or leveraged businesses; if none, challenge the scales.
- Residual scores reduced only with test evidence.
- Every critical risk has a KRI refreshed in the last 30 days.
- Total of independent top-5 impacts compared with equity cushion and liquidity (correlated risks not summed).
