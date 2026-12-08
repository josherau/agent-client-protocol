---
name: zero-based-budget-review
description: >-
  Runs a zero-based budget (ZBB) review on discretionary cost pools: scope selection, baseline, decision packages
  with minimum and incremental levels, cross-functional ranking, funding line, cost-to-achieve, and savings
  tracking with a rotation schedule. Use when a user says "zero-based budget", "ZBB", "cost reduction program",
  "justify every line", "SG&A is bloated", "margin crisis", "clean EBITDA before a sale", "priority-based budget",
  or "cut 10% of overhead". Not for the routine annual budget build (annual-budget, fpa-analyst), vendor price
  savings (spend-and-vendor-optimization), headcount modeling (headcount-cost-modeling), or distress cash triage (turnaround-cfo-playbook).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, annual-budget, fpa-analyst, spend-and-vendor-optimization, headcount-cost-modeling]
  feeds: [annual-budget, quality-of-earnings, covenant-compliance-tracker, board-pack-builder, strategic-plan-3yr, turnaround-cfo-playbook]
---

# Zero-Based Budget Review

Produces a ranked list of decision packages for a defined discretionary cost pool, a funding line that meets the target, the cost to achieve, the owners, and a savings tracker tied to the GL. Audience: CEO/CFO, department heads (package owners), board, and a lender or buyer who will test whether the savings are in run-rate EBITDA.

The method comes from Peter Pyhrr (Texas Instruments, 1970; "Zero-Base Budgeting," Harvard Business Review, Nov-Dec 1970): every cost starts at zero and must be justified by ranked decision packages. The governing principle: **ZBB is a ranking exercise, not a cut exercise.** The funding line falls where the budget says, and the packages above it are funded by priority, not by who argues loudest.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to zero-based reviews. Lenses firing by default: value (cost to serve), people (budget owners), cash, risk. No tax bullet: the skill does not set a tax position.

- **Cut cost to serve, not the capability customers pay for.** Rank packages by what each does to the value line and to cost-to-serve, so a cut does not weaken the product or service that supports price; a package that protects revenue sits above the line even when its cost is large. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#value-leakage-case-against-blanket-cuts); [FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium))
- **Owners pad the minimum level.** Each owner has reason to describe the lowest viable spend as close to today's; challenge the minimum against prior-year actuals and peers, and let owners keep a stated share of realized savings so they reveal slack instead of hiding it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#owned-versus-on-loan-budgets-proper-zbb); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **Classify each saving as permanent, deferral or avoidance.** A deferred hire, maintenance task or project returns in the next budget, so show it as timing; deferred maintenance in particular borrows from a later year at a higher cost. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#deferred-maintenance-capex-and-refurbish-versus-replace); [FW](../../resources/secret-cfo/FRAMEWORKS.md#savings-baseline-test))
- **Cost to achieve lands before the savings.** Severance and exit fees are paid in the first months while savings arrive over six to twelve months; show cumulative cash by month and the month it turns positive, so the plan does not strain a covenant or the 13-week. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#early-cash-levers-buy-time); [FW](../../resources/secret-cfo/FRAMEWORKS.md#13-week-direct-cash-forecast))
- **Set a leading-indicator tripwire before the cut.** A marketing or customer-success cut shows up in pipeline, win rate, churn or regretted attrition one to three quarters later; name the indicator and the level that reopens the decision before approving the package. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#kpi-chain-reaction-system))

## When to use / when not

| Use | Route instead |
|---|---|
| Overhead cost creep; margin gap; post-acquisition rationalization | Standard annual budget and forecast → `annual-budget`, `fpa-analyst` |
| Pre-sale: demonstrating a clean cost base | Vendor price renegotiation → `spend-and-vendor-optimization` |
| Pool is discretionary: marketing, professional fees, T&E, facilities, IT, SG&A | Directly variable COGS, committed contracts, regulated costs: out of scope |
| Rotating one-third of the cost base each year | Hire/no-hire cost modeling → `headcount-cost-modeling` |
| Savings must be reported to the lender as run-rate | Cash-crisis triage within 13 weeks → `turnaround-cfo-playbook` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| 12-24 months GL actuals by account and cost center for the in-scope pools | GL | Yes | STOP. |
| Headcount by cost center with loaded cost | Payroll (Gusto), `headcount-cost-modeling` | Yes if headcount is in scope | Exclude headcount from scope and say so. |
| Vendor and contract list for the pools with renewal dates and exit costs | AP, contracts, `commercial-legal:renewal-tracker` | Yes | List pools where exit cost is unknown; no cut claimed for them. |
| Current-year budget and prior-year budget variance | `annual-budget` output | Yes | Use prior-year actuals as baseline; flag. |
| Savings target and principle (flat vs reduce %, e.g., −10-15%) and sponsor | CEO/CFO | Yes | STOP. A ZBB without a sponsor and target becomes an across-the-board cut. |
| Strategy priorities for the year | `strategic-plan-3yr`, CEO | Yes for ranking | Rank on cost and risk only, and flag that strategic alignment was not scored. |
| Covenant and lender constraints (EBITDA floors, add-back rules) | `covenant-compliance-tracker` | If debt exists | Ask. |

## Procedure

**Model routing:** Steps 1-2 (baseline pulls, vendor and headcount mapping) are mechanical: Haiku subagent or script. Steps 3-8 (package design, ranking, challenge, risk) need the top model, and the ranking itself needs humans in the room.

1. **Scope and principle.** Choose the pools (default: SG&A, marketing, professional fees, T&E, facilities, IT; ~USD share of opex stated), the timeline (6-10 weeks), the sponsor, and the target. For companies under ~USD 50M revenue, zero-base one-third of the pool per year on rotation, or use priority-based budgeting (rank all programs, fund down to the line) rather than a full-company zero-base. *Check:* scope memo states pools, USD, exclusions (COGS, committed, regulated) and the target as USD and %.
2. **Baseline.** GL by cost center and vendor, headcount, 12-month actuals, contracts, committed amounts. Split each line into committed (cannot change this year), contractual with exit cost, and discretionary. *Check:* baseline ties to the GL pool total within USD 1; committed amounts documented with the clause.
3. **Decision packages** per budget owner (template: `references/decision-package-template.md`): purpose; activities; minimum level (what happens at the lowest viable spend); current level; incremental levels; benefit (revenue, margin, risk, compliance); consequence of cutting; alternatives (outsource, automate, eliminate, shared service). *Check:* every package has a minimum level and at least one incremental level; packages together cover 100% of baseline.
4. **Rank** in a cross-functional session using weighted scoring: strategic alignment 30%, quantified benefit 30%, risk if cut (compliance, safety, customer) 25%, cost and reversibility 15% (default weights `[Est]`; sponsor may reset). Packages that are legally required or contractually committed rank first. *Check:* scoring sheet saved; each score has a one-line rationale; ties broken by lower reversibility cost.
5. **Set the funding line.** Fund down the ranked list until the target budget is reached; the cut package or partial package sits below the line. Each below-line package gets the saving, the risk, the one-time cost to achieve and the effective date. *Check:* funded total = target budget; saving = baseline − funded total; reconciles to the sum of below-line USD.
6. **CFO challenge session.** Challenge the above-line packages for padding, and below-line packages for revenue harm. Do not cut revenue-generating capacity (sales, customer success) without an explicit analysis of contribution lost. Do not cut maintenance and compliance (deferred maintenance returns at a higher cost). *Check:* each revenue-linked cut has a contribution-margin estimate and a payback calculation.
7. **Cost to achieve and accounting.** One-time costs: severance (federal WARN Act, 29 U.S.C. §2101 et seq., applies to employers with 100 or more employees excluding part-time employees, with 60 days' notice before a plant closing (50 or more employees at a single site) or mass layoff (50 or more employees who are at least 33 percent of the site, or 500 or more); state mini-WARN laws can be stricter: verify), contract exit fees, lease exit, retention bonuses. Exit and termination costs are recognized under ASC 420 (one-time termination benefits at communication date, subject to the minimum retention period) or ASC 712 (ongoing plans); disclose per ASC 420-10-50. Route memo needs to `technical-accounting-memo`. *Check:* net savings = gross savings − cost to achieve; payback period stated. [unverified at primary source: fasb.org not reachable from this environment]
8. **Implementation controls.** Budget locks in the ERP; hiring approvals through a headcount control board; vendor changes through the contract owner; monthly tracking against baseline; named owner for benefit realization. *Check:* every saving has an owner, a GL account, a start date, and a monthly tracking row.
9. **Savings tracking and sustainability.** Savings count only when they appear in the GL against the baseline (same rule as `spend-and-vendor-optimization`). Report hard, avoidance and one-time separately. Audit at 3 and 6 months. Costs creep back within 2-3 years without governance, so schedule the next zero-base of the rotation. *Check:* tracker variance reconciles to the GL after volume and inflation adjustments.
10. **Present as `proposed`.** No notices, terminations, cancellations or budget changes happen without sponsor approval. Run `deliverable-tieout-review` before the board or lender sees the savings bridge. If the savings feed covenant EBITDA or a QoE add-back, route to `covenant-compliance-tracker` or `quality-of-earnings`: unrealized or run-rate-only savings are typically not accepted as add-backs without support.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Pool is mostly committed or variable COGS | Do not zero-base; use vendor and price levers |
| Company revenue under ~USD 50M, full zero-base proposed | Rotate one-third per year or use priority-based budgeting |
| Target is a flat % for every department | That is an across-the-board cut; run the ranking instead |
| Package has no minimum level | Return to owner; no ranking possible |
| Cut touches sales or customer success capacity | Require a contribution-margin payback analysis |
| Cost to achieve > 100% of annual saving | Payback > 12 months: defer or restructure the cut |
| Layoff or site closing at an employer with 100+ employees (WARN thresholds: plant closing of 50+ at a single site; mass layoff counts) | WARN and state mini-WARN analysis before announcement |
| Savings counted in add-backs | Must be realized in the GL or supported per the agreement/QoE standard |
| Realized hard savings < 70% of plan at 6 months | Root-cause (reversal, volume, scope); reset |
| ZBB savings claimed in consulting literature (10-25% of addressable SG&A) | Treat as a vendor claim `[Est]`; durability uneven; plan on the client's own package math |

## Formulas

- **Gross saving** = baseline pool − funded budget.
- **Saving %** = gross saving ÷ baseline pool.
- **Net first-year saving** = in-year saving (annualized × months in effect ÷ 12) − cost to achieve.
- **Payback (months)** = cost to achieve ÷ (annualized saving ÷ 12).
- **Package score** = Σ(weight × criterion score), 1-5 scale.
- **Cumulative funded %** = cumulative package USD ÷ baseline.

**Worked example** (USD thousands, FY26 proposal; addressable pool USD 4,000K; target −12% = USD 3,520K) [Calc]:

| Rank | Package | Cost | Cumulative |
|---|---|---|---|
| 1 | Compliance and statutory (audit, tax, insurance minimum) | 700 | 700 |
| 2 | Customer-facing sales T&E | 400 | 1,100 |
| 3 | Core demand generation | 900 | 2,000 |
| 4 | Core IT systems and security | 600 | 2,600 |
| 5 | Current facilities footprint | 500 | 3,100 |
| 6 | Events and sponsorships | 300 | 3,400 |
| 7 | Consulting and advisory (minimum level 120 of 250) | 250 | 3,650 |
| 8 | Internal T&E and offsites | 200 | 3,850 |
| 9 | Memberships and miscellaneous | 150 | 4,000 |

Funding line at 3,520: packages 1-6 fully funded (3,400) plus package 7 at its minimum level (120) = **3,520**. Saving = 130 (package 7 above minimum) + 200 + 150 = **USD 480K/yr = 12.0%**. If the cost to achieve is USD 60K (contract exits, cancellations) and the cuts take effect 1 April: in-year saving = 480 × 9 ÷ 12 = 360; net first-year = 360 − 60 = **USD 300K**; payback = 60 ÷ (480 ÷ 12) = **1.5 months** (cost to achieve ÷ monthly saving). Run-rate EBITDA effect: +USD 480K only once the GL shows it for the 6-month audit.

## Deliverable

1. **Verdict line first:**
   > `ZBB of USD 4.0M discretionary pool: USD 480K/yr (12.0%) saving at a USD 3.52M funding line; USD 360K lands in FY26, USD 300K net of USD 60K cost to achieve; payback 1.5 months. Largest cuts: consulting (USD 130K), internal T&E (USD 200K), memberships (USD 150K). No revenue-generating capacity cut.`
2. **Scope memo:** pools, baseline, exclusions, target, sponsor, timeline.
3. **Ranked package list** with scores, funding line, cumulative USD.
4. **Below-line schedule:** package, saving, risk, cost to achieve, owner, effective date.
5. **Challenge log:** padding found, revenue-linked cuts reviewed.
6. **Savings tracker** (hard/avoidance/one-time) tied to GL accounts, with 3- and 6-month audit dates.
7. **Rotation plan:** next zero-base pool and date.
8. **Not checked:** e.g., "Headcount excluded", "Exit costs for 3 contracts unknown", "Strategic alignment not scored: no priorities provided".
Files: `ZBB-Packages.xlsx` (formulas live). Labeled `proposed`. House style applies.

## Red flags

- Across-the-board cuts presented as ZBB.
- Cuts to sales or customer success capacity with no contribution analysis.
- Cutting maintenance, compliance or security; costs return higher and later.
- No named owner for benefit realization; savings not in the GL.
- Packages without a minimum level, or minimum level equal to the current level.
- Savings that reverse within two quarters (vendor swapped, headcount re-added under another cost center).
- A WARN notice problem discovered after the announcement.

## Common mistakes

- Zero-basing the whole company annually in a small organization: too heavy, gamed by padding.
- Treating consulting-literature savings ranges (10-25% of addressable SG&A) as a target instead of a claim to test.
- Netting savings against growth in other lines and calling it "flat".
- Forgetting cost to achieve and the accounting for exit costs.
- Ignoring that hiring freezes shift cost to contractors, which shows up in a different GL line.
- Counting the saving in the budget before the contract or notice date allows it.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Annual, before budget lock | Rotate one-third of the discretionary pool | CFO runs; CEO sponsors |
| Weeks 1-10 of a review | Packages, ranking, challenge, funding line | Package owners, CFO |
| Monthly after launch | Tracker vs baseline; headcount control board | Controller; CFO |
| 3 and 6 months after launch | Realization audit | CFO |
| Every 2-3 years per pool | Full zero-base of that pool | CFO and CEO |

## Sources

- Pyhrr, P. A., "Zero-Base Budgeting," Harvard Business Review, Nov-Dec 1970.
- FASB ASC 420 (exit or disposal cost obligations) and ASC 712 (nonretirement postemployment benefits): https://www.fasb.org — verify current codification. [unverified at primary source: fasb.org not reachable from this environment]
- WARN Act, 29 U.S.C. §2101-2109; 20 C.F.R. Part 639: https://www.dol.gov/agencies/eta/layoffs/warn — verify; state mini-WARN statutes vary.
- Research corpus: `research/05-pricing-profit-wc.md` §2.18. The 10-25% savings range comes from consultancy literature in that research (`[Est]`, unverified); scoring weights above are default proposals.
