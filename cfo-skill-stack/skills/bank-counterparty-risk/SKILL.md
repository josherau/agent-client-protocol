---
name: bank-counterparty-risk
description: >-
  Maps what is actually FDIC-insured by ownership category, scores each bank's health from Call Report data (uninsured
  deposit share, CET1, marked CET1, unrealized losses), sets exposure limits, diligences ICS/CDARS and fintech sweep
  programs (Mercury, Brex, Rho; post-Synapse lessons), and writes the "bank fails Friday" 48-hour contingency plan.
  Use for "FDIC limit", "uninsured deposits", "bank risk", "SVB-style risk", "ICS", "CDARS", "sweep account",
  "Mercury insured up to $5M", "second bank account", "bank health". Not for investment tiers and yields
  (treasury-investment-policy), payment fraud (payment-fraud-controls), or lender covenants (covenant-compliance-tracker).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, treasury-investment-policy, cash-flow-model-builder]
  feeds: [treasury-investment-policy, erm-risk-register, board-pack-builder, payment-fraud-controls]
---

# Bank Counterparty Risk

Produces a Counterparty Map (every bank, broker and fintech, with the legally insured amount and the uninsured exposure per institution), a quarterly bank-health score, limits, and a tested contingency plan. Audience: CEO/CFO, board, lender (cash dominion), auditor (concentration of credit risk disclosure, ASC 825-10-50-20 and ASC 275 for uninsured balances). [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]

Governing principle: **insurance is per depositor, per insured bank, per ownership category. It is not per account, and "up to USD 5M" marketing language is only as good as the legal wrapper and the recordkeeping behind it.**

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to bank and fintech counterparty risk. Lenses firing by default: cash and capital, risk and controls. No tax or pricing bullet: this skill sets deposit limits, not commercial terms.

- **Measure days to access, not only insured dollars.** Insured and uninsured are the legal answer; usable cash is whether payroll and critical vendors can be paid the week the bank freezes the account, so test the "bank fails Friday" plan against the first payroll and the 13-week cash low point. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#treasury-policy-buried-risk-and-the-flip-chart-test))
- **The lending bank is also a cash counterparty.** A cash-dominion agreement or lender account covenant puts operating cash and credit in the same institution, so a stress at that bank hits both; clear any move of balances with the lender first and map the dominion accounts as part of the counterparty map. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#seven-lessons-on-managing-banks); [FW](../../resources/secret-cfo/FRAMEWORKS.md#debt-stacking-lender-types-and-loan-to-own-risk))
- **Look through the wrapper to the program bank.** One institution can be the program bank behind several fintechs and sweep products, so exposure that looks spread across five names can be one failure; size the shared program banks together. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#correlated-risk-sizing))
- **Would the insurance actually pay?** A balance counts as insured only with the ownership-category and recordkeeping evidence in hand; where a program cannot supply it, treat the amount as uninsured in the map. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#insurance-reality-check))
- **Do not reward yield on uninsured balances.** A treasury owner measured on yield will reach for sweep and fintech programs; set the owner's target on insured-or-liquid share and loss avoided, and keep the owner, the limit approver and the reviewer separate people. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#treasury-forecast-regimen-insured-cash-and-reasonable-worst-case); [FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response))

## When to use / when not

| Use | Route instead |
|---|---|
| "How much of our cash is actually insured?" | Which instruments and tiers to hold → `treasury-investment-policy` |
| Quarterly bank health review; a bank in the news | Payment release and fraud controls → `payment-fraud-controls` |
| Evaluating Mercury/Brex/Rho/ICS sweep claims | Covenant minimum liquidity test → `covenant-compliance-tracker` |
| Building a second operating bank and a contingency plan | 13-week forecast for the buffer → `cash-flow-model-builder` |
| Board risk heat map line for counterparty risk | `erm-risk-register` |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Account list: legal owner entity, institution, account type, ledger balance, average and peak balance, signers | Bank portals, Mercury MCP `getAccounts`, Ramp, statements | Yes | STOP and list unmapped entities and accounts. |
| Ownership-category facts (single entity vs subsidiaries, trust accounts, retirement plans, escrow/fiduciary funds) | Org chart, `client-context-setup` | Yes | STOP for the insured-amount calc; ask. |
| Bank identifiers (FDIC cert, RSSD) | FDIC BankFind (banks.data.fdic.gov) | Yes | Look up; if the bank cannot be matched, list as "unscored". |
| Latest Call Report (FFIEC CDR): RC-O uninsured deposits, RC-R regulatory capital, RC-B/RC-L securities unrealized loss | FFIEC CDR / FDIC BankFind | Yes for scoring | Mark "unscored"; treat as amber until scored. Never assume green. |
| Sweep/fintech agreements: program banks list, FDIC pass-through language, withdrawal terms | Fintech legal page, contract | Yes for any fintech | STOP on the coverage claim. Report "unverified, treat as uninsured above single-bank limit". |
| Credit agreement cash dominion terms | Data room | If debt | Note not checked. |

## Procedure

**Model routing:** Steps 1, 2 and 3 (account mapping, insured-amount arithmetic, Call Report pulls, score table) are mechanical: Haiku or a script. Steps 4 to 8 need judgment: top model.

1. **Classify each depositor and category** (12 CFR Part 330, eCFR current to 2026-12-01; verify current). Standard maximum deposit insurance amount (SMDIA) is USD 250,000 (12 CFR 330.1) per depositor, per insured bank, per ownership category:

| Category | Rule that matters to a company |
|---|---|
| Corporation, partnership, unincorporated association (business) | One category per legal entity: **all** its accounts at one bank aggregate to USD 250K. A separately incorporated subsidiary is its own depositor only if it is a distinct legal entity engaged in an independent activity; a division or d/b/a is not. |
| Single (sole proprietor, individual) | USD 250K across all single accounts of that person at the bank; a sole proprietorship's business accounts are the owner's single category. |
| Joint | USD 250K per co-owner. |
| Trust (revocable and irrevocable, combined by the rule effective April 1, 2024, 87 FR 4455) | USD 250K per owner per unique beneficiary, maximum USD 1.25M per owner per bank (5+ beneficiaries); 12 CFR 330.10(b)(1)-(2). |
| Certain retirement accounts (IRA, self-directed 401(k) held in the plan's name) | USD 250K per owner. |
| Employee benefit plan, escrow, fiduciary/custodial funds | Pass-through to each beneficial owner per FDIC recordkeeping conditions (12 CFR 330.5, 330.7). Coverage fails if records at the bank or intermediary are inadequate. |

   *Check:* each account row carries depositor, category, bank, insured = min(aggregate in category, 250,000), uninsured = remainder. Sum by bank reconciles to total ledger balance.
2. **Build the Counterparty Map.** Columns: institution, FDIC cert, entity, category, ledger/average/peak balance, insured, uninsured, % of total liquidity, purpose, signers, cash-dominion flag, days to move funds (wire T+0, ACH T+1), reciprocal/sweep flag. *Check:* uninsured + insured = ledger for every bank; number of independent banks stated.
3. **Score each bank quarterly** (FFIEC Call Report; thresholds are [Est] practitioner conventions except regulatory floors):

| Metric | Green | Amber | Red |
|---|---|---|---|
| Uninsured deposits ÷ total deposits (RC-O) | <30% | 30–50% | >50% (SVB ~94%, Signature ~90%) |
| CET1 ratio (regulatory well-capitalized floor 6.5%) | ≥10% | 8–10% | <8% |
| Tier 1 leverage (well-capitalized ≥5%) | ≥7% | 5–7% | <5% |
| Unrealized losses on AFS+HTM ÷ CET1 capital | <25% | 25–50% | >50% |
| Loans ÷ deposits | <85% | 85–95% | >95% |
| Deposit growth yoy; brokered deposits ÷ total | <20%; <10% | 20–30%; 10–20% | >30%; >20% |
| Public bank: equity or CDS drop in 30 days | <15% | 15–30% | >30% |
| Enforcement actions (OCC/FRB/FDIC orders) | none | informal (MOU) | formal order / PCA |

   Unrealized-loss thresholds are 25% and 50% of CET1 capital.
4. **Apply action rules.** Any red: reduce exposure to the insured amount within 5 business days. Two ambers: cap uninsured exposure at 25% of total liquidity. One amber: monitor monthly. Large G-SIB or regional >USD 100B assets: apply the same scoring but exposure limit is the policy limit in step 5.
5. **Set limits** (policy; [Est] template): at least two banks with live operating accounts, one a large bank (>USD 100B assets) and one relationship/lending bank. Uninsured exposure at any one bank ≤ the lesser of USD 5M or 25% of total liquidity, unless G-SIB, covered by a reciprocal/sweep structure verified in step 6, or collateralized under a written agreement (pledged securities, FHLB letter of credit). Payroll account separate, funded T−1, minimal balance. Tier 2 money in a government MMF at a fund company or broker with SIPC coverage (an MMF's assets are held by its custodian; a sponsor bank failure does not freeze them). Lender bank holds the covenant minimum, not excess.
6. **Diligence reciprocal and sweep programs** (do not accept a coverage claim without all items):
   - **IntraFi ICS (demand/MMDA) and CDARS (CDs):** a bank places your balance in increments under USD 250K across network banks; your bank keeps the relationship and one statement. Obtain: the current placement bank list, your right to exclude banks, per-customer cap, any waiting period, rate versus plain deposit, and whether your balance is reciprocal or "one-way" (one-way placements can be less liquid).
   - **Mercury** (verified Dec 2026 against Mercury's support page and vault page): deposits are held at partner banks, currently named as Choice Financial Group and Column N.A. (2023 materials also named Evolve Bank & Trust, so the list changes); sweep networks make funds "eligible" for up to USD 5M of FDIC insurance (advertised as spreading across up to 20 banks, 20 × 250K). Coverage is conditional on pass-through requirements. **Mercury Treasury** (MMFs and Treasuries via an affiliated adviser) is not a deposit and is not FDIC-insured. Verify current limits and partner banks on the day of review; they are vendor-reported.
   - **Brex and Rho:** Brex account is a program-bank sweep with advertised multi-million coverage plus Brex Treasury (government MMF/Treasuries, not FDIC); Rho Treasury is MMF-based plus partner-bank accounts. [U] vendor-reported; obtain the same diligence set.
   - **Diligence list:** program banks and their health scores (step 3 applies to each); sweep waterfall order; withdrawal timing; FDIC pass-through language and titling ("FBO customers"); who keeps the ledger (bank or fintech); reconciliation attestation (frequency, auditor); what happens if the fintech, not the bank, fails; SOC 1/SOC 2 report.
   *Check:* a one-page program memo per fintech with each item answered or "not provided".
7. **Apply the post-Synapse lessons** (Synapse Financial Technologies filed Chapter 11 in April 2024; reported more than 100,000 end users and about USD 265M locked [unverified at primary source: court and press figures, not retrievable], with ledger mismatches between Synapse and partner banks, notably Evolve Bank & Trust):
   - FDIC insurance protects against **bank failure**. It does not guarantee prompt access when a **middleware or fintech** fails and the ledger of "who owns which dollar" is unreliable. Pass-through insurance depends on the bank's own records.
   - Prefer structures where the bank, not the fintech, holds the ledger of record, or where you hold a direct account titled in your company's name.
   - Obtain direct-to-bank statements and online access to the partner bank, not only the fintech's dashboard. Reconcile monthly.
   - FDIC proposed (approved September 2024, published Oct 2, 2024 at 89 FR 80135; RIN 3064-AG07, 12 CFR Part 375) custodial-account recordkeeping and daily reconciliation requirements. No final rule was found in a Dec 2026 search: treat it as proposed.
   - Keep a 5-business-day operating buffer outside any fintech-held balance.
8. **Contingency plan ("bank fails Friday").** Pre-opened, KYC-complete second operating account with online wires enabled; 5-business-day buffer (payroll plus critical vendors) outside the primary bank; standing instructions for payroll provider, EFTPS and state tax payments to switch accounts; customer remit-to change letter pre-drafted for AR; recovery time objective 1 business day; tested annually. FDIC makes insured deposits available generally within 1–2 business days of a failure; uninsured balances become receivership claims with an advance dividend and an unknown recovery. *Check:* a dated test record (a live USD test wire from and to the backup account).
9. **Reporting.** Quarterly review memo to CFO/CEO, annual to board, `erm-risk-register` KRI line "uninsured cash %" (threshold below). Disclose concentrations above FDIC limits per ASC 825-10-50-20 in the footnotes. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]

Stage everything; never open, close or fund accounts, and never move cash. Label recommendations `proposed`.

## Decision rules & thresholds

| Condition | Action |
|---|---|
| Uninsured balance at one bank >USD 250K and bank amber or red | Reduce within 5 business days (to insured, ICS, or MMF). |
| Any red | Insured-only within 5 business days. |
| Two ambers | Cap at 25% of liquidity. |
| Fintech program banks undisclosed | Treat all above USD 250K as uninsured and escalate. |
| Uninsured exposure >1 month of operating disbursements | Do not chase 10–20 bp of yield; move or insure first. |
| VC-style concentrated deposits at a tech-focused bank | Sweep, ICS, or Treasury MMF. |
| Lender requires cash dominion at a bank scoring amber/red | Negotiate a DACA at a stronger bank or collateralization; list in the lender conversation. |
| Single bank holds >50% of total liquidity | Red flag on the dashboard regardless of score. |

Context ([Data], FDIC/press): SVB failure March 2023, ~93–94% uninsured deposits, about USD 42B outflow in a day [unverified at primary source: fdic.gov and federalreserve.gov not reachable].

**Deposit insurance reform status** (searched Dec 2026): bills introduced March 2026 (Main Street Depositor Protection Act and companion proposals for USD 5M–10M coverage of non-interest-bearing transaction accounts); a House Financial Services subcommittee hearing June 4, 2026; **no enactment found**. Plan on USD 250,000. Re-verify on congress.gov before any client statement.

## Formulas

- **Insured amount** (business entity at one bank) = min(aggregate balance, 250,000).
- **Uninsured exposure** = ledger − insured − (verified reciprocal/sweep coverage) − (collateralized amount, if documented).
- **Exposure limit** = min(USD 5,000,000, 25% × total liquidity).
- **Uninsured share of liquidity** = Σ uninsured ÷ total liquidity.
- **Marked CET1** = (CET1 capital − unrealized AFS/HTM losses) ÷ risk-weighted assets.
- **Unrealized loss ratio** = unrealized AFS+HTM losses ÷ CET1 capital.

**Worked example** (USD, balances at 2026-11-30) [Calc]. Total liquidity USD 9.0M: Bank A (tech-focused regional) USD 4.2M, Bank B (G-SIB) USD 2.3M, Treasury MMF USD 2.5M. Single entity.

| Bank | Insured | Uninsured | % liquidity uninsured |
|---|---|---|---|
| A | 0.25M | 3.95M | 43.9% |
| B | 0.25M | 2.05M | 22.8% (G-SIB, limit waived) |
| MMF | n/a (SIPC/2a-7) | 0 bank exposure | n/a |

Limit = min(5.0M, 25% × 9.0M = 2.25M) = **USD 2.25M**. Bank A uninsured 3.95M exceeds it by **USD 1.70M**. Bank A Call Report: CET1 capital 105, RWA 1,000 ⇒ CET1 10.5% (green); unrealized losses 40 ⇒ marked CET1 (105 − 40)/1,000 = **6.5%**, loss ratio 40/105 = **38.1% (amber)**; uninsured deposits 46% (amber). Two ambers ⇒ cap 25% of liquidity. Action: move at least USD 1.70M to ICS (verified placement list) or the MMF within 5 business days; proposal only.

## Deliverable

1. **Verdict line:** `USD 6.00M of USD 9.00M liquidity (66.7%) is uninsured at banks; Bank A exceeds the USD 2.25M limit by USD 1.70M and scores amber on two metrics. Action by 2026-12-14.`
2. **Counterparty Map workbook** (`Counterparty-Map.xlsx`): account-level insured/uninsured with formulas, auto-scored health columns citing Call Report date, limits and breaches.
3. **One-page Bank Risk Dashboard:** exposure by bank, score, trend vs prior quarter, breaches, actions with owner and date.
4. **Fintech/sweep program memos** with the step 6 diligence checklist answered.
5. **Contingency checklist** with last test date and owner.
6. **Not checked** list (unscored banks, unverified program banks, undisclosed entities).

House style applies: currency, units, period; [Data]/[Calc]/[Est] tags; conclusion first.

## Red flags

- All cash at one bank because of the lender relationship.
- Payroll provider tied to a single bank with no fallback.
- Fintech program banks undisclosed, or "insured up to USD X" where X relies on a third-party sweep with a waiting period.
- Treating coverage as per account instead of per depositor per category.
- Subsidiaries assumed to have separate coverage while operating as divisions.
- Balances at a bank with a recent formal enforcement action, negative AOCI exceeding half of CET1, or deposit growth >30% yoy.
- No tested second account; never wired a test.
- Reliance on pending legislation for higher limits.
- Fintech dashboard is the only statement source; no direct bank statement.

## Common mistakes

- Using total deposits instead of uninsured deposits as the headline risk metric.
- Scoring only the fintech and not each program bank.
- Treating money market fund and Treasury bill holdings as bank exposure, or conversely, treating a "Treasury" product at a neobank as an MMF without checking the legal wrapper.
- Forgetting trust and escrow accounts have their own category rules and recordkeeping conditions.
- Testing the contingency plan on paper only.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Monthly | Refresh balances and insured amounts | Controller |
| Quarterly (~45 days after quarter end, when Call Reports post) | Score banks; update map and dashboard | CFO |
| Event (bank in news, rating or enforcement action, new fintech) | Re-score within 3 business days | CFO |
| Annual | Contingency test; board report; policy limit review | CEO / board |

## Sources

- FDIC deposit insurance rules: fdic.gov/deposit-insurance; 12 CFR Part 330; trust accounts final rule, "Simplification of Deposit Insurance Rules", 87 FR 4455 (Jan. 28, 2022), effective April 1, 2024 (verified in the Federal Register; 12 CFR 330.10).
- FFIEC CDR / FDIC BankFind (banks.data.fdic.gov), Call Report Schedules RC-O, RC-R, RC-B.
- Federal Reserve, "Review of the Federal Reserve's Supervision and Regulation of Silicon Valley Bank" (April 2023); FDIC "Options for Deposit Insurance Reform" (May 2023).
- FDIC NPR "Recordkeeping for Custodial Accounts", 89 Fed. Reg. 80135 (Oct. 2, 2024), RIN 3064-AG07 (verified as a Proposed Rule in the Federal Register; no final rule found there as of 2026-12-08).
- IntraFi (intrafi.com) program terms; Mercury support "Understanding FDIC insurance" and mercury.com/vault (vendor-reported; verify on review date).
- ABA Banking Journal (Mar 2026) on deposit insurance bills.
- FASB ASC 825-10-50-20 (concentrations of credit risk). Verify current codification. [unverified at primary source: ASC codification is login-only and fasb.org ASU PDFs returned HTTP 403]
- Research corpus: `research/04-treasury-capital-risk.md` §2.3, §4. Web verification: `references/verification-log.md`.
