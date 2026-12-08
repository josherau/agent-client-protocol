---
name: entity-governance-calendar
description: >-
  Builds and maintains the master compliance and governance calendar per legal entity: annual reports, Delaware
  franchise tax and method choice, state franchise/minimum taxes, registered agents, foreign qualifications, good
  standing, annual meetings and consents, minute book, UCC lapse, insurance renewals, and the current BOI/CTA status.
  Also runs the entity-cleanup procedure for inherited structures. Use when a user says "compliance calendar",
  "annual report due", "Delaware franchise tax", "good standing", "do we still need to file BOI", "dissolve dormant
  entities", "registered agent", or "minute book". Not for federal and payroll tax deadlines (tax-compliance-calendar),
  board packs (board-pack-builder), or legal drafting (corporate-legal:entity-compliance, counsel).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, corporate-legal:entity-compliance, corporate-legal:written-consent, corporate-legal:board-minutes, tax-compliance-calendar]
  feeds: [board-pack-builder, holdco-consolidation-pack, exit-readiness-program, tax-compliance-calendar, lender-reporting-package]
---

# Entity Governance Calendar

Produces one master calendar per legal entity (authority, filing, due date, amount, owner, status, document link), an entity register, a good-standing tracker, and a quarterly "next 60 days" alert. Audience: CFO, controller, counsel, lender (good standing is a representation in most credit agreements), and a buyer's diligence team. Dates are templates that must be verified per state each January; this skill states which dates were verified and which were not.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the entity calendar. Lenses firing by default: risk and controls, people. No tax or pricing bullet: this skill tracks filings and authority, it takes no tax position and sets no terms.

- **A calendar is owners, not dates.** Each item has one named owner and a named backup; an item due within ten days with no owner goes to the CFO, and the person responsible for each entity's good standing is on the register. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#delegation-of-authority-doa-and-board-decision-hygiene); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid))
- **Rank by consequence, not fee.** A USD 300 franchise tax lapse can void an entity, break a lender representation and delay a financing or sale; weight each item by probability times impact on a transaction, not by the amount due. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#exit-readiness-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing))
- **Each entity is fixed cost; dissolve what has no purpose.** Every entity carries filings, a bank account, franchise tax and audit scope; compare a dormant entity's annual carrying cost to its one-time dissolution cost, and clean the structure before a sale, not during diligence. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#overhead-sized-to-the-sustainable-base); [FW](../../resources/secret-cfo/FRAMEWORKS.md#post-merger-integration-in-three-phases))
- **Unverified dates are labeled, not smoothed over.** A law-dependent date not checked at the state this year carries `verify current` in the calendar and in any summary; presenting it as confirmed is the one error the calendar cannot afford. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#source-spot-checks))
- **Trigger the cascade from the event.** An ownership change hits the operating agreement, the equity ledger, bank resolutions, S-corporation eligibility and beneficial-ownership status within days; the calendar fires on the event as well as the date. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist); [FW](../../resources/secret-cfo/FRAMEWORKS.md#unfunded-model-and-conditional-triggers))

## When to use / when not

| Use | Route instead |
|---|---|
| Building or refreshing the entity calendar; annual January roll-forward | Federal income tax, payroll, 1099, estimates → `tax-compliance-calendar` |
| Inherited messy structure, dormant entities | Legal drafting of consents/minutes → `corporate-legal:written-consent`, `corporate-legal:board-minutes` |
| "Are we in good standing?" "Is BOI still required?" | Entity compliance legal review → `corporate-legal:entity-compliance` |
| Pre-sale or lender diligence on corporate hygiene | `exit-readiness-program`, `lender-reporting-package` |
| Multi-entity consolidation | `holdco-consolidation-pack` |
| Sales-tax registrations | `sales-use-tax-compliance`, `state-income-tax-nexus` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Entity list: legal name, EIN, state and date of formation, entity type, tax classification, owners and % | Formation docs, cap table (Carta), tax returns | Yes | STOP. Build the register first; do not build a calendar on a guessed entity list. |
| States where each entity operates, has employees, property or nexus | Payroll (Gusto), sales data, leases | Yes | STOP for foreign-qualification and state items; ask. |
| Registered agent and address per state | Agent portal, SOS | Yes | Ask; mark "agent unknown" as a red flag. |
| Fiscal year-end per entity | CLIENT.md, returns | Yes | Ask. All fiscal-year dates shift with FYE. |
| Good-standing certificates (≤90 days old) | State SOS | Yes for diligence | Order; list as open. |
| Operating agreements, bylaws, minute books, stock ledgers | Counsel, data room | Yes | Mark minute book "not provided". |
| Credit agreement good-standing and reporting covenants | `covenant-compliance-tracker` map | If debt | Ask. |
| Insurance, UCC-1, trademark, license schedules | Broker, counsel, USPTO | Yes | Ask. |

## Procedure

**Model routing:** register build, date computation (including weekend/holiday shifts), and ICS generation are mechanical: script or Haiku subagent. Verification of state rules, the method choice for Delaware tax, BOI applicability, and entity-cleanup decisions need the top model, with counsel for dissolutions.

1. **Build the entity register.** One row per entity: EIN, state of formation, type, tax classification (check Form 2553 or 8832 acceptance letters), owners, bank accounts, registered agents, foreign qualifications, status. Reconcile to the org chart, cap tables and filed returns. *Check:* every EIN on a filed return appears in the register; every register entity has a return or an "inactive" note.
2. **Verify status with each state.** Pull current good-standing status for each entity and each foreign qualification from the Secretary of State. *Check:* certificate or screenshot dated within 30 days is filed per entity; any "not in good standing / void / forfeited / revoked" status is a Priority-1 finding.
3. **Populate the federal anchor dates** (calendar-year entities; shift for FYE; weekend/holiday dates move to the next business day under IRC §7503): partnership and S-corp returns March 15 (15th day of the 3rd month); C-corp April 15 (4th month); extension Form 7004 gives 6 months (partnership/S-corp to September 15, C-corp to October 15); Form 5500 July 31 for calendar plan years (Form 5558 extends to October 15); payroll items belong to `tax-compliance-calendar`. *Check:* each date is computed from FYE by formula, not typed; 2027 dates are in `references/dates-and-state-rules.md`.
4. **Populate the state and entity items per state** from `references/dates-and-state-rules.md`: Delaware, California, Texas, New York, and each state in which the client operates. Delaware corporations: annual report and franchise tax due **March 1**; Delaware LLCs, LPs and GPs: **USD 400 annual tax due June 1** (Del. Code tit. 6 §18-1107(b)-(c) for LLCs, §17-1109(a)-(b) for LPs, §15-1208(a)-(b) for general partnerships that filed a statement of partnership existence; raised from USD 300 by 85 Del. Laws c. 273; the tax for a year is paid the following June 1, so confirm whether the payment due is the USD 300 or USD 400 year), no annual report. *Check:* each item cites the state authority; any item not verified from the state's own site is tagged `verify current`.
5. **Pick the Delaware franchise tax method every year.** The state's notice defaults to the Authorized Shares Method, which is usually the higher number for companies with many authorized shares and few issued. Compute both and file on the lower: Authorized Shares (USD 175 minimum; up to 5,000 shares USD 175; 5,001-10,000 USD 250; each additional 10,000 shares or portion USD 85) vs Assumed Par Value Capital (USD 400 per USD 1M of assumed par value capital, minimum USD 400). Maximum USD 200,000 (USD 250,000 for Large Corporate Filers) (8 Del. C. §503(a), (c)(4)); plus USD 50 annual report fee (8 Del. C. §391(a)(18)). *Check:* both computations shown; inputs (gross assets and issued shares from the prior fiscal year's Form 1120 Schedule L / financials) tied to the books.
6. **Governance items.** Annual shareholder/member meeting or written consent (elect directors/managers/officers, ratify prior acts, approve key matters); minute book current; stock ledger reconciled to the cap table (Carta); operating agreement amended after ownership changes; bank signer resolutions current; S-corp eligibility monitored (Form 2553 timely; shareholders eligible; one class of stock); intercompany agreements dated and signed; related-party loan notes current. *Check:* each entity has a consent or minutes for the last fiscal year; ledger and cap table reconcile share-for-share.
7. **Beneficial ownership (CTA/BOI): confirm status, then record it.** Status as of December 2026 (Federal Register document 2026-16576, 91 FR 52508, read in full): FinCEN published a final rule on August 14, 2026, effective August 14, 2026, that permanently adopts the March 2025 interim final rule: **no domestic (U.S.-formed) reporting company, and no U.S. person, must file or provide BOI**; a new company-applicant exemption was added; foreign-formed entities registered to do business in the U.S. with non-U.S. beneficial owners remain potentially subject. The research file's "final rule in 2026" is therefore confirmed. State-level beneficial ownership or annual-report disclosures can still apply, and banks keep separate customer due diligence duties (31 C.F.R. §1010.230). *Check:* the register carries a "BOI: exempt (domestic) / foreign: assess" column with the date reviewed; confirm the text at fincen.gov/boi before telling a client no filing is needed.
8. **Other recurring items.** Registered agent renewal and address changes; foreign qualification review (where the entity has employees, property, or regular business); business, professional and DOT licenses; sales-tax nexus review annually (economic nexus commonly USD 100,000 or 200 transactions, *South Dakota v. Wayfair*, 585 U.S. 162 (2018); thresholds vary by state); insurance renewals (GL, workers' comp audit, D&O, cyber); trademark and domain/SSL renewals; **UCC-1 lapse** at 5 years, continuation statement filed within the 6 months before lapse (UCC §9-515(a), (d)) for lender relationships. *Check:* each has an owner and a lead-time alert (60 days default; 90 for items needing signatures).
9. **Entity cleanup for inherited structures.** Inventory all entities; check good standing; classify dormant entities as dissolve (final returns, tax clearance or tax-status letters, cancellation) or reinstate (back fees and penalties); confirm each state registration; reconcile org chart to cap tables and returns. For each dissolution, compute cost to maintain (annual fees, taxes, agent, return preparation) vs cost to dissolve. *Check:* an action table with cost, deadline and counsel sign-off.
10. **Publish.** Master calendar (Sheet/ICS) with alerts at T-60 / T-30 / T-10 days; entity register; good-standing tracker; quarterly "next 60 days" memo. Stage everything: no filing, payment or consent is executed by this skill; label `proposed`.

## Entity register columns

| Column | Content |
|---|---|
| Entity / EIN | Legal name as on the formation document; EIN |
| Formation | State, date, file number |
| Type / tax class | Corp, LLC, LP; S-corp, partnership, disregarded (election date) |
| Owners | Holders and %, tied to cap table |
| FYE | For date computation |
| Qualified in | States with qualification date and file number |
| Registered agent | Name, renewal date |
| Good standing | Status, certificate date |
| BOI | Exempt (domestic) or foreign: assess; date reviewed |
| Next three deadlines | Computed, rolled, with owner |

## Decision rules & thresholds

| Condition | Rule |
|---|---|
| Entity not in good standing / void / revoked | Priority 1. Cure fees and penalties before any financing, sale, or contract signing; notify counsel; check lender rep and warranty |
| Delaware corp authorized shares method > APVC method | File with APVC; re-run annually (issued shares and assets change) |
| Delaware LLC with no activity | Still owes the annual tax (USD 400 under current 6 Del. C. §18-1107(b)) each June 1 until cancelled; evaluate cancellation if dormant |
| Dormant entity annual carrying cost > one-time dissolution cost within 2 years | Dissolve |
| Entity employs people or holds property in a non-formation state | Foreign qualification and state payroll/tax registration required; check |
| Ownership change | Update operating agreement, ledger, bank resolutions, S-corp eligibility within 30 days |
| Filing due date in ≤10 days with no owner/approval | Escalate to CFO |
| Law-dependent date not verified at the state's site this year | Tag `verify current`; do not present as confirmed |
| Entity with foreign owners or foreign formation | Assess BOI exemption individually; do not apply the domestic exemption blindly |

## Formulas

- **Delaware Authorized Shares tax** = USD 175 if ≤5,000 shares; USD 250 if 5,001-10,000; otherwise USD 250 + USD 85 × ⌈(shares − 10,000) ÷ 10,000⌉; capped at USD 200,000
- **Delaware APVC tax** = USD 400 × ⌈assumed par capital ÷ USD 1,000,000⌉ (minimum USD 400); assumed par = total gross assets ÷ total issued shares; capital = assumed par × authorized shares (use actual par if higher)
- **Late cost (Delaware)** = USD 200 penalty + 1.5% interest per month on tax and penalty (8 Del. C. §502(c) penalty, §504(c) interest; corp.delaware.gov)
- **Days to deadline** = due date − today, after weekend/holiday roll

**Worked example** (Delaware corporation, FY26 filing due March 1, 2027) [Calc]: authorized 10,000,000 shares; issued 4,000,000; gross assets USD 8.0M. Authorized Shares tax = 250 + 85 × ⌈(10,000,000 − 10,000) ÷ 10,000⌉ = 250 + 85 × 999 = **USD 85,165**. APVC: assumed par = 8.0M ÷ 4.0M = USD 2.00; capital = 2.00 × 10,000,000 = USD 20.0M; tax = 400 × 20 = **USD 8,000**. File under APVC, saving **USD 77,165**; add the USD 50 report fee. If filed three months late: 200 + 1.5% × 3 × (8,000 + 200) = **USD 569** (interest runs on tax and penalty) of penalty and interest, plus the risk of a void or not-in-good-standing status. (Note: the research file's "5M authorized shares → about USD 85k" figure corresponds to 10M shares; at 5M shares the tax is USD 42,665.)

## Deliverable

1. **Verdict first:** `12 entities; 10 in good standing; 2 need action (1 Delaware LLC unpaid June 2026 tax USD 300 [verify rate year; statute now USD 400] + USD 200 penalty + interest; 1 Texas franchise report due May 17, 2027). Next 60 days: 4 filings, USD 8,050 payable.`
2. Entity register (one row per entity, incl. BOI column).
3. Master calendar: entity | authority | filing | due date (rolled) | amount | owner | status | link; Sheet and ICS.
4. Good-standing tracker with certificate dates.
5. Delaware method comparison per corporation.
6. Cleanup action table (dissolve/reinstate, cost, deadline).
7. Quarterly "next 60 days" memo; **Not checked** list (e.g., "California FTB rates not verified at ftb.ca.gov"). Everything `proposed`.

## Red flags

- Administratively dissolved, void or revoked entity still operating or signing contracts.
- Missed Delaware franchise tax (void status after prolonged non-payment).
- S-corp with an ineligible shareholder (terminated election) or no timely Form 2553.
- Unfiled state returns where payroll exists; registered-agent lapse (missed service of process).
- Lender representation of good standing that is false.
- Stock ledger not reconciled to the cap table; no minutes for 2+ years.
- Authorized-shares-method tax paid by default for a startup-style share structure.
- Telling a foreign-owned entity that BOI no longer applies without checking.

## Common mistakes

- Typing dates instead of computing them from FYE and rolling for weekends.
- Treating the Delaware tax notice as the amount due.
- One calendar for the group instead of one per entity.
- Forgetting that dormant LLCs still owe annual fees.
- Assuming the CTA is repealed in every respect: the exemption is for U.S.-formed entities and U.S. persons; foreign entities and state rules remain.
- Letting UCC-1 financing statements lapse.

## Calendar review checklist

- Every entity in the register has a return or an inactive note; every EIN on a filed return is in the register.
- Dates are computed from FYE and rolled for weekends; none are typed.
- Each state item cites its authority and carries `verify current` unless checked this year.
- Good-standing certificates are dated within 30 days; BOI column reviewed and dated.
- Alerts exist at T-60, T-30 and T-10 days with an owner.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Each January | Roll the calendar to the new year; verify state dates and fees | Controller; CFO; counsel for changes |
| Quarterly | "Next 60 days" alert; good-standing refresh | Controller |
| Monthly | Status review of open items | Controller |
| On event (formation, ownership change, new state activity) | Update register, qualification, ledger | CFO; counsel |
| Annual (before March 1) | Delaware method comparison | CFO |

## Sources

- FinCEN, Beneficial Ownership Information Reporting: https://www.fincen.gov/boi ; Federal Register, "Beneficial Ownership Information Reporting Requirement Revision," Aug 14, 2026, doc 2026-16576 (text read at govinfo.gov 2026-12-08: "This rule is effective August 14, 2026"). **Verify current as of 2026-12-07.**
- Delaware Division of Corporations: https://corp.delaware.gov/paytaxes/ (read 2026-12-08: March 1 due date, USD 175/USD 400 minimums, USD 200,000/250,000 caps, USD 50 fee, USD 200 + 1.5% per month; 8 Del. C. §§502, 503, 504(c); 6 Del. C. §18-1107: USD 400 LLC tax due June 1). The corp.delaware.gov FAQ page still shows USD 300; the Code and the LLC tax page show USD 400.
- IRC §§6072(a)-(b), 6081(a)-(b), 7503; Treas. Reg. §1.6081-3(a) (automatic 6-month extension); Form 5500-EZ instructions (7th month; Form 5558 extension up to 2½ months); 8 Del. C. §§502, 503; 6 Del. C. §18-1107; UCC §9-515; 31 C.F.R. §1010.230.
- Research: `research/06-strategic-cfo-holdco.md` §2.20.
