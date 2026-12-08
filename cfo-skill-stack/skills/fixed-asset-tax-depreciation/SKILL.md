---
name: fixed-asset-tax-depreciation
description: >-
  Decides bonus (100%, property acquired after 1/19/2025) vs §179 (USD 2.56M limit, USD 4.09M phase-out, 2026)
  vs regular MACRS for each asset class, runs the placed-in-service and mid-quarter tests before 12/31, evaluates
  cost segregation and the de minimis and repair safe harbors, and maintains the federal and state tax
  depreciation registers. Use when a user says "bonus depreciation", "section 179", "buy equipment before year-end",
  "cost segregation", "placed in service", "vehicle depreciation", "elect out of bonus", "de minimis safe
  harbor", or "state decoupling". Not for book depreciation and capitalization policy (use close:adjust and
  technical-accounting-memo) or method-change filing (accounting-method-changes).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, accounting-method-changes, qbi-199a-planning, close:adjust]
  feeds: [tax-planning-meeting, year-end-tax-close, ma-tax-structuring]
---

# Fixed-Asset Tax Depreciation

Produces, for each 2026 addition, the recovery method (100% bonus, §179, or MACRS only), the placed-in-service evidence, the state add-back, and the tax saving in USD with PV; also the cost segregation go/no-go for owned real estate. Audience: owner, CPA preparing Form 4562, and the fixed-asset accountant. The governing principle: **a depreciation deduction is timing, not savings; buy only what the business needs, and prove the in-service date.**

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to fixed-asset tax elections. The skill is the tax lens, so the bullets give the cash and value consequence of the choice; no pricing bullet.

- **A deduction is a timing difference; ask what the asset earns.** The tax saving is a discount on a cash outlay, never a return. Test every purchase on its operating payback first, then add the after-tax timing benefit as a tiebreaker. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition); [FW](../../resources/secret-cfo/FRAMEWORKS.md#capex-risk-map-and-j-curve))
- **Compare the elections on PV and on next year's owner position.** Full expensing front-loads the deduction and strips later years; if the owner expects a lower bracket, an NOL or a sale, the method that defers deductions can win after tax. Run the PV at the owner's actual rate profile, not the top rate by default. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Cash comes first when the purchase is financed.** The tax saving arrives at filing or through estimates, months after the payment; with equipment debt the principal repayments are not deductible, so check that year-1 cash after debt service and estimated payments stays above the floor. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker); [FW](../../resources/secret-cfo/FRAMEWORKS.md#capex-envelope))
- **Year-end rush is the failure mode.** Q4 buying to hit a deduction concentrates mid-quarter convention, in-service-date and delivery risk; the pre-mortem is "the asset is not placed in service by 12/31", so require delivery and readiness evidence before the purchase order is signed. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#capex-risk-map-and-j-curve))
- **Recapture and exit are the reversal.** Accelerated deductions come back as ordinary-income recapture on a sale or on a sale of the business, and cost segregation raises the amount; stage the decision against the hold period and the exit plan, and route sale scenarios to `ma-tax-structuring`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition); [FW](../../resources/secret-cfo/FRAMEWORKS.md#valuation-with-maintenance-capex-adjusted-cash-flow))
- **Who owns the in-service evidence.** The fixed-asset accountant owns the register, the CPA the election; name who holds the placed-in-service file and the mileage logs, since the owner is the one defending them in an exam. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#capex-approval-roles-form-limits-and-monitoring-tiers))

## When to use / when not

| Use | Route instead |
|---|---|
| Q4: "should we buy before year-end?" | Book depreciation, capitalization policy → `close:adjust`, `technical-accounting-memo` |
| Bonus vs §179 vs elect out | Form 3115 for cost seg catch-up → `accounting-method-changes` |
| Cost segregation on owned building | Sale of the building (recapture, §1031) → `ma-tax-structuring` |
| Vehicle purchase for the owner | Owner perquisites and personal use → `s-corp-owner-compensation` |
| Planning orchestration | `tax-planning-meeting` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| 2026 additions list: description, cost, vendor, acquisition (contract) date, delivery date, in-service date, new/used, related-party flag | AP, Ramp, fixed-asset register (Kick/QBO) | Yes | STOP. List unsupported items. |
| Binding written contract dates for items ordered earlier | Contracts, POs | Yes for items near 1/19/2025 | Treat as acquired on the earlier of contract or delivery; flag. |
| Vehicle data: GVWR, business-use %, mileage logs | Fleet records | Yes for vehicles | Exclude personal-use deduction; flag. |
| Taxable income projection and owner marginal rates | `tax-planning-meeting` | Yes | STOP for §179 limit and elect-out analysis. |
| Real estate: purchase price, land allocation, improvements, date placed in service | Closing statement, appraisal | For cost seg | Skip cost seg. |
| States of filing and their bonus/§179 conformity | State DOR | Yes | Verify current; list states not checked. |
| Prior tax FA register | CPA | Yes | Ask. |

If `clients/<client>/CLIENT.md` is absent, ask these before starting, then offer to create it:

1. Accounting method and tax year?
2. Fixed-asset register available (system)?
3. Planned Q4 purchases and delivery dates?
4. States of filing?
5. Owned real estate with a basis above USD 750,000?

## Procedure

**Model routing:** Steps 1, 2, 7 (register build, classification, register update) are mechanical: Haiku or script. Steps 3-6, 8 (method choice, in-service judgment, cost seg decision, state conformity, memo) need the top model.

1. **Build the addition list and sweep for misses.** Pull FA additions, all AP lines coded to capex, and every invoice above USD 2,500 in expense accounts (de minimis safe harbor threshold). *Check:* the list reconciles to the GL additions within USD 1; each item has a vendor document.
2. **Classify each item:** MACRS class (3/5/7/10/15/20-year; 27.5/39-year real property), QIP (15-year interior improvements to nonresidential buildings), computer software (36-month, bonus-eligible), acquisition date, new or used. Used property qualifies for bonus if not previously used by the taxpayer and acquired by purchase from an unrelated party (§168(k)(2)(E)(i) and §179(d)(2)(A)-(C), (3)). Land never depreciates. *Check:* a class and recovery period for every line.
3. **Apply the date tests.** Bonus at 100% needs property **acquired and placed in service after 1/19/2025** (§168(k)(1), (2)(A); OBBBA §70301(c); Notice 2026-11 §3.03, 2026-6 I.R.B. 491; acquisition = binding written contract date; self-constructed property = construction start). Property acquired on or before 1/19/2025 stays on the phase-down (20% for 2026 placed in service). *Check:* a contract date for each item bought before mid-2025.
4. **Prove placed in service.** Ready and available for the specific use (Treas. Reg. §1.46-3(d)(1)(ii), "readiness and availability for a specifically assigned function"): delivered, installed, tested and operational by 12/31/2026. An invoice, deposit or delivery to a warehouse is not enough. Evidence: delivery receipt, installation sign-off, commissioning log, photo with date, first-use record. *Check:* an in-service memo for each Q4 item, signed by operations. Items not ready at 12/31 move to 2027.
5. **Choose the method per class and per asset** (Decision rules and Formulas): 
   - **Bonus 100%** (automatic unless elected out by class on Form 4562).
   - **§179:** limit USD 2,560,000 (§179(b)(1); Rev. Proc. 2025-32 §4.24); phase-out dollar-for-dollar above USD 4,090,000 of §179 property placed in service (zero at USD 6,650,000); taxable-income limit (active trade or business income incl. wages); SUV >6,000 lb GVWR capped at USD 32,000 for §179 only (bonus is not capped by it); can cover qualified real property improvements (roofs, HVAC, fire/alarm, security) and QIP.
   - **§280F:** passenger autos rated ≤6,000 lb unloaded gross vehicle weight (trucks and vans: gross vehicle weight) are capped (§280F(d)(5)(A); Rev. Proc. 2026-15 Tables 1 and 2: first-year USD 12,300 without bonus, USD 20,300 with).
   - **Elect out of bonus** for a class when: expected NOL wasted, QBI or wage-limit effect, state decoupling, §163(j)/§461(l) interaction, or a future higher bracket.
   *Check:* a comparison table per asset class: deduction in 2026, PV at 7% [Est], state effect.
6. **Evaluate cost segregation (owned real property).** An engineering study reclassifies 39/27.5-year components to 5/7/15-year; with 100% bonus the year-1 deduction is typically 15-40% of building basis [Est: practitioner range; no primary source]. Heuristic: study if building basis ≥ USD 750,000-1,000,000 and hold ≥3 years [Est]; cost USD 5,000-20,000+ for USD 1-5M buildings [Est]. Catch-up for prior-year acquisitions: Form 3115 (automatic under Rev. Proc. 2025-23 §6.01; §481(a) adjustment in the current year, no amended return). Recapture: §1245 ordinary income on sale. *Check:* net PV benefit after study cost and the expected hold period.
7. **Safe harbors:** de minimis (Treas. Reg. §1.263(a)-1(f)): expense items ≤USD 2,500 per item/invoice without an applicable financial statement (Notice 2015-82), ≤USD 5,000 with one, by annual election statement and consistent book policy; routine maintenance safe harbor; small taxpayer building safe harbor (avg receipts ≤ USD 10M; UBIA ≤ USD 1M; repairs ≤ lesser of USD 10,000 or 2% of UBIA). *Check:* election statement drafted (`proposed`); book policy matches.
8. **State conformity and the registers.** Many states decouple from bonus and/or limit §179 (e.g., CA, IL add-back, PA, NY partly [unverified at primary source: state DOR sites not reachable]; verify current for each state). Maintain separate federal, AMT/E&P if relevant, and state depreciation registers; compute the state add-back and the later recovery. *Check:* a state add-back USD amount per state, or "not evaluated".

### Escalate to the CPA or counsel before proceeding

- Any asset acquired under a contract dated within 60 days of 1/19/2025: counsel confirms the binding-contract date and any amendments.
- Leases, sale-leasebacks, or financing with a bargain purchase option: tax ownership (true lease vs conditional sale) is a legal conclusion.
- Related-party sales of used equipment, or assets acquired in a business combination (the §179/bonus used-property tests and §1060 allocation interact).
- Cost-seg studies: the engineer's report is an input; the CPA owns the method change and §481(a) adjustment.
- Nothing is placed in service by paperwork: the operations lead signs the in-service memo with a date and photograph.

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Asset not needed by the business | Do not buy for the deduction: a USD 400,000 purchase saves USD 148,000 of tax at 37% and costs USD 252,000 net. |
| Q4 delivery after 12/31 | No 2026 deduction; do not rush a half-installed asset. |
| SUV >6,000 lb GVWR | Use bonus (uncapped) rather than §179 (USD 32,000 cap); require business-use >50% (§280F(b)) and a mileage log. |
| Passenger auto ≤6,000 lb | §280F caps apply; deduction limited to the table. |
| Owner expects an NOL or lower bracket next year | Elect out of bonus; use MACRS or partial §179. |
| §179 property placed in service > USD 4.09M | §179 reduces dollar-for-dollar; bonus is unaffected. |
| >40% of depreciable basis (excluding §179 and real property) placed in service in Q4 | Mid-quarter convention applies to the non-bonus classes (§168(d)(3)(A)). Basis expensed under §179 is excluded from the 40% test (Treas. Reg. §1.168(d)-1(b)(4)); bonus-expensed basis is not excluded, so it still counts in the test. |
| Building basis ≥ USD 750,000-1,000,000 and hold ≥3 years | Cost seg study candidate. |
| Related-party used equipment | Not bonus-eligible. |
| High QBI owner with wage limit | Bonus reduces QBI; run `qbi-199a-planning`. |

## Formulas

- **Tax saved (timing)** = depreciation deduction × marginal rate (federal + state).
- **PV benefit of bonus vs MACRS** = Σ_t (MACRS_t × rate) ÷ (1 + r)^t subtracted from deduction × rate now.
- **Net cash effect of an optional purchase** = tax saved − cash spent.
- **§179 limit** = USD 2,560,000 − max(0; §179 property placed in service − USD 4,090,000); also ≤ business taxable income.
- **Cost seg PV gain** = (reclassified basis × rate) − PV of 39-year straight-line deductions × rate − study cost.

**Worked example** (USD, 2026, owner at 37% federal) [Calc]:

| Item | Calculation | Result |
|---|---|---|
| Needed equipment USD 400,000, in service 12/18/2026 | 100% bonus: 400,000 × 37% | Federal tax deferred USD 148,000; cash spent USD 400,000 |
| Same equipment, not needed | tax saved 148,000 − cash 400,000 | **−USD 252,000: reject** |
| SUV USD 90,000, 7,000 lb GVWR, 80% business | basis 72,000 (business use); §179 capped 32,000 vs bonus | Bonus: **USD 72,000** deduction (not 32,000) |
| Cost seg: building USD 3,000,000 (ex land); 25% reclassified | 750,000 deduction year 1 × 37% = 277,500 | PV of 39-yr SL on same 750,000 at 7% = 94,385 → **PV gain USD 183,115** before study cost (USD 15,000 [Est]) |
| State add-back (state decouples; state rate 6%) | 400,000 × 6% cash tax now, recovered over MACRS life | Show per state |

## Involuntary conversions (IRC §1033)

Added 2026-12-08 from the tax strategy atlas (entry 41); quotes verified and logged in `verification/wealth-results.jsonl`.

- **What it does.** If property is destroyed, stolen, seized or condemned and the proceeds are reinvested "into property similar or related in service or use", "no gain shall be recognized" (§1033(a)(1)); if the proceeds go to the owner as money, gain is deferred to the extent they are spent on similar property (§1033(a)(2)).
- **Window.** Replacement is due by the end of "2 years after the close of the first taxable year in which any part of the gain upon the conversion is realized" (§1033(a)(2)(B)(i)); for condemned real property held for business or investment, "subsection (a)(2)(B)(i) shall be applied by substituting "3 years" for "2 years"" (§1033(g)(4)). Replacing with stock requires control of a corporation (§1033(a)(2)(A)).
- **Basis.** Replacement property has a basis equal to "the cost of such property decreased in the amount of the gain not so recognized" (§1033(b)(2)), so the gain is deferred, not erased.
- **Worked example [Calc].** Condemnation award USD 1,500,000 on property with basis USD 400,000 (gain USD 1,100,000); replacement real property bought for USD 1,600,000 within 3 years. Recognized gain USD 0; replacement basis USD 500,000 (USD 1,600,000 less USD 1,100,000); tax deferred 23.8% × USD 1,100,000 = USD 261,800.
- **Mechanics.** Elect by omitting the gain from the return for the year realized and attaching a statement; if replacement fails, amend the year of realization. Use one regime per property: it stacks poorly with §1031, and the portion of an award received over time may fall under §453.
- **Substantiation file.** Casualty or condemnation notice (proves seizure or threat), proceeds trace, replacement purchase documents, election statement.
- **Tier.** CORE. The "similar or related in service or use" test is functional for owner-users and looser for investors.
- *Check:* proceeds trace to replacement cost; calendar the 2- or 3-year deadline on the day of the award; deferred gain and the lower basis carried into the depreciation schedules above.

## Deliverable

1. **Verdict first:** `2026 additions USD 1.12M: USD 940,000 qualify for 100% bonus (in service by 12/31), USD 90,000 SUV bonus, USD 90,000 deferred to 2027 (not in service). Federal tax deferred USD 347,800; PV benefit USD 80,200 [Est]. Cost seg on 100 Main St: PV gain USD 183,115.` (format; fill from data)
2. **Additions table:** item | class | acquisition date | in-service date and evidence | method | 2026 deduction | state add-back.
3. **Method comparison** per class (bonus / §179 / MACRS / elect out).
4. **Cost seg memo** and net PV.
5. **Registers** (federal, state) and Form 4562 draft (`proposed`).
6. **Not checked:** states' conformity, vehicle mileage logs.

## Red flags

- 100% bonus claimed on property under a binding contract on or before 1/19/2025.
- Land included in depreciable basis.
- Personal-use vehicles without mileage logs; business use ≤50% with accelerated deduction.
- Related-party used equipment.
- QIP that is not interior or not nonresidential.
- Year-end purchases delivered but not installed.
- Leased equipment where the lessee is not the tax owner (true lease).

## Common mistakes

- Treating the deduction as the saving.
- Using the old USD 1.25M / USD 3.13M §179 limits or the phase-down bonus rates.
- Capping an SUV under §179 rules when bonus is available.
- Forgetting state decoupling and the separate state register.
- Ignoring QBI and §163(j) interactions.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Monthly | Tag capex vs expense; capture contract/in-service dates | Controller |
| Q3-Q4 | Method comparison; Q4 in-service evidence plan | CFO; CPA |
| By 12/31 | In-service memos signed | Operations; CFO |
| Return | Form 4562, registers | CPA |

## Sources

- IRC §§168(k), 179, 280F, 263(a), 168(d); Treas. Reg. §§1.168(k)-2, 1.263(a)-1(f), 1.263(a)-3, 1.46-3(d), 1.168(d)-1; P.L. 119-21.
- Verified 2026-12-08 at primary sources: bonus 100% for property acquired and placed in service after 1/19/2025 (§168(k)(1), (2)(A), OBBBA §70301(c); Notice 2026-11 §3.03, 2026-6 I.R.B. 491, binding-contract rule); §179 USD 2,560,000 / 4,090,000 / SUV USD 32,000 (Rev. Proc. 2025-32 §4.24); §280F first-year USD 12,300 / 20,300 (Rev. Proc. 2026-15 Tables 2 and 1); QPP §168(n); de minimis Reg. §1.263(a)-1(f) and Notice 2015-82.
- State conformity and cost-seg heuristics: not verified; verify current.
- `references/rates-2026.md`; research corpus `research/02-tax.md` §2.4.
- For tax years beginning in 2027, use references/rates-2027.md.
