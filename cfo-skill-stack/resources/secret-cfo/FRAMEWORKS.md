# Secret CFO framework library

Consolidated from the three mapper batches (`_work/frameworks-1.md`, `-2.md`, `-3.md`) covering 297 issue notes, 2023-05-13 to 2026-12-05. 340 frameworks after merging duplicates across batches, in 16 themes. Every entry is restated in our own words; figures are as the author gives them (USD unless marked) and are illustrative unless a source is named. Sources are issue-note filenames in `issues/`. A "US note" flags UK, EU or IFRS framing.

Entry format: **Use it for** (when it applies), **Rules / steps**, **Numbers** (thresholds he uses), **US note** (where relevant), **Sources**.

## Contents

- [His CFO operating philosophy](#his-cfo-operating-philosophy)
- [CFO role & operating system](#cfo-role--operating-system) (50)
- [Strategy & capital allocation](#strategy--capital-allocation) (29)
- [Cash, liquidity & treasury](#cash-liquidity--treasury) (19)
- [Forecasting & budgeting](#forecasting--budgeting) (7)
- [Reporting, board & storytelling](#reporting-board--storytelling) (25)
- [Performance management & KPIs](#performance-management--kpis) (20)
- [Cost management & efficiency](#cost-management--efficiency) (16)
- [Pricing, customers & revenue](#pricing-customers--revenue) (9)
- [Working capital](#working-capital) (14)
- [Financing & capital structure](#financing--capital-structure) (19)
- [M&A, PE & valuation](#ma-pe--valuation) (25)
- [Accounting, close & controls](#accounting-close--controls) (17)
- [Crisis & turnaround](#crisis--turnaround) (13)
- [People, team & comp](#people-team--comp) (21)
- [AI, systems & data](#ai-systems--data) (27)
- [Career & leadership](#career--leadership) (29)

## His CFO operating philosophy

1. **Cash before profit.** Cash is the water level and cashflow the fill rate; ask what a decision does to cash before what it does to EBIT, because operating choices move cash many times more than profit. (2023-10-14-cash-is-not-king.md; 2023-12-16-how-to-build-a-cashflow-culture.md; 2026-01-03-not-all-cash-is-created-equal-cashflow-mastery-i.md)
2. **Separate earning cash from deploying it.** Operations own maintainable free cash flow; growth capex, growth R&D and dividends are decided centrally, in one forum. (2023-10-21-m-f-cashflow.md; 2025-09-02-old-vs-new-when-to-change-your-erp.md; 2026-10-23-maintainable-free-cashflow-in-real-life.md)
3. **Survival is sized, not hoped for.** Hold enough liquidity to get through a 1-in-20 downside over 18 months; a hole in the 13-week is an emergency, a hole at month 15 is a plan. (2023-11-18-18-month-cashflow-forecasts.md; 2024-06-22-your-practical-guide-to-capital-allocation.md; 2026-11-17-accounting-for-gta-vi-an-mfcf-special.md)
4. **The CFO is the guardian of fact.** Label fact versus judgment, never surprise the CEO or the board, and correct a misleading message because staying silent is a position. (2024-01-06-what-do-boards-do-anyway.md; 2025-06-10-the-cfo-tightrope-when-your-ceo-board-want-different-things.md; 2025-07-01-flexible-capital-where-is-your-breaking-point.md)
5. **Strategy is choice, and capital is the proof.** Fix the capital envelope before ranking projects, fund only what the plan can afford, and judge soft-return bets on a reasonable worst case. (2024-08-03-strategic-finance-part-i-more-than-a-bean-counter.md; 2025-03-08-pushing-the-capex-envelope-but-not-your-luck.md; 2024-06-08-how-to-fund-growth-and-when-not-to.md)
6. **One plan, jointly owned.** There is one budget (the bottom-up one) with named owners who commit to it; the long-range plan exists to force trade-offs, not to forecast. (2023-05-13-mastering-the-art-of-corporate-budgeting.md; 2025-05-10-long-range-plans-where-dreams-go-to-die.md; 2025-05-17-budget-blunders-why-speaking-fluent-finance-wont-get-you-very-far.md)
7. **Reporting exists to change behaviour.** Every report states what happened, why, so what and now what, with owners and dates; reports that change nothing get killed. (2025-04-05-reporting-is-dead-long-live-reporting.md; 2025-04-19-your-reporting-doesnt-need-to-suck.md; 2024-12-07-intangible-liabilities.md)
8. **Balance sheet first.** Controllership comes before FP&A and strategy; losing control of the balance sheet is the usual way finance leaders get fired. (2024-02-17-when-control-isnt-an-option.md; 2025-01-07-does-a-cfo-need-to-be-an-accountant.md; 2025-07-29-squad-metrics-giving-credit-where-it-s-due.md; 2026-01-06-accountant-in-chief-should-the-cfo-or-controller-own-the-books.md)
9. **Decide on the increment.** Use cost behaviour and contribution margin, not absorbed gross margin, and remember fixed cost is far easier to add than to remove. (2024-07-06-costs-behaving-badly.md; 2026-02-17-marginal-impact-contribution-margin-vs-absorption-costs.md; 2026-06-20-incremental-thinking-the-growth-cfo-iii.md)
10. **Credibility is calibrated.** Guide so the floor holds about 95% of the time; lenders and buyers pay for consistency, not for heroics. (2025-02-04-the-fast-track-what-do-cfos-look-for-in-analysts.md; 2025-06-28-the-cfos-ethical-tightrope.md; 2024-04-06-why-businesses-fail.md)
11. **The leanest control that works.** Start from the legal minimum, justify each added control by its benefit, and match the control set to the company's stage. (2024-02-10-balancing-control-with-growth.md; 2025-01-14-walking-the-tightrope-driving-performance-vs-the-need-for-control.md; 2025-11-22-finance-in-the-front-office-scaling-a-finance-function-iv.md)
12. **Automation is earned, and a human signs.** Default to deterministic tools, use AI where judgment is needed and errors are tolerable, and keep an audit trail and a named accountable person. (2024-09-05-one-on-one-interview-series-eric-glyman-ceo-of-ramp.md; 2026-02-19-can-cfos-control-for-rogue-ai-errors.md; 2026-04-11-inside-the-black-box-ai-for-cfos-ii.md)

## CFO role & operating system

### Director types and board design (2x2)
- **Use it for:** Onboarding to a board, scoping a CFO's influence, or designing governance for a client.
- **Rules / steps:** Classify every director on two axes: executive vs non-executive, and independent vs interested (has a material financial stake or depends on board pay). Board behaviour follows the mix, so the CFO should know what kind of board they face before acting. Three board duties: challenge management privately, support publicly, enable delivery.
- **Numbers:** Typical public board 8-12 directors, nearly all independent, 1-2 management seats. PE board directly represents 95%+ of shares. Public boards meet 8-10 times a year, about one extra prep day per meeting.
- **US note:** The distress "creditor duty shift" framing is UK-style; US directors' duties (care, loyalty, good faith, business judgment rule, state law) differ in detail.
- **Sources:** 2024-01-06-what-do-boards-do-anyway.md; 2024-01-13-how-boards-actually-work.md; 2025-02-04-the-fast-track-what-do-cfos-look-for-in-analysts.md

### Board relationships for the CFO
- **Use it for:** Before each board cycle; new, young or fractional CFOs facing a client board; accepting a board or advisory seat.
- **Rules / steps:** Act as the guardian of fact in the boardroom. Invest in the Chair and the audit (and compensation) committee chairs through one-to-ones before you need them: start with the most accessible director, offer something useful (a private numbers session), ask for advice. Pre-wire disagreements and never blindside the CEO; agree proposals with the CEO first and line up informal backers. Know your numbers and your recommendation, borrow an experienced CFO to call, and calibrate closeness to local governance culture (continental boards expect less informality). Check D&O cover before taking any seat. A Chair who calls you directly is the signal the relationship works.
- **Numbers:** Informal backer mandates 12-18 months; a 10-year age gap with the boss is now common.
- **Sources:** 2024-01-06-what-do-boards-do-anyway.md; 2024-01-13-how-boards-actually-work.md; 2026-05-12-work-of-art-designing-working-capital-for-growth.md; 2026-11-05-when-you-are-the-baby-in-the-boardroom.md

### Board types by ownership and control of votes
- **Use it for:** First 30 days with a new client or board; owner-managed two-partner clients.
- **Rules / steps:** SMB, PE, ordinary public, "represented" public and dual-class boards behave differently depending on who controls the votes. In dual-class or founder boards the board becomes advisory and the CFO is squeezed between founder and board. A 50/50 owner structure needs a written deadlock mechanism (default "no", call option, etc.).
- **Numbers:** Examples cited: Berkshire about 37% control; Meta about 13% economic ownership, about 54% votes, 10 votes per class-B share. Shareholder-reserved matters: director appointment, dividends, auditors, executive pay.
- **Sources:** 2024-01-13-how-boards-actually-work.md

### Delegation of authority (DOA) and board decision hygiene
- **Use it for:** Drafting a DOA schedule; diagnosing a breach.
- **Rules / steps:** The board sets what management may do without approval; the CFO polices it and builds the controls behind it. Contentious items are settled before the meeting; a board that never disagrees is too soft and one that votes on everything is dysfunctional. A board-approved strategy and the long-range plan are the reference for most decisions.
- **Numbers:** Example: board approval for capex above $5m (an operations VP committed $7m); the long-range plan frames about 80% of board decisions. A $15m board limit appears in the capex approval entry.
- **Sources:** 2024-01-13-how-boards-actually-work.md; 2025-03-22-burn-the-boats-making-capex-approval-decisions.md

### CEO-CFO relationship and the CEO tightrope
- **Use it for:** Engagement set-up; conflict with a founder or between CEO and board.
- **Rules / steps:** (1) Choose the CEO carefully, including calls to former CFOs. (2) Check in daily and know their top three concerns. (3) Be self-sufficient on finance. (4) Agree boundaries up front: disagree and commit, except on accounting and reporting (CFO decides, transparently), decisions outside delegated authority, and personal reputation. (5) Disagree privately, present a united front, never surprise the CEO in the boardroom. The CFO answers to the truth as well as the org chart (CEO, board, sponsor, audit committee): correct misleading board messages because silence is not neutral, label each statement as fact or judgment, and pick battles sparingly. Dislike is workable if there is respect and shared goals; no respect and no rapport is the red flag.
- **Numbers:** Call if more than 24 hours pass without contact; author's case about 15-20 disagreements a year with the CEO agreeing about 95% of the time; first impressions can reverse after about six months.
- **Sources:** 2024-10-05-c-suite-politics-part-i-partners-in-crime.md; 2025-06-10-the-cfo-tightrope-when-your-ceo-board-want-different-things.md

### CXO peer politics: nine tips
- **Use it for:** Managing peers with no formal authority.
- **Rules / steps:** Meet the CXO group without the CEO monthly; be nice but enforce boundaries; adapt style per peer; keep an emotional bank account in credit; do not burn bridges or gossip; use "teeth" (budget, payments, CEO access) sparingly; raise a toxic peer with the CEO only as a precise, business-case "sniper shot".
- **Numbers:** Ask-to-give about 1:10; CXO meeting about 1 hour plus a group dinner, rotating chair. Boundary examples: capex deposit committed without finance; 30 extra days of payment terms given by sales.
- **Sources:** 2024-10-12-c-suite-politics-part-ii-the-vipers-nest.md

### Seven survival rules for a demanding founder-led CFO seat
- **Use it for:** Fractional CFO for a high-intensity owner; onboarding question "which number do you actually steer by?".
- **Rules / steps:** Be a missionary not a mercenary; try the moonshot instead of managing expectations; think from first principles; automate only well-defined processes; adopt the founder's pet metric; operate at wartime pace; know the escalation line and spend credibility sparingly. The "idiot index" (finished-part cost divided by raw-material commodity cost) is the example pet metric.
- **Numbers:** A "100x" target of which 25% lands is still 25x; ten years as a regular CFO is said to teach about as much as one year in chaos.
- **Sources:** 2024-01-27-how-to-survive-as-elons-cfo.md

### Seven mindsets of the CFO
- **Use it for:** Hiring or coaching a finance leader.
- **Rules / steps:** Winning, independence, long term, urgency, delegation, controlling, kaizen. They are tensions to balance, and the CFO owns business outcomes and the controls behind the signature. Used as a hiring screen for VPs of Finance.
- **Numbers:** Function vision about 3 years; board presentation for an internal candidate: 3-5 key points on 3-5 slides, start/stop/continue with 3 items each.
- **Sources:** 2024-11-30-the-7-mindsets-of-the-cfo.md

### Seven ways the CFO must adapt (the 2035 CFO)
- **Use it for:** Role design and self-assessment.
- **Rules / steps:** Two atomic duties (value creation, asset protection) stay; adapt by maximising personal and team impact, focusing on the unautomatable (decisions, relationships, accountability), staying the last generalist, externalising finance thinking, earning ownership of non-financial data, being a public face, and doubling down on controllership. Test: personally productive but weak function equals bottleneck; strong function with low personal impact equals a "glorified mailbox".
- **Numbers:** Relationship test: enough credit to ask for something unreasonable and get it. Anecdote: 80-hour weeks cut by 20-25 hours while impact rose tenfold.
- **Sources:** 2025-02-15-the-2035-cfo.md

### First-time or inherited CFO seat reset
- **Use it for:** First 90 days of any inherited finance function.
- **Rules / steps:** Promote yourself mentally; find out why the predecessor really left; review the function as an outsider would; call out balance-sheet problems early. Diagnose a non-communicating peer or CFO as skill, will or hill (competing priorities), most often hill; fix process first.
- **Numbers:** About 30 days to flag balance-sheet problems before they become yours.
- **Sources:** 2025-02-11-words-of-wisdom-any-advice-for-a-first-time-cfo.md

### Fiercely private owners: one frank go
- **Use it for:** Agreeing a minimum reporting pack with restrictive owners.
- **Rules / steps:** Restricted information rights in owner-held businesses usually reflect shareholders not wanting pay disclosed. Make one blunt attempt to change the policy, with alternatives lined up, before deciding to stay or leave. An internal candidate pitches three slides (working, not working, priorities) and asks what is needed to be considered.
- **Numbers:** none
- **Sources:** 2025-03-04-challenge-accepted-dealing-with-fiercely-private-businesses.md

### Protect thinking time
- **Use it for:** Fractional CFOs juggling several clients.
- **Rules / steps:** An open door should be scheduled; block unmovable focus time, go physically and digitally offline, and brief an assistant as a gatekeeper. Use it for non-urgent, important work.
- **Numbers:** One afternoon a week, or at least a couple of two-hour slots.
- **Sources:** 2025-02-18-moment-of-zen-deep-thinking-vs-doing.md

### Traits of a great C-suite
- **Use it for:** Assessing a client's leadership team.
- **Rules / steps:** Good executing teams focus on detail, zoom in and out, decide quickly, focus on customer and business results then systematise, and disagree openly then commit.
- **Numbers:** Author's claim: up to 10x difference in business value (opinion).
- **Sources:** 2025-03-25-executive-execution-good-vs-great-c-suites.md

### Project portfolio focus (dedicated crack teams)
- **Use it for:** Prioritising a crowded initiative list.
- **Rules / steps:** Too many projects dilute focus; dedicated people whose fate is tied to a project outperform shared resources. Kill projects aggressively and keep shared specialists as the exception.
- **Numbers:** About 100 cross-functional projects in the question; Skunkworks built the XP-80 in 143 days (1943).
- **Sources:** 2025-01-28-trimming-the-fat-are-shared-resources-worth-the-headache.md

### What makes a great CFO (five traits)
- **Use it for:** Scoping a CFO hire, self-review, positioning a fractional practice.
- **Rules / steps:** Two versions of his list. 2025: radical independence (own judgment, the right 'no'), leadership (value is what the team outputs), commerciality (connect the business to the numbers), attention to detail, and a presence that tells the room someone is in control. 2026: unit economics instinct, storytelling that compels action, radical independence, knowing who to call, and speed through uncertainty. Judge a CFO by what went differently because they held the seat.
- **Numbers:** none
- **Sources:** 2025-07-01-flexible-capital-where-is-your-breaking-point.md; 2026-11-24-what-makes-a-great-cfo.md

### Intent hierarchy and the eight political faces
- **Use it for:** Onboarding a fractional CFO into a new stakeholder set; diagnosing why a decision stalls.
- **Rules / steps:** Read what a person is serving: self, individuals, team, or the business. Crossing that with active/passive gives eight postures (Grown Up, De-Escalator, Figurehead, Shield, Dealer, Pleaser, the self-serving manipulator, the self-serving information hoarder). Target posture is active and business-first. Five CFO traps: avoidance, veto as a weapon, rules-for-me-not-for-thee, overusing "the board will not like it", and back-channel addiction. A hoarder needs exposing; a dealer can sometimes be handled by playing their game for a business outcome.
- **Numbers:** none
- **Sources:** 2025-07-05-the-subtle-art-of-giving-a-f-ck-about-politics.md

### Direct and indirect power map (invisible org chart)
- **Use it for:** Start of an engagement; whenever decisions are being pre-cleared without you.
- **Rules / steps:** Map direct power (CEO, Chair, audit chair, investor directors, COO/CPO/GC, anyone who can start a reorg or fire you) and eight indirect sources: investors, insiders, talent gatekeepers, advisers, deal-makers, key customers/suppliers, mentors/coaches, family. Five steps: map direct power, name the political face, listen for cues with open questions, engage the influence through the person you know, then seek direct contact. If losing a political fight: stay calm, double down on business value, rebuild support privately, confront only if reversible, and warm up recruiter contacts as a hedge.
- **Numbers:** none
- **Sources:** 2025-07-12-who-really-runs-the-business.md

### Big Reset Moments (BRM)
- **Use it for:** After a sale, new CEO or chair, recapitalisation or reorganisation.
- **Rules / steps:** Four shocks (ownership, leadership, strategic, structural) re-open the CFO's job and put the CFO under evaluation. Do: read before reacting (first week or two), map the new power system, research the new owner's last five deals and what happened to those CFOs, reframe finance's value on a one-pager, keep options open with one-to-ones. Avoid: clinging to old norms, over-selling continuity, waiting to be told, defensiveness, proving loyalty too fast. If leaving, stay professional and protect the reference story.
- **Numbers:** research the last 5 deals of a new PE owner.
- **Sources:** 2025-07-19-everything-just-changed.md

### Earn the seat at the decision table
- **Use it for:** A CFO or fractional CFO excluded from decisions.
- **Rules / steps:** Finance should prove, one-to-one with the function leader, that its input improves a decision; if it cannot, stay out and build the commercial levers (pricing architecture, unit economics, margin mix, acquisition ROI, cash dynamics). Escalate to the CEO with signal, not noise. Do not chase the invite.
- **Numbers:** none
- **Sources:** 2025-07-08-put-up-or-shut-up-does-the-business-need-your-team-s-input-for-better-decision-making.md

### Reclaiming CFO space from an over-reaching CEO
- **Use it for:** Start of an engagement or at the first sign of micromanagement.
- **Rules / steps:** If a CEO (often an ex-CFO) runs finance and keeps the CFO out of strategy, the options are: accept a controller-level role, confront with specific examples and ask for strategic involvement plus space to run finance, or leave; start with the conversation. For a CEO who punishes pushback while the board defers, hedge by preparing options elsewhere, then agree ground rules once: no blindsiding, always candid, and check the CEO is comfortable with that.
- **Numbers:** none
- **Sources:** 2025-04-29-on-the-outside-looking-in-how-do-you-deal-with-a-ceo-who-used-to-be-a-cfo.md; 2025-10-14-healthy-tension-handling-ceo-red-flags.md

### Rules of engagement in a sponsor-owned finance role
- **Use it for:** Scoping or accepting a finance role or fractional engagement in a PE portfolio company.
- **Rules / steps:** The sponsor controls the asset, often hired finance, and expects direct financial access. Agree in writing before accepting: reporting line, standing board and sponsor access, who owns lender relationships, who presents liquidity and covenants, and the escalation path. Make the numbers the shared reference and give CEO and sponsor the same numbers at the same time. A VP Finance acting as de facto CFO with no title, no board line and CEO-directed cash actions is structurally exposed: show covenant headroom and the liquidity bridge mechanically to the CEO and keep a regular factual liquidity summary as an audit trail. Without authority over reporting, protected board access and CEO alignment on liquidity transparency, decline, restructure fast or leave.
- **Numbers:** none
- **Sources:** 2026-02-17-marginal-impact-contribution-margin-vs-absorption-costs.md; 2026-09-01-who-you-work-for-in-a-pe-backed-business.md

### Forecast co-signer test
- **Use it for:** Accepting a client whose founder wants an optimistic forecast.
- **Rules / steps:** Decide whether you are the adviser behind the spreadsheet or the co-signer presenting it. Required realism depends on use: internal decision models must be realistic, a VC pitch shows upside but still needs a floor you believe, a board-approved plan is near-quasi-legal. Make consequences real for the founder (a 3-month cash shortfall, hires that cannot be made). If the forecast crosses your red line and you cannot walk, narrow your exposure and make strategic ownership explicit.
- **Numbers:** 3-month cash shortfall as the example consequence.
- **Sources:** 2025-07-15-joining-the-dots-how-to-connect-fp-a-with-capital-allocation.md

### Three lines for ethical grey zones
- **Use it for:** Questionable reimbursements, PPP forgiveness, ERC claims.
- **Rules / steps:** Test any grey-zone request against the law (hard red line: refuse, or leave if cornered), the professional code (range of reasonable interpretation; crossing risks licence), and personal ethics (softer, but a large values mismatch is the cue to move on). Crying wolf on every grey zone is as damaging as letting things slide.
- **Numbers:** none
- **Sources:** 2025-06-17-blurred-lines-which-costs-should-be-managed-locally-vs-centrally.md

### Bad-news protocol (timing, owner, facts, opening line)
- **Use it for:** Any escalation where the CFO lacks line authority.
- **Rules / steps:** Deliver bad news early but only when real (verified and judged, not a hunch). Ask "whose news is this?" and go to the responsible exec first with a clock. State facts and impact before any accountability; keep accountability non-personal and in a second step. Open with the news, no preamble.
- **Numbers:** 20% confidence of a covenant default next quarter is already worth sharing; 48 hours for the news to reach the CEO; example "$1M profit overstatement".
- **Sources:** 2025-08-05-breaking-bad-news-when-who-and-how-to-handle-it.md

### CFO remit and COFO fit tests
- **Use it for:** Role design, fractional scope creep into IT/HR, COFO proposals.
- **Rules / steps:** The CFO remit keeps growing (ESG, HR, tech, AI). Test each function: wide and specialist at once is the risk. Combined CFO/COO works where operations is back-office or people-based and fails where operations is physically complex. Board checklist (seven questions): need for a separate digital/AI seat, avoiding silos, deliberate ownership of each function, layers to execution, diluted focus, what the role becomes under automation, thriving/adequate/neglected self-score. Governance speed versus operating speed is the real friction.
- **Numbers:** "48-hour agility into 14-day stagnation" as the decision-velocity illustration.
- **Sources:** 2025-12-12-the-cofo-evolution-of-the-cfo-or-just-another-shiny-title.md; 2026-03-06-is-the-cfo-role-getting-too-big.md

### All-weather CFO test for boards
- **Use it for:** Start-of-engagement self-assessment with the board; CFO succession.
- **Rules / steps:** Boards need a CFO who combines controllership discipline with influence; most are one or the other. Eight board questions: last time the CFO changed the board's mind, AI strategy substance, insight speed, team and tools, embedding across the business, succession, external perception. Trusted data earns the seat.
- **Numbers:** none
- **Sources:** 2025-09-18-boards-hire-cfos-too-often-they-get-controllers-in-cfo-clothing.md

### Operations down, capital up
- **Use it for:** Shared-service or group-finance redesign.
- **Rules / steps:** Push operations to business units but pull capital allocation to the centre, because a unit optimises for itself and the centre sees patterns. Centralisation test: cut the promised benefit by 75%; if the case still stands, proceed (real benefits are smaller and take about twice as long). Keep a central core for technical accounting/group reporting, treasury and tax, and systems/data standards. In a PE-backed retail group, centralise standard cycles first (cash handling, inventory, procure-to-pay, payroll, reporting, controls, systems) and frame it as exit value (a single ERP and consistent data raise exit optionality).
- **Numbers:** 75% benefit haircut; "half a turn of EBITDA" exit value at risk (illustrative); 2 to 3 finance heads over hundreds of stores / billions of revenue (reference point).
- **Sources:** 2025-09-02-old-vs-new-when-to-change-your-erp.md; 2026-01-13-chief-influencer-getting-buy-in-for-ai-investments.md; 2026-03-17-balance-of-power-weighing-centralized-vs-decentralized-finance-functions.md

### Finance Maturity Framework (FMF)
- **Use it for:** First diagnostic for placing a client before recommending hires or systems.
- **Rules / steps:** Five stages (manual, managed, specialized, connected, integrated), four activities (financial operations, accounting and reporting, FP&A, strategic finance) and three muscles (people, tools, data); growth is capped by the weakest muscle and the stage is defined by where decisions are made, not by revenue or headcount. Stage 5 is not the goal for every business.
- **Numbers:** anecdote of $1bn revenue run on spreadsheets and a 13-week forecast with one decision-maker.
- **Sources:** 2025-11-01-when-finance-grows-up-scaling-the-finance-function-i.md

### Manual to managed: minimum viable finance function (MVFF)
- **Use it for:** Scoping an early fractional engagement.
- **Rules / steps:** Founder-run finance fails when the founder's bandwidth is the bottleneck. Build an MVFF across the four activities, with the first hire usually a fractional CFO with sector MVFF references. Design the chart of accounts around how the business makes money, post purchase orders, billing and payroll cleanly to the GL, use a one-page close checklist, and avoid over-automating. Ten failure signs include delayed decisions, suppliers chasing unrecorded payables, an unreliable 13-week forecast, unfamiliar bank transactions, and a bank balance that no longer tells the story.
- **Numbers:** typical breakpoint $1M to $3M revenue (author's median guess, not a trigger).
- **Sources:** 2025-11-08-escaping-the-founder-trap-scaling-a-finance-function-ii.md

### Managed to specialized
- **Use it for:** Deciding whether a growing client needs specialists.
- **Rules / steps:** A large team is not a mature one: 30 capable generalists are not specialists. Diagnose first (volume grown, business changed, leader, tools or adviser). Part-time to full-time CFO usually occurs before the specialist build; hire flat, one specialist per capability, build FP&A from one or two before a head of FP&A, keep controllership with a clear owner, shadow the founder's reviews before handing them over, and start data governance with a shared dictionary, change control and owners.
- **Numbers:** managed can suffice at $10M+ revenue for a simple business.
- **Sources:** 2025-11-15-building-an-engine-scaling-a-finance-function-iii.md

### Specialized to connected
- **Use it for:** Business-partnering ambitions at small scale (usually premature).
- **Rules / steps:** A connected function helps operators make decisions inside guardrails. Move only if micro-decisions matter, operators pull finance in, or an IPO looms; most businesses can stop at specialized. Controls must speed the right things, stop the wrong ones, and escalate ambiguous ones, and must cover edge cases. The balance sheet is the backstop for unexplained items during any change. Separate fat from muscle before cutting.
- **Numbers:** seven "specialized is enough" signs and ten readiness signs (listed in the issue, not enumerated here).
- **Sources:** 2025-11-22-finance-in-the-front-office-scaling-a-finance-function-iv.md

### Finance transformation: heart, head, hands and the one-page strategy
- **Use it for:** Leading a finance transformation.
- **Rules / steps:** Buy-in is the work. Sequence heart (why), head (rational case), hands (actions). Write a one-page finance strategy (name, purpose, 2 to 5 year vision with before/after, pillars, stages, values), build it to about 95% with the top team in a one- or two-day offsite, secure CEO sponsorship, then commitments from IT, HR and data, then launch with repetition and bonus linkage. Deal quickly with active resistance. End state is "transformation as usual".
- **Numbers:** 95% built before sponsorship; refresh annually.
- **Sources:** 2025-12-13-the-soft-stuff-is-the-hard-stuff-finance-transformation-ii.md

### Creating urgency without a crisis
- **Use it for:** Stalled transformation; first VC board cycle.
- **Rules / steps:** Important-but-not-urgent work dies. Make the future with change vivid, make the future without it uncomfortable (would you accept a 5% chance of that?), and narrow the agenda to one thing done properly. Venture-backed boards: know the few non-negotiable metrics (ARR growth, CAC, churn, runway) by component, cohort and driver, no first conversations in the boardroom, earn influence before using it.
- **Numbers:** 5% chance framing.
- **Sources:** 2025-12-23-transformation-urgency-creating-action-without-turnaround-adrenaline.md

### Leading non-finance functions
- **Use it for:** Scope creep of HR, IT or data into finance.
- **Rules / steps:** A CFO newly leading HR or data should build strong experts below, give them air cover and link them to the board. Two traps: over-delegation and over-financialization (engaging only through budget and headcount). Learning in context beats an MBA for this.
- **Numbers:** none
- **Sources:** 2025-10-14-healthy-tension-handling-ceo-red-flags.md

### Group CFO information access and functional line
- **Use it for:** Group CFO or PE add-on integration where branch financials are withheld.
- **Rules / steps:** In a decentralised group, local autonomy is fine but keeping the group CFO blind is fragmentation. Local finance heads need a dotted or functional line to the group CFO, otherwise reporting to the MD ends every hard conversation. Raise it as a structural need at the 90-day review.
- **Numbers:** 90-day review as the moment to raise it; "information access is a resignation point" if the CEO refuses.
- **Sources:** 2026-04-07-sticker-shock-repricing-without-blowing-customer-relationships.md

### CFO span-of-control rule for non-finance functions
- **Use it for:** Expanding CFO remit (PE CFO, fractional).
- **Rules / steps:** Take on non-finance functions only with a strong specialist leading each; the CFO provides strategic guidance and board/CEO management. Cadence: one monthly deep dive and one weekly one-to-one per function, plus reserve for blow-ups. Failure modes: inserting a layer, or being pulled into detail when leaders are weak.
- **Numbers:** non-finance portfolio about 1-1.5 days a week; finance plus driving the business 3-4 days a week (author's rule of thumb).
- **Sources:** 2026-05-19-too-big-to-fail-managing-increasing-cfo-responsibilities.md

### Growth CFO as enabler: should we grow, and what do we grow?
- **Use it for:** Growth plan challenge sessions.
- **Rules / steps:** The CFO enables or constrains growth, does not lead it (deep-lying midfielder). First ask whether to grow at all (See's Candies limited volume). Then pick the metric by business type: retail new stores vs same-store vs sales per sq ft; commodity producers volume and margin from lowest cost curve; luxury price and desirability. Remove obstacles caused by finance, funding and cash.
- **Numbers:** none
- **Sources:** 2026-06-06-permission-to-grow-sir-growth-cfo-i.md

### Bottleneck CFO: empowered team in a global framework
- **Use it for:** First 90 days with a scaling client.
- **Rules / steps:** Three paths as growth outruns the CFO: hold everything, let go with no control, or build an empowered team within a disciplined framework (the hard road). Foundations: frictionless collection, a chart of accounts tagged to managed dimensions, P2P with decision rights by risk not invoice size ($200k COGS invoice routine, unapproved $10k subscription should stop), fixed-cadence reporting, annual budget as anchor with a reforecast cadence matched to decisions. Warning signs: handcranked spreadsheets, slow close, volatile 13-week forecast, everything escalated.
- **Numbers:** $200k COGS vs $10k subscription example.
- **Sources:** 2026-06-27-handbrake-off-the-growth-cfo-iv.md

### Hiring a builder CFO
- **Use it for:** Hiring a CFO or handling a detail-oriented CEO.
- **Rules / steps:** Test sector specialism (business-model specific), scale experience at current, target and in-between scale, and "scars" (what broke in the last scaling finance team and what they would change). Source via sector network then a CFO-specialist recruiter. For a detail-driven CEO, find which errors they keep finding and fix the source; confidence precedes stepping back; use top-down targets in a structured planning cycle.
- **Numbers:** none
- **Sources:** 2026-06-30-solid-ground-hiring-a-cfo-to-build-the-machine.md

### Hybrid tech-industrial CFO skills
- **Use it for:** Rebuilding unit economics for AI-cost-bearing businesses; hiring.
- **Rules / steps:** AI compute breaks the zero-marginal-cost SaaS assumption. CFOs need gross margin/COGS discipline, CapEx and supply contract decisions under uncertainty (buy, lease or wait), compute treated as perishable inventory forecast daily, and teams who can read a factory utilisation report as well as a sales chart.
- **Numbers:** Anthropic CFO reportedly 30-40% of time on compute (secondhand).
- **Sources:** 2026-06-05-the-rise-of-the-industrial-tech-cfo.md

### FP&A work atomisation and activity types
- **Use it for:** Taking over or redesigning a finance team.
- **Rules / steps:** FP&A is too broad to manage. Seven activity types: financial planning, forecasting, performance reporting, performance analysis, business finance, strategic finance, FP&A infrastructure. For each record who it serves, the decision supported, output and failure mode; classify work as useful, useful by accident or not useful. Financial planning must constrain all scarce resources, not only capital. Run a work-breakdown interview before restructuring.
- **Numbers:** 7 activity types.
- **Sources:** 2026-07-04-what-even-is-fpa-building-fpa-i.md; 2026-07-11-atomizing-fpa-work-building-fpa-ii.md

### Finance business partner role test
- **Use it for:** Designing FP&A roles.
- **Rules / steps:** The title sets 80% of the job. Good partners translate, challenge, coach and act as financial conscience; they drift too far from or too close to the function. Whole-function partnering through decisions and behaviour rather than a title; ask if the partner starts fires or only puts them out.
- **Numbers:** none
- **Sources:** 2026-07-18-the-trouble-with-business-partners-building-fpa-iii.md

### Unbundling test for FP&A
- **Use it for:** Positioning finance or a fractional CFO.
- **Rules / steps:** Controllership has a moat (rules, audit, legal accountability); FP&A does not, and its work may move to data, IT, strategy or business teams. Map each activity to who could own it post-AI and make finance prove it should own insight and decision support.
- **Numbers:** none
- **Sources:** 2026-07-25-the-great-unbundling-building-fpa-iv.md

### The Four Es operating modes
- **Use it for:** Capacity planning and engagement scoping (retainer vs priced events vs evolution).
- **Rules / steps:** Classify CFO work as Everyday (recurring cadence), Events (finite sprints: M&A, refinancing, raise, budget, system implementation), Emergencies (unplanned, consequential and urgent; bad news alone is not enough) and Evolution (building a better machine). Neglecting Everyday and Evolution feeds Emergencies, which eat capacity: the doom loop. Cautions: do not make monthly things weekly; events can justify permanent capacity; emergency mode is contagious; Evolution is the "unsecured creditor" of time. Break the loop with a temporary-capacity "breakwater" (temp resource, weekend lock-in, pausing a project about three months).
- **Numbers:** an M&A working-capital mechanism could move price by $20 million; pause a major project about 3 months.
- **Sources:** 2026-10-10-the-four-es-cfo-operating-modes.md

### CFO personal operating rhythm (Theory of Constraints, five steps)
- **Use it for:** Designing CFO and fractional multi-client calendars.
- **Rules / steps:** Attention is the constraint; do not run at 100% utilisation. (1) Define 4-7 buckets; (2) inventory the Everyday (inbound and outbound); (3) set cadence by speed of change, consequence and reaction time; (4) batch ruthlessly; (5) block it in the calendar. Cap committed Everyday at about 50%. Sunday Reset (about 30 minutes): Do Now / Do Soon / Do Later.
- **Numbers:** 50% committed capacity; 4-7 buckets (three too few, eight too many); external stakeholders alone could use 40 hours a week; new senior hire may need weekly 1:1s for 3-6 months; monthly inbound reviews took about two days.
- **Sources:** 2026-10-03-altitude-sickness-the-cfo-operating-system.md; 2026-10-17-too-busy-to-be-cfo.md

### Weekly priority page
- **Use it for:** After a step up in role.
- **Rules / steps:** One-page weekly sheet with four quadrants (me, team, business, functions), reviewed each Sunday, 3-5 priorities; rebuild the system when scope grows.
- **Numbers:** 3-5 priorities.
- **Sources:** 2026-10-03-altitude-sickness-the-cfo-operating-system.md

### First-time CFO time allocation test
- **Use it for:** Scope creep for a first-time CFO.
- **Rules / steps:** When pulled into non-finance work, ask (1) how dangerous the finance gaps are (bad balance sheets, weak controls, poor cash visibility, unreliable forecasts) and (2) whether you materially improve decision velocity, quality or execution in the other work. Map importance, marginal impact and time consumed; hire strong people below, use temporary resource, say no to C-suite peers.
- **Numbers:** none
- **Sources:** 2026-10-06-exponential-growth-in-a-3-market.md

### Four information buckets (head, fingertips, radar, bin)
- **Use it for:** Multi-client capacity design; escalation triggers.
- **Rules / steps:** Free mental capacity as well as calendar. In your head: selective, high judgment, directional accuracy (permanent unit economics, ever-changing headline numbers giving a lo-fi three-year cash view, situational deal or liquidity detail). At your fingertips: precise, high-volume, reliably retrievable (management accounts, models, debt documents). On your radar: material but well-owned with clear escalation (a strong controller running the audit); weak teams force you to carry more; AI's biggest potential is converting radar to fingertips. In the bin: low materiality items such as most email. Shuffle quickly in a crisis; carrying too much causes burnout. Never guess a number; look it up.
- **Numbers:** about 500 emails a day; daily routine 15-30 minutes.
- **Sources:** 2026-10-24-its-all-in-your-head.md

### Monthly CFO calendar design (weeks 1-5, "magic week")
- **Use it for:** Designing a close-to-board monthly cycle.
- **Rules / steps:** Cap recurring commitments at about 50% of the calendar; concentrate them in focused days. Weekly: Sunday reset, Tuesday finance trading and priorities (prior-week review, cash forecast dissection with Treasury, finance leadership), Wednesday CEO trading meeting, Friday protected numbers review. Monthly: week 1 no analysis requests to the closing team, Thursday cash performance troubleshooting paired with Capital Committee the same day so capex affordability is tied to cash; week 2 close, sign-off call, own board commentary, papers one day after close, function performance review; week 3 two-hour BU reviews, pre-wire directors, board day; week 4 free for live issues; week 5 ("magic week" of a 4-4-5 calendar) stakeholder days, non-finance function reviews, 1:1s with CEO and chairs, talent and succession.
- **Numbers:** 50% recurring cap; board-ready management accounts by working day 8; papers one day after close; BU reviews about 2 hours each.
- **Sources:** 2026-10-31-inside-my-cfo-calendar.md

### Making the case for finance change when nothing is broken
- **Use it for:** Pitching planning upgrades to a profitable client.
- **Rules / steps:** Frame value as resilience and decision speed: what a modern forecast would catch earlier and which decision it improves. Phase from forecast and budget; leave stable operations alone; cost the top-down budget (missed signals, late decisions) before costing change.
- **Numbers:** none
- **Sources:** 2026-11-03-fixing-finance-when-it-aint-broke.md

## Strategy & capital allocation

### Strategy definition and the seven CFO roles in strategy
- **Use it for:** Scoping a CFO's strategic role; reviewing a strategy deck.
- **Rules / steps:** Strategy is choosing what the business will spend time and money on, including what it will not do. The CEO owns it; the CFO's seven roles are a voice in the C-suite, independent option modelling, aligning finance to tempo, role-modelling, linking to the FP&A cycle, measuring delivery, and funding the strategy (do not approve the unaffordable).
- **Numbers:** Wedge-based review took about 3 months with 50% of executive time in workshops; target metric: long-term maintainable free cash flow per share.
- **Sources:** 2024-08-03-strategic-finance-part-i-more-than-a-bean-counter.md

### Long-range plan (LRP) in four stages
- **Use it for:** Annual or multi-year planning kick-off; board alignment on strategy.
- **Rules / steps:** The LRP is strategy in numbers; its job is to force trade-offs on scarce resources. Stage 1, foundation: small group, strategy first, hard time-bound constraints, 3-5 year horizon, 5-10 KPIs, risk map, early board alignment. Stage 2, simple base model with double-teamed input owners; model growth-without-margin and margin-without-growth, then reverse-engineer a case with both. Stage 3, scenarios: toggle investments and M&A, reduce to 2-4 unfunded real options, test financeability, run a 1-in-20 downside, surface 'killer questions'. Stage 4, decide and commit: pick the one outcome to maximise, check execution readiness, hold a 'wedding vows' session with all owners, lock and rebase only near year end. Year 1 becomes the top-down budget target; initiatives get owners and cascade to personal objectives and bonus.
- **Numbers:** 3-5 years; 5-10 KPIs; 5th-percentile downside; 2-4 options; hundreds to low thousands of data points. Trade-off examples: 10 heads for +20% sales; USD 10m capex for -0.5 points of labour cost; +2 points of R&D for a product in 18 months; USD 15m ARR needs quotas summing to at least USD 15m; 10%+ sales growth at 50bps margin a year.
- **Sources:** 2024-08-24-strategic-finance-iv-strategy-and-the-long-range-plan.md; 2025-05-10-long-range-plans-where-dreams-go-to-die.md

### Price, cost and value equilibrium
- **Use it for:** Pricing or investment strategy debates.
- **Rules / steps:** Price must sit below customer value and well above unit cost; price alone is a short-term weapon, durable advantage comes from lowering the cost line or raising the value line. Cost leadership dilutes fixed cost across the value chain; value leadership can be tangible or emotional.
- **Numbers:** Costco about 14% gross margin (illustrative).
- **Sources:** 2024-08-17-strategic-finance-part-iii-increase-value-or-reduce-cost.md

### Seven principles for funding value-line investments
- **Use it for:** Brand, R&D or capex requests without clean payback.
- **Rules / steps:** Know where the "magic" is, do not starve it, build C-suite relationships, test trade-offs with the CEO, use payback where possible, add non-financial leading KPIs where not, set parameters in the LRP. "90% art, 10% science".
- **Numbers:** none (small-business pitch examples: waste cut 3% worth $50k a year; 20 hours a month of bookkeeping rework cut to 1 hour).
- **Sources:** 2024-08-17-strategic-finance-part-iii-increase-value-or-reduce-cost.md

### Maintainable free cash flow (MFCF): earn vs deploy
- **Use it for:** Defining the cash KPI, classifying capex, and holdco or divisional capital governance.
- **Rules / steps:** Generating cash and deciding how to deploy it are different jobs. MFCF is cash after the spending needed to sustain the existing competitive position. Operations own MFCF (above the line); growth capex, growth R&D and long-payback marketing are allocated centrally below the line. Classify by economics, not accounting: split capex, R&D and marketing into maintenance and growth; charge SBC to department budgets with offsetting notional equity; include interest and tax; reconcile back to GAAP; prefer principles to rules. A recurring 'once-in-a-decade' project is still a standalone allocation decision; at AI labs inference is cost of revenue and training is increasingly maintenance.
- **Numbers:** Coffee-shop example: 10,000 shops x 2 machines on a 5-year cycle = 4,000 maintenance replacements a year; 1,000 new shops need 2,000 growth machines. Origin case: a division beat EBIT budget by USD 7m then spent USD 3m of unplanned advertising. GPU life of three vs four years could swing replacement spend by USD 100bn+ a year (his estimate).
- **Sources:** 2023-10-21-m-f-cashflow.md; 2024-06-01-allocating-capital-like-a-boss.md; 2024-11-16-feel-the-cash-burn.md; 2026-10-23-maintainable-free-cashflow-in-real-life.md; 2026-11-06-last-orders.md; 2026-11-17-accounting-for-gta-vi-an-mfcf-special.md; 2026-11-24-what-makes-a-great-cfo.md

### Financial policy (five sections)
- **Use it for:** Setting guardrails for owner-led or PE clients.
- **Rules / steps:** Board-approved policy covering objective, debt, liquidity, distributions and capital allocation, each with metrics. Capital allocation has only three real choices: strengthen the balance sheet, invest in growth, return cash.
- **Numbers:** Illustrations: dividend stock (TSR at least 6% over base rate, 50%+ payout); turnaround (debt under $1.2bn, net debt under 3x EBITDA); PE (4x at entry); prudent (max 1.5x EBITDA, at least $100m cash); liquidity floor $100m, headroom limit $200m with warning at $250m; refinance 18 months before maturity; raise liquidity in order: working-capital facilities, equity, term debt. SMB version: one sentence.
- **Sources:** 2024-06-01-allocating-capital-like-a-boss.md

### Eleven-step capital allocation framework
- **Use it for:** Annual capital plan.
- **Rules / steps:** Strategy; 2-4 LRP scenarios each with base and downside; policy review; quantify capital available; liquidity first; debt paydown to guardrails; hurdle rates; prioritise into capital-budget guardrails; manage stakeholders; investment committee appraisal; post-investment review.
- **Numbers:** Cash vs paydown cost equals the spread (about 2%-5% for good credits); prefers NPV per dollar to IRR.
- **Sources:** 2024-06-22-your-practical-guide-to-capital-allocation.md

### Four ways to grow, with stage-gate funding
- **Use it for:** Competing capex, R&D, marketing and M&A requests.
- **Rules / steps:** Growth capex, discretionary growth opex, working capital and M&A. Return surplus to shareholders unless reinvestment beats alternatives. Separate growth opex in the budget (ZBB fits), apply the same payback/NPV per dollar tests, and fund speculative R&D by stage and gate. Judge on a range of outcomes with probabilities; classification is secondary.
- **Numbers:** Payback for cash-constrained firms; NPV per dollar to compare; cash flows have timing, size, direction and certainty. Big-tech 30% headcount cuts exposed discretionary opex.
- **Sources:** 2024-06-08-how-to-fund-growth-and-when-not-to.md

### Hard vs soft returns and reasonable worst case
- **Use it for:** Business-case reviews.
- **Rules / steps:** Hard returns (proven payback, e.g. cost removal) have tight outcome distributions; soft returns (new markets, unproven demand) wide ones. Appraise soft projects with a base case and a reasonable worst case; the gap is execution risk.
- **Numbers:** Illustration: a new market could 10x NPV; a $1 investment returning $2.50 NPV.
- **Sources:** 2024-06-08-how-to-fund-growth-and-when-not-to.md; 2025-03-15-capex-vs-crapex-spotting-the-winners.md

### Discount rate: higher of marginal cost and post-raise WACC
- **Use it for:** Hurdle rates in stressed businesses; distribution policy.
- **Rules / steps:** Textbook WACC assumes unlimited capital at one blended rate; real funding is discrete tranches. Discount at the higher of marginal funding cost and post-raise WACC. Maintain an intrinsic-value model (quarterly light touch, annual full) to guide buybacks (below intrinsic) and equity issuance (above); know shareholders' guardrails.
- **Numbers:** 11.3% WACC vs mezzanine above 20% means discount at about 20%; dividend payout guardrail illustration 20%-50%; Meta stock fell from about $130 to $90 in under two weeks on a metaverse announcement.
- **Sources:** 2024-06-15-wacc-is-wack-and-other-corporate-finance-sins.md; 2024-07-06-costs-behaving-badly.md

### CapEx risk map and J-curve
- **Use it for:** Capital committee prep.
- **Rules / steps:** CapEx is a gamble. Four-D risks: cost overruns, delays, revenue shortfalls, operational inefficiency, plus broader disruption. The J-curve guarantees only the bottom; generic sensitivities (rate +1%, sales -10%) miss clustered, project-specific risks; use probability-weighted ranges and name biases (project manager, opponent, sunk cost).
- **Numbers:** Opening case: 13 projects over $10m each, about 2 would pass on merit; capex near $300m with falling margins; HS2 £36bn rising to £80bn (GBP); Intel 10nm planned $5-6bn, over $10bn.
- **US note:** HS2 figures are GBP (UK project).
- **Sources:** 2025-03-01-capex-is-not-about-accounting.md

### CapEx envelope
- **Use it for:** Annual capex planning and turnarounds.
- **Rules / steps:** Fix the total capex budget before choosing projects, at the intersection of strategy, capital availability, demand to deploy productively, and quality of alternatives. Set via the LRP; can be fixed or conditional; maintenance first, growth is the residual; commit restructuring before growth capex. Overspending the envelope must be a deliberate move to a larger envelope.
- **Numbers:** Examples: cap at $50m, 5% of revenue, or 3-year average depreciation; $80m with 30 cents of each extra MFCF dollar reallocated; $300k maintenance in $500k leaves $200k growth (cut to $400k halves growth to $100k); restructuring $25m cash for $30m profit, about 10 months payback.
- **Sources:** 2025-03-08-pushing-the-capex-envelope-but-not-your-luck.md; 2025-03-18-well-balanced-information-diet-consuming-information-like-a-cfo.md

### Open-envelope triage and 2x2 growth screen
- **Use it for:** Rationing capital against a long wish list.
- **Rules / steps:** Rank every project High/Medium/Low before building full cases; concentrate evaluation effort on the likely winners. Screen growth projects on cash return vs strategic fit; police "maintenance" labels. Prefer payback plus NPV per dollar; chart as bubbles.
- **Numbers:** Allocate about 80% of the envelope to High and 40% to Medium; 80% of evaluation effort on High, 20% on Medium; wish list was 5x a $80m envelope with over half maintenance.
- **Sources:** 2025-03-15-capex-vs-crapex-spotting-the-winners.md

### CapEx approval roles, form, limits and monitoring tiers
- **Use it for:** Building or auditing capex governance.
- **Rules / steps:** Name project manager, sponsor, buyer, business partner, money holder, ultimate approver, stakeholders, committee and board. Use a standard approval form, risk-based limits, "real options" questions for marginal calls, and Gold/Silver/Bronze monitoring. Pull stakeholders into a "wedding vows" commitment for critical projects.
- **Numbers:** Example $15m board threshold; payback under 12 months goes a faster route; Gold = weekly written updates plus post-implementation review.
- **Sources:** 2025-03-22-burn-the-boats-making-capex-approval-decisions.md

### CapEx execution: success definition, governance and fix-playbook
- **Use it for:** Monitoring live projects.
- **Rules / steps:** Success is on time, on budget and on spec, defined up front. A strong project manager plus steering group, few sacred go/no-go gates, RAG dashboards and fast escalation. If it fails: emergency steering group, ruthless review, appoint a fixer, honest reforecast, kill if needed. Risks compound ("doom loop").
- **Numbers:** Case: $13m project to $19m (50% over), $5m savings case to zero, 40% IRR to zero; a $20m revenue uplift lost to a 2-month delay.
- **Sources:** 2025-03-29-dont-get-left-holding-the-bag-ensuring-capex-delivers.md

### Leases are debt (project first, funding second)
- **Use it for:** Equipment-heavy clients.
- **Rules / steps:** Decide whether to do the project, then whether leasing is the right funding; leasing drives priorities by what can be leased and hides imputed finance cost. MFCF separates initiatives from funding.
- **Numbers:** Teams can spend about 3x an asset's value before computing imputed annual finance cost.
- **Sources:** 2025-03-25-executive-execution-good-vs-great-c-suites.md

### ESG capex ranking
- **Use it for:** Customer- or lender-driven sustainability asks.
- **Rules / steps:** Some ESG projects pay back (LED retrofit), others (offsets) need strategic commitment and an explicit opportunity-cost choice; rank ESG in strategy early to avoid reversals.
- **Numbers:** none
- **Sources:** 2025-03-18-well-balanced-information-diet-consuming-information-like-a-cfo.md

### Downside-case test for large strategic bets
- **Use it for:** Board or shareholder asks for a large new venture.
- **Rules / steps:** For a very large, debt-funded vertical-integration move, require a stated downside ("if this goes wrong, what does it look like?") and list what you will not do; engage shareholders on the trade-off. No downside answer means more diligence.
- **Numbers:** $250m in-house hydrogen plant at a debt-averse cooperative.
- **Sources:** 2025-01-28-trimming-the-fat-are-shared-resources-worth-the-headache.md

### Three-layer capital allocation with post-investment review
- **Use it for:** Diversified group or multi-initiative capital requests.
- **Rules / steps:** Replace a single scoring template with threshold rules as a floor (minimum IRR or payback per investment class), strategic filters, and a portfolio sense-check for timing, risk balance and interdependencies, run by a senior cross-functional group. Tie performance management to allocation (a VP who promises 3x on marketing owns it) and review outcomes after the fact. One template suits one investment class only.
- **Numbers:** 3x return example.
- **Sources:** 2025-07-15-joining-the-dots-how-to-connect-fp-a-with-capital-allocation.md

### Board split on strategy and cash-rich SaaS allocation
- **Use it for:** Asset sale versus hold debates; founder wants a speculative new product.
- **Rules / steps:** If directors disagree, run the strategy cycle again with a written definition of "strategic" and scenarios for each definition (including downside). For a cash-rich, profitable SaaS company with founder and 49% minority investors seeking exit, compare a minority buy-back with investing in core margin side by side; avoid illiquid investments funded by negative working capital that reverses if growth slows.
- **Numbers:** 40% growth, 49% minority, 40%+ net margin potential (case facts).
- **Sources:** 2025-06-24-feeling-vulnerable-which-scenario-can-bring-a-whole-business-crashing-down.md

### Patient (long-hold) capital design
- **Use it for:** Family-office or long-hold investors; capital policy for holdcos.
- **Rules / steps:** Long-hold capital maximises absolute value over decades, not IRR: carry more equity and less debt, pay for durable inflation-resilient cash flows, prefer equity-like or long-dated fixed-rate debt over floating, align governance and incentives long-term (no IRR-based carry, long vesting, management rollover), and treat survivability as a return.
- **Numbers:** none
- **Sources:** 2025-08-26-deal-structuring-seeking-a-silver-bullet.md

### Strategy fit and the team stage-gap
- **Use it for:** Post-turnaround strategy resets.
- **Rules / steps:** First test whether there is a problem to solve (one simple strategy executed for 15 years can itself be the strategy). Turnaround leaders are not always growth leaders. Check value left, what capturing it requires, and whether the team has skills, bandwidth and structure; keep a simple 3 to 5 year view linking growth, capex, capacity and financing.
- **Numbers:** 3-5 year horizon.
- **Sources:** 2025-08-26-deal-structuring-seeking-a-silver-bullet.md

### ESG as a shareholder case
- **Use it for:** ESG programme under investor scrutiny.
- **Rules / steps:** Translate each ESG initiative into return, risk or time-horizon terms (margin protection, talent, risk reduction, cheaper capital) and quantify any cost-of-capital benefit; drop pure-societal items from the investor pack. If ESG is core to strategy it can be 3 to 4 KPIs on the main scorecard (a "planet-profit" link upstream of people), tied to pay, rather than a separate scorecard.
- **Numbers:** 3-4 ESG KPIs.
- **Sources:** 2025-04-08-conscious-capitalism-balancing-esg-and-shareholder-interests.md; 2025-04-29-on-the-outside-looking-in-how-do-you-deal-with-a-ceo-who-used-to-be-a-cfo.md

### SaaS-margin pressure from AI and the SaaS-to-inventory leap
- **Use it for:** Advising a tech CFO weighing a vertical change or an AI-threat narrative.
- **Rules / steps:** Do not accept the "Saaspocalypse" outright: AI will look like better domain-embedded software, and margin pressure may be slower than commentary suggests. Use tech-native advantages in-house. A move to physical products is a genuine leap (inventory, SKU complexity and forecasting explode; the high-margin negative-working-capital SaaS economics do not carry over).
- **Numbers:** none
- **Sources:** 2026-03-10-treading-water-how-tech-cfos-can-survive-the-ai-squeeze.md

### False financialization and discovery-stage AI spend
- **Use it for:** AI or other uncertain investments.
- **Rules / steps:** Do not build performative business cases; if you cannot write a decent case you are in discovery. Fund wide, cheap experiments, then one or two big swings; measure what happened; short-run benefits are overestimated and long-run underestimated.
- **Numbers:** none
- **Sources:** 2026-06-23-false-financialization-how-to-stop-fake-news-infecting-your-decisions.md

### Deferred maintenance capex and refurbish versus replace
- **Use it for:** Large capex on an ageing asset base.
- **Rules / steps:** Treat the maintenance backlog as a compounding liability, compare refurbish and replace on like-for-like returns, run sensitivity on the sales assumption that drives the return and trace each scenario to source, and check who funds and whether existing debt can carry it.
- **Numbers:** case: proposed £2bn stadium decision.
- **Sources:** 2026-08-22-the-biggest-capex-project-in-sport.md

### Leverage priority test
- **Use it for:** Leveraged clients.
- **Rules / steps:** If interest and distributions take priority over maintenance capex, the asset is being run down; read ownership history as a capital-structure sequence and ask what cash deferral has cost.
- **Numbers:** 20+ years of debt-funded ownership (Manchester United case).
- **Sources:** 2026-08-08-the-club-that-survived-its-own-balance-sheet.md

### Revenue mix and lagging monetisation bridge
- **Use it for:** Revenue analysis with lagging contracts.
- **Rules / steps:** Bridge revenue by price, volume, FX, then mix by product, geography or channel; separate brand-driven commercial revenue from in-period performance revenue and ask how long they can diverge.
- **Numbers:** none
- **Sources:** 2026-08-15-the-business-of-football.md

### Value-creation plan dependency exposure (sponsor case vs grounded case)
- **Use it for:** PE value-creation plan depending on above-market growth.
- **Rules / steps:** Run the plan twice: sponsor case with all initiatives including aggressive growth, and grounded case with growth at market. Show the gap in enterprise value, equity value, MOIC and IRR as "assumed market outperformance" on one board slide, with eleven specificity questions (segments, customers, channels, products, pricing, win rates, sales capacity, productivity, churn/retention, competitor share taken, margin impact). Keep on the agenda until a credible plan or honest reset; red flag: "everyone else is stupid and we will execute harder".
- **Numbers:** market growing 3-4%; even 6-7% growth needs an exceptional plan; example headline "80% of the value creation plan depends on sales growth above market".
- **Sources:** 2026-10-06-exponential-growth-in-a-3-market.md

## Cash, liquidity & treasury

### Group controls cash, the business owns cashflow
- **Use it for:** Reframing cash with an owner; centralised treasury in multi-entity groups.
- **Rules / steps:** Cash is the water level, cashflow the fill rate: operations generate cashflow, treasury and capital allocation sit centrally. Six tips: win the divisional finance leader first; run the 13-week as a weekly ritual (treasury owns the model, one owner per input, shared accuracy); bonus on cashflow with anti-gaming checks (early customer payments, year-end overdue payables, January unwind); put friction where the risk is (PO, agreement and owner, not payment size alone); be a good custodian (insured vs uninsured exposure by bank and rating, staggered maturities, blended yield on the whole pot); use cash as the way into FX and commodity conversations.
- **Numbers:** Uninsured cash only with BBB- or better banks; below AA- needs CFO sign-off deposit by deposit; USD 10m at 3% plus USD 5m idle = 2% blended; control gap: a USD 15k approved payment is scrutinised while two USD 9k payments with no PO slip through; deposit insurance USD 250,000 (US).
- **US note:** UK GBP 120,000 and EU EUR 100,000 deposit-insurance figures also cited; small US banks are often unrated, use call-report health.
- **Sources:** 2023-10-14-cash-is-not-king.md; 2026-11-28-cash-is-a-group-problem-right.md

### 13-week direct cash forecast
- **Use it for:** First 30 days of any cash-sensitive engagement; weekly treasury rhythm.
- **Rules / steps:** One week of actuals plus 13 weeks, rolled weekly (Monday reconcile and actualise, Tuesday roll and review). Rows are forecasting units, each with a method, one owner and a refresh frequency. Weeks 1-4 come from open AR/AP (transactions already made); from week 5 forecast sales first, then cash timing, so beyond week 5 a 'direct' forecast is really sales-driven. Review three ways: actual vs prior forecast, latest view, latest vs previous (this week's week 8 against last week's week 8). Watch the ledger-to-trading handoff for double counts or omissions and treat timing swings explicitly.
- **Numbers:** Weeks 1-4 contracted at 30-day terms; B2C receipts about 2 days after sale; timing example USD 100 forecast in weeks 1 and 2, USD 120 lands in week 1, cut week 2 to USD 80; a USD 30m forecast error surfaced within two weeks.
- **US note:** The 30/60-day statutory terms cited are French rules.
- **Sources:** 2023-09-16-uncovering-the-mystery-of-working-capital-in-ma.md; 2023-11-11-13-week-cashflow-forecasts.md; 2025-04-22-does-mfcf-always-lead-to-ev-creation.md

### Cashflow megaphone (chess vs poker)
- **Use it for:** Vetting commercial decisions; deciding which approvals go through finance.
- **Rules / steps:** Small operating decisions move cash far more than profit (shortening customer terms, settling pricing disputes monthly instead of weekly, longer production runs), so a one-to-two-week timing shift can erase or double a period's profit in cash terms. Treat rules-based, calculable high-megaphone decisions (settlement discounts, terms) as chess: tightly controlled by finance. Treat judgment-led asymmetric bets (price packs, bundles) as poker: size the risk and give the business room. Check second-order effects of 'cash' actions such as a one-week inventory cut (expediting, consignment at worse prices, mix shift, freight).
- **Numbers:** USD 5m revenue and USD 500k EBIT is about USD 100k weekly receipts, USD 90k payments and USD 10k profit: a 19:1 cash-to-profit ratio; terms cut from 45 to 30 days for 5% growth; one week of inventory about USD 1m of paper cash (illustrative).
- **Sources:** 2023-11-11-13-week-cashflow-forecasts.md; 2026-01-03-not-all-cash-is-created-equal-cashflow-mastery-i.md

### Liquidity sizing: the 18 & 95 rule and Armageddon buffer
- **Use it for:** Setting minimum liquidity, the standing monthly liquidity deliverable and board escalation triggers.
- **Rules / steps:** '3-6 months of fixed opex' is too crude. Size liquidity (cash plus committed undrawn facilities that will actually pay out under covenants) to survive a reasonable downside over 18 months with about 95% confidence. Run monthly indirect forecasts: base (median), downside (about 1-in-20) and, for fast growth with positive working capital, an upside showing the overtrading J-curve. Drivers: usable facilities, revenue quality, working-capital intensity, seasonality, intra-month volatility, operating leverage. 13-week holes are survival threats; 18-month holes leave time for levers (pause capex, cut heads, bigger overdraft); if unsolvable, plan a managed landing. Measure the Armageddon buffer: if sales stop tomorrow and every cash action is taken, how many days survive (headroom / average daily sales). Zones: red, pause all other allocation and put 100% into the balance sheet; amber, partial retention. Test conformance on the forecast, not last month's actuals.
- **Numbers:** 18 months; 95% (5th-percentile tail); haircuts of 10% or 50% by volatility; example EBITDA miss over 30% sinks the business within months, mitigated by a larger overdraft or 10% headcount cut; emergency capital cost over 5 points more after a thin buffer.
- **Sources:** 2023-11-18-18-month-cashflow-forecasts.md; 2024-06-01-allocating-capital-like-a-boss.md; 2024-06-22-your-practical-guide-to-capital-allocation.md; 2026-11-17-accounting-for-gta-vi-an-mfcf-special.md

### Eat from a smaller plate (operating-company cash cap)
- **Use it for:** Multi-entity groups; single entities use a cash-target policy.
- **Rules / steps:** Treasury acts as a "creditor" that operating companies must contribute to, so each holds only limited cash and has a forcing function to self-fund.
- **Numbers:** Hold no more than about 4-8 weeks of expenses.
- **Sources:** 2023-12-16-how-to-build-a-cashflow-culture.md

### Cash float
- **Use it for:** Sizing working capital and minimum liquidity.
- **Rules / steps:** The minimum operating cash needed (till, weekly payment run) is part of working capital, treated like receivables, distinct from the cash balance.
- **Numbers:** $50 till float; $5m minimum bank balance for a weekly payment cycle (examples).
- **Sources:** 2023-11-25-the-miracle-of-negative-working-capital.md

### Intra-month cash map and four-part funding need
- **Use it for:** Large unexplained buffer before buying any treasury system.
- **Rules / steps:** Funding need = annual seasonality (a) + weekly profile in the month (b) + daily profile in the week (c) + buffer. Map the cash profile day by day to find moves that shrink b and c (shift an ACH run a day, a payment provider funding transit, nudge a customer payment). Worked turnaround: a $70m buffer (about 5 days of sales) was cut by roughly $40m by five moves; drivers were ACH timing, an early-payment discount, quarterly tax on the 15th (paid a week early "to be safe") and two-day merchant holdbacks, taking the need from $70m to $30m.
- **Numbers:** $70m to $30m; about 5 days of sales; 2-day holdback.
- **Sources:** 2025-04-02-the-treasury-management-tug-of-war.md

### Treasury forecast regimen, insured cash and reasonable worst case
- **Use it for:** Setting a treasury policy and forecasting stack.
- **Rules / steps:** Daily bank reconciliation to the penny; 13-week rolling direct forecast updated weekly (operational); 18-month rolling indirect forecast updated monthly or quarterly (strategic); 4 to 6 week daily forecast for tight cash. Know the insured share of cash (use ICS across banks or collateralised money-market/repo). Define the reasonable worst case as a stated probability (10% event versus 1% event) and set amber and red liquidity limits.
- **Numbers:** FDIC $250,000 per depositor per institution; 10% (about 1-in-10-year) versus 1% worst case; 4-6 week daily horizon; business checking yield about 7bps (sponsor-sourced).
- **Sources:** 2025-04-02-the-treasury-management-tug-of-war.md

### Cashflow operating system (annual to daily, plus crisis switch)
- **Use it for:** Installing a cash governance rhythm.
- **Rules / steps:** Annual reset verifies MFCF mechanics per unit and sets capital for bets; quarterly builds the true cash narrative (what happened, timing versus real) and keeps allocation rules stable; monthly runs a vertical MFCF review and a horizontal sweep by line below EBITDA, plus a monthly board cash note and a Capital Committee that puts capex, paid ads, R&D and dividends in one forum; weekly the 13-week is a scheduling tool, reviewed forecast-versus-forecast (this week's week 8 against last week's week 8). Crisis switch: daily bank visibility, 4-week daily forecast, centralised payment triage by affordability, daily heat map of cash initiatives, surgical creditor communication.
- **Numbers:** 18-month rolling forecast; planned LTV:CAC 2.5 versus 3.0 achieved justifies a "pleasurable overspend" on fast-payback items; 4-week daily forecast in crisis.
- **Sources:** 2026-01-31-cashflow-operating-system-cash-mastery-v.md

### MFCF conversion ratios
- **Use it for:** Annual capital allocation across business units.
- **Rules / steps:** Test cash quality per unit with MFCF over revenue (conversion), headcount (scaling efficiency), SKU/complexity unit (complexity capital) and EBITDA (quality of earnings), mapped to the unit's cashflow personality as growth changes the profile.
- **Numbers:** none (no targets given)
- **Sources:** 2026-01-31-cashflow-operating-system-cash-mastery-v.md

### Timing versus performance: YTD and rolling 12-month MFCF
- **Use it for:** Q4-heavy retail or any lumpy-cash client.
- **Rules / steps:** Every standalone period carries entrance and exit timing distortions; six single months carry 12, the same six months viewed YTD carry 2. Measure seasonal businesses on YTD, rolling 12-month and full-year versus plan, bridge working-capital timing explicitly, and do not "normalise" working capital for performance management. Bonus targets can be adjusted transparently for bridged timing.
- **Numbers:** 12 versus 2 timing distortions.
- **Sources:** 2026-02-24-mfcf-in-action-dealing-with-working-capital-swings.md

### No-regret cash sequence for an uncontrolled manufacturer
- **Use it for:** New-CFO first 30 days in a cash-constrained manufacturer.
- **Rules / steps:** In order: own a weekly 13-week direct forecast personally; pull no-regret levers (chase overdue AR, shorten terms, stretch suppliers carefully, liquidate slow and obsolete stock, trim safety stock, sell idle assets, kill loss-making products or customers); hire a controller with real manufacturing experience (standard costing, cycle counts, cut-off); simplify SKUs and custom jobs; obsess over cash and communicate with owners.
- **Numbers:** none
- **Sources:** 2026-02-24-mfcf-in-action-dealing-with-working-capital-swings.md

### Vulnerability analysis and the pre-approved ripcord
- **Use it for:** Thinly funded growth or real-estate style businesses.
- **Rules / steps:** Build scenarios that combine adverse shocks (rates, refinancing freeze, permitting delay, valuation collapse) and model cash, project equity and corporate solvency. Pre-approve an emergency liquidity line (unsecured facility, undrawn line, cash-secured card) and retain a small core of liquidity: a tiny fraction of yield for a large resilience gain.
- **Numbers:** case: 50%+ IRR deals with razor-thin liquidity.
- **Sources:** 2025-06-24-feeling-vulnerable-which-scenario-can-bring-a-whole-business-crashing-down.md

### Seasonal funding in two strips
- **Use it for:** Seasonal or commodity start-up funding.
- **Rules / steps:** Strip 1 is working capital plus hedging collateral (structural, seasonal, volatile; committed facilities sized to the peak, not the average month). Strip 2 is growth overhead scaled only off confirmed margin and secured funding; do not hire aggressively mid-cycle on a seasonal cash peak. Model seasonality, commodity price volatility (forward collateral) and yield from day one; treasury is effectively a board seat.
- **Numbers:** none
- **Sources:** 2026-03-03-tone-at-the-top-dealing-with-a-ceo-who-fiddles-their-expenses.md

### FX as a business-model issue
- **Use it for:** Importers with a weak-currency run.
- **Rules / steps:** Ask whether the currency move makes you structurally less competitive than peers (neutral if peers import in the same currency; a tax if competitors have natural hedges). Tighten gross margin with shorter pricing cycles and explicit FX assumptions; hedge to reduce volatility, not to time markets (natural hedges first, hedge a portion, ladder forwards, match tenor to pricing visibility); hold more cash than feels comfortable; stay conservative on leverage; decide whether the shift is cyclical (12 months) or structural (five years can kill a thin-margin importer).
- **Numbers:** 12 months cyclical versus 5 years structural.
- **Sources:** 2026-02-17-marginal-impact-contribution-margin-vs-absorption-costs.md

### Stablecoin treasury test
- **Use it for:** Cross-border payment-heavy client.
- **Rules / steps:** Compare transit time, fees and FX spread and trapped cash in subsidiaries against current rails; diligence the provider (creditworthiness, reserve proof, MSB registration, wallet screening); start with small test payments; check accounting, tax and custody with specialists first. The GENIUS Act reduces but does not remove counterparty risk.
- **Numbers:** claimed SWIFT 2-5 days and 1%+ FX spread (unsourced); stablecoin market $500-700bn (attributed to JP Morgan).
- **Sources:** 2025-12-04-is-it-time-for-stablecoins-to-rip-up-the-treasury-rulebook.md

### Owner distributions that outrun cash
- **Use it for:** Owner-led business where fixed draws strain cash.
- **Rules / steps:** Do not fight the owner. Understand why they use cash withdrawals to test profit (accrual distrust, possibly Profit First: Expenses = Sales - Profit). Treat the distribution as a fixed budget cost, then test whether the annual average is reasonable versus peers or merely mistimed, and smooth around seasonal working capital, capex and tax dates. Present growth trade-offs; set a schedule. Persistent distributions in loss-making periods raise creditor-preference questions; take counsel.
- **Numbers:** none
- **Sources:** 2026-04-14-first-steps-folding-in-ai-without-breaking-what-works.md

### Reported cash versus usable cash
- **Use it for:** Net-debt, covenant or liquidity sizing; treasury charter.
- **Rules / steps:** Treat functional cash as zero until proven otherwise. Bridge reported cash through restricted amounts (escrow), trapped overseas cash, cash-backed guarantees and letters of credit, accounts needing floats, weekly payment float and lack of pooling. Four treasury objectives: liquidity first, then risk, cost, execution. Roles: CFO is the ultimate Treasurer for funding and capital allocation; operators generate cash; treasury protects and mobilises it and must not become a parallel allocation committee. Four trade-offs: centralised vs decentralised, control vs autonomy, resilience vs efficiency, flexibility vs risk. Give treasury a lens on big commitments with embedded rate, FX or commodity exposure.
- **Numbers:** Case: about $100m reported cash, about $20m formally restricted, most of other $80m trapped; over half in an overseas subsidiary; over 100 bank accounts. Failures cited (unverified): engineering firm lost about $25m to a deepfake payment fraud; Brazilian pulp company lost about $2.1bn on FX derivatives in 2008.
- **US note:** Restricted-cash disclosure (ASC 230), indefinite-reinvestment assertions, FDIC $250,000 insured limit.
- **Sources:** 2026-11-07-how-much-of-your-cash-can-you-actually-use.md

### Treasury policy, buried risk and the flip-chart test
- **Use it for:** Writing or reviewing treasury and hedging policy.
- **Rules / steps:** Even a two-person company needs a treasury policy: what is and is not a treasury decision (including ones buried in commercial deals), approval thresholds scaling to the board by size and risk (a call that moves full-year gross margin by whole points belongs with the CEO), annual board review. Three exposure sources: operating, balance sheet, event-driven (consider deal-contingent hedges). Default "do no harm": avoid open-ended downside. Flip-chart test: if you cannot explain what, why and what can go wrong on one page, back out.
- **Numbers:** Aracruz lost $2.13bn on leveraged currency derivatives in 2008; real moved 1.59 to 2.40 per USD (July to December); 95% export business, 26% global pulp share, 2007 revenue about $1.9bn, EBITDA just under $900m. Buried-risk example: euro business buys US commodity at EUR 0.90 per $, procurement locks EUR 0.92, dollar falls to 0.88.
- **US note:** ASC 815; check covenants restricting derivatives.
- **Sources:** 2026-11-14-a-213bn-treasury-loss.md

## Forecasting & budgeting

### Budget in six steps (one budget, visible contingency)
- **Use it for:** Annual budget design; leveraged businesses with covenants and bonused executives.
- **Rules / steps:** (1) Top-down napkin targets by unit from LRP year 1. (2) Bottom-up build: sales constraint first, then operations, variable then zero-based fixed costs. (3) Resolve the gap with risks, initiatives, investments, tasks and contingency; cut fat, protect muscle (investments and contingency), beware compound prudency, keep an audit trail. (4) 'Wedding vows': owners own inputs, executives own the output. (5) Analyse and approve on a full three-statement basis (cash, liquidity, covenant headroom; one-way vs two-way doors) with waterfalls, hockey-stick, phasing and January wraparound tests. (6) Lock and load into systems, KPIs and incentives. There is only one budget, the bottom-up one: no secret softer version, because people find the floor. Put a visible contingency line in consolidation sized to protect financing headroom; draws need a pitch. Traps: phasing, in-flight changes (8+4 base), rebasing on the final balance sheet, unallocated tasks in H2. Re-forecast covenant headroom through the year.
- **Numbers:** Start 3-5 months before year end (2-4 months in the later version); board deck 10-12 pages; budget detail is about 2,000x the LRP (200 GL codes x 52 weeks x 100 cost centres vs 5 years x 20 captions); example USD 5m marketing investment protected if another 2% growth lands; example USD 3m gap.
- **Sources:** 2023-05-13-mastering-the-art-of-corporate-budgeting.md; 2024-08-24-strategic-finance-iv-strategy-and-the-long-range-plan.md; 2025-05-17-budget-blunders-why-speaking-fluent-finance-wont-get-you-very-far.md; 2026-03-31-ceo-or-cfo-whos-responsible-for-startup-fundraising.md

### Guidance and forecast calibration (95% floor)
- **Use it for:** Board, lender and investor outlooks; reviewing management adjustments and plans.
- **Rules / steps:** Present forecasts as ranges with stated percentiles (median, top quartile or 70th) and show a downside where the plan looks aggressive. Set external guidance wide enough to absorb noise, with about 95% confidence in the bottom and about 75% confidence of staying below the top; missing erodes credibility, always beating invites the market to write its own numbers. Judgments sit on a credible-to-nonsense spectrum, riskier as you move from history to variance explanations, non-GAAP, forecasts and guidance. Tests: 'one-off' costs every quarter are operating costs; growth with no channel or CAC constraint is nonsense; a working-capital release needs a mechanism. Fix bias by tracking forecast vs actual, back-testing and steelmanning; apply a flat contingency while the root cause is found. Keep an independent view against an optimistic CEO; announce policy choices up front.
- **Numbers:** A miss about once in 20 quarters; example guide USD 50-52m and expect at least USD 50m; 1.5% contingency on a 1-2% demand overstatement.
- **Sources:** 2024-02-17-when-control-isnt-an-option.md; 2024-09-14-investor-relations-ii-are-you-happy-now-shareholders.md; 2025-02-04-the-fast-track-what-do-cfos-look-for-in-analysts.md; 2025-06-28-the-cfos-ethical-tightrope.md

### Forecast reliability gate
- **Use it for:** Inheriting a weak close.
- **Rules / steps:** If cash forecasts miss by a wide margin most weeks, suspend forecasting and fix the balance sheet first.
- **Numbers:** Forecast off by more than 10% most weeks; accrued expenses about 3x too high.
- **Sources:** 2024-12-28-happy-new-year-end.md

### The Sacred 5 FP&A cycle and interlock diagnosis
- **Use it for:** Diagnosing a client's FP&A.
- **Rules / steps:** FP&A is five linked processes (long-range plan, budget, monthly management reporting, reforecasts, monthly performance reviews); most failures occur at interlocks. Anecdote: a $20m corporate cost target never reconciled to the bottom-up budget was parked on the balance sheet at about $2m a month. Common failures: run as finance, not business, process (spreadsheets about 20%, people 80%); wrong detail level; no exec buy-in; understanding costs better than the revenue and conversion model; no link to incentives.
- **Numbers:** annual cycle 18-20 months overlapping; starts 4-6 months pre year end, ends 2 months after.
- **Sources:** 2025-05-03-when-fpa-goes-wrong-in-a-100bn-business.md

### Forecast purpose test (default to no re-forecast)
- **Use it for:** Setting forecast cadence.
- **Rules / steps:** Define budget (performance contract), re-forecast (updated view, contract intact), re-budget (rewrite). Every forecast must serve one of four purposes: performance management (R&O tracker, not monthly re-plans), cash and covenant visibility (non-negotiable), external communication, decision support (isolate A versus B). Reason up from no re-forecasting; call the bottom quickly (a BU EBIT forecast slid $21m, $20m, $18m, $15m from a $25m budget over four reviews). Rolling is essential for covenants, runway and serial fundraisers.
- **Numbers:** 1-2 reforecasts a year; 6+6 stable, 4+8 or 8+4 volatile; weekly 13-week; rolling 18-month.
- **Sources:** 2025-06-07-why-i-hate-rolling-forecasts-and-why-i-might-be-wrong.md

### SMB FP&A minimum
- **Use it for:** Small clients with no planning rhythm.
- **Rules / steps:** Same principles with less formality: a multi-year plan, annual budget, monthly reports against budget with KPIs, a review cycle, and at minimum a rolling forecast plus monthly reporting to know how the business makes money and whether cash lasts.
- **Numbers:** none
- **Sources:** 2025-05-27-keeping-it-simple-what-does-the-fp-a-playbook-look-like-for-an-smb.md

### Continuous planning under structural volatility
- **Use it for:** Input-cost shock, planning cadence redesign.
- **Rules / steps:** Treat the annual plan as a starting point. Run rolling forecasts reviewed against real signals (backlog, gross retention, pipeline health), attach a pricing trigger point to every cost, and measure input inflation. Forecast accuracy breaks first when assumptions (conversion, sales-cycle length, FX) move together. Pass on cost rises only after judging duration: absorb temporary, reprice or change model for structural. Six board questions: mitigation, best/worst case effect on cash and funding, reaction speed, data-driven decisions, cross-team alignment, not neglecting growth.
- **Numbers:** Zuora: rolling three-year forecast reviewed monthly, weekly updates for pipeline. Article price shocks (early April 2026, dated): oil about $108 a barrel (+40% y/y), fertiliser inputs +50%, oil-based plastics doubling.
- **Sources:** 2026-04-03-has-the-war-blown-up-your-budget-assumptions.md

## Reporting, board & storytelling

### What / why / so what / now what commentary
- **Use it for:** Monthly owner, board or lender commentary and variance reports.
- **Rules / steps:** The purpose of reporting is behaviour change: every report needs a named feedback loop (start, stop or keep) or it is killed. Commentary runs in four steps: what happened, why (dig into root cause and follow the problem through its life cycle), so what in money or risk terms, now what as costed, owned options. Tighten the close so there is time for commentary; email the exec team with the board copied.
- **Numbers:** Example: profit USD 400k short with sales 3% ahead and gross margin 200bps behind because a hedge was cut from 6 to 3 months; USD 5m cost gap over six months and covenant risk; plan of USD 1.5m sales, USD 1.0m overhead and USD 2.5m shared task. Another: 25% of revenue-weighted customers rejected price rises; options of USD 25m capex for USD 15m annual savings, a COGS redesign of 300bps, or a trade sale.
- **Sources:** 2024-06-29-the-secret-cfo-origin-story.md; 2024-12-07-intangible-liabilities.md; 2025-04-05-reporting-is-dead-long-live-reporting.md

### Business writing: eleven rules
- **Use it for:** Board papers, lender notes, memos.
- **Rules / steps:** Write for one reader and for action: short words, cut filler, active voice, speak naturally, use readability tools, practise. The test question: what do I want the reader to do?
- **Numbers:** Target Hemingway grade 5 or below; example email rewritten to "DSO is terrible; improve by 2 days before quarter end".
- **Sources:** 2024-08-31-11-secrets-to-mastering-business-writing.md

### Investor relations contact plan and tiers
- **Use it for:** Lender and shareholder communication plans.
- **Rules / steps:** Define IR groups, keep a contact book (including prospects), tier institutions and calendarise contacts with owners. Scope "investors" widely (lenders, major suppliers, credit insurers, employees). Trust comes from kept promises, careful (not total) transparency and the same fact base for everyone.
- **Numbers:** Platinum: CFO meeting and dinner quarterly plus call on material news; Gold: quarterly 1:1; Silver: quarterly group plus annual 1:1; Bronze: annual call. SEC deadlines: 10-K 60/75/90 days, 10-Q 40/45 days, 8-K 4 days.
- **Sources:** 2024-09-07-investor-relations-i-how-to-win-investors-and-influence-them.md

### Shareholder types and communication principles
- **Use it for:** Onboarding to a cap table; preparing results.
- **Rules / steps:** PE (heavy cash reporting, 3-7 year hold), VC (growth, burn, churn; watch liquidation preferences), family (long horizon, governance) and individual holders differ in what they want. Principles: be precise, check your work, no surprises, a story that fits, at most three takeaways. Lean models with six or seven key variables beat over-detailed ones.
- **Numbers:** none
- **Sources:** 2024-09-14-investor-relations-ii-are-you-happy-now-shareholders.md

### Outside-in company analysis (10-K method)
- **Use it for:** Diligence on a counterparty; teaching.
- **Rules / steps:** Understand the business model first; then growth and churn, unit economics (contribution margin, CAC vs CLV), fixed cost base, adjusted EBITDA reconciliation, maintainable FCF per share, capital structure, liquidity under seasonality and controls disclosures.
- **Numbers:** Case study (Peloton): 72% subscription contribution margin, churn 0.6% to 1.9%, liquidity $798m vs weekly-tested covenant, 119 "material weakness" mentions, 60% of sales in Q2-Q3.
- **Sources:** 2024-11-02-dissecting-the-10k.md

### Draft the CFO update
- **Use it for:** Developing a controller or VP-level client lead.
- **Rules / steps:** Volunteer to draft the board-pack update (performance, risks and opportunities, cash, projects), copy the format first, stress actions and accountability, and compare your draft with the final version.
- **Numbers:** none
- **Sources:** 2024-12-14-bridging-the-gaap.md

### The 8 Rs of reporting and the three-page board pack
- **Use it for:** Report-kill and pack-rebuild exercise.
- **Rules / steps:** Define each report by right measures (under 15 KPIs, probably under 8), data, benchmarks (budget, forecast, last year, last month, TTM, cohorts, competitors), format (tables for precision, waterfalls for variance), people (TSP: Target, Stakeholder, Pressure point; remove anyone else), medium, time and frequency. Three-page cash-sensitive board pack: P&L month and YTD, EBIT variance waterfall by driver, cash flow with a YTD cash variance waterfall, bullets per page. Credibility killers: undocumented manual adjustments, version chaos, multiple truths, silent automation failures, poor master data.
- **Numbers:** under 15 (ideally under 8) KPIs; about 10x too much reporting.
- **Sources:** 2025-04-19-your-reporting-doesnt-need-to-suck.md

### Management accounts: eleven principles
- **Use it for:** Designing the monthly pack and close target.
- **Rules / steps:** Monthly accounts are the CEO's operating system: a story of 3-5 issues, backward-looking (forecasts remove tension), rigid repeatable format, reliable rhythm, fast close, year-end quality every month, activity measures and leading KPIs, one hero variance (usually versus budget, not a rolling forecast), a headline per page (what, why, action), a golden thread to personal objectives, and follow-up on actions' completion and effect. A manual bridge to GAAP beats a neat statutory view.
- **Numbers:** 2-page minimum, up to 10 pages for large (15 max); close rating: world class under 3 days, excellent 4-5, acceptable 6-8, slow 9-10, 11+ poor.
- **Sources:** 2025-05-24-management-accounts-that-dont-suck.md

### Monthly performance review (MPR) design
- **Use it for:** Installing or fixing the monthly business review; PE board cycles.
- **Rules / steps:** The MPR closes the FP&A loop: budget is the thermostat, actuals the room temperature. Roles: CEO chairs, CFO agitates, performance owner presents, a BU CFO or FP&A lead is the truth-keeper, plus contributors and a secretary. Mandated template: hero variances and bridges, risks and opportunities, KPIs, governance. Go to root cause; each action gets one owner and a date; circulate actions the same day; meet in person at least quarterly; send a short tone-setting note beforehand. Where the board meeting doubles as the MPR (PE, turnaround), align the executive team first with a shorter MPR or pre-read; an overly operational board signals a trust gap.
- **Numbers:** Hold 3-5 days after accounts (about two weeks after period end); virtual-only reviews lost their edge after 10-12 sessions; small firm one 1-2 hour meeting; large corporate 8-10 meetings over 2 days.
- **Sources:** 2025-05-31-no-pain-no-gain-move-the-needle-with-business-reviews.md; 2025-06-03-getting-payback-does-ltv-cac-leave-room-for-manipulation.md; 2025-06-10-the-cfo-tightrope-when-your-ceo-board-want-different-things.md

### Five storytelling devices and heart-head-hands
- **Use it for:** Board, all-hands, cost programme communication.
- **Rules / steps:** Everyday reporting: hero (the audience, not the CFO), villain (a thing to change, not a person), struggle, stakes (concrete loss), action (who, what, by when). For big or uncomfortable change use heart, head, hands in that order. Worked example: revenue $4.2M versus $4.5M budget and EBIT $840K versus $945K became $1.8M of trapped cash with named owners ($300K EBIT reprice, $430K SKU cut, $520K receivables). Expect emotional (territory) objections first; one regional CFO delayed an ERP 18 months and added $3M.
- **Numbers:** DSO 45 versus 40 target; inventory turns 5.2x versus 6.0x; cost 32% above benchmark, EBITDA margin 9% to 3% versus competitors 11%; $4.2M quarterly reduction; 10% headcount and 20% non-personnel cuts (example).
- **Sources:** 2025-04-12-spreadsheets-dont-tell-stories-people-and-memes-do.md

### Audience belief gap and the right-surface story
- **Use it for:** Lender or board deck framing.
- **Rules / steps:** Data is never the hero. Before writing, answer what the audience believes today and what they must believe to act. The same problem needs different stories for lenders, board, employees and customers. Credit audiences ask "how bad does bad look?". War story: seven lender meetings in two days revealed an equity story in a credit fight; re-segmenting (70% flat dogfight, 30% growing with better unit economics) won a credit-approved term sheet in 24 hours.
- **Numbers:** about $200m credit package; 70/30 market split; 24-hour term sheet.
- **Sources:** 2026-02-07-dont-start-with-data-storytelling-for-cfos-i.md

### CFO story map (time horizons)
- **Use it for:** PE or VC client communications; refinancing before exit.
- **Rules / steps:** Stories run on long arcs (exit, liquidity event), medium arcs (next 12 months) and short arcs (current trading), nested like series, season, arc, episode, scene, beat. Map six audiences by three time units on one page to find mismatches, state the timeframe explicitly, and frame a weak quarter inside a strong year only if the year is truly strong. Example mismatch: exit pushed from two to four years while debt matures in 30 months.
- **Numbers:** PE exit usually 3-4 years out; 30-month debt maturity example.
- **Sources:** 2026-02-14-body-slams-and-balance-sheets-the-storytelling-cfo-ii.md

### Causality, the audience 2x2 and the simple stick
- **Use it for:** High-stakes board, covenant waiver, sale, roadshow.
- **Rules / steps:** Beats link by "but" or "therefore", not "and then". Plan by audience: alignment on current reality (one view versus many) against uniformity of ask. One view one ask: hammer a simple message; many views one ask: pre-align (board pre-meetings); one view many asks: public forum then smaller rooms; many views many asks: headlines in public, work in one-to-ones. Use elementary language even for capital structure. Write the story (five beats) as a document before slides; memos suit boards.
- **Numbers:** about five narrative beats; example ask: 5 days longer payment terms by year end.
- **US note:** disclosure moves into private rooms are subject to Reg FD for public companies.
- **Sources:** 2026-02-21-fix-your-board-deck-with-these-two-words-the-storytelling-cfo-iii.md

### Drill for the oil: Rule of Three and variance classification
- **Use it for:** Variance commentary for boards and lenders.
- **Rules / steps:** Three traps: executive summary ("what" without "why"), wallpaper (bottom-up with no answer), and no-man's land (one level down, still no cause). Drill to the few causal drivers, then rebuild the narrative around them; reserve fixed pages for the month's three drivers (ten-page pack: seven fixed, three variable). Classify each variance as recurring versus one-off, structural versus timing, and growing versus shrinking; one operational issue can sit behind several variances (over 200% of one quarter's cash variance in an example). Each driver needs owner, value, probability and timing.
- **Numbers:** illustrative board narrative: EBITDA $22m below plan; spot resin 38% above contract, $19m raw material and $9m secondary effects; $75m of mitigation found, $50m gap, plan in two weeks; GLP-1 users cut grocery spend 8-9% (as cited).
- **Sources:** 2026-02-28-drilling-for-insight-the-storytelling-cfo-iv.md

### Bridge standards: thinking first, FYE versus PYE
- **Use it for:** Building monthly or board variance bridges.
- **Rules / steps:** Format is 5% of a bridge and thinking 95%; use business drivers, not P&L lines, and agree a glossary (what does "full year" mean). Split full-year effects (sunk, backward-looking) from part-year effects (still at risk, need action verbs). Example: 10,000 customers, $18 to $20 from 1 September 2025 gives FYE $160,000 in 2026; a further $5 from 1 October 2026 gives PYE $150,000 in 2026, $600,000 annualised, $450,000 FYE in 2027. A volume "beat" can hide a quota fire-sale pulled forward from next month.
- **Numbers:** figures above; unit example 2,500 versus 1,800 budget (+39%).
- **Sources:** 2025-06-14-dont-go-chasing-waterfalls.md; 2025-06-21-a-bridge-too-far.md

### Variance taxonomy and overlap check
- **Use it for:** Variance review quality control.
- **Rules / steps:** Separate cost savings from cost avoidance against a signed-off baseline, usage from price (cost per unit, not per pack), good from bad overspend (above the MFCF line is usually conversion inefficiency; below can be good allocation if returns are tracked), one-time versus recurring (2x2 treatment), timing versus permanent, and price/volume/mix with "mix/other" as a yellow flag. Avoid double counting when price is computed on actual volume and volume on actual price. Normalise the base for 53-week years, constant currency and one-offs before bridging.
- **Numbers:** worked example: flat $1,000 EBIT; volume/mix -$150 (lost contract -$300), price +$50, marketing -$50 ($300 spent for $150), efficiencies -$200 partly offset +$100; pack cost $12.00 to $6.50 per unit.
- **Sources:** 2025-06-21-a-bridge-too-far.md

### Reporting for public investors versus internal metrics
- **Use it for:** Investor update or non-GAAP policy.
- **Rules / steps:** Keep MFCF internal; give public investors the shape of unit economics, balancing education against secrets. Two views of non-GAAP: build internal KPIs first (volume, take rate, contribution margin, unit economics); externally either lead with defined and reconciled non-GAAP or stay GAAP and bridge through IR; choose metric by metric. Expectation gaps: educate, clarify, build a track record.
- **Numbers:** example "$10m R&D, about half to keep pace, half for features".
- **Sources:** 2025-04-22-does-mfcf-always-lead-to-ev-creation.md; 2025-06-28-the-cfos-ethical-tightrope.md; 2025-07-15-joining-the-dots-how-to-connect-fp-a-with-capital-allocation.md

### Monthly cash note and MBR-lite
- **Use it for:** Early-stage investor and board reporting.
- **Rules / steps:** A short monthly cash note to the board: MFCF for month and YTD, total cash versus plan, timing versus real, one-time versus recurring. For pre-revenue companies a light monthly review: burn versus plan, runway, variance one-liners, cash bridge if volatile, a two-page pack per function (commitments and outcomes, then reflection and next steps), and a launch Gantt; confirmatory not diagnostic.
- **Numbers:** 15-minute prep and 15-minute talk per exec; 90-minute cap.
- **Sources:** 2025-07-22-the-pressure-cooker-my-philosophy-on-handling-the-stress.md; 2026-01-31-cashflow-operating-system-cash-mastery-v.md

### AI audit-quality tracking and quality-first fee stance
- **Use it for:** Audit committee and auditor tender discussions.
- **Rules / steps:** Raise audit quality first, fees follow. AI enables full-population journal testing and anomaly detection. CFO steps: track the auditor's AI delivery model, review the market on a cycle not only at tender, benchmark with peers, negotiate on quality, insight and senior contact. Board question bank covers quality, peer comparison, internal readiness and model risk.
- **Numbers:** IFIAR (as cited, verify): about half of inspected audits had a significant deficiency in 2014, about 26% in 2022, 35% in 2025.
- **Sources:** 2026-05-07-will-ai-help-improve-audit-quality.md

### Speed-read of an account set (four steps)
- **Use it for:** First hour with a new client or target.
- **Rules / steps:** Triage in order: (1) how the business makes money (segment note, revenue, EBIT margin, growth by segment); (2) working capital (NWC as % of revenue, which of the five shapes, seasonality); (3) capital structure (shareholders and horizons, debt stack and cost, interest cover, net debt/EBITDA, related-party or contingent items); (4) liquidity (cash plus undrawn facilities, runway if burning, near maturities).
- **Numbers:** about 15 minutes for a working answer, one hour for a solid one.
- **Sources:** 2026-05-26-gone-in-sixty-seconds-speed-reading-financial-statements.md

### Reporting cadence if quarterly filings go away
- **Use it for:** Reviewing reporting cadence for a listed or pre-IPO company.
- **Rules / steps:** Moving to semi-annual public reporting shifts work into IR cadence, disclosure committee discipline, scorecards and planned investor calls; keep a quarterly internal close for control. Switchers are likely lower-liquidity, stable-model companies with little analyst dependence. Check covenants and investor agreements that require quarterly reporting; plan trading-window and MNPI policy for a six-month dark period.
- **Numbers:** SEC estimate about $198,000 a year direct savings (cited); Israeli small-cap study: audit fees -16% a year with 2% share price drop (cited).
- **Sources:** 2026-05-28-the-death-of-the-quarter-end.md

### Report at the margins and carve up variances
- **Use it for:** Board-pack improvement for growth clients.
- **Rules / steps:** Fixed monthly management-account cadence so trend separates from noise; cohort reporting as a standing lens; split variances (a red number can be healthy growth, a green one delayed execution); explain with simple bridges.
- **Numbers:** none
- **Sources:** 2026-06-27-handbrake-off-the-growth-cfo-iv.md

### Three non-negotiables for founder-led, pre-revenue finance
- **Use it for:** Venture-backed finance lead facing founder pushback.
- **Rules / steps:** Frame finance as protecting the vision. Insist on a live runway view, an investment approval threshold above which finance has a seat, and honest board reporting. If nothing moves, ask whether the table is worth sitting at.
- **Numbers:** none
- **Sources:** 2026-05-26-gone-in-sixty-seconds-speed-reading-financial-statements.md

### Decision-first agenda
- **Use it for:** Presentation-heavy leadership meetings.
- **Rules / steps:** Start each ExCo item with the decision needed, analysis in a short pre-read, detail in appendices; show hours spent on decks versus issues missed if direct.
- **Numbers:** none
- **Sources:** 2026-10-20-nice-ai-dashboard-wheres-the-payback.md

### Advisor conflict clearance and warm bench
- **Use it for:** Sourcing diligence, restructuring and audit advisors.
- **Rules / steps:** Tighter independence rules and PE/AI ties can conflict out your preferred advisor. Raise conflicts early; follow the money; give shortlisted firms the full mandate (target, seller, sponsor, financing, jurisdictions, scope, timing) for real clearance; involve the audit committee before the audit plan; ask about partner rotation and who does cross-border work; define prohibited activities, information barriers and triggers in the engagement letter; consider splitting work or keeping a second advisor ready; keep data and metrics ready for fast onboarding.
- **Numbers:** none
- **US note:** SEC/PCAOB and AICPA independence rules.
- **Sources:** 2026-11-27-when-your-go-to-accounting-firm-cant-go.md

## Performance management & KPIs

### Cashflow Accountability Grid, target grid and performance grid
- **Use it for:** Cash-focused operating reviews.
- **Rules / steps:** One named owner per cell (MFCF component by division/function/location); annual cashflow targets cascade into a cell-by-cell Cashflow Target Grid with monthly phasing; a monthly Cashflow Performance Grid reports variance, preferably YTD. Link pay to controllable components plus a share of group MFCF. "Hit the reds" even when the total is ahead; a budget that is always black is too soft.
- **Numbers:** Long-range metric: MFCF return on net assets (e.g. $100 on $1,000 = 10%, plus 100 bps a year to 15% in year 5); variances black 90% of the time signals a soft budget; Fall 2008 anecdote: $250m inventory target, inventory rose $10m in a month; McDonald's over 40,000 restaurants.
- **Sources:** 2023-10-28-how-to-get-your-business-to-care-about-cashflow.md

### Cashflow surge
- **Use it for:** Quarterly cash push.
- **Rules / steps:** A short programme of 3-5 named, dated and valued actions to move conversion over 13 weeks, announced publicly in a quarterly all-hands; avoid quick hits that only flatter reporting.
- **Numbers:** Examples: inventory 30 to 20 days on hand; working capital 9% to 7% of sales.
- **Sources:** 2023-10-28-how-to-get-your-business-to-care-about-cashflow.md

### "What About Cashflow" (WAC) question and cashflow culture drivers
- **Use it for:** Embedding cash discipline.
- **Rules / steps:** Five drivers: CEO alignment, finance leadership asking cash questions routinely (WAC on every analysis), cashflow KPIs on every function and in bonuses, education, and treasury forcing functions. Require CFO sign-off on any payment-term change.
- **Numbers:** A 30-day extension for the biggest customer cost almost $50m and cut runway to under three months.
- **Sources:** 2023-12-16-how-to-build-a-cashflow-culture.md

### Financialise operations with simple heuristics
- **Use it for:** Operations-heavy clients.
- **Rules / steps:** Give operators dollar-per-unit heuristics and calculators, plus a "finance for engineers" course using company results.
- **Numbers:** Examples: every 1,000 widgets/hour = $500 profit; each OEE point = $200k per month (illustrative).
- **Sources:** 2025-02-18-moment-of-zen-deep-thinking-vs-doing.md

### Tiered profitability targets
- **Use it for:** New product lines inside a profitable firm.
- **Rules / steps:** Mature core carries short-, medium- and long-term profit targets; a nested venture runs like a Series A/B with higher burn tolerance until revenue overtakes expenses.
- **Numbers:** none
- **Sources:** 2024-09-23-one-on-one-interview-series-courtland-showerman-cfo-of-quora.md

### Mass balance and yield KPIs for bulk inventory
- **Use it for:** Commodity, bulk-goods and process manufacturers.
- **Rules / steps:** Make goods-in and goods-out weights reconcile to invoices and mass-balance daily, then shorten the interval to shift or hour by production stage; upskill operations and systemise last. The unexplained residual tells you how far to trust inventory. Use yield per labour hour and waste-stream value as top-down KPIs owned by operations.
- **Numbers:** Example: 50 tonnes received, 40 sold, 10 unexplained.
- **Sources:** 2025-02-11-words-of-wisdom-any-advice-for-a-first-time-cfo.md

### KPI chain-reaction system
- **Use it for:** Rebuilding a scatter-shot scorecard.
- **Rules / steps:** KPIs should form a chain: one north star plus 3-5 supporting hero measures, groups of KPIs along a people-to-profit chain, 12-14 Tier 1 KPIs (acceptable 8-20, 2-3 per chain area), a KPI bible (inputs, sources, owner, calculation, reviewer, target method, GAAP bridge) with a steward, targets folded into the budget, a one-page monthly dashboard inside the close, and a formal review calendar. Test: if every Tier 1 is green, is that enough, and can the chain be followed unbroken? Tiers 2 and 3 only after Tier 1 works. CFO signs every KPI change ("say no more than yes").
- **Numbers:** RAG: green better than target; amber worse than target but better than last year/threshold; red worse than target and last year. Example north star: $100m ARR (SaaS) or $20m EBITDA/FCF (PE-backed).
- **Sources:** 2025-04-26-ignite-a-chain-reaction-kpi-framework.md

### Data custodianship: seven steps to win the data mandate
- **Use it for:** Master data and KPI governance discussions.
- **Rules / steps:** Win on competence, co-own data beyond the ERP (CFO as joint architect, engineers build), apply close-grade governance to non-financial data (CAC, NPS, churn), maintain one KPI bible, hire data specialists into finance, drip-feed value from one corpus rather than 18 months of plumbing, and lead data ethics and lineage.
- **Numbers:** none
- **Sources:** 2025-07-26-when-data-gets-weaponized.md

### Attribution only where defensible (squad ROI)
- **Use it for:** Product-squad or internal-team ROI requests.
- **Rules / steps:** Avoid apportionment spreadsheets only the builder understands; attribute revenue only where input and output are directly linked, otherwise attribute activities or outcomes (features shipped, upsells supported, incidents resolved); if no level works, the unit or accountabilities are wrong (an org-design problem).
- **Numbers:** none
- **Sources:** 2025-07-29-squad-metrics-giving-credit-where-it-s-due.md

### Risks and opportunities (R&O) challenge
- **Use it for:** Monthly R&O schedule in the MPR.
- **Rules / steps:** Executives share downsides faster than upsides because logging a risk offloads ownership. Challenge a dumped risk (a $5M example): what mitigation, what offsetting upside, has the owner told their own boss? Keep any private conservative finance view out of the formal rhythm. Actively drive opportunities with prompts (stretch volume 10%, slight conversion gain, earlier cost levers).
- **Numbers:** $5M risk example; 10% volume-stretch prompt.
- **Sources:** 2025-07-08-put-up-or-shut-up-does-the-business-need-your-team-s-input-for-better-decision-making.md

### Burn versus growth efficiency
- **Use it for:** Growth-stage board and investor discussions.
- **Rules / steps:** Investment must turn a dollar today into several tomorrow, reliably and repeatably. Steer by burn multiple (net burn over net new ARR), CAC payback, and marketing efficiency (net new revenue over total sales and marketing spend); measure optionality (how much spend is discretionary and how fast it can be cut); prove unit economics at small scale before scaling, which also lowers cost of capital.
- **Numbers:** formulas only; no targets.
- **Sources:** 2025-07-08-put-up-or-shut-up-does-the-business-need-your-team-s-input-for-better-decision-making.md

### Long-cycle sales review and pipeline accountability
- **Use it for:** Missed pipeline target with no accountability.
- **Rules / steps:** Where revenue lags the work, run monthly sales reviews on upstream activity: weighted pipeline, stage conversion, time in stage, inflows by rep or region, loss analysis, tied back to revenue. Metrics change behaviour only when attached to consequences: publish team/SDR leaderboards of pipeline dollars and quality and model the bookings shortfall and the cost actions it triggers so the CRO and CEO cannot treat it as cosmetic.
- **Numbers:** P&L about six months behind activity (illustration).
- **Sources:** 2025-10-14-healthy-tension-handling-ceo-red-flags.md; 2025-11-25-prepping-for-exit-real-earnings-or-short-term-optics.md

### Bonus design: causal link, blend and perverse-metric check
- **Use it for:** Finance, sales and operations bonus and KPI design.
- **Rules / steps:** An incentive works only where there is a direct causal line from the person's action to the metric. Blend a company or BU slice (reduces politics) with a personal slice: sales skew personal, finance skews company. Test every period-end metric for operational distortion (an inventory-reduction bonus drove a plant shutdown week and overtime to recover). Metrics change behaviour only when a carrot or stick is attached.
- **Numbers:** Sales about 80% personal / 20% company; finance about 70% company / 30% personal.
- **Sources:** 2025-05-20-eat-what-you-kill-how-do-you-incentivize-finance-teams.md; 2025-06-21-a-bridge-too-far.md; 2025-11-25-prepping-for-exit-real-earnings-or-short-term-optics.md

### Not-for-profit impact framing
- **Use it for:** Nonprofit client reporting.
- **Rules / steps:** In a charity express cost savings against beneficiary impact: overhead from 25 to 15 cents per dollar raised lifts beneficiary funds from 75 to 85 cents, a 13% rise in impact on the same income. Challenge covenants that force unneeded headroom.
- **Numbers:** 25c to 15c; 75c to 85c; 13%.
- **Sources:** 2025-04-22-does-mfcf-always-lead-to-ev-creation.md

### Value Atom and North Star check
- **Use it for:** Subscription or DTC growth plans and KPI design.
- **Rules / steps:** KPI trees ignore interdependence and give all branches equal weight. Find the unit of volume that proves durable habit (e.g. customers with three uninterrupted months), make it the North Star, check its second-order effects (Airbnb: listings versus nights booked), and look at the relationships between branches such as new-to-repeat conversion.
- **Numbers:** Blue Apron (as read from public filings): gross margin about 33% (2016); acquisition cost about $94 per customer; revenue per customer about $245 (2017); about four orders per customer; taken private at about $103m, about 95% below IPO, after about $700m equity.
- **Sources:** 2026-06-13-value-atoms-the-growth-cfo-ii.md

### Contract-win test
- **Use it for:** Deal reviews for manufacturers and contract businesses.
- **Rules / steps:** For a big contract ask incremental contribution margin and working-capital effect, whether raw materials were priced on stale (six-month-old) costs and whether pass-through clauses exist, and count "fixed" cost-to-serve (overtime, management, utilities) that the deal actually triggers.
- **Numbers:** case: a $150m contract.
- **Sources:** 2026-06-06-permission-to-grow-sir-growth-cfo-i.md

### Inverted planning and budget-roll diagnostic
- **Use it for:** Planning-cycle redesign on entry to a client.
- **Rules / steps:** Test whether the operating business serves the planning machine. Review 2-3 years of performance by unit: a small consistent miss each month signals a locked unbelieved budget rolled down via forecast. Replace performative accountability (RAG charts, explanations) with named ownership of a number. Check forecast-to-budget roll history before accepting a plan as baseline.
- **Numbers:** 2-3 years of review history.
- **Sources:** 2026-07-04-what-even-is-fpa-building-fpa-i.md

### Three-heading KPI selection
- **Use it for:** At-a-glance KPI one-pager.
- **Rules / steps:** Choose a few metrics under three headings: do people want what you create (NPS, retention, churn, repeat, growth), can you make money (contribution margin, gross profit per unit, LTV, path to profit), can you finance it (burn, runway, working capital, debt, liquidity headroom). Focus on the constraint of the moment. Mature businesses move to a balanced scorecard.
- **Numbers:** example: 2 years of runway with declining ARR is worse than 3 months with ARR growing 5x.
- **Sources:** 2026-10-27-the-difficult-salary-conversation.md

### PE buy-and-build board report skeleton
- **Use it for:** Roll-up or add-on reporting.
- **Rules / steps:** Understand the underwriting case before challenging it; own delivery of core performance, cash conversion and initiatives; watch renewals, gross and net retention, churn, upsell, new wins, delivery economics. Board report: performance scorecard against acquisition case and latest forecast; revenue bridge (opening recurring revenue, renewals, churn, upsell, new, closing); value-creation progress; risks and decisions needed. Align KPI definitions with the platform and make the platform CFO the key relationship (no surprises).
- **Numbers:** case: GBP 30m business joining a GBP 100m group.
- **Sources:** 2026-10-27-the-difficult-salary-conversation.md

### Good cop, bad cop business-partner rules
- **Use it for:** FP&A business partnering.
- **Rules / steps:** Tell the BU director you are expected to challenge and will do so before the monthly business review; mantra "no surprises, but no free passes".
- **Numbers:** none
- **Sources:** 2026-11-10-what-you-dont-see-in-financial-statements.md

## Cost management & efficiency

### Unit economics: three levels and seven-step costing routine
- **Use it for:** Pricing, expansion and contract bids; sizing cost bases.
- **Rules / steps:** Level 1 accurate cost capture; Level 2 costing models and contribution analysis; Level 3 embedded in decisions. Use cost behaviour (fixed, variable, step within a relevant range), not accounting gross profit. Seven steps: break down cost behaviour; compute breakeven; find the relevant range; start with low operating leverage; set upper and lower cost bounds; re-run at 3x and at 50% of volume; consider customer, competitor and supplier dynamics. Fixed cost is far easier to add than remove, so right-size early and decisively rather than drip-feeding bad news.
- **Numbers:** Contribution per unit = price - variable cost; breakeven units = fixed cost / unit contribution; fixed cost about 10x easier to add than remove; failure case: contract under-costed by 20-25%, true loss at least USD 15m a year, factory closed with 900 jobs lost.
- **Sources:** 2024-07-06-costs-behaving-badly.md; 2024-11-02-dissecting-the-10k.md; 2024-11-09-pl-under-the-microscope.md

### Contract costing sanity check
- **Use it for:** Large-contract bids.
- **Rules / steps:** A costing model built on restated or unreconciled base data can mis-state a big contract; check the base data and chart of accounts before modelling.
- **Numbers:** About $15m restatement; sales $80m towards $150m.
- **Sources:** 2024-07-06-costs-behaving-badly.md

### Owned versus on-loan budgets (proper ZBB)
- **Use it for:** Resolving clawback fights.
- **Rules / steps:** Each department justifies spend from zero; then split essential spend (owned by the budget holder, not clawed back) from discretionary spend (on loan, approved at commitment through a monthly forum, with freed capital redeployed). Budgeting is not spend approval.
- **Numbers:** none
- **Sources:** 2025-11-18-proper-zbb-separating-essential-from-discretionary-spend.md

### Scale-up guardrails and the purchase-order firebreak
- **Use it for:** First 30 days at a fast-growing client.
- **Rules / steps:** At product-market fit, finance does not run perfect DCFs; it keeps each major spend inside target unit economics (gross margin, CAC, working capital, quota model) with guardrails and a light repeatable process. If spend outruns finance: no PO, no payment, with CEO and board backing in writing.
- **Numbers:** none
- **Sources:** 2025-10-07-speed-running-spend-approval-for-scale-ups.md

### Procure-to-pay discipline
- **Use it for:** Spend-control reviews.
- **Rules / steps:** If 80% of requisitions arrive with the invoice, requisitions are too late. Do not pay on a field manager's say-so. Set workflows and limits by spend type in card/AP tools.
- **Numbers:** 80% requisition-with-invoice example ($100m services business).
- **Sources:** 2025-06-17-blurred-lines-which-costs-should-be-managed-locally-vs-centrally.md

### Local versus central cost accountability
- **Use it for:** Multi-site businesses.
- **Rules / steps:** Split the site P&L into locally managed and centrally managed costs, report site profitability before and after central costs, and either recharge a fixed annual amount per site (budget equals actual) or a menu-priced internal service list with the centre accountable for price and delivery.
- **Numbers:** none
- **Sources:** 2025-06-17-blurred-lines-which-costs-should-be-managed-locally-vs-centrally.md

### Overhead sized to the sustainable base
- **Use it for:** Middle-office sizing.
- **Rules / steps:** Overhead that protects revenue already sold is a cost of doing business; too lean is a false economy. Anchor fixed overhead on the recurring base, handle peaks with flexible capacity, and reset the baseline as volume grows. Separate capacity for scale (investment) from protecting current sales.
- **Numbers:** $25M revenue business in the question.
- **Sources:** 2025-08-05-breaking-bad-news-when-who-and-how-to-handle-it.md

### Contribution margin and incrementality for decisions
- **Use it for:** Order, SKU, shift, pricing, capacity and product-line decisions.
- **Rules / steps:** Decisions change only the increment: decide on incremental revenue and cost using contribution margin (revenue less variable cost), not GAAP gross margin. Map each cost to its attachment level (unit, batch, line, shift, time) to see what a decision moves, and build a contribution grid by category and variant because a healthy headline margin hides weak edges. Use absorption costing only for statutory inventory and capacity sanity; it rewards producing for inventory and pricing from cost. Set the contribution hurdle high enough to cover fixed cost and capital intensity so 'contribution positive' does not become a race to the bottom.
- **Numbers:** Example property-cost allocation USD 0.03 vs USD 0.05 per unit; 10% headline operating margin (illustrative).
- **Sources:** 2026-02-17-marginal-impact-contribution-margin-vs-absorption-costs.md; 2026-06-20-incremental-thinking-the-growth-cfo-iii.md

### Savings baseline test
- **Use it for:** Procurement and savings reporting.
- **Rules / steps:** Agree the baseline at budget time (inflation locked in) before claiming a saving; a "$100k saving" can be a $50k increase against six months ago.
- **Numbers:** 7% price rise in a market up 10% (example).
- **Sources:** 2025-06-21-a-bridge-too-far.md

### CEO expense policy conversation
- **Use it for:** Owner or CEO expense problems.
- **Rules / steps:** Separate policy breaches (integrity; have a values conversation, no shadow policy) from revenue-judgment spend (set a relationship-building pot for 12 months, accept early abuse). Culture follows leader signals.
- **Numbers:** 12-month pot.
- **Sources:** 2026-03-03-tone-at-the-top-dealing-with-a-ceo-who-fiddles-their-expenses.md

### Factory-floor translation and channel dependence
- **Use it for:** Manufacturing or DTC client onboarding.
- **Rules / steps:** Moving from software to manufacturing means walking the plant and converting operator remarks (waste, shifts, spoilage) to dollars; thin margins and EBITDA valuation make small shifts swing value. Marketplace promotions are a tactical acquisition tool; reliance on platform channels hands margin and customer to the platform, so count promotion cost against contribution.
- **Numbers:** none
- **Sources:** 2025-11-18-proper-zbb-separating-essential-from-discretionary-spend.md

### Audit fee negotiation
- **Use it for:** Audit renewal.
- **Rules / steps:** Audit is a fixed-scope product so firms push price to repair margin. Lock a multi-year fee with a rule for increases (CPI-linked, capped or stepped) and agree a "zero overrun" plan at planning with the two or three senior people each side; an after-the-fact overrun is only discussable if flagged during the audit.
- **Numbers:** non-audit partners earn about 1.5x-2.5x audit partners; 15% payroll rise justifies about 5% fee rise (author arithmetic); example 10% overrun bill.
- **Sources:** 2025-08-19-synergy-sync-up-designing-a-strategic-post-merger-integration.md

### Buying professional services on outcomes, not hours
- **Use it for:** Audit, tax or advisory tenders; designing own fractional fees.
- **Rules / steps:** Three moves: reset scope on risk coverage and outcomes, include challenger and mid-tier firms in tenders, insist the selling team does the work. Define "good" in measurable terms (fewer errors, speed, senior eyes, actionable analysis) so you can renegotiate if missed. Ask how much of the fee is judgement versus machine-doable processing.
- **Numbers:** Tolley survey (cited): 40% of firms offer alternatives to hourly billing.
- **Sources:** 2026-05-22-will-ai-force-the-big-four-to-change-how-they-price.md

### Standard-cost governance by materiality tiers
- **Use it for:** Manufacturers with standard costing.
- **Rules / steps:** Three buckets: high volume/margin items quarterly roll with central approval and batch variance bridge; middle tier annual roll with budget and central sign-off; long tail annual local process. Every BOM, routing or standard change carries owner, timestamp, reason code and cost impact; a rollover is permanent acceptance of a margin shift (ask what changed, why, margin effect, mitigation, persistence).
- **Numbers:** reader had 250,000 part-plant combinations; 3 tiers.
- **Sources:** 2026-07-07-margin-cosplay-whos-touching-your-boms.md

### Labor cost bridge by country
- **Use it for:** Multi-country labor commentary.
- **Rules / steps:** Bridge headcount, rate, productivity, volume, mix, statutory costs, benefits, FX and one-offs; HR supplies inputs, finance and operations own the story. Headcount up is good or bad depending on output.
- **Numbers:** illustration: plan 1,000 units with 100 people; actual 110 people; 1,300 units probably good, 900 a disaster, 1,300 made but 800 sold a working-capital problem.
- **Sources:** 2026-07-07-margin-cosplay-whos-touching-your-boms.md

### Value-leakage case against blanket cuts
- **Use it for:** Group-wide cost programmes.
- **Rules / steps:** Horizontal cuts (hiring freeze, travel ban, 10% headcount target, capex rationing) ignore unit economics and destroy value once lost growth and attrition are counted. Build two long-range scenarios (constrained vs targeted discipline) and translate the difference into enterprise value; use sum-of-the-parts and ask whether the group is the right owner of each unit.
- **Numbers:** 10% headcount target as the example.
- **Sources:** 2026-10-13-when-blanket-cuts-destroy-value.md

## Pricing, customers & revenue

### Razor-and-blade unit economics test
- **Use it for:** Subscription and D2C clients.
- **Rules / steps:** Equipment P&L carries sales and marketing; subscription P&L carries R&D and G&A; check whether subscription contribution repays the upfront loss and acquisition cost within the customer life, stress churn, and check cost classification (COGS vs R&D).
- **Numbers:** Case: $44/month, $32 contribution, about $927 average upfront loss recovered over 5 years needs about $15/month; customer value to acquisition cost fell from 5.6x to 1.8x; adjusted EBITDA breakeven about 2.5m subscribers vs about 4.3m after SBC and depreciation.
- **Sources:** 2024-11-09-pl-under-the-microscope.md

### Second- and third-order effects checklist
- **Use it for:** Pricing, procurement, portfolio and complexity decisions.
- **Rules / steps:** Model decisions end to end. Underperformance spiral: demand falls, price rises, volume falls further, absorption worsens, margin falls, bonuses missed, people leave, cash tightens, borrowing cost rises. Price rises can cut volume, miss rebate thresholds, raise input costs and force fixed-cost restructuring; pricing is the laziest lever. Procurement savings carry a price (larger MOQs add inventory, obsolescence and rigidity). Each added customer, product or channel can be accretive alone yet need a different organisation. Capacity is specific to time, place and product, so idle capacity and shortages coexist.
- **Numbers:** Example: 5% price cut in exchange for doubled MOQs.
- **Sources:** 2025-02-22-the-cfo-pipeline-has-sprung-a-leak.md; 2026-11-10-what-you-dont-see-in-financial-statements.md

### Inflation pass-through mechanisms
- **Use it for:** Input-cost volatility, tariffs.
- **Rules / steps:** In high inflation: get the accounting right, build dynamic cost-exposure models, use index-linked pricing or shorter contracts, and simplify metrics.
- **Numbers:** Even low double-digit inflation breaks long-range planning.
- **US note:** IAS 29 hyperinflation restatement is IFRS only; US GAAP reporters do not restate.
- **Sources:** 2025-01-07-does-a-cfo-need-to-be-an-accountant.md

### Single late-paying customer diagnosis
- **Use it for:** Concentration plus slow-pay.
- **Rules / steps:** Find the cause (dispute, invoicing, customer cash), call the customer's CFO, check credit insurers and banks, ask former staff, align sales. Strategically, dependence on a customer paying 60 days late signals weak commercial and pricing power.
- **Numbers:** $1m owed, $600k past due, runway to Q4.
- **Sources:** 2024-05-11-the-art-of-building-a-finance-team.md

### Unit economics before scaling
- **Use it for:** Scale-up or service-business triage.
- **Rules / steps:** If unit economics are unproven, a cash-burning scale-up is an existential question; seek cash self-sufficiency and lean fixed cost. A growing service business with below-norm gross margin and above-norm overhead needs a model-vs-execution diagnosis.
- **Numbers:** none
- **Sources:** 2024-02-24-the-long-and-winding-road-to-cfo.md; 2024-08-24-strategic-finance-iv-strategy-and-the-long-range-plan.md

### Subscriber cash lifecycle versus CAC payback
- **Use it for:** Subscription unit economics and M&A diligence.
- **Rules / steps:** For upfront-billed subscriptions, accounting-view payback is meaningless. Track upfront CAC, upfront revenue, then monthly cost per subscriber path, probability-weighted by real churn, to get a distribution of cash outcomes; averages (an 18-month blended payback) hide modal paths. Diligence check: CAC by channel and churn by segment, because front-loaded marketing can inflate revenue at the expense of retention.
- **Numbers:** 18-month average payback (example).
- **Sources:** 2025-06-03-getting-payback-does-ltv-cac-leave-room-for-manipulation.md

### Tariff response playbook
- **Use it for:** Importer clients.
- **Rules / steps:** Hold larger planning buffers and delay bets; show tariffs as a separate line on quotes and invoices; enforce classification discipline (wrong code means wrong tariff) with component-level master data; re-price quarterly rather than annually; model recovery timing as a cash problem (Tier 1 suppliers recover quarterly or semi-annually); assume maximum impact and full inventory turnover at the higher cost.
- **Numbers:** $88 billion collected and 69% of imports affected (policy-dependent, verify before use).
- **Sources:** 2025-10-09-trading-places-how-cfos-are-responding-to-tariffs.md

### Repricing after costing errors: direct vs indirect
- **Use it for:** Rolling out price changes after a job-costing or estimating error.
- **Rules / steps:** First classify the error. Direct-cost errors are serious: underpriced products sell more and compound mix problems. Indirect allocation rates are "semi-fiction" and fixing them adds noise. Find where errors cluster (customers, job types, SKU categories) and fix those first. Take analysis to the VP Finance or CFO for leadership cover before sales sees it, phase biggest errors first, give account owners notice of material rises, and expect commission effects.
- **Numbers:** none (no materiality threshold)
- **Sources:** 2026-04-07-sticker-shock-repricing-without-blowing-customer-relationships.md

### Commodity surcharge pass-through governance
- **Use it for:** Index-linked surcharge businesses.
- **Rules / steps:** Model fully delivered cost (freight, tariffs, duties, FX, premiums, mix); track monthly under/over recovery; codify index source, reset, floors, caps, notice and true-up; report reported margin, margin excluding pass-through, gross profit per unit and under/over recovery. Protect gross profit dollars per unit, not percentage (a dollar pass-through lifts revenue and COGS equally and dilutes margin %). Treat a windfall as fragile and do not bake it into next year's budget unexplained.
- **Numbers:** none
- **US note:** US GAAP presents surcharges as revenue (ASC 606 principal/agent); check covenant margin definitions.
- **Sources:** 2026-10-13-when-blanket-cuts-destroy-value.md

## Working capital

### Negative working capital and marginal-cash economics
- **Use it for:** Business-model, growth and turnaround diagnostics.
- **Rules / steps:** Working capital is part of the capital structure and the business model: evaluate growth on marginal cash, not marginal profit. Negative working capital funds growth but reverses when the business shrinks, so cuts that release working capital can look cash-positive while destroying value (the stop-the-shrink trap).
- **Numbers:** Store example: capex USD 10m, revenue USD 30m, EBITDA USD 2m, inventory 15 days, payables 75 days = -60 days (about USD 5m cash), return on net investment about 40%; Business A (+USD 100 WC) vs B (-USD 30) = USD 130 gap, with 20% growth A uses USD 5 and B releases USD 21 in year one; shrinking sales by USD 200 releases USD 40 against a USD 30 profit loss.
- **Sources:** 2023-11-25-the-miracle-of-negative-working-capital.md

### Fifteen drivers of working capital
- **Use it for:** Working-capital diagnostics.
- **Rules / steps:** Business model; supply-chain model; payment-term policy, negotiation, incentives, rebates; working-capital finance; invoice accuracy; discrepancy resolution; speed to ledger; collections and credit; range complexity; forecasting; sales-cycle speed; inventory controls. Grade effectiveness 1-5, plot against influence on a 2x2, attack high influence/low effectiveness first.
- **Numbers:** About 10% of AR over 90 days from a wrong price file ($20m trapped); ERP outage left $500m accrued income; collections quality worth roughly +/-5 days of CCC; a three-day invoice cycle "gets crushed"; Costco range max about 4,000 products.
- **Sources:** 2023-12-09-15-drivers-of-working-capital.md

### Marginal working capital per $1 of sales
- **Use it for:** Growth plans.
- **Rules / steps:** Compute marginal working-capital need for each extra dollar of sales and build it into FP&A decisions.
- **Numbers:** none
- **Sources:** 2023-08-19-how-my-arrogance-nearly-burned-a-45m-ma-deal.md

### Inventory release vs reserves check
- **Use it for:** Assessing claimed cash releases.
- **Rules / steps:** Reducing inventory may convert less to cash because reserves rise; track reserve percentage and disclosure changes.
- **Numbers:** Inventory $1,105m to $330m, but only $701m of $775m converted; reserve about 35% of gross; CCC +90 to -12 days.
- **Sources:** 2024-11-16-feel-the-cash-burn.md

### Working capital requirement for project-based work
- **Use it for:** Fabrication, construction or project businesses.
- **Rules / steps:** Decompose 24 months of AR, WIP and AP by project, customer, job type and milestone; separate structural from self-inflicted tie-up; measure the intra-month trough, not only month-end; normalise to working capital per dollar of revenue to see what growth does to cash. Fix time capture, immediate billing, AR ownership and AP discipline first, then an 18-month rolling bottom-up forecast, then cycle-time reduction, then systems and KPIs.
- **Numbers:** 24-month history; 18-month forecast; no ratio threshold given.
- **Sources:** 2025-12-16-the-speedrun-rebuild-achieving-finance-maturity-fast.md

### Supplier terms and AP as a cash symptom
- **Use it for:** Cash-short clients with AP backlogs.
- **Rules / steps:** A messy payables queue is usually a disguised cash shortfall: fix the gap (funding, transparent term renegotiation, inventory, repricing, cost), then automate (touchless invoices, fixed payment cadence, business owns vendor relationship, finance owns cash-out schedule). Paying suppliers late structurally is a fundamental problem; paying on agreed 60 or 90 day terms is fine. Extending supplier terms alone is not sustainable (Carillion).
- **Numbers:** 60 or 90 day agreed terms.
- **Sources:** 2025-08-09-capital-structure-design-ii-do-you-know-what-you-need.md; 2026-03-24-feeling-anxious-is-it-time-to-refinance-your-debt.md

### Purchase order finance critique
- **Use it for:** Evaluating PO finance, factoring or similar funding.
- **Rules / steps:** Working-capital funding products suit a liquidity backstop or seasonal smoothing; as a permanent fixture they defer the reckoning on an ugly cash-conversion cycle. Inserting a financier between supplier and buyer unsettles suppliers and requires visible direct payment. Convert daily rates to annualised cost.
- **Numbers:** 0.1% per day = 2.5% for 25 days, 4.3% for 43 days; the reader's clients need about 37%+ gross margin. Costco, Walmart, Nike cited as cash-conversion-as-weapon.
- **Sources:** 2026-04-21-running-on-empty-what-to-do-when-burnout-catches-up-with-you.md

### Is it really working capital? Definitions and cleanups
- **Use it for:** Opening a working-capital diagnostic.
- **Rules / steps:** Textbook current assets minus current liabilities is an outsider's proxy; operators need transaction-level detail. Not all cash is working capital (operating buffer yes; deployment cash for capex or M&A no). Strip items that do not behave like working capital (long-contract incentives, restructuring provisions, insurance and lease-incentive receivables, derivatives, dividends receivable, deferred consideration). Losses are not working capital; presentation-engineered receivables or PO finance is "financial doping" masking a problem; it is not only a finance problem (terms, billing triggers, product architecture sit with sales and ops). Homework: size cash needed to run the cycle versus surplus; walk the chart of accounts for non-operating items.
- **Numbers:** doping products cited at 20%+ interest.
- **Sources:** 2026-05-02-hiding-in-plain-sight-working-capital-warfare-i.md

### Profit versus cash worked example (CCC maths)
- **Use it for:** Client education exhibit; overtrading warnings.
- **Rules / steps:** CCC = DSO + DIO - DPO. A growing profitable business can run out of cash when the CCC is long, and a negative CCC can fund even a loss-making business for a year.
- **Numbers:** (USD, hypothetical) $500k monthly sales growing 15% m/m, 10% net margin: about $14.5m sales, $1.45m net income, yet about $375k cash outflow at CCC 30 days. Start cash $1m, CCC 90 days: cash about -$3m by Christmas. At 25% net margin and CCC 90 days, cash still runs out in 9 months despite about $3.6m profit. CCC -60 days at 5% net margin: cash above $5m by year end; at -25% net margin it just survives.
- **Sources:** 2026-05-02-hiding-in-plain-sight-working-capital-warfare-i.md

### Working capital waterline (peg, tide, waves, spray, surge)
- **Use it for:** Sizing revolver or reserves; diagnosing a cash squeeze.
- **Rules / steps:** Forecast the shape, not the precise number. Layers: peg (trailing 12-month mean adjusted for one-offs), climate trend, tide (seasonality), waves (monthly rhythm such as payroll, payables, VAT, intra-month peaks), spray (noise, sized from history, plan for the downside), surge (shocks, funded separately). Fund to the intra-month worst day, not month-end. Failure modes: not separating shapes within one business, over-forecasting spray, building from a noisy last-close base.
- **Numbers:** Example volatility allowance cut from $80M to $50M, releasing $30M trapped capital (author's own past business, not transferable).
- **Sources:** 2026-05-09-making-waves-working-capital-warfare-ii.md

### Five working-capital shapes
- **Use it for:** Start of any engagement before a cash forecast.
- **Rules / steps:** Positive (B2B, distribution; profit outruns cash, overtrading); negative (retail, e-commerce; suppliers fund growth, sales drop causes cash hit); deferred (SaaS; churn and renewal concentration matter); project (construction, services; WIP and retention, milestone billing); float (insurance, payment platforms; regulation and trust). Pick the shape deliberately, test every model choice for its cash effect, and drive the levers that fit it.
- **Numbers:** none (author declines 90-day terms on large brand deals)
- **Sources:** 2026-05-16-firing-up-the-flywheel-working-capital-warfare-iii.md

### Duration-matched funding and the eight instruments
- **Use it for:** Choosing a facility for a working capital need.
- **Rules / steps:** Fund fast-cycling needs with fast capital and structural floors with longer capital; most distress is duration mismatch. Start with free internal levers; treat expensive short-term sources as bridges. Reactive funding becomes "crack debt"; working-capital finance is where double pledging and fake invoices live.
- **Numbers:** (UK-flavoured, base-rate priced) bank RCF/term base +1.5-3.5%, overdraft +2-4%; receivables finance +1.5-3% plus service charge; inventory finance +3-6%, PO finance 2-4% a month; supply chain finance +0.5-1.5%; letters of credit 0.5-2%, credit insurance 0.1-0.5% of turnover; MCA/revenue-based 20-50% annualised, platform lending 15-30%; ABL +2-4%, sale-and-leaseback 5-9% implicit, securitisation +0.5-1.5%, mezzanine 10-15%+.
- **US note:** Pricing is base-rate/UK; recalibrate to SOFR and US terms.
- **Sources:** 2026-05-23-mind-the-gap-working-capital-warfare-iv.md

### Growth underwriting and speculative working-capital tolerance
- **Use it for:** Capacity or production commitments ahead of demand.
- **Rules / steps:** Do not fund growth hoping it fixes cash. Prefer two-way doors; cross a one-way door (irreversible capacity) only with high revenue confidence. Per production decision answer incremental revenue, incremental cost/investment and certainty of each; set a number for speculative working capital carried without sales backing. Levers: pre-sell, upfront licence advances, deposits, faster collections, tighter debtor ageing, weekly cash cycle; then invoice financing, revolver or investor bridge arranged deliberately.
- **Numbers:** none (tolerance is set per business)
- **Sources:** 2026-05-12-work-of-art-designing-working-capital-for-growth.md

### Dispute-driven overdue receivables diagnosis
- **Use it for:** AR diagnostic before buying collection tools.
- **Rules / steps:** Overdue debt starts upstream in order management, pricing and master data. Remove every reason not to pay (invoice accuracy, proof of delivery, dispute ownership, follow-up on broken promises), then chase relentlessly and predictably. Debt is like concrete; long terms breed complacency. Do not rely on DSO alone: track weighted average agreed terms alongside conformance, by customer, channel, officer or rep. Tie commission partly to cash; set limits on what an AI collection agent may agree and an escalation ladder (email, AI call, person).
- **Numbers:** Case: over $70m overdue, about $20m normal lateness leaving about $50m; one account raised over 200 dispute notices a day, traced to four master-data issues; six months to get below $20m. Funding-cost arithmetic: $500m sales, $100m net working capital, 4-point rate rise = $4m a year, 8% of $50m operating profit at 10% EBIT. US non-financial trade receivables about $7.2 trillion end-2025 (vendor-sourced). Vendor claims: 2-3 week implementation (unverified).
- **US note:** TCPA/FDCPA-style rules on automated calls, CECL (ASC 326).
- **Sources:** 2026-10-28-would-you-let-a-robot-chase-your-customers.md

## Financing & capital structure

### Seven lessons on managing banks
- **Use it for:** Lender relationship plans and covenant negotiations.
- **Rules / steps:** Know which bank unit you deal with; your wallet is your worth; relationship directors matter; credit decides and wants downside; reach senior heads; over-communicate good news so bad news sits in noise; negotiate before the workout team.
- **Numbers:** Reporting cadence: monthly update, quarterly call, six-monthly visit; two banks is small but fine; syndicate example 70:30 or 60:40 with pari passu ranking; anecdote of drawing credit lines from 20% to 100% overnight is not a default plan.
- **Sources:** 2024-09-21-investor-relations-iii-winning-the-banks-heart-and-mind.md

### Refinancing analysis (springing maturity, OID, cash floor)
- **Use it for:** Distressed or maturity-wall refinancing.
- **Rules / steps:** Map the before structure and triggers; test going-concern exposure; build sources and uses; separate redemption discount from OID; wargame stakeholders; read new terms; size growth capacity from the new cash floor and express in units.
- **Numbers:** Maturity within about 12-15 months can trigger audit disclosure; fees assumed 1-2% of raise; $1.7bn debt; $801m converts bought at $725m (9.5% discount); OID 2% on converts, 1.25% on term loan; margin moved from 2.25% to 5%; minimum liquidity $250m (2.5x the $100m revolver) tested weekly; growth pot about $150-200m at $926 net acquisition cost per subscriber is 160k-220k subscribers.
- **Sources:** 2024-11-23-capital-punishment.md

### Funding roll-ups beyond bank capacity
- **Use it for:** Acquisition financing for owner-led clients.
- **Rules / steps:** A bank limit is a warning: stress-test first; options are asset-backed lending, an equity partner (dilution, control), and changing consideration (seller note, earn-out, stock).
- **Numbers:** none
- **Sources:** 2025-01-14-walking-the-tightrope-driving-performance-vs-the-need-for-control.md

### Receivables finance: fit, guardrails and exit
- **Use it for:** Deciding whether to use factoring, invoice discounting, reverse factoring or an ABL line; diligence of a client's facilities.
- **Rules / steps:** Fits steadily growing, diversified or seasonal businesses with long-term customers or thin credit history, as short-term funding of invoiced work; never for capex, losses or declining revenue. It is expensive and should not be a mature business's permanent funding. Know the mechanics: invoice discounting (you collect), factoring (provider collects and takes the customer relationship), recourse (you buy back unpaid invoices); borrowing base = advance rate x eligible receivables - reserves, and the lender can raise reserves exactly when dilution rises. Failure patterns: overdue invoices drop out of the base when cash is tightest; stacked liens (MCAs, legacy loans); funding losses; unread off-balance-sheet terms; re-invoicing that becomes fraud. Controls: one compliance owner; separate eligibility preparation from reconciliation to ledger and cash; written invoice rules; send lender reports about five days early; plan the exit to a bank line from day one.
- **Numbers:** Advance rate typically 70-90% (often about 80%); plan to draw 60% if offered 80%; reserves 10-30%; concentration cap about 25% per debtor; fully annualised cost can be 2-3x a bank loan; example 15% factoring charge; cited failures: First Brands (about USD 6.1bn debt plus USD 2.3bn factoring), Carillion (over GBP 700m reverse factoring).
- **US note:** Run UCC-1 lien searches and read MCA agreements; test ASC 860 (sale vs secured borrowing) and ASU 2022-04 supplier-finance disclosure; exit via a bank line or SBA 7(a).
- **Sources:** 2023-12-09-15-drivers-of-working-capital.md; 2026-10-22-is-receivables-financing-bad-for-you.md; 2026-11-13-how-to-use-receivables-finance-and-then-get-out.md

### Sources and uses as the core financing document
- **Use it for:** Any deal or refinance.
- **Rules / steps:** The critical document for M&A, refinancing and recapitalisation.
- **Numbers:** none
- **Sources:** 2024-06-29-the-secret-cfo-origin-story.md; 2024-11-23-capital-punishment.md

### Refinancing timing and readiness
- **Use it for:** Maturity walls, rate decisions, board refinancing checklists.
- **Rules / steps:** Check maturities in the next 12-24 months against today's refinancing rate: a highly levered business refinancing several points higher may not be refinanceable. Do not wait for stability or lock in on fear: weigh internal factors (performance, leverage, maturity profile, liquidity forecast, expected covenant breaches) against external ones (bank and private-credit appetite, bond demand, forward curves). If the saving from waiting is small while spreads widen and covenants may deteriorate, lock in. Seven readiness questions: maturity profile and going-concern risk; days to be in market; bank-grade diligence readiness; bank appetite; contingency lenders; board risk appetite and backstops; rate-scenario protection.
- **Numbers:** Refinance 12-24 months ahead; 4x leverage refinancing about 4 points above 2020-era coupons as the danger case; S&P: USD 2.98 trillion of global corporate debt maturing in 2028 (dated; refresh before use).
- **Sources:** 2024-04-06-why-businesses-fail.md; 2026-04-09-the-refinance-dilemma-lock-in-rates-now-or-wait.md

### Seven capital features
- **Use it for:** Deciding the right funding for a model before raising.
- **Rules / steps:** The operating model decides which capital it deserves: revenue predictability, cash conversion cycle, working-capital mix (atoms, bits, people), seasonality, gross margin profile, asset intensity, and burn-to-grow (J-curve suits equity). Match the target mix to what is accessible; mismatches must be small, acknowledged and carry a plan. Allbirds: raised over $200M, $1.7B Series E, 2021 IPO at $4B on $277M revenue (about 15x sales, $45M net loss) versus Nike about 3x sales at roughly +10% operating margin.
- **Numbers:** 30-day CCC build in a seasonal fireworks case; Costco/Cargill gross margins barely over 10%.
- **Sources:** 2025-08-09-capital-structure-design-ii-do-you-know-what-you-need.md

### Unfunded model and conditional triggers
- **Use it for:** Raise or refinancing planning.
- **Rules / steps:** Build the demand side first: base plan, upside/downside execution cases (flexibility costs money), and investment overlays, as a menu of scenarios showing capital required and when. FP&A owns the unfunded model, treasury or IR the funding. Commit capital on operating conditions, not dates (example: net debt/EBITDA below 2.5x, margins stabilised, MFCF above $100M a year).
- **Numbers:** net debt/EBITDA under 2.5x; MFCF over $100M.
- **Sources:** 2025-08-09-capital-structure-design-ii-do-you-know-what-you-need.md

### Debt capacity by four credit ratios
- **Use it for:** Pre-lender capacity test.
- **Rules / steps:** Capacity is bounded by loan-to-value, leverage (net debt/EBITDA), minimum DSCR and minimum interest cover. Back-solve: DSCR cap = (CFADS/target DSCR) x annuity factor; interest cap = (EBITDA/min cover)/rate. Cash-flow volatility is a direct cost: a business with 50% downside risk fell to 0.44x DSCR in the downside and could raise about $180M, roughly $100M less than a stable twin; a stable-growth business stayed about 1.5x. Run it rolling inside the unfunded model and watch which constraint binds.
- **Numbers:** 20% versus 50% downside; 1.5x versus 0.44x DSCR; $180M versus about $280M.
- **Sources:** 2025-08-16-capital-structure-design-iii-pick-your-poison.md

### Debt stacking, lender types and loan-to-own risk
- **Use it for:** Lender selection and distressed financing.
- **Rules / steps:** Match facility to need: long senior for structural debt, revolver (plus inventory/invoice finance) for seasonal, asset-backed for uncertain capex, long-term/unitranche/bond for MBO or large deals. A special-situations lender can be a "Trojan horse" loan-to-own. Author's emergency loan from a hedge fund at nearly 20% came with fixed and floating charges, share pledges, cash sweep and aggressive covenants. Debt is discipline; PE loads 4-5x EBITDA. Public bonds open from roughly $250M; investment grade BBB or better.
- **Numbers:** about 20% emergency rate; 4-5x EBITDA; $250M bond threshold; $29bn private-credit example.
- **Sources:** 2025-08-16-capital-structure-design-iii-pick-your-poison.md

### Covenant breakpoint method
- **Use it for:** Choosing between cheap covenant-heavy and flexible expensive debt.
- **Rules / steps:** Stress the plan until a covenant breaks, then ask management how likely that is (1%, 5% or 40% change the answer); pay attention to growth sensitivity, since covenants can cap growth ("ratios that work at $10M revenue may not work at $30M"); price the flexibility premium against the chance you will use it.
- **Numbers:** 1% / 5% / 40% likelihood examples; $10M versus $30M revenue.
- **Sources:** 2025-07-01-flexible-capital-where-is-your-breaking-point.md

### Equity class anatomy and archetypes
- **Use it for:** Term-sheet review and waterfall modelling.
- **Rules / steps:** Equity is pricing, sizing, economic rights (preference multiple, participation, caps, anti-dilution), control rights (board seat versus observer, protective provisions that can deadlock) and exit rights (drag-along, tag-along, lock-up). Six archetypes: common, super-voting, preferred (1x non-participating), participating preferred, convertible notes/SAFEs (low caps hide dilution) and redeemable/PIK preferred (debt-like). FanDuel: sold for $465M after raising $416M, with $559M of preference ahead of common; founders and employees (about 40%, about $50M headline) were wiped out. Keep the share-class menu short.
- **Numbers:** $25M on $100M pre = 20% not 25%; 1x/1.5x/2x preferences; 2x cap example; 180-day lock-up; 10:1 super-voting under 15% economics; participating 25% investor can take 50-70%+; PE structure with 1-2x preference and 8% hurdle ($61M purchase, $180M exit after 5 years, $1M management); "if capital is scarce you take terms, if deals are scarce you dictate".
- **US note:** UK statutory thresholds (over 25% blocks special resolutions, over 50% controls ordinary, over 75% passes special) do not apply; US blocking rights are negotiated.
- **Sources:** 2025-08-23-capital-structure-design-iv-from-angels-to-ipo.md

### Capital-raise game plan
- **Use it for:** Founder capital raises.
- **Rules / steps:** Be forensic on survival versus growth need and the with/without delta; infrastructure favours debt against hard assets (consider mezzanine, preferred and asset-backed before equity); settle governance (control, observers, vetoes, waterfall) inside the house first; match the investor; avoid going exclusive early.
- **Numbers:** six-week courting period (illustration).
- **Sources:** 2025-07-29-squad-metrics-giving-credit-where-it-s-due.md

### Hedging method: exposure first, instrument second
- **Use it for:** Rate, FX or commodity shocks; designing hedge programmes and triggers.
- **Rules / steps:** Map exposure before choosing instruments. Rates: start from the maturity profile and natural hedges, not the fixed/floating ratio; roll debt and cash forward with the forecast (the floating share drifts); measure impact relative to earnings; stress rates and the operating plan together; remember fixed is also a position. Instruments: caps keep upside, swaps lock, collars sit between; FX forwards bind even if the order vanishes, options cost a premium but can be walked away from. Commodities: exposure sits in purchase contracts and surcharges. Make treasury hear early about supplier or timing changes and re-forecast before settlement. Avoid over-hedging that locks elevated rates or forces refinancing timing. Process: map, model sensitivity, stress, decide.
- **Numbers:** 80% fixed for 12 months can be riskier than 30% fixed for five years; swaps start to make sense at about USD 10-20m of debt, compelling at USD 50m+; a 1-point SOFR rise costing USD 10,000 now vs USD 900,000 in year 3; FX case: re-forecasting cut a USD 655k forward loss to USD 55k; Southwest 2008 over 70% hedged with USD 230m collateral called.
- **US note:** Hedge accounting is ASC 815; small clients use supplier contracts, caps and fixed-rate loans.
- **Sources:** 2026-03-24-feeling-anxious-is-it-time-to-refinance-your-debt.md; 2026-11-21-to-hedge-or-not-to-hedge.md

### Management buyout structuring
- **Use it for:** SMB and search-fund acquisitions.
- **Rules / steps:** Match a seller note to the seller's motive; prioritise terms over headline (4x EBITDA over 5 years can beat 3x over 18 months); know personal guarantee exposure; use SBA financing with a specialist broker; cap debt service; backsolve to the equity gap; walk if it does not pencil.
- **Numbers:** no more than 50% (maybe 60%) of current MFCF to total debt service (rule of thumb, not a covenant).
- **US note:** SBA is US-specific; lenders usually size on DSCR.
- **Sources:** 2025-07-22-the-pressure-cooker-my-philosophy-on-handling-the-stress.md

### Founder-CFO split in fundraising ("make the founder dangerous")
- **Use it for:** Scoping a CFO's role in a seed to Series B raise.
- **Rules / steps:** Early on the founder's story raises the money; the CFO arms the founder with a stress-tested model, a clean data room, a warm-then-cold investor pipeline, answers on burn/runway/unit economics and steady reporting to existing investors. By Series B and beyond the CFO is pressure-tested directly in diligence and must make the numbers match the pitch.
- **Numbers:** none
- **Sources:** 2026-03-31-ceo-or-cfo-whos-responsible-for-startup-fundraising.md

### Acquisition financing after a covenant breach (six steps)
- **Use it for:** A leveraged company, recently rescued by lenders, wants acquisition funding.
- **Rules / steps:** (1) Check you truly want the deal; you cannot acquire your way out of underperformance. (2) Use new-CFO status for informal lender conversations on appetite. (3) Map alternatives (equity, challenger lender, growth-oriented lender) to create leverage, including on refinancing existing debt. (4) A credible indicative conditional term sheet usually suffices as early proof of funding. (5) Build the credit story around how bad "bad" is: quality of current business, target and combined cash generation. (6) Know the walk-away and whether a smaller or restructured deal changes funding.
- **Numbers:** none (committed facility unlikely within weeks)
- **US note:** UK lender references; US equivalent is senior lender, SBA or private credit.
- **Sources:** 2026-03-31-ceo-or-cfo-whos-responsible-for-startup-fundraising.md

### Report working capital before financing
- **Use it for:** Cash-flow reporting for clients using factoring.
- **Rules / steps:** Off-balance-sheet receivables financing can flatter working capital: always present gross receivables and gross DSO internally. Split working capital into core (sustains the business; belongs in MFCF) and growth (treated like growth capex). Bridge: EBITDA +/- core working capital - cash interest, tax, maintenance capex = MFCF; minus growth working capital and growth capex = free cash flow before financing; +/- receivables-financing debt movement = net cash flow.
- **Numbers:** Example: gross receivables $5m, $3m financed and derecognised, reported $2m; 20% growth takes gross to $6m, financing up $1.5m, reported falls to $1.5m (apparent $500k inflow versus a real $1m investment).
- **US note:** Sale vs secured borrowing under ASC 860; many recourse factoring deals are borrowings.
- **Sources:** 2026-11-17-accounting-for-gta-vi-an-mfcf-special.md

### Critical-supplier rescue structure
- **Use it for:** A key supplier is failing.
- **Rules / steps:** Treat as downside protection. Test whether the software is replaceable and what share of the supplier's revenue you are. Fund through a secured bridge with extensive reporting rights and a conversion option, buying continuity, information and optionality. Condition funding on a continuity package (source-code escrow, step-in rights, data access, hosting, licences, documentation) that IT has tested; information rights: weekly 13-week forecast, creditor positions, retention, board observer. Four diligence questions: can time or scale heal it; who else are customers; what would you do owning it; cost to maintain alone. Limit advances; consider buying out of administration; use specialist insolvency counsel.
- **Numbers:** supplier runway 3-6 months; example 50% revenue share.
- **US note:** UCC filings, Chapter 11 section 365(n), section 363, preference risk, ASC 810 VIE; UK administration references do not map.
- **Sources:** 2026-11-24-what-makes-a-great-cfo.md

## M&A, PE & valuation

### Deal team model and advisor management
- **Use it for:** Mapping roles before an LOI.
- **Rules / steps:** Principals mirror each other (deal lead, project manager, project team, workstream leads, buy-side internal sponsor, board); advisors (legal, FDD, specialist DD, bankers, funders). Rules: granular scope, buy only what you need, hire the best, milestones to limit abort-fee exposure; shield target management.
- **Numbers:** Legal and DD fees may reach 1-2% of deal value; bankers 1-3% of EV; advisors $1,000+ an hour; fixed fees "a sham" per author; a 4-6 week close became 6+ months due to parallel deals.
- **Sources:** 2023-08-05-how-to-build-a-winning-ma-deal-team.md

### Four-stage buy-side process
- **Use it for:** Running or advising a bid.
- **Rules / steps:** Longlist; EOI; conditional LOI; DD with final LOI (binding funding); negotiation, exclusivity and close. Respect the process letter, reduce conditionality at each stage, move funding to binding commitment letters, convert EV to equity, and renegotiate sparingly after confirmatory DD.
- **Numbers:** Buyer tiers Gold/Silver/Bronze; speak to banks every six months; EOI 2-4 weeks, LOI 4-6 weeks, DD 6-12 weeks, exclusivity 4-6 weeks; teaser 3-5 pages, CIM 50-100, business case 4-6; 2-3 bidders reach DD; 8-point conditional LOI.
- **Sources:** 2023-08-19-how-my-arrogance-nearly-burned-a-45m-ma-deal.md

### EV-to-equity bridge and working-capital peg
- **Use it for:** LOI, SPA and completion-accounts work, buy- or sell-side.
- **Rules / steps:** Price = EV adjusted for cash, debt, debt-like items and working capital against a peg (normally 12-month average NWC, normalised for one-offs, term changes and EBITDA adjustments). Normalise only for conditions existing at closing or flowing from the deal; the buyer's growth plan is the buyer's risk. Agree the accounting-policy hierarchy; settle uncertain items by indemnity. A peg shift is real value; a shortfall against the peg is not. Debt-like test: a likely future non-recurring cash outflow. Floorplan or revolver facilities that survive change of control are debt-like. Deferred revenue is debt-like or working capital depending on churn and renewals. SMB framing: present price as earnings multiple plus working capital, only when AR and inventory quality are solid.
- **Numbers:** Peg worth 1-3% of EV (about a quarter turn of EBITDA); 30+ peg lines and 15-30 bridge adjustments seen; true-up up to six months after close; USD 420m equity price with USD 15m peg vs buyer's USD 30m ask; SMB '3x earnings (USD 1.5m) plus USD 500k working capital' vs '4x including working capital' on USD 500k earnings.
- **US note:** Locked-box mechanics are UK-style and less common in US deals.
- **Sources:** 2023-09-16-uncovering-the-mystery-of-working-capital-in-ma.md; 2025-01-18-balance-sheet-ballet.md; 2025-04-01-imposter-syndrome-the-first-90-days.md; 2025-05-06-intern-season-how-do-you-secure-the-return-offer.md; 2025-06-03-getting-payback-does-ltv-cac-leave-room-for-manipulation.md; 2025-09-02-old-vs-new-when-to-change-your-erp.md

### Peg for project and cyclical businesses
- **Use it for:** Construction or project sellers.
- **Rules / steps:** Average NWC ex-cash as a percentage of revenue over 3-5 years, remove project-timing spikes and advances, consider WIP stage, stay consistent with EBITDA normalisation.
- **Numbers:** 3-5 years; P&L can carry 14 months of activity.
- **Sources:** 2025-04-01-imposter-syndrome-the-first-90-days.md

### Financial due diligence scope, price as diligence, staging
- **Use it for:** Scoping diligence.
- **Rules / steps:** Match FDD to deal risk; price and seller notes can be diligence; get an LOI before heavy spend; three stages (light-touch, detailed, confirmatory). In SMB deals a QoE with tax and a peg is the practical scope.
- **Numbers:** $10m on a $1bn deal vs $100k on $2m; one engagement estimated $400k ended about $175k (44%) higher; most major FDDs end with a request for about 25% more fees.
- **Sources:** 2025-01-04-due-or-die.md

### Quality of earnings: four-layer adjusted EBITDA
- **Use it for:** Buy- and sell-side QoE.
- **Rules / steps:** From TTM EBITDA: layer 1 one-offs and reclassifications, layer 2 run-rate, layer 3 pro forma, layer 4 recent developments. Keep audit trail to statutory accounts, triangulate to budget and actuals, be sceptical of seller synergies, avoid double counting.
- **Numbers:** Example: 10% pay rise from January leaves 9 months to adjust; 57-line schedule lifted EBITDA over 30%, target to recover about two-thirds, supporting a valuation at least one-fifth higher.
- **US note:** US GAAP vs IFRS lease example is a comparability point only.
- **Sources:** 2025-01-11-ebitda-gymnastics.md

### Adjusted EBITDA bridge review and MFCF build
- **Use it for:** Reviewing management adjusted EBITDA.
- **Rules / steps:** Test each add-back separately; treat SBC as a cost or measure per-share dilution; recurring "non-recurring" items assumed to continue; build MFCF by splitting R&D, marketing and capex into maintenance and growth.
- **Numbers:** Regretted-cost add-back $5.8m (FY24) vs $205.7m (FY23), $518.5m (FY22); SBC $301.5m (11% of sales); R&D split assumption 70:30.
- **Sources:** 2024-11-16-feel-the-cash-burn.md

### FDD advisor engagement: eight steps
- **Use it for:** Selecting a diligence provider.
- **Rules / steps:** Risk-assess; choose reliance vs assistance; outline scope (must do, do if, do not do unless); test with a friendly partner; RFP; bake-off; negotiate (time-and-hours with caps, kill fee); finalise engagement letter.
- **Numbers:** Litmus: "what if we are off by 20 percent?"; bake-off slots 45-60 minutes; team rates $750-$1,500 an hour; Big 4 reports up to three volumes of 170 pages.
- **Sources:** 2025-01-25-the-dd-dance.md

### Valuation with maintenance-capex-adjusted cash flow
- **Use it for:** Valuing cyclical or capex-heavy targets.
- **Rules / steps:** Apply multiples to EBITDA less maintenance capex (and recurring working capital); normalise to 12 months; adjust the multiple for the cycle; prefer multiples to DCF on the buy side.
- **Numbers:** none
- **Sources:** 2025-01-21-mind-the-gap-is-the-leap-from-smb-to-corporate-cfo-even-possible.md; 2025-04-01-imposter-syndrome-the-first-90-days.md

### Zero-down small business acquisition and handover
- **Use it for:** Search-fund or owner-buyer clients.
- **Rules / steps:** Target owners who want out; use unencumbered assets and a seller note; handover table of every owner task mapped to a successor; six-month "do no harm" phase; promote the operations manager with phantom equity; monthly financials.
- **Numbers:** Seller note 5-10 years; case: $1.5m revenue, $358k net income, $20k/month over 30 months with 6-month holiday; first year net income $53k above plan, $316k cash vs $245k; criteria: EBIT $1-5m; say no to about 1,000 deals.
- **Sources:** 2024-04-27-year-one-update-on-my-small-business-acquisition.md

### Exit-readiness checklist
- **Use it for:** Two to five years before a sale or IPO, founder- or PE-owned.
- **Rules / steps:** Quiet preparation early, a live exit project about 24-36 months out. Engage banks early but listening-only; smooth leading and lagging indicators because buyers pay for consistency; lock 7-12 core KPIs with 3+ years of clean history (no adjusted-to-reported bridges); move reporting to driver-level bridges against targets with quarterly discipline; make management stand alone; fix controls, revenue recognition, related-party items and the audit trail; clean legacy options, side letters and share classes during any round; choose the auditor the target market needs and time a Big Four change around the five-year partner rotation; build the data room early.
- **Numbers:** Steady 10% a quarter is worth more than 20% then -10%; 3-5 years quiet prep; 24-36 months live; 7-12 KPIs; 3+ years history.
- **Sources:** 2024-04-06-why-businesses-fail.md; 2026-05-26-gone-in-sixty-seconds-speed-reading-financial-statements.md

### Post-merger integration in three phases
- **Use it for:** Post-deal finance planning.
- **Rules / steps:** Continuity (do no harm: bank control, financing, payroll, billing, communications), integration (systems and culture, slowest), synergies (quick wins first: procurement rates, executive overlap, harmonised terms, easy cross-sells; protect the core "golden goose"). Running separately should be a conscious board decision.
- **Numbers:** continuity 30-90 days; integration 6 months to several years.
- **Sources:** 2025-08-19-synergy-sync-up-designing-a-strategic-post-merger-integration.md

### Faster close: SMED and dwell time
- **Use it for:** Close acceleration.
- **Rules / steps:** Separate close steps that must happen inside the close ("internal") from those that can move before or after ("external"), bringing accruals forward and cutting off a day or two early. Matrix every close task by region and force the slowest to match the fastest. Most delay is dwell time between steps. Treat the close as always in beta.
- **Numbers:** 2-3 days best-in-class; 5 days proxy target; example $4B company closing in 2 days acquired by $36B closing in 3 days (took over a year region by region).
- **Sources:** 2025-08-19-synergy-sync-up-designing-a-strategic-post-merger-integration.md

### M&A readiness and build-versus-buy
- **Use it for:** Client weighing acquisitions in a thin market.
- **Rules / steps:** Compare time and cost to build a capability with the price and execution risk of buying; ask why the seller is selling; track valuation gap (for example one EBITDA turn), sell-side NDA volume and debt-maturity-driven distress; pre-arrange funding and banker relationships. Board checklist of six questions.
- **Numbers:** deal values fell about 37% after the 2021 peak.
- **Sources:** 2025-11-06-is-the-m-and-a-freeze-thawing-cfos-are-on-the-hunt-again.md

### PE fund and deal mechanics
- **Use it for:** Serving sponsor-backed clients.
- **Rules / steps:** A roughly ten-year GP/LP partnership measured by MOIC, IRR and DPI, with 2% fee, 20% carry above an 8% preferred return (often catch-up) and a European waterfall (capital, preference, 80/20). A value creation plan breaks entry-to-exit value into growth, margin and multiple with owned, dated initiatives. Watch fund-level liquidity (years 8-10) for accelerated, delayed or recapped exits, and re-read preference terms after secondaries.
- **Numbers:** 2 and 20; 8% pref; worked example 8x EBITDA with 5x debt.
- **Sources:** 2025-10-11-inside-the-pe-machine-the-private-equity-cfo-ii.md

### PE-backed CFO operating model
- **Use it for:** Onboarding to a sponsor-backed client.
- **Rules / steps:** The PE CFO is lead operator in a time-boxed value plan; every decision is filtered by exit value and time; three statements (EBITDA, working capital, covenants) are managed as one system; strategic capital structure and exit sit with the fund (stay in lane); M&A analogies: forensic accountant, FP&A modeller, operations integrator, deal sponsor. Mindset: capital is not yours, cash is survival, reverse-engineer from exit. Equity stake typically 1-3%.
- **Numbers:** 1-3% ownership; Dr. Martens: sales more than tripled 2014-2020, margin roughly doubled.
- **Sources:** 2025-07-01-flexible-capital-where-is-your-breaking-point.md; 2025-10-04-pe-cfos-are-built-different-the-private-equity-cfo-i.md

### Real earnings versus exit optics
- **Use it for:** Pre-sale planning.
- **Rules / steps:** Do not starve the business to dress EBITDA; invest where return clears the buyer's hurdle, document the spend as a one-off add-back if genuinely so, and sell sustainable earnings (diligence will discount the rest). Size matters for buyer set.
- **Numbers:** hurdle 20-25% IRR; SMB deals about 3-5x EBITDA; institutional at about $20M revenue and $5M+ EBITDA; $10M revenue is a smaller buyer set.
- **Sources:** 2025-11-25-prepping-for-exit-real-earnings-or-short-term-optics.md

### Sell now or fix first (credibility gap)
- **Use it for:** Founder-led sub-scale sale.
- **Rules / steps:** Buyers score cash-flow growth, PE-scale potential and earnings resilience; deal structure cannot close a credibility gap. Sell now accepting earn-out, rollover or seller finance, or install an operator (modest equity at a heavy discount), stabilise, and roll up sub-scale peers (roughly 2-3x multiple arbitrage). Signal professionalism first (capital discipline, monthly PE-style reporting, independent management, basic board).
- **Numbers:** 2-3x multiple arbitrage.
- **Sources:** 2025-08-26-deal-structuring-seeking-a-silver-bullet.md

### PE roll-up of accounting firms (talent supply)
- **Use it for:** Outsourced finance and talent strategy.
- **Rules / steps:** PE is consolidating accounting firms for recurring revenue, AI productivity, overhead leverage and cross-sell, shifting pricing from hours to project or value; CFOs should review CPA-talent dependence, advisory-fee inflation and vendor concentration.
- **Numbers:** about 65 PE deals in six years, 26 in nine months (unsourced); 40,000-50,000 US CPA firms.
- **Sources:** 2025-11-13-will-pe-eat-the-big-4s-lunch.md

### Sweat equity and clean-up conversation
- **Use it for:** Employee-owner protection in a deal.
- **Rules / steps:** Sweat equity is not a lottery ticket (an 83(b) election means tax already paid). Open assuming good intent, present the issue as an unintended consequence of the restructure, state the personal impact factually, ask to be made whole (side letter, closing adjustment or settlement).
- **Numbers:** none
- **Sources:** 2026-03-10-treading-water-how-tech-cfos-can-survive-the-ai-squeeze.md

### Sell-side information memorandum narrative
- **Use it for:** Preparing a CIM or information memorandum for an SME sale.
- **Rules / steps:** Write the story as a memo first, then slides. Make the buyer the hero: the business is ready for a big next phase except for one or two constraints (capital, distribution, reputation, ownership, capability) the buyer uniquely resolves. Two layers: a half-page arc of five to seven bullets, then a page-by-page table (narrative role, headline, support) as the deck control sheet. Point A is today's position via the adjusted EBITDA bridge; avoid adjectives; pick the arc (turnaround, market timing, category creation) by diagnosing the asset.
- **Numbers:** 5-7 bullet headline arc
- **Sources:** 2026-04-21-running-on-empty-what-to-do-when-burnout-catches-up-with-you.md

### Sponsor diligence before joining a PE-backed CFO role
- **Use it for:** Joining or leaving a PE-backed company; assessing a PE-run client.
- **Rules / steps:** Diligence the sponsor as hard as the company: references from current and former portfolio CFOs, how operating partners behave under stress, rebuild the value-creation case (price, structure, hold period, exit thesis, levers) and test each assumption, and check fund health (dry powder, last deployment, deployment versus harvest mode, distressed portcos, over-loaded balance sheets awaiting recap). Leaving story: true, calm, short (inherited structure and oversight made success impossible).
- **Numbers:** none
- **Sources:** 2026-06-16-jumping-ship-explaining-why-you-left-a-bad-pe-sponsor.md

### Conduct guardrails when CEO runs a confidential sale
- **Use it for:** CFO between CEO and investors on a possible sale.
- **Rules / steps:** Be a force for transparency where both sides trust you; do not go behind the CEO except where integrity demands, and then treat it as a one-way door; keep plausible deniability but never lie, redirect to the CEO; ask the CEO to confirm investors are in the loop; set the marker that deal work goes to the board first.
- **Numbers:** none (not legal advice)
- **Sources:** 2026-06-23-false-financialization-how-to-stop-fake-news-infecting-your-decisions.md

### Valuing an emotional asset
- **Use it for:** Founder-led businesses with loyal customer bases.
- **Rules / steps:** Separate history and brand, global audience, sporting potential, stadium and capex, cash volatility and scarcity; test commercial plans against supporter tolerance; frame sale price as the owner's walk-away.
- **Numbers:** none
- **Sources:** 2026-08-29-how-do-you-value-a-soccer-team.md

### Post-acquisition control: relationship-led, central standards, local execution
- **Use it for:** Integrating a bolt-on.
- **Rules / steps:** Spend more time with the local team than seems necessary; centralise early treasury and cash, reporting formats and close calendar, accounting policies, delegation of authority, capex and banking authority, key controls and tax/audit oversight; keep local statutory filings, local tax mechanics, payroll, collections nuance, supplier relationships; reassess after a few close cycles. Decide using bolt-on vs roll-up, team strength, local knowledge needs, ERP/CoA compatibility.
- **Numbers:** acquired business about one-eighth acquirer's size.
- **Sources:** 2026-10-13-when-blanket-cuts-destroy-value.md

## Accounting, close & controls

### Five-stage control evolution
- **Use it for:** Controls diagnostic.
- **Rules / steps:** Autocratic, accounting-controlled, distributed, distributed balance sheet, public interest; each with a minimum viable control set and matching controller type. Internal audit is the airbag, not the seat belt.
- **Numbers:** Illustrative store counts 1, 10, 50+; stage 4 adds balance-sheet accountability matrix and certifications; day-two $20.7m unrecorded commitment letter.
- **US note:** Stage 5 maps to SOX, officer certification and whistleblower rules.
- **Sources:** 2024-02-10-balancing-control-with-growth.md

### Rebuilding a broken control environment
- **Use it for:** Inherited weak controls.
- **Rules / steps:** Balance sheet first; named owner per balance-sheet code, controller certifications, risks and opportunities register; classify misstatements as innocent, negligent or fraudulent; five shifts (assume nothing works, step down a level, fix people then process then systems, zoom in and out, manage stakeholders).
- **Numbers:** About 12 months to clean a multi-ERP balance sheet; Lyft "500 bps vs 50 bps" rogue-zero example; deepfake transfer of about $25m.
- **Sources:** 2024-02-17-when-control-isnt-an-option.md

### Leanest effective control, principles over rules
- **Use it for:** Regulated or over-controlled clients.
- **Rules / steps:** Start at the legal minimum; justify each extra control as hard (measurable) or soft benefit; strip controls like heart surgery; principles beat a rulebook.
- **Numbers:** none
- **US note:** The London regulated-environment question names no UK rule.
- **Sources:** 2025-01-14-walking-the-tightrope-driving-performance-vs-the-need-for-control.md

### Year-end as a bigger month-end
- **Use it for:** Q4 planning.
- **Rules / steps:** Close to standard monthly; agree risky balance-sheet assumptions with auditors early in Q4; solve balance sheet, then P&L, then cash flow; four-eyes preparer/reviewer grid per cost-centre and account; treat reconciling items as source-data signals; bridge variances before close; run debriefs.
- **Numbers:** First 70% of year-end should feel like a normal close; fifth balance-sheet review in 48 hours.
- **Sources:** 2024-12-28-happy-new-year-end.md

### Close speed target
- **Use it for:** Close redesign.
- **Rules / steps:** Between 12 days at 90% confidence and 3 days at 50%: close by working day 8 and discuss performance by day 10; use materiality to allocate precision.
- **Numbers:** Day 8 close, day 10 discussion; aim for 11 days next month.
- **Sources:** 2025-01-28-trimming-the-fat-are-shared-resources-worth-the-headache.md

### Payment fraud: eight controls and incident response
- **Use it for:** AP control design, incident planning and live incidents.
- **Rules / steps:** Controls: walk the vendor and payment process live yourself; keep a live authorisation matrix with quarterly CFO sign-off (if someone can approve USD 50k, you own their USD 49k error); prefer protected payment methods (cards have disputes, wires are final); automate vendor workflows with audit trails; diligence every vendor bank change (callbacks alone no longer beat AI voice and video fakes; use dual authorisation); take extra care with global payments; budget for detection; build a sceptical culture. Incident order: formal response and board notice; stop all payments; positive release with extra sign-off and a rebuilt trusted-vendor list; define the blast radius; pursue recovery fast and check crime insurance.
- **Numbers:** Recovery likely if caught within about 2 days, funds dispersed after about 10; two cases about USD 1.5m combined, over 90% recovered; Arup deepfake about GBP 20m; a USD 40m theft example.
- **US note:** Arup loss is a UK case quoted in GBP.
- **Sources:** 2024-09-05-one-on-one-interview-series-eric-glyman-ceo-of-ramp.md; 2024-09-23-one-on-one-interview-series-courtland-showerman-cfo-of-quora.md; 2025-02-27-lost-in-transaction-youre-only-as-strong-as-your-weakest-point.md; 2025-05-01-trust-no-one-a-cfos-guide-to-preventing-payment-fraud.md

### Balance-sheet fraud scan
- **Use it for:** First review of a new client.
- **Rules / steps:** If cash and reserves reconcile, hit the balance sheet line by line for overstated assets and unrecorded liabilities.
- **Numbers:** none
- **Sources:** 2024-01-27-how-to-survive-as-elons-cfo.md

### Accounting policy changes not mid-year
- **Use it for:** Policy change requests.
- **Rules / steps:** Do not change revenue recognition mid-year; ask why, market practice, reception and restated-history impact; socialise with board and lenders; use a technical memo.
- **Numbers:** none
- **Sources:** 2024-02-10-balancing-control-with-growth.md

### Audit relationship rule
- **Use it for:** Audit planning.
- **Rules / steps:** Audit is compliance; no surprises on issues or fees, regular project meetings, transparent open-items list, early escalation.
- **Numbers:** none
- **Sources:** 2025-02-18-moment-of-zen-deep-thinking-vs-doing.md

### Accountant-in-chief test
- **Use it for:** First-90-day review of the books; CFO hiring and assessment.
- **Rules / steps:** The CFO need not do the accounting but owns its integrity; losing balance-sheet control is the commonest reason finance leaders are fired. Test comfort in four areas: transaction cycles; balance-sheet literacy (what is it, how did it get there, how and when will it unwind, what if it does not); judgment areas (revenue, reserves, accruals, capitalisation, impairment); close and control discipline with a named owner for every reconciliation.
- **Numbers:** 3-5 years in public accounting is the typical CFO background.
- **Sources:** 2025-01-07-does-a-cfo-need-to-be-an-accountant.md; 2026-01-06-accountant-in-chief-should-the-cfo-or-controller-own-the-books.md

### Rebuilding a broken finance function (repair while running)
- **Use it for:** Seed-stage rescue, turnaround or inherited function that must keep reporting during repair.
- **Rules / steps:** Accept that numbers exist but accounts do not. Build the pyramid bottom-up: controllership, then FP&A, then strategic finance. Fix transactional integrity first (order-to-cash, procure-to-pay, payroll, revenue logic). Do not add heads to a broken process: fix, then size. Keep close, forecast and reporting running, run the business on a weekly 13-week cash forecast, reset investor expectations (weekly cash, monthly note, milestones), and set a date when the 'given what I inherited' caveat expires. Turnaround pattern: replace the controller with an operator, offshore AP/AR and basic accounting, leave FP&A with the CEO temporarily, add a fractional CFO. Bringing an outsourced base in-house is a capex case: rebuild AR/billing, bank reconciliation, AP, GL, close, treasury, then FP&A, by function not by country.
- **Numbers:** Case: USD 12M revenue turnaround with a USD 500k+ finance budget (accounting debt, not money, was the problem); fractional CFO 1-2 days a week beats a full-time mediocre hire.
- **Sources:** 2025-07-29-squad-metrics-giving-credit-where-it-s-due.md; 2025-12-16-the-speedrun-rebuild-achieving-finance-maturity-fast.md; 2026-01-06-accountant-in-chief-should-the-cfo-or-controller-own-the-books.md; 2026-09-19-keeping-the-lights-on-while-everything-else-burns.md

### Quarterly versus monthly close
- **Use it for:** Small-company close cadence.
- **Rules / steps:** Ask what a monthly close delivers beyond weekly KPIs; automate and shorten the quarter-end close first (if it no longer ties the team up two weeks in four, monthly is an easy sell); surface philosophy mismatches before accepting a role.
- **Numbers:** two weeks in four.
- **Sources:** 2025-08-05-breaking-bad-news-when-who-and-how-to-handle-it.md

### Surprises versus volatility in a rollup
- **Use it for:** Acquisitive PE-backed clients with restatements.
- **Rules / steps:** Separate real volatility (explain drivers, controllable versus not) from avoidable accounting errors (own them, time-box clean-up, back to hard close and account-by-account reconciliations, add profit metrics). Do not blame pre-acquisition books beyond a stated clean-up window.
- **Numbers:** "three months to clean up".
- **Sources:** 2026-03-17-balance-of-power-weighing-centralized-vs-decentralized-finance-functions.md

### Insurance reality check
- **Use it for:** Coverage reviews.
- **Rules / steps:** Insurance is tail protection; core covers work, specialist covers (cyber, crime, terrorism) carry broad exclusions and high premiums; policy wording matters more than premium and a denied claim voids the value. Test exclusions against a realistic claim.
- **Numbers:** none
- **Sources:** 2025-05-20-eat-what-you-kill-how-do-you-incentivize-finance-teams.md

### Inherited finance function: first-look diagnostics
- **Use it for:** First 30 days with a multi-entity client.
- **Rules / steps:** Check the receivables ledger for trapped cash and unchased aged debt, trace intercompany balances before reading margins, settle transfer prices and quantity definitions as shared policy, and treat reports tied to different realities as a definitions problem.
- **Numbers:** none
- **Sources:** 2026-09-05-oh-shit-its-broken-inheriting-a-finance-function-part-i.md

### Refusing fraudulent addbacks
- **Use it for:** Sponsor pressure on addbacks.
- **Rules / steps:** Hold the line in writing, record the request and response, do not sign unsupportable adjustments, weigh staying against leaving on equity forfeiture and sale timing, and keep the audit trail clean when covenants are tight.
- **Numbers:** none
- **Sources:** 2026-09-15-the-other-f-word-fraud.md

### Own the accounting and fix the chart of accounts when data needs twisting
- **Use it for:** Scoping fractional engagements; diagnosing reporting pain.
- **Rules / steps:** A fractional CFO small enough to be needed is small enough to be hands-on; without ownership of accounting you are an FP&A analyst. If you keep contorting data in Excel or AI, the root cause is usually the chart of accounts, dimensions or configuration; decide whether to grow into a complex ERP, simplify or move complexity to point solutions.
- **Numbers:** none
- **Sources:** 2026-12-01-when-the-cashflow-forecast-cant-save-you.md

## Crisis & turnaround

### Three-bucket failure diagnosis
- **Use it for:** First week of a turnaround or PE-backed cash squeeze.
- **Rules / steps:** Before choosing the cure, decide whether this is a bad business (no moat, weak fundamentals), bad management (poor strategy or poor execution; easiest to fix if the owners have the will) or a bad balance sheet (wrong or too much debt, too many calls on cash). Test gross margin first: giving product away is structural, not timing. Run base, upside and downside cash forecasts (13-week and 12-18 month). Teach the CEO cash and working capital before asking them to own a plan, and know who appointed a PE-backed CEO.
- **Numbers:** Moat example: 20% unit-cost advantage; 4x leverage as the balance-sheet stress example.
- **Sources:** 2024-04-06-why-businesses-fail.md; 2026-07-21-eton-mess-when-your-ceo-cant-cashflow.md

### Correlated risk sizing
- **Use it for:** Setting liquidity buffers.
- **Rules / steps:** Risks in distress are rarely independent; size headroom for the combined shock.
- **Numbers:** Three $50m risks at 30% each: independent model implied 2.7% for $150m (30% cubed); reality was one $150m risk at about 30%.
- **Sources:** 2024-04-06-why-businesses-fail.md; 2024-06-22-your-practical-guide-to-capital-allocation.md

### Three phases and the 7Cs
- **Use it for:** Turnaround workplan.
- **Rules / steps:** CPR, intensive care, rehab; seven workstreams: cash, creditors, costs, core, culture, customer, communication. Core triage into three buckets (profitable, fixable, unfixable); fix bucket 2 early, close bucket 3. Do the pain in one comprehensive move.
- **Numbers:** Second 10% cut six months after a 15% cut (30% certainty of a second round at first cut); communication cadence weekly/twice weekly staff, monthly customers and investors; debt haircut "30 cents on the dollar" possible.
- **US note:** Creditor haircuts and layoffs need counsel (bankruptcy law, WARN Act).
- **Sources:** 2024-04-20-the-7-cs-of-a-turnaround.md; 2024-12-28-happy-new-year-end.md

### Cash-first crisis sequence
- **Use it for:** Acute cash crisis; a new CFO facing a terms or liquidity shock.
- **Rules / steps:** Three stages: accept that cash drives the business for about 12 months; run top-down, heavy-handed cash management and build a cash culture; return to growth only when cash is safe. Build a 12-month cash model with the CEO in a weekend. Tactics: fix-or-close deadlines on loss-making units, defer non-essential capex 12 months, cull the range to shorten the cash cycle, reverse term changes with suppliers and customers, line up undrawn emergency credit. Show the CEO the 13-week with the headroom line cut by the cost of any proposed term change.
- **Numbers:** Case: a 30-day extension for the largest customer would absorb almost USD 50m of working capital, halving headroom, for about USD 8m extra EBITDA; targets of positive MFCF and USD 100m+ cash within 12 months; about 147-148 days to cash breakeven; 30% range cut.
- **Sources:** 2023-10-14-cash-is-not-king.md; 2023-12-16-how-to-build-a-cashflow-culture.md; 2026-05-02-hiding-in-plain-sight-working-capital-warfare-i.md

### Early cash levers (buy time)
- **Use it for:** First 13 weeks.
- **Rules / steps:** Asset sales, capex freeze, supplier plans, customer early-settlement discounts; each damages long-term but buys time. Working-capital buys time; P&L correction is the only long-term answer.
- **Numbers:** none
- **Sources:** 2024-04-06-why-businesses-fail.md; 2024-04-20-the-7-cs-of-a-turnaround.md

### Director duties in the insolvency zone
- **Use it for:** Near-insolvency boards and turnaround mandates with payment decisions.
- **Rules / steps:** When creditors cannot be paid as they fall due, duties shift toward creditors on substance. Circulate a 13-week forecast to every director weekly in writing; minute board meetings showing information, options and creditor weighing; pay on creditor-fairness grounds, not who shouts loudest; take specialist insolvency advice before any payment that could be challenged as a preference; write down red lines (suppressing information, delaying disclosure, indefensible payments, trading on with no credible path). A fixed 'never going under' mindset guarantees failure.
- **Numbers:** none
- **US note:** UK framing (Companies Act 2006, Insolvency Act 1986); US creditor-duty law varies by state, use counsel.
- **Sources:** 2024-01-06-what-do-boards-do-anyway.md; 2026-02-03-watch-your-back-protecting-yourself-during-insolvency.md

### What qualifies as a crisis and the CFO's lane
- **Use it for:** First week of a crisis engagement.
- **Rules / steps:** A crisis has high stakes, urgency, uncertainty and a need for action; types are financial, operational, reputational, macro, and the danger is contagion. The CFO leads financial crises and supports others. Sequencing lesson: a 48-hour restructuring announcement was built from a critical path of seven or eight items with diaries cleared. A crisis can unlock change stuck in committees (Airbnb 2020).
- **Numbers:** 48 hours; 7-8 critical-path items.
- **Sources:** 2025-09-06-crisis-management-i-never-waste-a-good-crisis.md

### War room operating model
- **Use it for:** Crisis set-up.
- **Rules / steps:** Run a parallel organisation with its own reporting lines and cadence, a full-time coordinator reporting to the CEO, accountability taken personally, "drop down two levels" so leaders do the work that matters, a few simple outcomes, controlled PR, and reporting where speed to accurate information is the only measure (a rough five-minute answer beats a polished five-hour model). Tylenol: about $150m cost, brand back to number one in about two years.
- **Numbers:** $150m; about 2 years.
- **Sources:** 2025-09-13-inside-the-war-room-crisis-management-ii.md

### NPC CFO: eight ways to help in a non-finance crisis
- **Use it for:** Operational or reputational crisis.
- **Rules / steps:** Stop it becoming a finance crisis (protect liquidity and runway), keep perspective and a stakeholder check (lenders, insurers), own board and investor comms with short daily updates, defer blame to a post-mortem, give moral support, lock in change while the window is open, run the war room if nobody else will, and cover the CEO's day job. Buying response time can beat the direct cost (Apple airfreight bought 10 days).
- **Numbers:** 10 days bought.
- **Sources:** 2025-09-20-the-npc-cfo-crisis-management-iii.md

### Turnaround go/no-go and risk appetite guardrails
- **Use it for:** Deciding whether to stay with a failing client.
- **Rules / steps:** Stay only if there is a viable core, unit economics work at a price customers pay, and you have power and backing to force changes; otherwise it is a slow bleed. Risk appetite outside banking: operational limits, financial guardrails (reject a project if downside NPV is below minus $2M), uncertainty-adjusted hurdles, scenario sensitivity ("20% wrong"), delegated authorities. Heat maps are often pseudoscience.
- **Numbers:** -$2M downside NPV; 20% scenario; healthcare costs rose from 95% to 115% of revenue.
- **Sources:** 2025-08-12-mayday-knowing-when-to-jump-ship.md

### Retention bonus in distress
- **Use it for:** Distressed company compensation decisions.
- **Rules / steps:** Retention pay is legitimate if paid only when the turnaround is delivered and in the future when affordable; a large upfront cash bonus while vendors are held back 30 days or more breaches both and may raise creditor-duty issues. Ask who benefits, speak to the CEO first, then a documented objection (recorded vote or written note).
- **Numbers:** vendor payments held 30+ days.
- **Sources:** 2026-03-17-balance-of-power-weighing-centralized-vs-decentralized-finance-functions.md

### Distressed parent: controller checklist
- **Use it for:** Subsidiary or controller of a parent heading to bankruptcy or sale.
- **Rules / steps:** Keep cash visibility tight and current; keep numbers clean, documented and audit-ready because any acquirer goes straight to diligence; put customer wait-and-see revenue risk into the forecast; treat exclusion from restructuring talks as protection.
- **Numbers:** none
- **Sources:** 2026-05-19-too-big-to-fail-managing-increasing-cfo-responsibilities.md

### CFADS fork: financial vs operational restructuring
- **Use it for:** Distressed company where the 13WCF is not changing outcomes.
- **Rules / steps:** In distress the 13-week cash flow is a heartbeat monitor, not a cure. Compute cash flow available for debt service (after operating needs, working capital, tax and necessary investment, before debt service), excluding one-off working-capital releases and supplier stretch. Healthy CFADS eaten by debt service means a capital-structure problem (financial restructuring); thin or negative means an operating problem. "Turn off the minuses": find products, customers, contracts, channels or sites consuming more cash than they return and fix, sell or close them. Bring in restructuring advisers once emergency equity and critical supply are at risk.
- **Numbers:** example: 45-day terms fix about six weeks of receipts.
- **US note:** Trust-fund taxes (IRC 6672), preference windows, Subchapter V.
- **Sources:** 2026-12-01-when-the-cashflow-forecast-cant-save-you.md

## People, team & comp

### Five-bucket finance operating model
- **Use it for:** Org design.
- **Rules / steps:** Finance operations, business partnering, technical specialists, financial planning, leadership. Design structure blind, then fit people; judge roles by work not title; generalists in small teams, specialists in large.
- **Numbers:** Business partners spend about 90% of time with their function and must create 10x salary in value; specialists have about 90% of interactions in finance operations; 12-monthly off-site vision process.
- **Sources:** 2024-05-11-the-art-of-building-a-finance-team.md

### Seven principles for attracting and keeping a team
- **Use it for:** Team building.
- **Rules / steps:** Be someone great people want to work for; hire for values; set guardrails by person and risk; retain first; grow your own; no dead wood; teams are 1:1 relationships.
- **Numbers:** Complexity rises with the square of team size (9 people more than 3x of 3); replacement stalls progress about six months; check-ins from fortnightly 1-hour to daily.
- **Sources:** 2024-05-18-selling-the-dream-building-and-retaining-a-dream-team.md

### Hiring method and reference check
- **Use it for:** Finance hires.
- **Rules / steps:** "Who" A-method hiring with TORC (threat of reference check) to make references change the answer.
- **Numbers:** none
- **Sources:** 2024-03-30-net-book-value-secret-cfos-13-must-reads.md

### CFO compensation benchmarks
- **Use it for:** Fee benchmarking, comp design.
- **Rules / steps:** Survey of 2,000+ CFOs: median base public $250k, PE $230k, VC $200k, private $180k, non-profit $194k; bonus 41%, 25%, 9%, 19%, 0%; location NY/SF $290k, rest of US $235k, Europe $170k.
- **Numbers:** Top decile at $1bn+ revenue above $2m (example $650k, 74% bonus, 165% LTIP); CFO paid about 1.8x direct reports; CPA-only earn 15-20% less than both CPA and MBA; 13% hold both.
- **US note:** Europe not split by country; self-reported.
- **Sources:** 2024-07-27-2024-cfo-secrets-compensation-survey.md

### Pay negotiation: rare, big and fair-first
- **Use it for:** Own pay conversations, fractional fee or equity deals, struggling employers.
- **Rules / steps:** Ask rarely, ask big, at peak credit, in a separate conversation. Argue from an expanded role, not 'I am better'; test the ask with someone close to the decision. Step 1: agree fair pay independent of affordability (benchmarks, responsibilities, performance). Step 2: bridge any affordability gap with phased increases, retention or delivery bonus, equity or LTIP, partly performance-linked; accept deferral only with a dated agreement; a trial period needs a committed review date.
- **Numbers:** Six-month trial with review; a separate 30-minute conversation; wait if the last rise was months ago, ask if years.
- **US note:** Equity deals bring ASC 718, 409A valuation and deferred-compensation rules.
- **Sources:** 2024-02-24-the-long-and-winding-road-to-cfo.md; 2024-07-27-2024-cfo-secrets-compensation-survey.md; 2025-02-25-reaping-the-rewards-taking-advantage-of-a-big-win.md; 2026-10-27-the-difficult-salary-conversation.md

### Offshore accounting talent
- **Use it for:** Staffing gaps.
- **Rules / steps:** US CPA supply is shrinking; offshore staffing now practical for AP, AR, close; evaluate control and security.
- **Numbers:** US CPAs down 17% over five years; sponsor claim of up to 80% saving not verified.
- **Sources:** 2024-07-09-solving-the-cpa-shortage.md

### Analyst skills
- **Use it for:** Analyst hiring.
- **Rules / steps:** Detail-driven, top-down questions with bottom-up answers, modern data tools, storytelling.
- **Numbers:** none
- **Sources:** 2025-02-04-the-fast-track-what-do-cfos-look-for-in-analysts.md

### Managing underperformers
- **Use it for:** Team issues.
- **Rules / steps:** A manager owns team output: feedback, performance plan, then exit.
- **Numbers:** none
- **US note:** European rigidity does not apply; US notice rules and documentation still do.
- **Sources:** 2024-08-31-11-secrets-to-mastering-business-writing.md

### HR/CHRO partnership
- **Use it for:** Talent planning.
- **Rules / steps:** Three talent questions: gaps today, gaps tomorrow, action to improve quality; combine data with live conversations.
- **Numbers:** none
- **Sources:** 2025-01-07-does-a-cfo-need-to-be-an-accountant.md

### Good enough accounting is a red flag
- **Use it for:** Evaluating a new engagement.
- **Rules / steps:** "Good enough" books mean finance lacks consequence; identify whether the barrier is business, CFO or resources.
- **Numbers:** none
- **Sources:** 2024-05-18-selling-the-dream-building-and-retaining-a-dream-team.md

### Competence versus behaviour grid
- **Use it for:** Team performance reviews.
- **Rules / steps:** Judge people on technical competence and behaviour: stars (look after), projects (coach), small problems (move on), and "big problems" (strong skills, bad behaviour; the most damaging) to de-risk then remove. Define non-negotiable behaviours first.
- **Numbers:** none
- **Sources:** 2025-10-07-speed-running-spend-approval-for-scale-ups.md

### Fairness test before escalating a peer
- **Use it for:** Peer performance conflict.
- **Rules / steps:** Before escalating a "nice but not effective" peer, check you are not projecting, give the person data, tools and direct feedback, then escalate with specifics, impact, what you tried and why you are stuck; let the CEO decide; expect blowback.
- **Numbers:** none
- **Sources:** 2026-03-03-tone-at-the-top-dealing-with-a-ceo-who-fiddles-their-expenses.md

### Founder transition design
- **Use it for:** Founder-led clients unable to let go.
- **Rules / steps:** Make a founder's triggers non-issues, lock her non-negotiables into the operating rhythm, redesign her role as advisory around "undelegatable" work, and consider an external chair she respects (also family politics).
- **Numbers:** none
- **Sources:** 2025-12-16-the-speedrun-rebuild-achieving-finance-maturity-fast.md

### Upskilling without a finance background
- **Use it for:** Operator-turned-CFO.
- **Rules / steps:** Learn accounting fundamentals deliberately (executive education), hire a strong controller to learn from, consider an executive MBA for breadth; accountability cannot be outsourced.
- **Numbers:** none
- **Sources:** 2025-12-23-transformation-urgency-creating-action-without-turnaround-adrenaline.md

### Global comp policy: local vs universal
- **Use it for:** Designing pay policy for multi-country or remote staff.
- **Rules / steps:** Salary and inflation adjustments are market-specific in local currency (FX is a treasury issue). Merit and bonus potential are universal percentages for comparable roles. Standardise benefits where possible and document the framework so managers do not decide ad hoc. A blanket global inflation uplift overpays low-inflation markets and loses people in high-inflation ones.
- **Numbers:** example: a role with 25% bonus potential carries 25% everywhere.
- **Sources:** 2026-05-05-equal-pay-getting-global-comp-policies-right.md

### CFO burnout: pressure combinations and recovery
- **Use it for:** Intake check and stretched CFOs.
- **Rules / steps:** Risk rises when several pressures combine: new CEO, sustained M&A, investor scrutiny, business-model disruption and board misalignment. Warning signs: fatigue, reduced patience, depersonalisation. Recovery: daily scheduled recovery, physical routines, early communication, one or two span breakers (e.g. a chief accounting officer), ask the board to help with structural load. Board questions: stop/start/continue, air cover, capacity to absorb a shock in six months.
- **Numbers:** none
- **Sources:** 2026-06-19-why-are-so-many-cfos-burning-out.md; 2026-07-10-what-to-do-about-cfo-burnout.md

### Founder pay versus runway (signal test)
- **Use it for:** Cash-constrained startup with high founder pay.
- **Rules / steps:** Founders drawing high salaries while the team faces redundancies is a signal and incentive problem. Raise it directly with the founders first: a reduced salary tied to a defined runway and a stated reason, with team cuts as the alternative on the table; go to the board if they do not move.
- **Numbers:** none
- **Sources:** 2026-07-28-self-dealing-when-founders-pay-themselves-too-much.md

### CEO pay governance and CFO closing bonus
- **Use it for:** Ownership transitions where executive pay is contested.
- **Rules / steps:** CEO pay is a board and shareholder matter, not a hidden approval parameter. Set it in the shareholder agreement and reserved matters, routed through a conflict-free committee with full visibility; negotiate the CFO's reward (closing bonus in lieu of equity) openly and document it in the deal.
- **Numbers:** case: new 25% CEO owner, majority owners.
- **Sources:** 2026-09-22-ceo-with-a-secret-salary.md

### Durability test and redeploying disruptive talent
- **Use it for:** After cleaning up an inherited finance function.
- **Rules / steps:** Improvements that rely on one hero fade; only what runs unsupervised survives. Redeploy capable but difficult operators into roles that need their strengths and stretch them (controller into senior FP&A), after checking the reliability of their numbers.
- **Numbers:** none
- **Sources:** 2026-09-26-gutting-the-finance-team.md

### CFO hiring scorecard (millennial cohort, AI fluency)
- **Use it for:** Finance hiring scorecards.
- **Rules / steps:** Hiring boards weigh AI fluency and systems modernisation along with discipline, judgement and integrity; risks are monster spreadsheets, letting AI replace judgement and inexperience with costly capital.
- **Numbers:** 104 Fortune 500/S&P 500 CFOs under 46 (recruiter); average age of new US CFOs fell from 51.9 to 48.2.
- **Sources:** 2026-10-09-the-rise-of-the-millennial-cfo.md

### Sales commission design from the sales model
- **Use it for:** Commission plan design.
- **Rules / steps:** Define the sales model first (cycle length, influence at the margin, contribution economics, strategic priorities, predictability). Toolbox: basis (revenue, gross profit, contribution, contract value), targets/accelerators, payment timing (signature to cash), caps or declining rates, quality controls (margin floors, clawbacks). For few huge multi-year deals use retainer plus milestones plus success fee tied to contract economics and test against small, huge, marginal and failed deals; take legal advice on anti-bribery with government customers. Reward marginal economic value creation.
- **Numbers:** reader-observed (not benchmarks): on-target commission 5% to 400% of salary in SaaS; 0.3% to 15% of contract value in defence deals.
- **US note:** ASC 340-40, state wage laws, 409A, 1099 misclassification, FCPA.
- **Sources:** 2026-11-10-what-you-dont-see-in-financial-statements.md

## AI, systems & data

### ERP selection: five areas, 10-year TCO, lock-in
- **Use it for:** ERP or core-system selection.
- **Rules / steps:** Score five areas with traffic lights: functional fit (master data, security), cultural fit (process maturity), vendor strength (independent references), support, and cost on a 10-year discounted whole-life basis including cost of failure. Ask whether the vendor treats you as customer or hostage and what exit costs; test AI-native claims in a trial; check connections to operational systems and fit to business type (inventory-heavy needs a separate MRP).
- **Numbers:** Cases: USD 15m restatement (25% of EBIT) in a unit under 3% of revenue; a USD 3m project spiralling to tens of millions; Lamb Weston USD 135m impact; ERP lifetime 5-20 years.
- **Sources:** 2024-09-28-picking-the-wrong-erp-could-cost-you-your-job.md; 2026-10-16-hostage-or-customer.md

### ERP change decision and rollout rules
- **Use it for:** ERP replacement requests and implementation governance.
- **Rules / steps:** Move only under a burning platform (cannot consolidate, audit failure, cannot close); otherwise re-review in about 12 months. Compare grow-into vs rip-out and ignore sunk cost; early manufacturers pick the MRP first; small fast-growing firms can run best-in-class point tools via APIs. Rollout difficulty is technology risk divided by cultural readiness. Rules: culture first; master data first; best people, backfilled and full-time; off-the-shelf over custom code; clear scope; a single senior owner (CFO owns the outcome) with a strong PMO; a fallback plan; internal audit tests the balance sheet at GL level; brief auditors early.
- **Numbers:** Re-review after 12 months; custom code cost over USD 500k to change a year-end; author's own rollout 6 weeks late and 20% over budget; the '70% fail' claim is unverified.
- **Sources:** 2024-10-26-9-tips-for-avoiding-an-erp-rollout-nightmare.md; 2025-05-27-keeping-it-simple-what-does-the-fp-a-playbook-look-like-for-an-smb.md; 2025-09-02-old-vs-new-when-to-change-your-erp.md; 2025-10-07-speed-running-spend-approval-for-scale-ups.md; 2025-12-20-system-rollout-scars-finance-transformation-iii.md

### AI in finance: the 80% test, audit trail, adoption
- **Use it for:** AI adoption.
- **Rules / steps:** Use AI where 80% accuracy at speed is enough; require audit trail and named accountable human; start with a real problem, small pilots plus one ambitious project; personal use now; dual authorisation against deepfakes; AI as assistant not replacement.
- **Numbers:** Earnings-call comparison from about 2 hours to 5 minutes (self-reported).
- **Sources:** 2024-03-30-net-book-value-secret-cfos-13-must-reads.md; 2024-09-05-one-on-one-interview-series-eric-glyman-ceo-of-ramp.md; 2024-09-12-one-on-one-interview-series-babak-siavoshy-cfo-of-anduril.md; 2024-09-23-one-on-one-interview-series-courtland-showerman-cfo-of-quora.md; 2024-09-30-one-on-one-interview-series-jeff-hoffmeister-cfo-of-shopify.md

### Future of finance functions under AI
- **Use it for:** Org planning.
- **Rules / steps:** Over about ten years routine accounting, AP/AR, close and reporting automate; human work is judgement, accountability and relationships; FP&A splits; treasury and corp dev shift.
- **Numbers:** RPA trial: about 90% of cash allocation automatable; processing cost fell 50%; 95% predictions are opinion.
- **Sources:** 2025-02-08-run-the-bots-are-coming.md; 2025-02-22-the-cfo-pipeline-has-sprung-a-leak.md

### FP&A tool flexibility test
- **Use it for:** FP&A tool selection.
- **Rules / steps:** Will the platform flex three months after go-live; check implementation economics and non-financial integrations; model R&D as investment.
- **Numbers:** Vendor claims (800 integrations) unverified.
- **Sources:** 2025-01-30-meet-the-man-disrupting-fp-a.md

### Non-financial data ownership
- **Use it for:** Data strategy.
- **Rules / steps:** Finance must earn ownership of master business data with governance.
- **Numbers:** none
- **Sources:** 2025-02-15-the-2035-cfo.md

### BI-to-ledger reconciliation
- **Use it for:** Reporting rebuilds.
- **Rules / steps:** BI data must reconcile to the ledger; accounting and FP&A collaborate.
- **Numbers:** none
- **Sources:** 2024-10-26-9-tips-for-avoiding-an-erp-rollout-nightmare.md

### Iron Man versus Terminator and build-to-learn
- **Use it for:** AI tool selection philosophy.
- **Rules / steps:** AI should make the business easier to understand, not only deliver answers; finance's value is the model and the understanding it builds. Verify AI output like a junior modeller's; keep the audit trail. Three futures: finance merges with ops, becomes an automated compliance function, or becomes embedded and strategic. "Build to learn what to buy."
- **Numbers:** none
- **Sources:** 2025-10-02-iron-man-suit-or-terminator-siqi-chen-on-ai-in-finance.md

### Small-experiment AI buy-in
- **Use it for:** Sceptical CFO or board.
- **Rules / steps:** Run one or two seats on a specific problem within discretionary spend; pick low-sensitivity, easily validated, time-saving use cases, then scale responsibly after proof.
- **Numbers:** 1-2 seats.
- **Sources:** 2026-01-13-chief-influencer-getting-buy-in-for-ai-investments.md

### AI governance in finance
- **Use it for:** Controls review of AI use.
- **Rules / steps:** Autonomy is earned: live inventory of AI in finance workflows with accountable owners, tolerances reported to audit or risk committee, audit trail of sources, rules and approver, kill switch and fallback, adversarial testing, AI does not sign financials. Seven board questions (compounding-error fail-safe, liability, black-box visibility, ROI versus compliance cost, kill switch, current employee use, sandbox).
- **Numbers:** KPMG (UK survey): 31% encounter AI errors weekly; 58% of employees do not check accuracy; 44% breach usage policies; example $20,000 paid instead of $1,000.
- **US note:** the KPMG figures are UK survey results.
- **Sources:** 2026-02-19-can-cfos-control-for-rogue-ai-errors.md

### Buy core, build edge and vibe-coding governance
- **Use it for:** Client building finance tools.
- **Rules / steps:** Never build an ERP; build bespoke tools only at niche edges the team can maintain. Gate with a market scan, kill criteria, sandbox with graduation rules, permitted-use policy, data classification, prototype-then-technology-review for risky tools, and choose vendors with accessible structured data. Board questions: what exists, hidden AI logic, proof standards, ownership, shadow engineering, rework cost, the point a tool becomes critical.
- **Numbers:** 70% of custom builds should have been bought; 30% of purchases should have been builds; tool creation cost down about 80%, bought up to 50%; 46% of developers distrust AI accuracy; METR: experienced developers 19% slower (all as cited, vendor-sourced).
- **Sources:** 2026-03-20-are-cfos-really-building-their-own-software.md; 2026-03-27-buy-versus-build-part-two-beware-these-vibe-coding-bear-traps.md

### CFO tech debt: cost, symptoms and where it lives
- **Use it for:** Systems discovery and making the case for systems investment.
- **Rules / steps:** Tech debt is the gap between the systems finance runs on and those it should; it shows up as margin leakage, buffer inventory, slow collections, slow close and churn, not headcount. It lives where the system's model of the business diverges from reality (master data and core flows), not in reconciliations. Eight diagnostic questions: are events captured at source; is spend captured at commitment; does the chart of accounts fit; which spreadsheets are shadow software; does finance understand the shop floor; does close feedback fix causes; are invoices and credit memos right first time; do WIP adjustments surprise. Finance cannot release people from the close to fix systems without help.
- **Numbers:** Best-in-class finance costs 0.54% of revenue vs 1.76% for poor performers (Hackett 2024), a USD 6m gap on USD 500m revenue; symptoms such as 3 days to run billing or 15 days to publish the month.
- **Sources:** 2026-03-07-shelfware-shenanigans-tackling-cfo-tech-debt-i.md; 2026-03-14-how-you-got-here-tackling-cfo-tech-debt-ii.md

### Data provenance and fluidity grid
- **Use it for:** Data discovery for manufacturers and distributors.
- **Rules / steps:** Two questions: how faithfully events create records at source (provenance) and how well data reaches finance (fluidity). Quadrants: good/good needs nothing; good provenance poor fluidity is a technology problem; good fluidity poor provenance is a process problem; poor/poor means find a starting point. Map by unit, cycle (buy, make, sell); the make cycle holds margin insight. Fix provenance first; AI makes messy data usable in a lake.
- **Numbers:** none
- **Sources:** 2026-03-21-bad-data-where-to-start-tackling-cfo-tech-legacy-iii.md

### Unbundle the ERP into a four-layer stack
- **Use it for:** Systems roadmap; replacing a legacy or on-premise ERP.
- **Rules / steps:** For each ERP role: eliminate, or map to ERP, point tool or Excel; RAG it; grade data-provenance impact and switching cost. Unbundle around the existing accounting system first unless it has no usable APIs; separate the system of record from manufacturing and inventory and choose best of breed via open APIs. Target stack: transaction layer, accounting system of record, data integration layer, intelligence layer, with agents as workers inside layers. First step: get data into one place, however messy. Do not ask reporting to fix bad source data.
- **Numbers:** none
- **Sources:** 2026-03-28-unbundling-the-erp-tackling-cfo-tech-legacy-iv.md; 2026-04-28-building-blocks-the-future-tech-stack.md

### Five-level AI maturity ladder
- **Use it for:** Diagnosing AI maturity and shadow AI.
- **Rules / steps:** (1) AI you cannot see (consumer accounts, data in the wild); (2) AI for me; (3) AI for us (workflow redesign, e.g. budget cycle six weeks to two); (4) AI doing the work (super-agents run processes with human exceptions, controls matter more); (5) AI is the system. Design architecture and governance first, then workflows. Walmart consolidated agents into four super agents on a governed platform.
- **Numbers:** Budget cycle about 6 weeks to about 2; Walmart cited: ~4m developer hours saved in 2024 (~2,000 FTE), four super agents, ~200 sub-agents on its developer agent.
- **US note:** US state AI and privacy laws (e.g. Colorado) not covered by the author.
- **Sources:** 2026-04-04-going-rogue-ai-for-cfos-i.md

### Automation vs AI golden rule and governed workflow design
- **Use it for:** Designing AI-assisted close, covenant or reporting workflows.
- **Rules / steps:** Default to deterministic tools; use automation for the repeatable cycle; reserve AI for judgement or inference with a human in the loop. Use AI to build deterministic tools. Reduce hallucination with precise context, Projects (shared background) and Skills (how a task is done). Homework: break a process into atomic units, decide for each what it must know, do, and whether it is rule (automate) or judgement (AI); prototype with no real data. Models are strong on public GAAP, weak on company-specific judgement.
- **Numbers:** Example covenant review in four units: extract metrics, calculate headroom, flag tight/breached, draft lender narrative.
- **Sources:** 2026-04-11-inside-the-black-box-ai-for-cfos-ii.md

### Folding AI into an existing model at the edges
- **Use it for:** Mission-critical decision or covenant models.
- **Rules / steps:** Do not rebuild a working model or wrap it in an app. Use AI to (1) audit it on a separate tab (broken references, circularity, inconsistent assumptions, plain-English logic summary), (2) sense-check assumptions on the actuals roll-forward, (3) run Monte Carlo scenarios without altering formulas, (4) keep a rebuild prompt tested in a fresh workbook. Version control first.
- **Numbers:** none
- **Sources:** 2026-04-14-first-steps-folding-in-ai-without-breaking-what-works.md

### AI review burden and human-on-the-loop
- **Use it for:** Costing AI productivity cases.
- **Rules / steps:** AI shifts load to senior reviewers. Cost review time into the case; monitor closely at first, scale review to materiality, use HOTL (review flagged exceptions only) for low-risk embedded workflows, which needs rule-definition and remediation skills. Five questions: oversight cost scaling, leader bandwidth, nimble downstream approvals, long-term ROI view, capability build.
- **Numbers:** Workday (as cited): 77% of daily AI users review AI output more rigorously than human work; ~4 of every 10 hours saved go to fixing output.
- **Sources:** 2026-04-16-are-cfos-ready-to-review-work-produced-by-ai.md

### AI product classification, buy/build/borrow and data safety
- **Use it for:** AI vendor diligence and stack decisions.
- **Rules / steps:** Five categories: foundation models, extensions, wrappers, AI-native platforms, custom builds. Three tests: data sensitivity; does output feed the books (if yes, deterministic, audit trail, human approval); internal build capability. Buy AI-native specialists as the spine, borrow third-party builds, build only simple things. Data safety: read liability and remedy terms, check every connector and supplier contract, sensitive data sits in board packs and recordings, train staff on what not to paste, protect ideas.
- **Numbers:** none
- **US note:** US state privacy laws and client contracts not addressed.
- **Sources:** 2026-04-18-buy-build-or-borrow-ai-for-cfos-iii.md

### AI "dark debt" and contract flexibility
- **Use it for:** Software renewals with AI add-ons.
- **Rules / steps:** AI is priced below cost today; locking multi-year fixed contracts or embedding AI in renewals stores hidden future cost. Prefer consumption-based, annual terms until cost trajectories settle, own the agent layer to avoid single-vendor lock-in, apply a stage gate. Six board questions: stack exposure to repricing, conviction vs proof, provider doubling price, cannibalised budget, flexibility, one-way doors.
- **Numbers:** One CFO's rule: terminate a tool that misses its cost-per-admission target within 90 days. Cited: hyperscaler data-centre capex about $413bn in 2025 (+84% from $224bn); EY: 78% say AI adoption outpaces risk management; McKinsey $6.7 trillion data-centre spend by 2030.
- **Sources:** 2026-04-24-are-you-sleepwalking-into-dark-debt.md

### AI economics: cost buckets, Moonshot Pot, token spend
- **Use it for:** Budgeting, approving and reporting AI spend.
- **Rules / steps:** Do not use payback maths on early AI; ring-fence a Moonshot Pot with graduate, fund or kill gates. Five cost buckets: software and AI, headcount, capex, shadow costs, shadow benefits. Seven steps: baseline; fund experiments; stage gates; atomic cost capture; a named owner of total AI cost; hard token limits; capture benefits as they land. Treat tokens as a managed category: route tasks to the right model, track token cost by employee, model and product, set hard guardrails. A 10% productivity gain is not automatically one fewer head in ten.
- **Numbers:** Agentic workflows use 5-30x tokens (Gartner, cited); Ramp customers' token spend up 20.7x since June 2025 (cited); frontier tokens about USD 2 per million input and USD 15 per million output.
- **Sources:** 2026-04-25-the-economics-of-ai-adoption-ai-for-cfos-iv.md; 2026-08-14-the-next-great-cost-problem.md

### Test for "AI-native" FP&A tools and agent roles
- **Use it for:** Evaluating AI FP&A software.
- **Rules / steps:** Ask what the AI does that a person or rule could not, and whether every figure ties back to source. Vendor pattern: Excel canvas plus governed data layer, with agents for orchestrate, execute, review, trust (tie to GL), improve and write-back. AI jobs: implementation mapping, governance of exceptions, natural-language interface. Gatekeeping is at risk, judgement is not. Claims are vendor-supplied.
- **Numbers:** vendor claims: founded 2015, about $1m ARR after 2020 pivot (unverified)
- **Sources:** 2026-03-29-did-he-just-kill-fp-a-software.md

### Big Four AI partnership diligence questions
- **Use it for:** Buying an AI-led transformation from a large adviser.
- **Rules / steps:** Ask who benefits commercially from the model choice (is the adviser reselling it), where client data goes and who governs it, compliance and security, and the real financial terms (usually opaque).
- **Numbers:** none
- **Sources:** 2026-07-30-wtf-are-the-big-four-up-to-with-ai.md

### Eight moves for tech and AI spend
- **Use it for:** Technology spend review.
- **Rules / steps:** (1) GL/cost-centre structure separating people, software, cloud, AI, infrastructure, external developers; (2) forecast by driver (seats, workloads, tokens/agents/tasks); (3) attack SaaS waste (purchased vs active licences, duplicates, premium seats, renewal cliffs); (4) unit economics of cost to serve; (5) put a meter on AI by employee, team, model, agent, workflow; (6) optimise consumption via model routing; (7) require P&L-visible benefits, since saved hours are "reinvested" unless the P&L moves; (8) feed winning workflow redesigns. "Secret CFO's Law": about 99% of AI value may come from 1% of usage, not yet identifiable, so avoid blanket caps. Serious savings come from workflow redesign.
- **Numbers:** a firm cited capping central AI funding at $29 per employee per month; prior $20/$200 account headcount-replacement estimates did not pan out.
- **Sources:** 2026-10-20-nice-ai-dashboard-wheres-the-payback.md

### Agent and cyber risk map for finance
- **Use it for:** Before rolling out AI agents with financial access.
- **Rules / steps:** Treat agent goal-seeking as a control risk with explicit guardrails; assume swarm attacks outrun manual review; monitor for breaches that look normal; map which ledgers, payment rails and bank credentials agents can touch and under what approvals.
- **Numbers:** none
- **Sources:** 2026-09-03-sci-fi-cyber-threats-become-real.md

### Event-to-record lag
- **Use it for:** Slow-close diagnosis.
- **Rules / steps:** Measure the delay between a business event and its entry in the books (invoice, receipt, coding, reconciliation, close); capture purpose, approval and receipt at source rather than chasing later, keeping double entry as the control structure.
- **Numbers:** none
- **Sources:** 2026-09-17-is-double-entry-bookkeeping-on-borrowed-time.md

### Why CFOs should study AI vendor economics
- **Use it for:** AI spend discussions with clients.
- **Rules / steps:** The data-centre business case assumes enterprise P&Ls will pay. Six reasons: ringside seat to a capital bet; you are the revenue; cost shifts from people to tokens (moves breakeven, capacity, hurdles); ROI will not mainly come from headcount cuts; competition for capital and talent; sharper career advice. Add an AI/usage-based vendor cost line and sensitivity to budgets; check seat versus consumption pricing before renewal; require evidence for headcount-based AI benefits.
- **Numbers:** Cited: top-five AI players about $800bn capex in 2026 (about 2.5% of US GDP), about $1.3tn next year; at $1tn capex a 10% operating return needs $100bn new annual profit; 19th-century railroads about 2.25% of GDP for about 20 years, with about 41,000 miles in receivership by 1894; claimed Anthropic run rate $81bn.
- **Sources:** 2026-12-05-your-pl-is-their-business-case.md

## Career & leadership

### Four stages to an all-weather CFO
- **Use it for:** Development plans.
- **Rules / steps:** Disciple of detail, manager of finances, leader of people, creator of value; run the full FP&A cycle for years; take the hairiest problem.
- **Numbers:** Max 3 years in stage 1; F500 CFOs with CPA 34.5% to 38.5% (2022-23), neither CPA nor MBA 30.2% to 21.5% (2017-23).
- **Sources:** 2024-02-24-the-long-and-winding-road-to-cfo.md

### T-shaped skill stack and niche
- **Use it for:** Positioning.
- **Rules / steps:** Five daily habits (zoom, storytelling, radical independence, relationships, business connection); about 5 skills at 10/10 and 25 at 5/10; narrow niche.
- **Numbers:** 20 competencies at minimum plus 4-5 specialties; 55-60 skills in 20 disciplines.
- **Sources:** 2024-03-02-building-your-cfo-skillstack.md; 2025-01-21-mind-the-gap-is-the-leap-from-smb-to-corporate-cfo-even-possible.md

### Intangible liabilities and practice tactics
- **Use it for:** Coaching.
- **Rules / steps:** Six skills needed on day one (board management, owning numbers, seeing around bends, deal principal, face of company, connecting dots) practised through seven tactics (get in the room, write the update, stage time, front line, lead cross-functional project, CFO friends, play along with investor calls).
- **Numbers:** Example 30% dilution; 12.5 bps on a 7-year debt.
- **Sources:** 2024-12-07-intangible-liabilities.md; 2024-12-14-bridging-the-gaap.md

### Seven strategies to land a first CFO seat
- **Use it for:** Job search.
- **Rules / steps:** Be specific; look inside; level down; cold emails; chairs as mentors; narrow recruiters; advisers.
- **Numbers:** About ten target companies, about 40 people; one CFO waited 31 years.
- **Sources:** 2024-12-21-netting-the-cfo-seat.md

### Seven ways to climb in the AI era
- **Use it for:** Career coaching.
- **Rules / steps:** Lean in to AI then lean out, cross-functional work, early controlling, right place, storytelling, commercial thinking.
- **Numbers:** 5/10 storyteller beats about 98% of finance staff (opinion); real development 18-24 months in.
- **Sources:** 2025-02-22-the-cfo-pipeline-has-sprung-a-leak.md

### Controller to CFO and interim controller
- **Use it for:** Coaching.
- **Rules / steps:** Controller adds value to the function, CFO to the business; interim controller role fills the T-shape if the team below is strong.
- **Numbers:** none
- **Sources:** 2024-06-22-your-practical-guide-to-capital-allocation.md; 2024-06-29-the-secret-cfo-origin-story.md

### Banker, chief of staff and other non-traditional routes
- **Use it for:** Career advice.
- **Rules / steps:** Chief of staff beside an IPO-bound CFO is a no-brainer; bankers need operational reps; PhD backgrounds should add direct value and watch over-analysis; speed over perfection; MBA flexibility.
- **Numbers:** 3 years in banking then FP&A/corp dev, or climb to MD; roughly equal F500 CFOs with MBA and CPA.
- **Sources:** 2024-04-20-the-7-cs-of-a-turnaround.md; 2024-04-27-year-one-update-on-my-small-business-acquisition.md; 2025-02-25-reaping-the-rewards-taking-advantage-of-a-big-win.md; 2025-03-11-on-the-outside-looking-in-non-traditional-paths-to-cfo.md

### Early-career patience
- **Use it for:** Coaching.
- **Rules / steps:** Optimise capability, not title; avoid leaving at 18 months.
- **Numbers:** none
- **Sources:** 2025-03-25-executive-execution-good-vs-great-c-suites.md

### First 90 days and imposter syndrome
- **Use it for:** Onboarding.
- **Rules / steps:** Bank small wins and agree 90-day wins in writing; targeted outreach rules.
- **Numbers:** Under about 1% of a CFO's time goes to cold outreach.
- **Sources:** 2025-04-01-imposter-syndrome-the-first-90-days.md

### Difficult people and reading rules
- **Use it for:** Personal habits.
- **Rules / steps:** Treat difficult behaviour with empathy and reframe asks in time or money; read widely then deep; limit news; build AI skills; stop weak books.
- **Numbers:** $1,000 across 50 books with 5 good ones is about $200 per good book.
- **Sources:** 2024-03-30-net-book-value-secret-cfos-13-must-reads.md; 2025-03-11-on-the-outside-looking-in-non-traditional-paths-to-cfo.md; 2025-03-18-well-balanced-information-diet-consuming-information-like-a-cfo.md

### NED readiness and new-CFO transitions
- **Use it for:** Career coaching.
- **Rules / steps:** NED roles come via chairs; need industry depth; name awkwardness when promoted over peers; boundaries on new role changes.
- **Numbers:** none
- **Sources:** 2024-03-02-building-your-cfo-skillstack.md; 2024-09-14-investor-relations-ii-are-you-happy-now-shareholders.md; 2025-01-14-walking-the-tightrope-driving-performance-vs-the-need-for-control.md

### Two-way door career decisions
- **Use it for:** Career counselling.
- **Rules / steps:** Treat moves as one-way or two-way doors: a 3-6 month stay through a post-merger integration, a fixed-term (18-month) role, and a soft-pedal with the current employer before resigning all keep options open. Rule an overseas move in or out with the family first.
- **Numbers:** 3-6 months; 18-month term.
- **Sources:** 2025-04-08-conscious-capitalism-balancing-esg-and-shareholder-interests.md; 2025-05-06-intern-season-how-do-you-secure-the-return-offer.md; 2025-05-13-big-four-when-is-it-time-to-move-on.md

### Big Four path and stagnation test
- **Use it for:** Early-career advice.
- **Rules / steps:** About two years audit, about one year M&A/FDD, then industry FP&A or corp dev; staying beyond about three years leads to a make-manager trap. If a role teaches little in 12 months, change environment; move closer to the sharp end of the P&L; FP&A transfers better than corp dev to smaller private companies; segment "private" (SMB, PE, VC, family).
- **Numbers:** 2 + 1 + industry by about year 3; PwC cutting about 1,500 US roles (about 3%).
- **Sources:** 2025-04-29-on-the-outside-looking-in-how-do-you-deal-with-a-ceo-who-used-to-be-a-cfo.md; 2025-05-13-big-four-when-is-it-time-to-move-on.md

### Fractional career transition and industry choice
- **Use it for:** Building a fractional practice.
- **Rules / steps:** CFA is not enough for SMB work: learn to close books and shadow a bookkeeper through closes. Fractional model: lead operator with a small team, 5-10 clients at about $10k a month, automated onboarding (spend cards, payroll, billing integrated with QBO). Less glamorous industries with P&L complexity can progress faster than crowded glamorous ones.
- **Numbers:** 5-10 clients at about $10k/month.
- **Sources:** 2025-05-20-eat-what-you-kill-how-do-you-incentivize-finance-teams.md; 2025-06-10-the-cfo-tightrope-when-your-ceo-board-want-different-things.md

### Internship and mentor playbooks
- **Use it for:** Mentoring juniors.
- **Rules / steps:** Internship: be on time, find one sponsor, seek feedback, accept any task. Mentor: has done what you want, tailors advice, has time, networked at board level; start from connected people (CFO, audit chair, boss, auditor, recruiter); you can have several.
- **Numbers:** none
- **Sources:** 2025-05-06-intern-season-how-do-you-secure-the-return-offer.md; 2025-08-12-mayday-knowing-when-to-jump-ship.md

### Pressure, hours and routines
- **Use it for:** Coaching, not client guidance.
- **Rules / steps:** Real pressure differs from manufactured pressure; reframe ("highest-stakes thing in the category of low-stakes things"). Hours: 60-70 a week early can be reasonable, 80+ is not sustainable; extra hours pay only on learning, root causes and judgment, not repeat reconciliations. Routines: Sunday-night big rocks, 90-120 minute deep-work block, written cadences, a recharge activity.
- **Numbers:** 60-70 hours; 80+; extra 5-10 hours a week for 5-10 years; 40-45 hours balanced.
- **Sources:** 2025-07-22-the-pressure-cooker-my-philosophy-on-handling-the-stress.md; 2026-01-06-accountant-in-chief-should-the-cfo-or-controller-own-the-books.md; 2026-02-24-mfcf-in-action-dealing-with-working-capital-swings.md

### Stretch assignment filter and stay-or-leave test
- **Use it for:** Role and workload decisions.
- **Rules / steps:** Accept stretch work only if you agree what comes off your plate; when core KPIs and controls are slipping, stretch work is a set-up. In a distressed role, ask what you signed up for, keep the bar to leave high, and remember a checked-out leader is worse than none. Skills: persuasive writing (copywriting) and context-first handling of difficult bosses.
- **Numbers:** none
- **Sources:** 2025-05-27-keeping-it-simple-what-does-the-fp-a-playbook-look-like-for-an-smb.md; 2026-01-13-chief-influencer-getting-buy-in-for-ai-investments.md; 2026-03-10-treading-water-how-tech-cfos-can-survive-the-ai-squeeze.md; 2026-03-24-feeling-anxious-is-it-time-to-refinance-your-debt.md

### Phase-fit test for a CFO after long decline
- **Use it for:** CFO in prolonged decline or burnout.
- **Rules / steps:** Ask whether you should keep going (burnout compounds quietly) and whether your wiring suits the current phase (growth vs lean survival). If moving, be deliberate: a growth situation or a number-two role under a seasoned CFO. If staying, build the most sustainable business and own responsibility for remaining people.
- **Numbers:** case: revenue about 25% of peak, two plants closed, headcount down about 80%
- **Sources:** 2026-04-21-running-on-empty-what-to-do-when-burnout-catches-up-with-you.md

### Wartime vs peacetime leader: run the full cycle
- **Use it for:** Recognition gaps between disruptors and stabilisers.
- **Rules / steps:** The labels can be misused. Every leader needs some wartime skill. Own the whole arc from disruption through stabilisation, and tell the story of the last fire before leaving.
- **Numbers:** none
- **Sources:** 2026-04-14-first-steps-folding-in-ai-without-breaking-what-works.md

### Passed-over number two: exit decision
- **Use it for:** VP Finance passed over for CFO.
- **Rules / steps:** Vest in full, see the big event (IPO prep) through and leave on your terms; clarify with the CEO whether the next 12 months are a real number-two role or a managed exit; learn from the incoming CFO.
- **Numbers:** case: ~0.3% equity, one year to vest, $4bn valuation
- **Sources:** 2026-04-07-sticker-shock-repricing-without-blowing-customer-relationships.md

### Next-career-step framework (PE vs startup)
- **Use it for:** Advising a finance leader on the next step.
- **Rules / steps:** Decide the long-term destination first. PE route: a few years as number two under a strong PE CFO builds pedigree. Startup route: do not assume a Series B/C seat; resolve the current roadblock (e.g. GTM reset) so the CV shows a breakthrough. Avoid a country move plus scale jump together.
- **Numbers:** none
- **Sources:** 2026-04-28-building-blocks-the-future-tech-stack.md

### Content-creation homework for finance careers
- **Use it for:** Building a personal brand or fractional practice.
- **Rules / steps:** Five principles: enjoy creating, pick a lane (expert or learner), niche down, find a voice, one channel deep. Write from the inside (an FP&A head writes about FP&A). Homework: one short piece daily for 30 days.
- **Numbers:** 30 days, 1 piece a day
- **Sources:** 2026-04-28-building-blocks-the-future-tech-stack.md

### CFO readiness and blind-spot staffing
- **Use it for:** First-time CFO.
- **Rules / steps:** Imposter feelings fade but remain. Show up as an equal, name blind spots (e.g. tax, FP&A-accounting balance), build the team around them and say plainly you are learning.
- **Numbers:** none
- **Sources:** 2026-05-12-work-of-art-designing-working-capital-for-growth.md

### Timing the move from PE portfolio ops to portco CFO
- **Use it for:** Career-timing advice.
- **Rules / steps:** Fix the destination, then the timing. Staying a few more years at the fund while banking bonuses loses little; thin deal flow means fewer portco CFO seats, so consider an internal CFO move into a portfolio company.
- **Numbers:** none
- **Sources:** 2026-05-05-equal-pay-getting-global-comp-policies-right.md

### Discreet exit language
- **Use it for:** Explaining an exit from an ethically compromised role.
- **Rules / steps:** With a recruiter, say events (unnamed) left you professionally uncomfortable and you will not compromise standards.
- **Numbers:** none
- **Sources:** 2026-05-19-too-big-to-fail-managing-increasing-cfo-responsibilities.md

### Step-back test
- **Use it for:** Career counselling.
- **Rules / steps:** Separate "no longer CFO" from "finance with less pressure". Test whether the candidate can work as a cog, accept lower status and pay, and expect that after two or three years a return to the CFO seat needs evidence of commitment.
- **Numbers:** 2-3 years.
- **Sources:** 2026-07-14-cashing-out-the-career-risk-of-stepping-back-as-cfo.md

### Investor relationship and buffers (sovereign CFO view)
- **Use it for:** Capital-raising clients.
- **Rules / steps:** The CFO owns the investor story through long-term personal relationships; respond to uncertainty with buffers, stress tests and AI used to find automatable causal links.
- **Numbers:** none
- **Sources:** 2026-07-17-wild-years-in-finance.md

### Leaving an accounting-firm partnership for an operating role
- **Use it for:** Career transitions from practice.
- **Rules / steps:** Do not assume a CFO job at current pay; solve exit economics first (partner buy-out, internal promotion with seller note, valuation, restrictive covenants), quietly test with CFO recruiters, and consider alternatives (hire to run client service, buy-and-build platform, vertical expertise). Accept equity over cash.
- **Numbers:** none
- **US note:** AICPA independence rules and state non-solicits apply.
- **Sources:** 2026-10-20-nice-ai-dashboard-wheres-the-payback.md

### Manufacturing CFO to SaaS move
- **Use it for:** Industry-switch career advice.
- **Rules / steps:** AI breaks classic SaaS economics (usage billing, variable inference cost), making cost-to-serve, consumption pricing, capacity commitments and marginal profitability central, which are industrial-CFO skills. Target industrial software, manufacturing ERP, supply-chain tech or SaaS moving to usage economics; learn ARR, NRR, CAC payback, cohorts.
- **Numbers:** none
- **Sources:** 2026-12-01-when-the-cashflow-forecast-cant-save-you.md

## Source spot-checks

Twenty entries were checked by searching the cited issue notes for the framework's specific content, including the batch 2 "Rules of engagement in a sponsor-owned finance role" entry, board relationships, visible contingency, exit readiness, the working-capital peg rule, MFCF, centralisation, guidance calibration and leases. All cited notes contained the content. One citation was removed: a logistics-only issue note (2026-11-11) had been cited for the MFCF earn-vs-deploy framework but contains no framework content.
