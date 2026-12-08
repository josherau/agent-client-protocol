---
name: rd-expensing-and-credit
description: >-
  Plans and quantifies domestic R&E expensing under IRC §174A (OBBBA, tax years beginning after 12/31/2024),
  the Rev. Proc. 2025-28 transition elections, and the §41 research credit (ASC vs regular, §280C(c) reduced
  credit, startup payroll tax offset), with the four-part test file that survives audit. Use when a user says
  "R&D credit", "section 174", "174A", "capitalized software development costs", "Form 6765", "payroll tax
  offset for startups", "ASC credit", or "can we still amend for 2022-2024 R&D". Not for accounting for
  capitalized software under ASC 350-40 (use technical-accounting-memo), method-change mechanics (accounting-method-changes),
  or state credits detail.
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, accounting-method-changes, small-business:tax-season-organizer]
  feeds: [tax-planning-meeting, year-end-tax-close, tax-controversy-and-risk]
---

# R&E Expensing and the Research Credit

Produces (1) the §174A treatment decision for 2026 and any unamortized 2022-2024 balance, (2) the §41 credit computation under both methods with the better one selected, (3) the payroll-offset decision for qualifying startups, and (4) the documentation package. Audience: CFO, the CPA signing Form 6765, and an IRS examiner. The governing principle: **the credit is won or lost on contemporaneous evidence of experimentation, not on the dollar computation.**

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to R&E and the research credit. The skill is the tax lens, so the bullets give the cash and exit consequences. Lenses firing by default: tax, cash, people (engineers and vendors), value (exit).

- **Do not annualize the transition catch-up.** Deducting the unamortized 2022-2024 balance in 2025 and 2026 is a one-time cash-tax reduction; flag it as timing in the forecast and cash-tax guidance, and show the step back up when the balance is used. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#timing-versus-performance-ytd-and-rolling-12-month-mfcf); [FW](../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor))
- **Decide the deduction against where the cash lands.** A current deduction is worth cash only if there is income to absorb it; a loss company or one heading into an ownership change may be better served by the amortization election or the payroll offset. Run both on usable-cash terms before choosing. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **The credit is as good as the file.** Time percentages from engineers and a study vendor paid on contingency both lean toward a bigger claim. Set the fee on the sustained benefit, require ticket and project records now, and carry the credit in the plan at the documented portion, `[Est]`. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#buying-professional-services-on-outcomes-not-hours); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
- **The election dates are one-way doors.** The small-business retroactive election and the amortization election each close on a date and bind later years; calendar them with the decider's name, because the work is cheap and a lapse is permanent. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accounting-policy-changes-not-mid-year); [FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist))
- **An aggressive claim becomes a diligence finding.** A buyer will haircut an unsupported credit and may ask for an escrow or indemnity; weigh the extra credit against that cost, and treat routine development narrowed out of the claim as a price paid for a clean sale. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#quality-of-earnings-four-layer-adjusted-ebitda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#refusing-fraudulent-addbacks))

## When to use / when not

| Use | Route instead |
|---|---|
| Software or product development spend in 2026 | ASC 350-40 / ASC 730 accounting → `technical-accounting-memo` |
| Deciding expense vs amortize under §174A | Form 3115 mechanics → `accounting-method-changes` |
| Startup (receipts < USD 5M) wanting payroll offset | Payroll compliance and Form 8974 → `payroll-tax-compliance` |
| Claim for prior open years | Audit exposure → `tax-controversy-and-risk` |
| Year-end plan | `tax-planning-meeting` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Projects: business components, objectives, uncertainty, alternatives tested | Engineering leads, Jira/GitHub | Yes | STOP. No project list means no credit claim. |
| Employee list with W-2 Box 1 wages and % time on qualified services (direct, supervision, support) | Gusto/payroll, time tracking | Yes | STOP. List staff without time data; do not guess percentages. |
| Contractor invoices and contracts (who bears risk and owns rights) | AP, contracts | Yes | Exclude contractor QREs not supported. |
| Supplies consumed in research | GL | Yes | Exclude if not traced. |
| Gross receipts for the current and prior 4 years; prior 3 years' QREs | Prior Form 6765 | Yes for the regular/ASC computation | Compute ASC with 6% rule only if no prior QREs are certain. |
| Entity type, controlled group, tax year, return due date | CPA | Yes | Ask. |
| Prior 174 capitalization (2022-2024) and unamortized balance | Prior returns, tax FA register | Yes | STOP for the transition decision. |

If `clients/<client>/CLIENT.md` is absent, ask these before starting, then offer to create it:

1. Entity type, receipts for the last 5 years, controlled group?
2. Which products/projects involve engineering or software development?
3. Are time records or tickets available by employee?
4. Prior R&D credits or 174 capitalization?
5. Who is the CPA?

## Procedure

**Model routing:** Steps 4 and 5 (QRE roll-up and credit arithmetic) are mechanical: Haiku or script; the Gusto `calculate_rd_tax_credit` helper may be used for a first pass and is checked against Step 5. Steps 1-3, 6-8 (eligibility, elections, evidence, risk) need the top model.

1. **Classify each project and cost under §174A.** Specified R&E costs (including software development, software development is treated as R&E by statute, §174A(d)(3)) incurred in tax years beginning after 12/31/2024 are deductible when paid or incurred (§174A(a)), or the taxpayer may elect to capitalize and amortize over ≥60 months from first benefit, by the return due date including extensions (§174A(c)(1)-(2)), or the §59(e) 10-year election. Foreign research (performed outside the US) stays 15-year amortization under §174(a)(2)(B), beginning at the midpoint of the tax year. Exclude land, depreciable property (§174A(d)(1): property subject to the §167 depreciation or §611 depletion allowance), and overhead not directly tied. *Check:* every cost bucket is labeled domestic/foreign and expensed/amortized.
2. **Decide the 2026 treatment and the transition position.**
   - **2026 costs:** default is current deduction. Consider the §174A(c) amortization election only when a loss/NOL would be wasted or the §41/§280C interplay favors it.
   - **Unamortized 2022-2024 domestic balance:** deduct in full in the first tax year beginning after 12/31/2024 (2025 for calendar-year filers) or ratably over that year and the next (2025-2026) (OBBBA §70302(f)(2)(A)-(B); Rev. Proc. 2025-28). This is a cut-off treatment with no §481(a) adjustment. For the 2026 year, any remaining ratable half is deductible in 2026.
   - **Small business retroactive election (SBR):** average annual gross receipts ≤ USD 31M (§448(c); Rev. Proc. 2025-28 §3.02); apply to tax years beginning after 12/31/2021 (OBBBA §70302(f)(1)); made by a statement on an amended return or administrative adjustment request, with no accounting method change required (Rev. Proc. 2025-28 §3.03(2), §3.04); the statute lets the taxpayer treat it as a §481 method change (OBBBA §70302(f)(1)(C)); deadline **July 6, 2026 (Rev. Proc. 2025-28 §3.03(3)(a); one year after enactment, 7/4/2026 being a Saturday, §7503): closed as of 2026-12-07.** The superseding-return relief for 2024 years (§§8.02-8.03) has also expired. Do not offer this to a client who missed it.
   *Check:* the decision cites the Rev. Proc. 2025-28 section; no §481(a) amount applies to the transition itself.
3. **Apply the §41(d) four-part test to each business component** (§41(d)(1)(A)-(C); Treas. Reg. §1.41-4(a)(3)): (1) permitted purpose (new or improved function, performance, reliability, quality); (2) technological in nature (physical or biological science, engineering, computer science); (3) elimination of uncertainty about capability, method, or design; (4) process of experimentation: substantially all (≥80%) of the activities are elements of a process of experimentation (§41(d)(1)(C); Reg. §1.41-4(a)(6)) (modeling, simulation, systematic trial and error). Exclusions (§41(d)(4)(A)-(H)): research after commercial production, adaptation or duplication, surveys, funded research, foreign research. Internal-use software must also meet the high threshold of innovation test (Treas. Reg. §1.41-4(c)(6)(iii)-(iv), (vii)); software for sale or hosted for customers does not. *Check:* one page per business component with the four tests answered and evidence cited (ticket IDs, test plans).
4. **Compute QREs** (§41(b)): W-2 wages for qualified services × time %; supplies consumed; 65% of contract research (75% for qualified research consortia, 100% for qualified energy research; §41(b)(3)); computer rental for research. Wages: use contemporaneous time tracking or a documented technical-lead estimate by project (a survey alone is weak). *Check:* wages tie to the payroll register within USD 1; contractor payments trace to invoices and agreements with substantial rights and economic risk language.
5. **Compute the credit both ways** (Formulas) and select the higher after §280C. Regular: 20% × (QREs − base amount; base ≥ 50% of current QREs). ASC (§41(c)(4)(A)-(B)): 14% × (QREs − 50% × average QREs of the 3 prior years); 6% × QREs if any of the 3 prior years had zero QREs. Regular (§41(a)(1), (c)(1)-(2)). §280C(c): either reduce the §174A deduction by the credit (cost = credit × tax rate) or elect the reduced credit (credit × (1 − the §11(b) rate, 21%), §280C(c)(2)(B)-(C)) on a timely filed original return, including extensions; the election is irrevocable. *Check:* a side-by-side with the election cost for pass-throughs at 37% (the reduced-credit election at 21% is usually better).
6. **Payroll-tax offset (startups).** Qualified small business: gross receipts < USD 5M for the election year and no gross receipts before the 5th preceding tax year. Elect on Form 6765 by the return due date including extensions (§41(h)(4); Form 6765 instructions); claim on Form 8974 against employer payroll tax from the first quarter beginning after the return is filed (§3111(f)(1)); up to USD 500,000 per year (USD 250,000 against OASDI and USD 250,000 against Medicare employer share, §41(h)(3)); not available after 5 or more preceding years of election (§41(h)(1)(B)); the election can be revoked only with IRS consent (§41(h)(4)). *Check:* eligibility computed with controlled-group aggregation; Form 8974 quarterly sequence in `payroll-tax-compliance`.
7. **Assemble the audit file.** Project memos; time records; payroll tie-out; contracts; test plans/results; ticket exports; Form 6765 Section G business-component reporting (optional for tax years beginning before 2026; required for tax years beginning after 2025, Form 6765 instructions rev. Dec 2025); for refund claims, the supporting statement required since 1/10/2022 (all business components, QRE by component, officer signature) [unverified at primary source: cached form instructions refer only to "required information for a valid research credit claim"]. *Check:* a cold reader can trace any QRE dollar to a person, a project and a record.
8. **Deliver the computation and the position.** State the authority level: credit portion with full contemporaneous documentation "should" be sustained; reconstructed percentages "more likely than not" at best. Stage Form 6765 and elections for the CPA; do not file.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Domestic software development in 2026 | Deduct currently under §174A(a), (d)(3) unless a documented reason to amortize. |
| Foreign development costs | 15-year amortization from the midpoint of the tax year (§174(a)(2)(B)); separate bucket. |
| SBR election not made by July 6, 2026 | Not available for 2022-2024 restatement; use 2025-2026 transition only. |
| Credit year with no prior-3-year QREs | ASC at 6% of QREs. |
| Pass-through owner at 37% | Elect the reduced credit under §280C(c)(2): cost 21% vs 37%. |
| Receipts < USD 5M and first revenue within 5 years | Evaluate payroll offset: cash benefit now, no income tax needed. |
| Time % based on reconstruction after year-end with no records | Reduce the claimed wages or accept "more likely than not" and say so. |
| Credit study vendor on contingency | Require project-level documentation; fee typically 10-30% of benefit [Est]; avoid unsupported studies. |
| Credit study identifies only routine development | Narrow the business components; do not claim. |

Benchmark: practitioner claim that the ASC credit is about 6-10% of qualified wages for software firms [Est; verify per client; no primary source].

## Formulas

- **ASC credit** = 14% × max(0; QREs − 50% × avg QREs of the 3 prior years); if no prior QREs: 6% × QREs.
- **Regular credit** = 20% × (QREs − base amount); base amount = fixed-base % × avg gross receipts of the 4 prior years, minimum 50% of current QREs.
- **QREs** = qualified wages × time % + supplies + 65% × contract research + computer rental.
- **Reduced credit (§280C(c)(2))** = credit × (1 − 21%).
- **Deduction-reduction cost** = credit × owner/entity marginal rate.
- **Payroll offset limit** = min(credit, USD 500,000; USD 250,000 OASDI + USD 250,000 Medicare per year).

**Worked example** (USD, 2026) [Calc]:

| Item | Calculation | Result |
|---|---|---|
| QREs | wages 645,000 + supplies 60,000 + 65% × 300,000 contract (195,000) | USD 900,000 |
| Prior 3-year average QREs | given | USD 500,000 |
| ASC credit | 14% × (900,000 − 50% × 500,000 = 650,000) | **USD 91,000** |
| §280C reduced credit | 91,000 × (1 − 21%) | USD 71,890 (credit allowed; no deduction reduction) |
| Alternative: full credit, reduce §174A deduction by 91,000 | at 37% owner rate: 91,000 × 37% | cost USD 33,670; at 21%: USD 19,110 |
| Better election for a 37% pass-through owner | cost of the reduced credit = 91,000 − 71,890 = USD 19,110 vs USD 33,670 | **Elect reduced credit: saves USD 14,560** |
| §174A deduction on USD 900,000 domestic cost | 900,000 × 21% (C-corp) vs five-year amortization with PV benefit | immediate deduction USD 189,000 tax effect at 21%; amortization defers |

## Deliverable

1. **Verdict first:** `2026 ASC credit USD 91,000 on USD 900,000 QREs (reduced-credit election: USD 71,890 net). Domestic costs expensed under §174A. SBR retroactive window closed 7/6/2026. Risk: Medium (time % supported by Jira-based allocation).` (format; fill from data)
2. **QRE schedule** by employee and project with source references.
3. **Credit computation:** regular vs ASC vs elections.
4. **§174A position memo:** treatment, transition, SBR status.
5. **Audit file index** and open evidence gaps.
6. **Forms (drafts, `proposed`):** Form 6765, Form 8974 plan, Form 3115 or statement.
7. **Not checked:** state R&D credits.

## Red flags

- Credit claimed on routine development, bug fixes, or post-launch maintenance.
- Time percentages unchanged across employees (e.g., everyone 80%).
- Contractors with no substantial-rights or economic-risk language; foreign contractors claimed.
- Officers' wages claimed at 100% with no records.
- SBR election offered after the deadline.
- Payroll offset claimed while controlled-group receipts exceed USD 5M.
- Credit and §174A deduction both claimed in full without §280C.

## Common mistakes

- Treating every software dollar as qualified research.
- Choosing the regular method out of habit; ASC is easier and often equal or better.
- Forgetting §280C(c) and double-benefiting.
- Missing that the reduced-credit election must be on the original timely return.
- Assuming 2022-2024 amended returns are still possible.
- Claiming contractor costs at 100% instead of 65%.
- Skipping the state R&D credit review, which often carries its own documentation and carryforward rules.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Quarterly | Project and time tracking refresh | Engineering lead; controller |
| Q4 | Estimate QRE and §174A position for planning | CFO |
| Return preparation | Form 6765, election, offset | CPA; CFO reviews |
| Annually | Audit file refresh | CFO |

## Sources

- Primary: IRC §§174(a)(2)(B), 174A(a), (c), (d)(3), 41(b)(3), (c), (d), (h), 280C(c)(2), 3111(f), 59(e), 448(c); Treas. Reg. §1.41-4; P.L. 119-21 §70302(f); Rev. Proc. 2025-28 §§3.02-3.04, 8.02-8.03; Form 6765 instructions (rev. Dec 2025). Verified at primary source 2026-12-08.
- Not verified: the 1/10/2022 refund-claim supporting-statement elements; the 6-10% ASC benchmark.
- `references/rates-2026.md`; research corpus `research/02-tax.md` §2.5.
- For tax years beginning in 2027, use references/rates-2027.md.
