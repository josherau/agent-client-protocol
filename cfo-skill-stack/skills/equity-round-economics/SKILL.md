---
name: equity-round-economics
description: >-
  Computes the economics of an equity round: post-money and pre-money SAFE and convertible-note conversion, option
  pool top-up (pre-money shuffle), pro forma cap table and founder dilution, liquidation preference and participation
  waterfalls at multiple exit values, term-sheet comparison on proceeds to common, and anti-dilution adjustments
  (broad-based weighted average, narrow-based, full ratchet). Use when a user says "SAFE conversion", "dilution",
  "pro forma cap table", "option pool shuffle", "post-money cap", "liquidation preference", "participating preferred",
  "waterfall", "anti-dilution", "down round", or "compare term sheets". Not for running the raise (equity-fundraising-playbook),
  409A or grants (equity-incentive-design), QSBS eligibility (qsbs-1202-planning), or debt.
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, client-context-setup, equity-fundraising-playbook, equity-incentive-design, qsbs-1202-planning, cost-of-capital]
  feeds: [equity-fundraising-playbook, board-pack-builder, equity-incentive-design, scenario-stress-test, loi-term-sheet-builder, strategic-plan-3yr]
---

# Equity Round Economics

Produces the numbers behind an equity decision: what every SAFE, note and new investor converts into, who owns what after the round, what each holder receives at each exit value, and how a down round or a preference stack changes that. Audience: founders and owners, the board, investors' counsel, and the CPA preparing the cap table for the 409A and tax reporting.

Principle: **headline valuation is not the economics.** Compare term sheets by proceeds to common at exits of USD 15M, 30M, 60M, 100M and 250M, with the option pool, preference, participation and anti-dilution in the model. Every figure in this skill was verified by script (`references/worked-cases.md` reproduces the code); rerun it on client inputs and show the calculation.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to equity round economics. Lenses firing by default: value (terms against headline), tax (flags), cash and capital, people.

- **Pick the exit grid from what the board believes.** Compare offers at exit values the board thinks plausible, find the crossover exit where one term sheet overtakes another, and state the probability of exits below it; a higher headline that pays common less below the crossover is a bet, not an upgrade. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case))
- **The effective pre-money is headline minus the pool top-up.** An option pool created in the pre-money dilutes existing holders only, so compare offers on effective pre-money and on the pool sized to the hiring plan, not on the headline. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#seven-capital-features); [FW](../../resources/secret-cfo/FRAMEWORKS.md#capital-raise-game-plan))
- **Treat redemption and accruing preferences as debt-like claims.** A redemption right at preference plus accrued dividends is a cash call years out; test it against the company's funding capacity and covenants, and show the accrued preference at the redemption date beside the headline. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#equity-class-anatomy-and-archetypes))
- **Sign each convertible with the model open.** Every SAFE or note adds conversion at the next round; show founders the post-conversion ownership after each new instrument, since stacked forms dilute them by more than the last cheque suggests. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Tax lens: the round resets clocks.** A priced round invalidates the old option strike and starts holding periods on new stock, so freeze grants from the term sheet and route valuation and election questions to `equity-incentive-design` and `qsbs-1202-planning`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Read control as price.** Board composition, drag-along and veto rights transfer value without appearing in the waterfall; map who controls each reserved matter before comparing economics. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#director-types-and-board-design-2x2); [FW](../../resources/secret-cfo/FRAMEWORKS.md#board-types-by-ownership-and-control-of-votes))

## When to use / when not

| Use | Route instead |
|---|---|
| Convert SAFEs and notes at a priced round | Running the raise, data room, process → `equity-fundraising-playbook` |
| Pro forma cap table by round, founder dilution | 409A valuation, option grants, vesting design → `equity-incentive-design` |
| Option pool top-up sizing | QSBS eligibility, holding periods, caps → `qsbs-1202-planning` |
| Liquidation waterfall at several exits | Sale-process proceeds net of debt, escrow, earnout → `loi-term-sheet-builder` |
| Anti-dilution in a down round | Debt alternative to a down round → `debt-financing-selector` |
| Comparing two or more term sheets | Cost of equity vs debt → `cost-of-capital` |
| Pass-through (LLC) waterfalls with profits interests | Out of scope here; route to `technical-accounting-memo` and counsel |

## Inputs

| Input | Source | Req. | If missing |
|---|---|---|---|
| Cap table by class: shares outstanding, options granted and exercised, unissued pool, warrants, with grant prices | Carta (`cap_table__get__company`, `cap_table__list__securities`, read-only), Pulley, Excel, stock ledger | Yes | STOP. Never reconstruct from the deck. |
| Each SAFE and note: form (post-money vs pre-money; YC version), amount, cap, discount, MFN, interest rate and accrual dates, maturity, side letters (pro rata) | Executed instruments | Yes | STOP and list instruments not seen. |
| New round terms: pre- or post-money, raise, pool target (% post) and basis, liquidation preference multiple, participation, cap, seniority, dividends, anti-dilution type, pay-to-play | Term sheet | Yes | STOP the affected calculation; others proceed. |
| Existing preferred terms (prior series: price, preference, participation, seniority, conversion price) | Charter, prior SPA | Yes for waterfall and anti-dilution | STOP the waterfall. |
| Exit values to test; transaction fees; net debt; management carve-out | User, `scenario-stress-test` | Yes for waterfall | Default grid USD 15M, 30M, 60M, 100M, 250M labeled `[Est]`. |
| Holder tax facts (QSBS stock issued after 2025-07-04, S-corp status) | `qsbs-1202-planning` | Optional | Note QSBS interplay not checked. |

## Procedure

**Model routing:** steps 1, 2, 4, 5 and 8 (extract, compute, iterate waterfall, tie-outs) are mechanical: script or Haiku subagent writing to disk; the script is the verification. Steps 3, 6, 7 and 9 (instrument interpretation, term-sheet judgment, negotiation levers, recommendations) need judgment and stay with the top model.

1. **Load and reconcile the capitalization.** Fully diluted (FD) shares = common + preferred as converted + options granted + unissued pool + warrants + convertible securities as the converting instruments define. *Check:* FD total = stock ledger = Carta export; unissued pool and promised options separated; differences itemized, no plugs.
2. **Read each instrument as written.** For each SAFE/note record the formula in the executed form (not the typical one): post-money vs pre-money cap; definition of Company Capitalization (and whether the pool increase in the financing is included); discount; MFN; interest and accrual; conversion price = lower of cap price and discount price. *Check:* a one-line conversion formula per instrument with the clause cited.
3. **Convert SAFEs and notes** (Formulas). Post-money SAFE ownership = purchase ÷ post-money cap, measured before the priced round, including all converting SAFEs and notes, so SAFE dilution falls on existing holders, not on other SAFEs. Pre-money SAFEs and notes with pre-money caps dilute each other and need iterative or sequential conversion. *Check:* post-money SAFE ownership percentages sum to Σ(purchase ÷ cap) across instruments; each holder's shares × conversion price ≈ purchase amount (plus interest for notes).
4. **Solve the option pool top-up.** Target the unissued pool as a % of post-money FD. The top-up sits in the pre-money and dilutes existing holders, not the new investor (the "pool shuffle"). Solve algebraically (Formulas); never iterate by hand. *Check:* post-round unissued pool ÷ total = target; implied effective pre-money (headline pre-money less pool value) shown.
5. **Build the pro forma cap table** by holder: before, SAFE/note conversion, pool top-up, new money, after; percentage and share counts; founder ownership; preference stack total. Run scenarios: pool at 10/15/20%; round at three valuations. *Check:* shares × price = round amount; ownership sums to 100.00%; investor % = raise ÷ post-money.
6. **Model the preferences and the waterfall** (Formulas). For each exit: list securities in seniority order; determine conversion by equilibrium (each non-participating class converts if its as-converted payout exceeds its preference; iterate from the lowest preference per share); pay senior preferences, then pari passu or junior, then participating residual subject to caps, then common; deduct fees, debt and carve-out first. *Check:* payouts sum to the exit net of deductions to the dollar; no class receives less than zero; conversion decisions consistent (no class would switch if it could).
7. **Compare term sheets.** Run the waterfall for every offer on the same exit grid; show proceeds to common and effective founder share of proceeds; compute the crossover exit where one offer beats the other. Also compare: dividends (cumulative accrues into preference), seniority (standard pari passu vs stacked), pay-to-play, redemption, drag-along thresholds, board composition, protective provisions, no-shop. *Check:* the crossover exit and the break-even narrative: "offer A pays common more only above USD X".
8. **Anti-dilution for a down round.** Compute the new conversion price under the clause (broad-based weighted average, narrow-based, or full ratchet), the new conversion ratio, the extra as-converted shares, and the cascading effect on other holders' ownership. Check the carve-outs (exempted issuances) and any pay-to-play waiver. *Check:* ratio = old conversion price ÷ new; as-converted shares recomputed; total FD after adjustment shown.
9. **Tax and valuation flags** (no calculations here). New 409A after a priced round (30-45 days is practice [Est]; a valuation is not reasonable if it ignores later material information or is more than 12 months old, Treas. Reg. §1.409A-1(b)(5)(iv)(B)(1)); options struck at FMV (IRC §409A); founder 83(b) elections within 30 days (IRC §83(b)(2)); QSBS holding periods and issue-date tiers for stock issued after 2025-07-04 (route `qsbs-1202-planning`); S-corp one-class-of-stock limit (IRC §1361(b)(1)(D); Treas. Reg. §1.1361-1(l)). *Check:* flags listed with owner.
10. **Deliver as `proposed`** with formulas live in the workbook. Never sign, accept, or file anything.

## Decision rules & thresholds

| Condition | Rule (ranges are practitioner [Est] unless a source is cited; replace with a dated benchmark before quoting) |
|---|---|
| Liquidation preference | 1x non-participating is market standard (NVCA model); >1x or participating in a non-distressed deal is a red flag |
| Participation | Uncapped participating pays the investor ahead of common at every exit; ask for a cap of 2-3x total return or remove |
| Cumulative dividends | 6-10% accruing into the preference is investor-favorable; model it into the preference |
| Anti-dilution | Broad-based weighted average is standard; narrow-based is more investor-favorable; full ratchet: avoid |
| Option pool | Post-money 10-15% at Series A; pool shuffle in pre-money >15% is a negotiation item; size by 18-24 months of hiring plan |
| SAFE stack | Total SAFE ownership >25-30%, mixed forms (pre/post-money) or uncapped SAFEs: model and flag before the round |
| Seniority | Standard pari passu; stacked (last-in first-out) is a red flag outside distress |
| Redemption rights | After 5-7 years at preference plus accrued dividends; flag if company cannot fund it |
| Drag-along | Must require common-holder approval; flag if investors alone can drag |
| Board | Series A 2 common / 1-2 investor / 1 independent is typical `[Est]` |
| Control vs price | A higher-pre-money term sheet with participation can pay common less below a crossover exit (see example); decide on the exit distribution the board believes |
| 83(b) | Within 30 days of grant or purchase; missed election is not curable |
| Material event | Freeze option grants from term sheet to new 409A |

## Formulas

- **Round math.** Post = Pre + New money. Price per share = Pre-money ÷ pre-money FD shares (including converting SAFEs/notes and the pool top-up). New investor % = New money ÷ Post. New shares = New money ÷ Price.
- **Post-money SAFE** (YC post-money form; verify against the executed instrument): ownership = Purchase ÷ Post-money cap. Safe Price = Cap ÷ Company Capitalization (all issued shares, all converting securities, issued options and promised options, and the unissued pool, excluding a pool increase made in the financing except to the extent promised options exceed the pool). Conversion price = min(Safe Price, discount price = round price × (1 − discount)). Shares = Purchase ÷ conversion price. If SAFEs are the only converting items: SAFE shares = existing FD × s ÷ (1 − s), s = Purchase ÷ Cap. SAFE converts into shadow preferred with preference = purchase amount (1x).
- **Pre-money SAFE / pre-money-cap note**: price = Cap ÷ pre-money capitalization excluding the converting instruments (confirm the executed definition; if it includes other converting instruments, solve iteratively); stacked instruments dilute each other's percentages.
- **Convertible note**: shares = (principal + accrued interest) ÷ conversion price; interest simple = principal × rate × days ÷ 365; conversion price = min(cap price, round price × (1 − discount)).
- **Pool top-up (target p% unissued post-money):** with S = pre-round FD (including converting SAFEs and the existing unissued pool U), I = new investor %, total T = (S − U) ÷ (1 − p − I); new pool shares N = pT − U; investor shares = I·T.
- **Dilution** = 1 − old shares ÷ new total; holder new % = holder shares ÷ new total.
- **Non-participating conversion breakpoint** = Preference ÷ as-converted ownership %.
- **Participating payout** = min(exit, preference) + as-converted % × (exit − preference), then the cap: total ≤ cap multiple × investment unless converting is better; converts when as-converted % × exit > cap.
- **Anti-dilution (broad-based weighted average):** CP2 = CP1 × (A + B) ÷ (A + C); A = FD shares before issue, B = new money ÷ CP1, C = new shares issued. Narrow-based: A excludes options and other convertibles. Full ratchet: CP2 = new issue price. Conversion ratio = CP1 ÷ CP2.

**Worked example** (all [Calc], script-verified):

| Step | Result |
|---|---|
| Existing FD 8,000,000 (founders 7,000,000 + unissued pool 1,000,000); USD 1.0M post-money SAFE at USD 10M cap | s = 10%; SAFE shares = 8,000,000 × 0.10 ÷ 0.90 = **888,889**; Safe Price **USD 1.1250** |
| Series A USD 5.0M at USD 20.0M pre; pool top-up 1,000,000 shares in the pre-money | Pre-money FD = 8,000,000 + 888,889 + 1,000,000 = 9,888,889 |
| Round price | 20,000,000 ÷ 9,888,889 = **USD 2.0225**; new shares **2,472,222**; total **12,361,111** |
| Ownership | Series A **20.00%**; SAFE **7.19%**; founders **56.63%**; existing pool 8.09%; top-up 8.09% |
| SAFE vs discount | 20% discount price = USD 1.618 > cap price USD 1.125, so the SAFE converts at the cap: 44.4% below the Series A price |
| Note: USD 0.5M, 6% simple, 18 months, 20% discount | interest USD 45,000; shares = 545,000 ÷ 1.618 = **336,840** |
| Stacked SAFEs: two USD 1.0M post-money SAFEs at USD 10M cap | total 20% post-SAFE; founders 80.0% (10,000,000 total shares, SAFE price USD 1.00) |
| Same two as pre-money SAFEs | price USD 1.25; 1,600,000 shares; founders 83.3% (instruments dilute each other) |
| Pool target 10% unissued post with 20% investor, S = 8,888,889, U = 500,000 | T = 11,984,127; top-up **698,413**; investor shares 2,396,825; price **USD 2.0861**; check pre-money 20.0M |
| Down round USD 2.0M at USD 1.00 against Series A CP1 USD 2.00, FD 20,000,000 | B = 1,000,000; broad CP2 = 2.00 × 21 ÷ 22 = **USD 1.9091**; ratio 1.0476; 2,500,000 preferred → **2,619,048** common; full ratchet CP2 USD 1.00 → 5,000,000 |
| Waterfall, post-Series A (preferred A USD 5.0M, SAFE shadow USD 1.0M, common 9,000,000 as-if all granted [Est simplification: unissued pool shown sharing in proceeds; in a real waterfall it receives nothing]) | see tables below |

1x non-participating Series A (SAFE shadow series 1x non-participating) [Calc]:

| Exit (USD M) | Series A | SAFE shadow | Common |
|---|---|---|---|
| 5 | 4.167 | 0.833 | 0.000 |
| 10 | 5.000 | 1.000 | 4.000 |
| 30 | 6.000 (converts) | 2.157 | 21.843 |
| 100 | 20.000 | 7.191 | 72.809 |

Series A conversion breakpoint = USD 5.0M ÷ 20% = USD 25M. Same cap table with Series A **uncapped 1x participating**: common receives 3.138 / 18.202 / 69.169 at exits of 10 / 30 / 100, a loss to common of 0.862 / 3.641 / 3.640 versus non-participating.

Term-sheet comparison, USD 5.0M investment [Calc]: Offer A USD 20M pre, 1x participating (investor 20.0%); Offer B USD 17M pre, 1x non-participating (investor 22.73%); Offer C USD 20M pre, 1x participating capped at 3x. Proceeds to common (USD M):

| Exit | A | B | C |
|---|---|---|---|
| 15 | 8.00 | 10.00 | 8.00 |
| 30 | 20.00 | 23.18 | 20.00 |
| 60 | 44.00 | 46.36 | 45.00 |
| 100 | 76.00 | 77.27 | 80.00 |
| 250 | 196.00 | 193.18 | 200.00 |

A beats B for common only above **USD 146.7M**: the USD 3M higher pre-money costs common up to USD 3.4M (at a USD 22M exit, B's conversion point) at exits below that. Capped offer C beats B from about USD 66M and A from USD 55M (where A's uncapped participation overtakes the cap).

## Deliverable

1. **One-line verdict first:**
   > `Series A at USD 20.0M pre / USD 5.0M raise prices at USD 2.0225; founders end at 56.63% (from 87.5% of FD pre-SAFE); the participating-preferred offer pays common less than the USD 17M-pre clean offer at every exit below USD 146.7M.`
2. **Conversion schedule:** instrument | terms | price | shares | % post | clause cite.
3. **Pro forma cap table** (before / after) with share counts and %; pool math; preference stack.
4. **Waterfall tables** at the exit grid with conversion decisions; chart of breakpoints.
5. **Term-sheet comparison:** proceeds to common by exit, crossover exits, control-term comparison.
6. **Down-round table** (if applicable): CP2, ratio, shares, cascading ownership under broad / narrow / full ratchet.
7. **Flags:** 409A, 83(b), QSBS, S-corp, with owners.
8. Files: `Cap-Table-ProForma.xlsx` (formulas, not hardcodes), `Waterfall.xlsx`, reproducing script; labeled `proposed`.
9. **Not checked:** e.g. "Side-letter pro rata rights not provided"; "MFN SAFE terms not read".

House style applies: currency, units, period on every figure; [Data]/[Calc]/[Est]; conclusion first.

## Red flags

- Different SAFE forms (pre- and post-money) or caps in one stack; MFN SAFEs that reprice retroactively; side letters granting pro rata or MFN.
- Uncapped SAFEs; total SAFE ownership >25-30% before the priced round.
- Pool refresh confusion: pre- vs post-money basis, or top-up counted in the investor's price.
- Participating preferred without a cap, cumulative dividends compounding into the preference, multiples >1x, stacked seniority.
- Full-ratchet anti-dilution; narrow-based without a reason; pay-to-play missing in a down round.
- Redemption rights the company cannot fund; drag-along without common approval.
- Options granted before a 409A or after a term sheet; 83(b) elections missed.
- Cap table not matching the ledger; promised-but-ungranted equity omitted from capitalization.
- Waterfall that ignores transaction fees, debt or management carve-out.

## Common mistakes

- Treating pre-money and post-money caps as interchangeable.
- Computing SAFE shares on the wrong denominator (excluding other converting SAFEs).
- Forgetting the pool top-up sits in the pre-money, so the investor's price falls and founders absorb it.
- Assuming 1x means non-participating.
- Running the waterfall at one exit value; the crossover is the insight.
- Applying anti-dilution to the whole round instead of the affected series, or forgetting exempted issuances.
- Quoting dilution benchmarks with no source or year.
- Letting the unissued pool share in exit proceeds; in a real waterfall unissued options receive nothing.

## Cadence & ownership

| When | What | Owner / sign-off |
|---|---|---|
| Before term-sheet response | Pro forma and waterfall for each offer | CFO prepares; CEO and board decide; counsel reviews |
| At closing | Final conversion schedule and cap table | CFO with counsel; Carta/ledger updated by authorized officer |
| Within 30-45 days after a priced round | New 409A inputs | CFO; valuation firm |
| Each new financing, down round or secondary | Recompute anti-dilution and waterfall | CFO |
| Annually | Cap table reconciliation to ledger | CFO |

## Sources

- NVCA Model Legal Documents (term sheet, certificate of incorporation, stock purchase agreement): nvca.org/model-legal-documents. A fall 2026 update to seven documents was reported for 2026-11-16 (Baker Donelson alert, secondary); October 2025 update per Foley. Verify versions on nvca.org [unverified at primary source: nvca.org not reachable].
- Y Combinator SAFE documents (post-money SAFE, Company Capitalization, Safe Preferred Stock): ycombinator.com/documents. Conversion mechanics here follow the post-money form from memory of the instrument; read the executed document.
- IRC §409A; IRC §83(b); IRC §1202 (as amended by Pub. L. 119-21, stock issued after 2025-07-04: 50/75/100% at 3/4/5 years, USD 15M cap, IRC §1202(a)(1)(B), (a)(5), (b)(1)(B); see `qsbs-1202-planning`); Treas. Reg. §1.1361-1(l).
- Feld and Mendelson, Venture Deals; Cooley GO and Wilson Sonsini term-sheet guides (anti-dilution formula). Carta State of Private Markets for pool and dilution benchmarks (verify current).
- Research: `research/04-treasury-capital-risk.md` §2.11-2.12. Note: the research example's "5,000,000 preferred → 5,238,095 common" is corrected here to the USD 5.0M investment at USD 2.00 (2,500,000 preferred → 2,619,048 common).
- Verification code and extra cases: `references/worked-cases.md`.
