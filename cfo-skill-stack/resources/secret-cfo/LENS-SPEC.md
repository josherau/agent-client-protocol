# LENS-SPEC: adding an "## Operating lens" section to every skill

Phase 2 spec. Each skill in `skills/` gets one tailored `## Operating lens` section that applies the operating doctrine ([`skills/cfo-operating-doctrine/SKILL.md`](../../skills/cfo-operating-doctrine/SKILL.md), condensed in [`DOCTRINE.md`](../../DOCTRINE.md)) to that skill's own decisions. Three reference implementations are already applied: `close-process-design`, `holdco-capital-allocation`, `value-pricing-and-packaging` (text reproduced at the end).

## Contents

- [What the section is for](#what-the-section-is-for)
- [Placement and format](#placement-and-format)
- [Writing the bullets](#writing-the-bullets)
- [Tax and value bullets: when to include](#tax-and-value-bullets-when-to-include)
- [Edits outside the section](#edits-outside-the-section)
- [Procedure per skill](#procedure-per-skill)
- [Acceptance checklist](#acceptance-checklist)
- [Worked examples](#worked-examples)

## What the section is for

The doctrine is always on (session hook and `cfo-router` step 0), so the section must not restate it. Its job is to say **what the doctrine's moves mean for this skill's specific decisions**: which number is the real driver here, where cash and profit diverge in this domain, what the second-order effect of this skill's typical recommendation is, who games this skill's metric and how. A reader who already knows the doctrine should learn something about the domain from every bullet.

## Placement and format

- Heading: exactly `## Operating lens`.
- Placement: immediately after the purpose paragraph(s) under `# Title` (including any "Principle:" or "governing principle" paragraph), and before `## When to use`. If a skill has a separate "Produces" paragraph, place it after that.
- First line: one sentence, "Applies `cfo-operating-doctrine` to <domain>.", with the skill name linked to `../cfo-operating-doctrine/SKILL.md`, followed by either `Lenses firing by default: <list>.` or, for skills with no tax or value bullet, one clause saying why (e.g. "No tax or pricing bullet: this skill sets process, not commercial terms.").
- Then **4–7 bullets**. Format: `- **<Move, as an imperative or a claim, ≤8 words>.** <Application to this skill in 1–3 sentences, with a number, threshold or check where one exists.> (<anchor links>)`.
- Anchor links: `([FW](../../resources/secret-cfo/FRAMEWORKS.md#<slug>))`, several separated by `; `. A bullet drawn from the doctrine's house additions (tax lens) links `([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))`. Slugs are GitHub-style: lowercase, punctuation removed, spaces to hyphens (`Second- and third-order effects checklist` → `second--and-third-order-effects-checklist`). Every link must resolve (check below).
- Figures from the Secret CFO material are illustrative: tag them `[Est]` unless the skill already sources them.

## Writing the bullets

Each bullet is one thinking move from the doctrine sequence or a standing lens, or one Secret CFO framework, applied to this skill. Aim to cover at least three different doctrine steps or lenses across the bullets.

| Doctrine move | Ask of the skill | Typical bullet shape |
|---|---|---|
| 1 Frame / decider | Which decision does this output feed, and who makes it? | "Design back from the decision…", "Start from the decision, not the template" |
| 2 Number and driver | Which 1–3 drivers actually move this skill's headline figure? | "The driver is X, not Y" |
| 3 Cash before profit | Where do cash and profit diverge in this domain? | "Billing terms are price", "Usable cash, not reported cash" |
| 4 Timing vs performance | Which effects here are timing or policy, not performance? | "Flux must say timing or performance" |
| 5 Materiality | Where should this skill spend precision, and where accept an estimate? | "Materiality decides where precision goes" |
| 6 Second-order | What does this skill's usual recommendation trigger downstream? | "Second-order effects before launch" |
| 7 Incentives | Who games this skill's metric, and how? Who owns the number? | "Pay reps for the margin", "The approver owns the error" |
| 8 Pre-mortem | What makes this skill's output wrong? Correlated risks? | "Reasonable worst case on every line" |
| 9 Reversibility | Which of its recommendations are one-way doors? | "Door type on every acquisition" |
| 10 Confidence and trigger | What observable trigger should reopen this skill's conclusion? | "Revisit when X crosses Y" |

**Boilerplate test (mandatory).** For each bullet, ask: would it still make sense pasted, unchanged, into a different skill? If yes, rewrite it until it names this skill's objects (its accounts, metrics, steps, thresholds, counterparties). Bullets like "Always consider cash flow" or "Think about second-order effects" fail.

**Do not:**
- repeat a rule the skill already states (including its `### Secret CFO playbook additions`); a lens bullet may sharpen or connect it, never duplicate it;
- introduce a new tax rate, threshold, legal figure or ASC/IRC citation (those live in `references/rates-2026.md` and the skill's own procedure);
- quote the newsletter (paraphrase; a quote of 15 words or fewer only if indispensable, and rare);
- add generic leadership, politics or career advice;
- exceed 7 bullets.

## Tax and value bullets: when to include

Include a **tax-lens bullet** and a **value/pricing-lens bullet** only where the skill makes or informs a strategic or commercial decision (capital, price, structure, deal, entity, owner pay, distributions, growth, customer or supplier terms).

| Skill type (examples) | Tax bullet | Value bullet |
|---|---|---|
| Strategy, capital, M&A, financing, holdco (`holdco-capital-allocation`, `business-case-evaluator`, `loi-term-sheet-builder`, `debt-financing-selector`) | Yes | Usually (quality of revenue, price vs value of a target, pricing as the fix) |
| Pricing, profitability, working capital, spend (`value-pricing-and-packaging`, `ap-terms-and-early-pay`, `customer-product-profitability`) | Where taxability, timing or entity matters (sales tax on packages, deductibility timing) | Yes |
| Tax skills (`ptet-salt-planning`, `s-corp-owner-compensation`) | The skill is the tax lens: write the bullet as the cash/value consequence of the tax choice instead | Only if the tax choice changes price or terms |
| Accounting, close, audit, controls, compliance (`close-process-design`, `audit-close-out`, `information-returns-1099-w2`) | No, unless the skill's output directly sets a tax position | No |
| Reporting (`board-pack-builder`, `investor-update-writer`) | No | Only where the pack presents pricing or margin decisions |

The tax bullet never states a rate; it names the question (after-tax level, who pays, timing or character, election or deadline, exit consequence, state) as it arises in this skill, and routes to `tax-strategy-lens` (in build) or the specific tax skill.

## Edits outside the section

1. Add `cfo-operating-doctrine` as the first item of `metadata.depends_on`.
2. Keep `SKILL.md` at **450 lines or fewer**. If the section pushes it over, move the longest worked example, benchmark table or template from `SKILL.md` into a `references/*.md` file (one level deep; a table of contents if over 100 lines) and leave a one-line pointer. Never cut Procedure steps or Decision rules to make room.
3. Change no other line. Do not touch any `references/rates-2026.md`, legal figures, `resources/tax-strategy-atlas/` or `resources/pricing-research/`.

## Procedure per skill

**Model routing:** reading the skill and drafting candidate bullets can run on Sonnet; choosing the final 4–7 bullets and the boilerplate test need the top model or a top-model review pass.

1. Read the skill's purpose, Procedure, Decision rules and any `### Secret CFO playbook additions`. List the 2–4 decisions the skill makes or informs. *Check:* written down before drafting.
2. For each decision, walk the doctrine table above and the six lenses; keep moves that would change how this skill's procedure is run or read. *Check:* at least three different doctrine steps or lenses.
3. Find the best FRAMEWORKS.md entry for each move (search the TOC; `SKILL-INTEGRATION.md` lists the rows mapped to this skill). *Check:* each bullet has an anchor or is marked as a doctrine house addition.
4. Decide tax and value bullets with the table above.
5. Draft, run the boilerplate test, cut to 4–7 bullets.
6. Insert, update `depends_on`, check line count.
7. Validate:

```bash
python3 scripts/lint_skills.py <skill> && python3 scripts/check_canonical_facts.py
python3 - <<'PY' skills/<skill>/SKILL.md
import re, sys
from pathlib import Path
fw = Path('resources/secret-cfo/FRAMEWORKS.md').read_text()
slug = lambda h: re.sub(r'[^\w\- ]', '', h.strip().lower()).replace(' ', '-')
ok = {slug(h) for h in re.findall(r'^#{2,3} (.+)$', fw, re.M)}
bad = [a for a in re.findall(r'FRAMEWORKS\.md#([\w-]+)', Path(sys.argv[1]).read_text()) if a not in ok]
print('broken anchors:', bad or 'none')
PY
```

## Acceptance checklist

- [ ] `## Operating lens` sits between the purpose paragraph(s) and `## When to use`.
- [ ] Intro line names the lenses firing by default, or says why there is no tax/value bullet.
- [ ] 4–7 bullets; each passes the boilerplate test; at least three doctrine steps or lenses covered.
- [ ] Each bullet carries a working anchor, or links the doctrine for a house addition.
- [ ] Tax and value bullets present if and only if the skill makes or informs a strategic or commercial decision.
- [ ] No new rate, threshold, legal figure or long quote; Secret CFO figures tagged `[Est]`.
- [ ] `cfo-operating-doctrine` first in `depends_on`; `SKILL.md` ≤ 450 lines; lint and canonical-facts checks pass.

## Worked examples

These are the applied texts. Use them for tone, density and anchor format; do not copy bullets. Links are relative to a skill folder (`skills/<skill>/`), as they appear in the applied files.

### 1. Accounting skill: `close-process-design`

Why this shape: the skill sets process, not commercial terms, so no tax or value bullet. The bullets cover framing (step 1), materiality (5), balance-sheet-first habit, timing vs performance (4), incentives and ownership (7), and second-order speed effects (6).

#### Applied text

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to close design. No tax or pricing bullet: this skill sets process, not commercial terms.

- **Design back from the decision the numbers feed.** The binding date is the earliest external use (lender certificate, board pack, owner distribution decision), not a benchmark; a BD5 close nobody reads until BD15 buys nothing. Ask who decides what on these numbers, and when, before setting the target. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#management-accounts-eleven-principles); [FW](../../resources/secret-cfo/FRAMEWORKS.md#quarterly-versus-monthly-close))
- **Materiality decides where precision goes.** Spend reviewer hours where an error could change a reader's decision; below clearly trivial, accept the estimate and move on. A day saved on Low-rated accounts is worth more than a perfect prepaid schedule. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#close-speed-target))
- **Balance sheet first, then P&L, then cash flow.** Sequence BD2–BD4 so every High account is reconciled before flux starts; a P&L variance explained on an unreconciled balance sheet is a guess. Reconciling items are signals about source data, not plugs. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#accountant-in-chief-test); [FW](../../resources/secret-cfo/FRAMEWORKS.md#year-end-as-a-bigger-month-end))
- **Flux must say timing or performance.** Each flux explanation states whether the variance is timing (accrual, cutoff, reversal) or performance, and one-off or recurring; a "one-off" in three consecutive months is reclassified as run-rate in the review notes. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#variance-taxonomy-and-overlap-check); [FW](../../resources/secret-cfo/FRAMEWORKS.md#guidance-and-forecast-calibration-95-floor))
- **Named owners, and the approver owns the error.** One preparer and one reviewer per task and per High account, by name. Whoever approves manual JEs up to performance materiality ÷ 4 owns the error just under that limit; set the limit with that in mind. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response); [FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-control-environment))
- **Remove dwell time before adding people or software.** Most delay sits between steps; move work outside the close window (accruals forward, cutoff a day early) and fix the process before sizing the team. Pair days-to-close with post-BD5 adjustments: a faster close with more than 3 late adjustments is not faster. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#faster-close-smed-and-dwell-time); [FW](../../resources/secret-cfo/FRAMEWORKS.md#rebuilding-a-broken-finance-function-repair-while-running))

### 2. Strategy skill: `holdco-capital-allocation`

Why this shape: allocation is the most strategic decision in the stack, so tax and value bullets are included. Cash before profit and earn vs deploy lead because the skill's Step 1 sizes cash; the hurdle bullet sharpens, rather than repeats, the existing cost-of-capital dependency; the existing "Secret CFO playbook additions" (financial policy, eleven steps) are not repeated.

#### Applied text

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to capital allocation. Lenses firing by default: cash and capital, tax, value, people, risk.

- **Usable cash, not reported cash.** Size allocable cash from usable cash at the 13-week low point: strip restricted, trapped, float and minimum-operating cash entity by entity before Step 1. Cash that cannot be upstreamed (covenant baskets, minority holders, solvency tests) is not allocable; opcos hold no more than about 4–8 weeks of expenses and sweep the rest `[Est]`. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#eat-from-a-smaller-plate-operating-company-cash-cap))
- **Earn vs deploy.** Opcos own maintainable free cash flow; growth capex, growth opex, M&A and distributions are decided only in the allocation forum. Police "maintenance" labels: a request that adds capacity is growth and joins the ranking. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#maintainable-free-cash-flow-mfcf-earn-vs-deploy); [FW](../../resources/secret-cfo/FRAMEWORKS.md#open-envelope-triage-and-2x2-growth-screen))
- **Hurdle at the margin.** When the next dollar comes from a revolver draw, seller note or mezzanine, rank uses against the higher of that marginal cost and post-raise WACC, not the blended rate from `cost-of-capital`; compare on NPV per dollar. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#discount-rate-higher-of-marginal-cost-and-post-raise-wacc))
- **Tax lens: rank on owner-level, after-tax cash.** Paydown returns are after-tax rates; hold-vs-sell uses proceeds after entity- and owner-level tax on the actual basis; retained earnings at a pass-through still create owner tax distributions that come before any reinvestment. Route structure questions to `tax-strategy-lens` (in build), `ma-tax-structuring`, `qsbs-1202-planning`. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Value lens before Fix or Sell.** Diagnose the ROIC gap first: price below value (route `pricing-economics`), a cost line out of line, or a structurally bad business. Do not starve a Harvest opco to dress EBITDA before a sale; buyers discount it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-bucket-failure-diagnosis); [FW](../../resources/secret-cfo/FRAMEWORKS.md#real-earnings-versus-exit-optics))
- **Pre-mortem and door type on every acquisition and Sell line.** Add a reasonable-worst-case column; the gap to base is execution risk. An acquisition is a one-way door and cannot fix an underperforming core. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#hard-vs-soft-returns-and-reasonable-worst-case); [FW](../../resources/secret-cfo/FRAMEWORKS.md#acquisition-financing-after-a-covenant-breach-six-steps))
- **The requester owns the return.** The GM who asks for growth capital owns the promised return at the 12- and 36-month post-audit; bonus on controllable cash plus a slice of group cash, never revenue alone. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#three-layer-capital-allocation-with-post-investment-review); [FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-accountability-grid-target-grid-and-performance-grid))

### 3. Pricing skill: `value-pricing-and-packaging`

Why this shape: the value lens is the skill itself, so its bullets push past the skill's EVC method into the doctrine moves it lacked (other levers, incrementality, second-order, cash timing, pass-through, incentives). The tax bullet is about taxability of the package, the tax question a packaging decision actually raises.

#### Applied text

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to pricing and packaging. Lenses firing by default: value, cash, tax (taxability), people (deal desk).

- **Price is one of three levers.** If EVC minus the floor is thin, the durable fix is raising the value line (fences, outcomes, proof) or lowering cost-to-serve, not a lower price; price alone is a short-term weapon. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#price-cost-and-value-equilibrium))
- **Floors on the increment.** Set floors on the variable cost and cost-to-serve a tier actually triggers (onboarding, support hours, hosting), not absorbed gross margin, and keep the floor CM% high enough to carry fixed cost. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#contribution-margin-and-incrementality-for-decisions))
- **Second-order effects before launch.** Model downgrade flows, the reference price a new tier sets for existing accounts and renewals, channel-partner margin, and how the deal desk will discount the new list; a tier-mix miss is a price miss. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#second--and-third-order-effects-checklist))
- **Billing terms are price.** Annual upfront vs monthly, usage billed in arrears and payment terms move cash more than ARPA moves profit; show cash collected per account over the first 12 months by tier next to ARPA. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#cashflow-megaphone-chess-vs-poker); [FW](../../resources/secret-cfo/FRAMEWORKS.md#subscriber-cash-lifecycle-versus-cac-payback))
- **Build pass-through into the package.** Where a tier carries a volatile input (AI compute, freight, licensed content), write the repricing mechanism (index, cap, true-up date) into the terms and protect gross profit dollars per unit, not margin percent. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#commodity-surcharge-pass-through-governance); [FW](../../resources/secret-cfo/FRAMEWORKS.md#hybrid-tech-industrial-cfo-skills))
- **Tax lens: taxability of the package.** Bundling a component some states tax (SaaS, digital goods) with non-taxable services, or moving to usage pricing, can change sales-tax treatment and invoice separation requirements state by state; run `sales-use-tax-compliance` before the price book is published. ([doctrine](../cfo-operating-doctrine/SKILL.md#tax-lens-house-addition))
- **Pay reps for the margin, not the logo.** Commission on bookings at list with no margin floor pays reps to discount the new tiers; set floors and clawbacks with `sales-comp-margin-design`. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#sales-commission-design-from-the-sales-model); [FW](../../resources/secret-cfo/FRAMEWORKS.md#bonus-design-causal-link-blend-and-perverse-metric-check))
