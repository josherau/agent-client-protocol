---
name: client-context-setup
description: >-
  Creates or updates the per-client context file (clients/<client>/CLIENT.md) that every CFO-stack skill reads first:
  legal entity map, tax classification, fiscal year-end, accounting basis, systems, materiality, approval matrix, banks,
  lenders and covenants, owners and cap table, advisors, key dates, plus the inputs the doctrine lenses need (owner tax
  profile, pricing model, owners' objectives). Pulls from connected systems before asking, then
  runs a short interview for the gaps. Use when onboarding a new fractional client or portfolio company, when "set up
  client", "new client", "update client profile", "entity map", or when any stack skill finds no CLIENT.md. Not for the
  close-specific profile (use close:close-setup) or the finance health assessment (use finance-health-diagnostic).
metadata:
  as_of: 2026-12-07
  jurisdiction: US
  depends_on: [cfo-operating-doctrine, close:close-setup]
  feeds: [cfo-router, cfo-operating-doctrine, all stack skills]
---

# Client Context Setup

Writes one file per client that removes the same 20 questions from every downstream skill, and prevents the most dangerous fractional-CFO error: applying one client's facts (entity type, FYE, covenant, basis) to another.

## Operating lens

Applies [`cfo-operating-doctrine`](../cfo-operating-doctrine/SKILL.md) to the client file. Lenses firing by default: risk and controls, cash and capital (as inputs). No tax or pricing bullet: this skill records the tax and pricing facts other skills use; it takes no position on them.

- **A blank lens input switches that lens off.** Owner tax profile, pricing model and owners' objectives decide which lenses can fire; a blank is named in the five-line summary as a gap, never filled by assumption, because every tax, hold-horizon or risk-appetite answer downstream rests on it. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#fiercely-private-owners-one-frank-go); [FW](../../resources/secret-cfo/FRAMEWORKS.md#decision-first-agenda))
- **Re-verify on the events that change decisions.** The 90-day clock is the floor; a refinancing, covenant waiver, entity election, acquisition or change in owner intent resets the fields cash, tax and capital skills read, so re-verify those before any external deliverable. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#inherited-finance-function-first-look-diagnostics); [FW](../../resources/secret-cfo/FRAMEWORKS.md#first-time-or-inherited-cfo-seat-reset))
- **The approval matrix names who owns the error under each limit.** Fill it with people, a second approver and a callback rule per limit; a matrix where one person creates vendors and releases payments is a finding in the first week, before any control design. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#payment-fraud-eight-controls-and-incident-response); [FW](../../resources/secret-cfo/FRAMEWORKS.md#delegation-of-authority-doa-and-board-decision-hygiene))
- **Record covenants and banks as cash facts.** Each covenant carries the section, test date and last known headroom, and each bank carries purpose and insured structure, so downstream cash skills start from usable cash and the breakpoint rather than from the reported balance. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#reported-cash-versus-usable-cash); [FW](../../resources/secret-cfo/FRAMEWORKS.md#covenant-breakpoint-method))
- **A conflict between sources is a finding.** A fiscal year-end that differs between ledger and return, or an owner on the cap table absent from the entity list, is recorded both ways and flagged to the user; silent reconciliation hides the control gap. ([FW](../../resources/secret-cfo/FRAMEWORKS.md#source-spot-checks); [FW](../../resources/secret-cfo/FRAMEWORKS.md#own-the-accounting-and-fix-the-chart-of-accounts-when-data-needs-twisting))

## When to use / when not

| Use | Route instead |
|---|---|
| New client or newly acquired portfolio company | Close checklist profile → `close:close-setup` (run after this; reuse fields) |
| Facts changed: new entity, lender, S election, FYE change, acquisition | Scoring the finance function → `finance-health-diagnostic` |
| Any stack skill reports "no CLIENT.md" | |

## Inputs

Pull first, ask second. The interview covers only what systems could not answer.

| Field group | Pull from | Ask if not found |
|---|---|---|
| Legal entities, EINs (last 4 only), state of formation, ownership % between entities | Accounting system entity list, Carta, prior tax returns | Yes |
| Tax classification per entity (C, S, partnership, disregarded) and S/check-the-box election dates | Prior returns, CPA | Yes |
| Fiscal year-end; accounting basis (cash / accrual / modified / tax basis / GAAP); assurance level (none / compilation / review / audit) and firm | Ledger settings, last FS report | Yes |
| Systems: GL, AP, cards, payroll, bank(s), CRM, billing, inventory, FP&A, cap table | Connected MCP servers (QBO, NetSuite, Xero, Kick, Mercury, Ramp, Gusto, Carta, HubSpot) | Confirm |
| Bank accounts by entity and institution; balances vs FDIC limit | Mercury/bank connectors | Yes |
| Debt: lender, facility, maturity, covenants (§ refs), reporting deadlines | Debt schedule, credit agreement | Yes |
| Owners, board, investors, guarantors | Carta, operating agreement | Yes |
| Approval matrix (who approves what USD amount), signers, callback contacts | Existing policy | Yes; if none, propose the default from `internal-controls-design` |
| Materiality for reporting (USD), rounding convention | — | Default: lesser of 0.5% revenue or 5% EBITDA (annual) |
| Advisors: CPA/tax preparer, auditor, attorney, banker, insurance broker | — | Yes |
| Key dates: tax deadlines, covenant tests, board meetings, renewals, audit fieldwork | Derived | Generated |
| **Lens input: owner tax profile.** Owners' resident states; who prepares owner returns; owner marginal-rate band as supplied by the CPA (never assumed); PTET elections by state; stock or interests that may be QSBS-eligible; basis tracking in place (Y/N); NOLs or credit carryforwards; pending elections and their deadlines | Prior returns, CPA, `owner-1040-integration` | Yes for pass-throughs; otherwise ask in round 2 |
| **Lens input: pricing model.** Revenue model (subscription, usage, project, unit, retainer); pricing metric; list vs typical pocket price; standard payment terms; contracts with pass-through or index clauses; top-10 customer share of revenue; last price change date | Billing, CRM, contracts | Yes |
| **Lens input: owners' objectives.** Hold horizon and exit intent (sell, pass on, hold indefinitely, target date); owners' cash needs (draw or distribution expectation, USD per year); risk appetite (maximum leverage or minimum cash the owners will accept); succession; non-negotiables (control, family employment, location) | Owner interview | Yes; one round, owners answer in their own words |

## Procedure

1. **Check for an existing file** at `clients/<client-slug>/CLIENT.md`. If one exists, load it, show `last_verified`, and work in update mode. Only changed fields are confirmed.
2. **Sweep connected systems.** Model routing: pulls and field extraction run in a Haiku subagent; consistency checks (step 4) and red-flag judgments stay with the top model. Record each field with its provenance: `[Data: QBO company info 2026-12-07]`.
3. **Interview** for the gaps. Ask a maximum of 5 questions per round, grouped, highest-consequence first: entity/tax type → FYE/basis → debt → approvals → advisors. A second round covers the lens inputs: owners' objectives first (they change every strategic answer), then owner tax profile, then pricing model.
4. **Consistency checks** before writing:
   - An S-corp in the entity map with more than one class of stock, or with an entity/non-resident owner, is an **eligibility red flag**. Route to `entity-selection-conversion`.
   - A ledger on cash basis while a lender agreement requires GAAP is a **reporting mismatch**. Route to `accounting-foundation-setup`.
   - A bank balance above USD 250K per depositor, per insured bank, per ownership category, not in ICS/sweep, is an **FDIC exposure**. Route to `bank-counterparty-risk`.
   - Missing covenant section references means there is **no covenant map**. Route to `covenant-compliance-tracker`.
   - Owners' stated cash needs exceed trailing free cash flow after debt service and tax distributions: **owner draws outrun cash**. Route to `distributions-and-payout-policy`.
   - Exit intent within 36 months with no clean KPI history or no reviewed financials: **exit-readiness gap**. Route to `exit-readiness-program`.
   - Pass-through entity with no owner tax profile: the tax lens cannot run. Record as `[Unverified]` and flag to the CPA.
5. **Write `CLIENT.md`** using the template below. Store no secrets, no full EINs/SSNs, no bank account numbers (last 4 only).
6. **Generate the key-dates calendar** from FYE, entity types, covenants and board cadence. Hand it off to `fractional-engagement-os` and `tax-compliance-calendar`.

## CLIENT.md template

```markdown
# <Client legal name> — client context
last_verified: YYYY-MM-DD   verified_by: <name>
## Entities
| Entity | State | Tax class | Election date | Owned by (%) | Books in | FYE |
## Accounting
basis: accrual-GAAP | assurance: review (Firm, FY25) | materiality_usd: 50,000 | rounding: USD K in decks
## Systems
GL: QBO | AP: Bill | Cards: Ramp | Payroll: Gusto | Bank: Mercury (op), Chase (ICS) | CRM: HubSpot | Cap table: Carta
## Banks & liquidity
| Bank | Entity | Purpose | Insured structure | Typical balance |
## Debt & covenants
| Lender | Facility | Maturity | Covenants (§) | Test freq | Report due |
## Ownership & governance
owners/board/investors/guarantors
## Approval matrix
| Action | ≤USD | Approver | Second approver | Callback required |
## Advisors
CPA / auditor / attorney / banker / broker
## Owner tax profile (lens input)
resident states | owner-return preparer | marginal-rate band (per CPA) | PTET elections | QSBS candidates | basis tracked | carryforwards | pending elections + deadlines
## Pricing model (lens input)
revenue model | pricing metric | list vs pocket | standard terms | pass-through/index clauses | top-10 customer share | last price change
## Owners' objectives (lens input)
hold horizon / exit intent + date | owner cash needs (USD/yr) | risk appetite (max leverage, min cash) | succession | non-negotiables
## Key dates (next 12 months)
## Known issues & red flags
```

## Decision rules & thresholds

| Condition | Action |
|---|---|
| `last_verified` older than 90 days, or a known event (acquisition, refinancing, election) has occurred since | Re-verify before any external deliverable |
| Field has no provenance | Mark `[Unverified]`. Downstream skills must treat it as missing. |
| Two sources conflict (e.g. ledger FYE ≠ return FYE) | Record both. Do not pick one silently. Flag for the user. |

## Deliverable

`clients/<client-slug>/CLIENT.md` (proposed until the user confirms), plus a 5-line summary:
- entity count and types;
- the 3 nearest deadlines;
- red flags found;
- fields still unverified, including any lens input left blank.

## Red flags

- S-corp eligibility breaches: second class of stock via disproportionate distributions, or an ineligible shareholder.
- Personal and business accounts commingled, or a guarantor on debt not listed as an owner.
- No written approval matrix while one person can create vendors and release payments.
- An entity in the org chart with no books, no return, or no bank account (or the reverse).

## Common mistakes

- Copying a prior client's file as a template and leaving stale facts in it.
- Recording "LLC" without the tax classification. LLC is a legal form, not a tax status.

## Cadence & ownership

Created at onboarding, re-verified quarterly and on any structural event. Owned by the engagement lead (the fractional CFO). The client owner confirms entity, tax and ownership facts.

## Sources

- Per-client context pattern from Headcount, F3-Insights and anthomakr finance-team-template (research `00` §3, §6).
- FDIC deposit insurance coverage rules: https://www.fdic.gov/resources/deposit-insurance/ — USD 250K per depositor, per insured bank, per ownership category.
- IRC §1361 (S-corporation eligibility).
