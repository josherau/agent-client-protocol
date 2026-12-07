# 04 - Treasury, Investments, Capital Structure & Financing, Risk/Insurance

Research date: 2026-12-07. Audience: fractional CFO/COO serving US SMB/LMM clients ($2M-$100M revenue; C-corp, S-corp, LLC/partnership, multi-entity holdcos) plus own portfolio holdco.
Existing user skills NOT duplicated: 13-week cash forecast (cash-flow-model-builder), cash reconciliation (cash-reconciliation-reporting), cash dashboard (cfo-cash-dashboard). Working-capital / CCC is out of scope (covered elsewhere).

Verification legend used throughout: [V] = verified this session against a web result or primary source I could name; [K] = from standard practitioner/regulatory knowledge, stable but re-check before putting in a client deliverable; [U] = could not verify / vendor-reported / conflicting sources. Section 4 lists all [U] items.

---

## 1. PROPOSED SKILLS (kebab-case, purpose, triggers)

| # | Skill | Purpose | Trigger phrases |
|---|-------|---------|-----------------|
| 1 | `treasury-investment-policy` | Draft/refresh a Treasury Policy + Investment Policy Statement (IPS): objectives hierarchy, cash tiers, sizing, eligible instruments, limits, approval authority, reporting | "treasury policy", "investment policy statement", "IPS", "what should we do with excess cash", "cash tiers", "reserve policy" |
| 2 | `idle-cash-yield-optimizer` | Yield math: tax-equivalent yield, T-bill/Treasury-MMF vs deposit vs sweep, ladder build, cost of carry, negative-carry check vs revolver | "where should we park cash", "T-bill vs money market", "tax-equivalent yield", "cost of carry", "idle cash drag", "ladder" |
| 3 | `bank-counterparty-risk` | Post-SVB multi-bank architecture, FDIC coverage map, reciprocal deposits/sweeps, bank health scoring (uninsured %, CET1, unrealized losses), contingency liquidity | "FDIC limit", "ICS", "CDARS", "sweep", "bank risk", "SVB", "is our bank safe", "too much cash at one bank", "Mercury/Brex/Rho treasury" |
| 4 | `payment-fraud-controls` | Payment-control design and audit: positive pay, dual approval, ACH debit blocks, vendor-master change control, BEC playbook, incident response | "positive pay", "wire fraud", "BEC", "vendor bank change", "payment controls", "dual approval", "ACH debit block", "we got a fake invoice" |
| 5 | `debt-financing-selector` | Choose and compare debt instruments (revolver, ABL, term loan, SBA 7(a)/504, venture debt, RBF, equipment finance, mezz); all-in cost, term-sheet red flags | "should we borrow", "bank line", "SBA loan", "venture debt", "revenue based financing", "equipment loan", "compare loan offers", "term sheet from lender" |
| 6 | `abl-borrowing-base` | Build/audit the borrowing base certificate: eligibility rules, advance rates, reserves, availability; field-exam readiness | "borrowing base", "ABL", "BBC", "eligible receivables", "availability", "field exam", "dilution reserve" |
| 7 | `covenant-design-and-compliance` | Negotiate covenant definitions/levels, compute quarterly tests, headroom, forward projection, cure strategy, compliance certificate | "covenant", "DSCR", "FCCR", "leverage ratio", "compliance certificate", "are we in compliance", "covenant headroom", "waiver", "equity cure" |
| 8 | `lender-reporting-package` | Monthly/quarterly/annual lender package: contents, calendar, checklist, cover memo; refinancing-trigger monitor | "lender package", "bank reporting", "monthly covenant package", "lender update", "when should we refinance" |
| 9 | `interest-rate-hedging` | Swap vs cap vs do-nothing analysis; sizing; ASC 815 simplified method for private co; hedge docs; ISDA/credit-line implications | "swap", "interest rate cap", "hedge our term loan", "SOFR exposure", "hedge accounting", "ASC 815" |
| 10 | `equity-fundraising-playbook` | CFO-seat fundraise: readiness, data room, model, investor update cadence, process tracker, closing checklist | "raising capital", "data room", "investor update", "fundraise", "Series A", "minority equity", "family office", "diligence request list" |
| 11 | `cap-table-safe-dilution-modeling` | SAFE/convertible note conversion math, pro-forma round modeling, option pool shuffle, 409A/QSBS interplay | "SAFE", "convertible note", "dilution", "cap table", "pro forma", "option pool", "409A", "QSBS" |
| 12 | `term-sheet-economics` | Priced-round term sheet analysis: liquidation preference, participation, anti-dilution, waterfall at exit scenarios, control terms | "term sheet", "liquidation preference", "participating preferred", "anti-dilution", "waterfall", "preferred equity terms", "NVCA" |
| 13 | `fx-risk-policy` | Exposure mapping, transaction vs translation, natural hedges, forward program, FX policy | "FX exposure", "currency risk", "forward contract", "hedge euros", "foreign subsidiary", "ASC 830" |
| 14 | `cost-of-capital-hurdle-rates` | Private-company WACC (build-up), hurdle rates, ROIC/EVA, project screening | "WACC", "cost of capital", "hurdle rate", "ROIC", "build-up method", "size premium", "should we invest in X", "discount rate" |
| 15 | `distributions-and-payout-policy` | S-corp/LLC tax distributions, dividends, buybacks/redemptions, basis/AAA checks, covenant restricted-payments checks | "tax distribution", "owner distribution", "S-corp distribution", "dividend", "redemption", "buyback", "PTET" |
| 16 | `holdco-cash-management` | Holdco/opco cash pooling, upstream sweeps, intercompany loans (AFR, notes), management fees, minimum cash by entity | "holdco", "intercompany loan", "cash sweep", "management fee", "upstream dividend", "cash pooling", "due to/from" |
| 17 | `erm-risk-register` | SMB enterprise risk register (COSO ERM 2017 aligned): scoring, KRIs, owners, quarterly review, board report | "risk register", "ERM", "top risks", "risk appetite", "board risk report", "key risk indicators" |
| 18 | `insurance-program-review` | Coverage gap analysis (D&O, E&O/PL, cyber, crime/social engineering, key person, BI, EPLI, umbrella), benchmark premiums, renewal calendar, broker RFP | "insurance review", "D&O", "cyber insurance", "crime policy", "key person", "business interruption", "renewal", "broker" |

Suggested orchestration: #1 -> #2/#3/#4; #5 -> #6/#7/#8/#9; #10 -> #11/#12; #14 -> #15/#16; #17 -> #18. Handoffs to existing skills: #2 and #3 read from cash dashboard/13-week forecast (liquidity floor); #7 consumes projections from the cash-flow model.

---

## 2. PER-SKILL PLAYBOOKS

### 2.1 `treasury-investment-policy`

**Purpose/output:** a 3-6 page board-approvable Treasury Policy + IPS and a one-page monthly "Treasury Scorecard".

**Inputs required:** trailing-12-month operating disbursements by week (payroll, AP, taxes, debt service), 13-week forecast (min cash week), debt agreements (minimum liquidity covenant, cash dominion), bank account list and balances, entity/tax status, existing investment accounts, owner risk tolerance, board/lender restrictions.

**Process (numbered):**
1. Establish the objectives hierarchy in writing: (1) Safety of principal, (2) Liquidity, (3) Yield. Survey support: AFP 2025 Liquidity Survey reported safety as the top short-term investment objective for 61% of organizations, liquidity 35%, yield 5% (per a secondary summary; sums to 101% so treat as approximate) [U-minor]; the policy should make yield explicitly subordinate. Source: AFP press release "61 percent of organizations choose safety..." (financialprofessionals.org).
2. Measure the liquidity need: compute (a) average monthly cash operating disbursements (exclude non-cash, include debt service and tax payments), (b) the minimum-cash week from the 13-week forecast, (c) any covenant minimum liquidity, (d) peak-to-trough seasonal swing.
3. Segment cash into three tiers and size each (see table). Sizing rules are practitioner conventions [K], not regulation.

| Tier | Purpose | Sizing rule | Horizon | Eligible vehicles |
|------|---------|-------------|---------|-------------------|
| Tier 1 Operating | Pay bills, payroll, debt service | Greater of (a) 1.0-1.5 months cash disbursements, (b) 13-wk forecast trough + 20% buffer, (c) covenant minimum liquidity | 0-30 days | Operating DDAs, ICS/insured sweep, government/Treasury MMF |
| Tier 2 Reserve | Absorb shock (customer loss, late AR, seasonality) | Top up to total of Tiers 1+2 = 3 months opex (stable, diversified service co.), 4-6 months (cyclical, project-based, concentrated customers, VC-backed burn) | 1-12 months | Treasury/government MMF, T-bills <=12m, FDIC-insured CDs (laddered), reciprocal deposits |
| Tier 3 Strategic | Planned uses: M&A, capex, tax reserve, owner distributions at year end | Only cash beyond Tiers 1+2 AND earmarked or surplus; never fund with money needed inside 12 months | 12-36 months | Treasuries/agencies <=3y, high-grade CDs, (optional) IG corporates/SMA with board approval |

4. Set eligible instruments and hard limits (template numbers; adjust to client):
   - Permitted: US Treasury bills/notes; Treasury and government MMFs (SEC Rule 2a-7 funds); agency discount notes; FDIC-insured CDs within coverage; reciprocal deposit networks; (Tier 3 only) commercial paper rated at least A-1/P-1 (S&P/Moody's) and A-1+/P-1 preferred, corporates rated A-/A3 or better, <=3 years.
   - Prohibited: equities, crypto/stablecoins as treasury assets, structured notes, auction-rate securities, leveraged/inverse ETFs, derivatives except approved hedges, any instrument rated below policy minimum, private credit/real estate funds.
   - Limits: max 100% in Treasuries/government MMF; max 25-35% of total liquidity at any single bank above FDIC coverage (see 2.3); max 5% per corporate issuer, 10% per CD issuer (within FDIC coverage); max 50% of Tier 3 in any non-government sector; weighted average maturity (WAM) <=90 days total portfolio, <=12 months for Tier 2 individual positions, max single maturity 36 months (Tier 3); MMF must be Rule 2a-7 registered with minimum $1B fund assets and AAAm/Aaa-mf rating if rated.
   - Credit downgrade rule: sell/exit within 10 business days of downgrade below minimum unless CFO documents a hold decision.
5. Rule 2a-7 facts the policy must reflect (SEC 2023 MMF reform; compliance dates through Oct 2, 2024) [V/K]: WAM <=60 days, WAL <=120 days; minimum daily liquid assets 25% and weekly liquid assets 50%; institutional prime and institutional tax-exempt funds have floating NAV and a MANDATORY liquidity fee when daily net redemptions exceed 5% of net assets (redemption gates removed); government and retail MMFs keep stable $1.00 NAV; government MMFs must hold >=99.5% in cash, government securities, and repo collateralized by government securities, and are not subject to mandatory fees. Policy default: government or Treasury MMFs only for operating/reserve money; prohibit institutional prime funds unless board approves (fee/NAV-float risk). Source: SEC Release IC-34959 (July 2023).
6. Maturity ladder (Tier 2/3): build rungs matched to known outflows (quarterly estimated taxes, annual insurance premium, debt amortization, bonus payments). Example for $6M reserve: 1/6 each in 1,2,3,6,9,12-month T-bills, roll each maturity into the 12-month point (rolling ladder) or let it mature to fund the outflow. Rule: no rung may mature later than the earliest date the funds could be needed under the downside 13-week case.
7. Approval authority matrix: CFO/controller invests within policy; two-person rule (initiator + approver) for any transfer to investment account; transfers > $250K or > 10% of liquidity need CEO co-approval; any exception, new instrument class, or new counterparty goes to CEO + board/owner; annual policy re-approval by board/audit committee.
8. Counterparty/custody rules: investments held in the company's name at a custodian/broker (SIPC) or fund family; never pooled under a fintech's name without confirming beneficial ownership and the legal wrapper (see 2.3); require account control agreements if lender requires (DACA).
9. Reporting: monthly one-page scorecard (balances by tier and counterparty, % FDIC-covered, yield vs benchmark = 3-month T-bill/Treasury MMF index, WAM, upcoming maturities, policy exceptions, limit utilization). Quarterly to board. Annual review.
10. Lender/covenant overlay: check credit agreement for (a) cash dominion/blocked accounts, (b) permitted investments definition (often only Treasuries, CDs of lender, MMFs rated AAA), (c) minimum liquidity definition (does it include revolver availability? does it exclude restricted cash?). Align the IPS "permitted investments" to the credit agreement; the agreement controls.

**Decision rules:**
- If 13-week trough < Tier 1 target -> no Tier 2/3 investing; fund shortfall first (revolver, owner support).
- If revolver is drawn, do not build Tier 3: pay down revolver (see negative carry in 2.2) but retain Tier 1 + 1 month.
- If client is S-corp/LLC and will make owner tax distributions in 60 days, Tier 3 must be earmarked for them.
- Customer concentration >30% of revenue or lender covenant -> move up one band in Tier 2 sizing.

**Deliverables:** `Treasury-Policy-IPS.docx` (sections: Purpose & scope; Objectives; Authority & delegation; Cash tiers & targets; Permitted/prohibited investments; Limits table; Counterparty & custody; Bank selection & KYC; Payment controls cross-reference; Reporting; Exceptions; Review cycle; Approval signature block); `Treasury-Scorecard.xlsx`.

**Red flags:** cash >$250K at one bank with no sweep; yield-chasing (a sweep/fund yielding >50bp above T-bills without explanation); funds in "high-yield savings" via a fintech whose program banks are not disclosed; prime MMF in operating tier; cash tiers undefined so CFO cannot say what is "excess"; policy never approved by board; investing the covenant minimum liquidity in a non-qualifying account.

**Sources:** SEC IC-34959 MMF reforms (sec.gov/rules-regulations/2023/07/s7-14-22); 17 CFR 270.2a-7; AFP Liquidity Survey (financialprofessionals.org/training-resources/resources/survey-research-economic-data/Details/liquidity-survey); GFOA Investment Policy best practice (gfoa.org) and university treasury IPS templates (e.g., search "[university] investment policy statement operating funds"; many use 3 tiers: operating/liquidity/core) [K]; AFP "Treasury policy" guidance (members only).

---

### 2.2 `idle-cash-yield-optimizer`

**Purpose:** quantify the after-tax, after-risk best home for each cash tier and the dollars at stake.

**Inputs:** balances by account and yield (APY/7-day SEC yield), fund expense ratios, entity tax rate (federal+state), state of operations, revolver rate, cash needs by date.

**Formulas:**
- Simple yield (annualized) from T-bill discount: price = 100 - d x t/360; investment yield (bond-equivalent) = (100 - P)/P x 365/t. For a 13-week bill at 4.00% discount: P = 100 - 4.00 x 91/360 = 98.9889; BEY = (1.0111/98.9889) x 365/91 = 4.097%.
- MMF 7-day SEC yield is net of fees; compare net-to-net. Net spread = gross yield - expense ratio.
- State-tax-adjusted yield. States exempt interest on direct US obligations (federal statute 31 U.S.C. 3124). A fund passes the exemption through only if it holds enough direct Treasury/agency paper; thresholds vary (commonly 50% at quarter-ends in states such as CA, NY, CT; confirm per state) [K]. Repo and many agency securities do NOT qualify in many states. Funds publish a "% US government obligations / state-exempt income" table annually (fund tax information page).
  - Effective state rate for a C-corp or entity paying entity-level tax: t_s_eff = t_s x (1 - t_f) (state tax is federally deductible). For pass-through owners subject to SALT cap, deductibility is limited (OBBBA SALT cap $40,000 for 2025, +1%/yr through 2029, phased down for MAGI >$500K [K], verify) so use t_s without offset.
  - After-state-tax yield of a fund with exempt fraction p: y_net = y x [1 - t_s_eff x (1 - p)].
  - Tax-equivalent yield of a fully exempt instrument vs a fully state-taxable alternative: TEY = y_treasury / (1 - t_s_eff). Example: state 7%, C-corp federal 21%: t_s_eff = 5.53%; Treasury MMF at 4.00% => TEY = 4.00/(1-0.0553) = 4.234%. A bank deposit must pay >=4.23% to beat it; the state tax benefit is worth 23bp, or $2,300/yr per $1M. Material only above ~$1M in a >5% state; below that, rank on safety/convenience.
  - T-bills in 0% income-tax states (TX, FL, NV, WA, WY, SD, TN, NH on wages): TEY adjustment = 0; Pick highest net yield.
- Cost of carry (negative carry): carry = yield_on_cash - cost_of_borrowing. Example (illustrative, rates vary): $1M held at 3.6% while drawing a revolver at SOFR+3.00% ~ 7.3% => -3.7% => $37K/yr. Rule: if carry < -150bp and the revolver can be redrawn within 1 business day, sweep excess to pay down (maintain Tier 1 only). Check for unused-line fees (25-50bp) and minimum-draw/prepay terms.
- Earnings credit rate (ECR) on analysis accounts: net service fees offset = balance x ECR/12. Compare to moving balances to MMF and paying fees in cash: breakeven balance = monthly fees / ((MMF yield - ECR)/12).
- Cost of idle cash ("drag") = balance above Tier 1 target x (best eligible yield - actual yield). Report in $ per year.

**Process:**
1. Pull all accounts/yields (Mercury MCP `getAccounts`, `getTreasury`, `getAutoTransferRules` if client banks at Mercury; else statements).
2. Classify cash into tiers per 2.1.
3. For each tier choose vehicle by safety first, then net after-tax yield, then operational friction (T+0 vs T+1 settlement; cutoff times; wire-in/out ability).
4. Build ladder (rung table with maturity, amount, expected yield, use of funds).
5. Run alternatives table: (a) operating DDA/ECR, (b) bank sweep/reciprocal deposit, (c) fintech treasury product, (d) Treasury MMF, (e) T-bill ladder direct, (f) T-bill ETF (SGOV-type) [note: ETFs are not 2a-7 funds, price fluctuation small but nonzero; policy must permit], (g) CDs.
6. Output a recommendation with $ benefit, operational steps, and approvals required.

**Decision rules:**
- Below $250K total liquidity: single insured bank/sweep; yield optimization not worth the fee/time.
- $250K-$2M: operating bank + one government/Treasury MMF (same-day liquidity) + optional 3-6 month T-bills.
- >$2M: ladder + two banks + MMF; run state-tax math.
- Never take a yield pickup > 50bp over same-maturity T-bill for Tier 1/2 without a named reason (credit/term/liquidity).
- Compare MMF proceeds timing: government MMFs usually T+0 (cutoff ~1-3 pm ET); some sweeps are T+1; payroll funding must be pre-positioned the prior day.

**Deliverables:** one-page "Cash Yield Review" (table of accounts, yield, tier, recommended action, annual $ impact), ladder schedule, assumptions box with tax rates.

**Red flags:** advertised "APY" that includes promotional bonus; sweep programs where yield differs by balance tier and drops past a threshold; rate-chasing among neobank products that are not FDIC-insured (MMF-based programs are SEC/SIPC-regime, not FDIC); T-bills inside an IRA-like or restricted account counted as liquid; ignoring that a state-exempt claim requires direct Treasuries, not repo.

**Sources:** TreasuryDirect T-bill yield definitions (treasurydirect.gov); IRS/state revenue department guidance on US obligation interest; 31 U.S.C. 3124; fund family state-tax tables (Vanguard/Fidelity/Schwab pages).

---

### 2.3 `bank-counterparty-risk`

**Purpose:** build a post-SVB counterparty framework: know exactly what is insured, diversify, monitor bank health, define the 48-hour liquidity contingency.

**Background facts:**
- FDIC standard maximum deposit insurance amount: $250,000 per depositor, per insured bank, per ownership category (single, joint, trust, business/corporation/partnership/unincorporated association, etc.). A corporation, partnership, or unincorporated association is ONE category: all its accounts at one bank are aggregated to $250K [V/K]. Source: fdic.gov/deposit-insurance.
- SVB (March 10, 2023): about 93-94% of deposits were uninsured; failure followed a run (~$42B outflow in a day) after unrealized losses on held-to-maturity securities were disclosed. Signature Bank had roughly 90% uninsured deposits [K].
- FDIC's 2023 options report favored "targeted coverage" for business payment accounts; as of the March 2026 reporting I found, bills (Main Street Depositor Protection Act, possible $5M coverage for noninterest-bearing transaction accounts; Senate TAG-style proposals) were introduced but NOT enacted [V: ABA Banking Journal 2026/03; Semafor 3/25/26]. Do not plan around higher limits.
- Reciprocal deposit networks: IntraFi (ICS for demand/MMDA, CDARS for CDs) places funds in increments below $250K across network banks, giving multi-million insured coverage via one relationship; typically bank-offered, often "up to $150M+" per customer depending on bank [K/U]. Funds are "reciprocal" so your bank keeps the balance on its books; ICS has per-bank placement caps and may carry slightly lower rate; customer receives a single statement. Verify each placement bank list for "excluded institutions" (you can exclude banks).
- Fintech/neobank programs (verify per client; vendor-reported [U]):
  - Mercury: operates as a fintech with partner banks (Choice Financial, Evolve, Column) and offers "Mercury Vault" sweep (multi-bank FDIC through a sweep network, advertised coverage up to $5M, later expanded - verify current) and "Mercury Treasury" (investing in MMFs/Treasuries via an affiliated adviser; NOT FDIC-insured, SIPC/regime of the fund).
  - Brex: Brex Business Account FDIC-sweep via program banks (advertised multi-million coverage) and Brex Treasury (government MMF / Treasuries via Brex's broker-dealer or partner; not FDIC).
  - Rho: Rho Treasury (government MMF-based) plus partner-bank accounts.
  - Key diligence: FDIC pass-through coverage depends on recordkeeping and the account being properly titled for the benefit of customers; the FDIC's 2024 proposed rule on custodial account recordkeeping, plus the 2024 Synapse collapse where customer funds were mismatched, make "who holds my money" a real question. Always obtain: list of program banks, the sweep waterfall, how quickly funds can be withdrawn, FDIC pass-through language in the agreement, and the fintech's reconciliation attestation. [K/U]
- Money market funds are not FDIC-insured but are separate legal entities with assets held at custodian: a bank failure does not freeze fund assets (a key reason to keep Tier 2 in a government MMF at a large broker/fund family).

**Process:**
1. Build the Counterparty Map: every bank/broker/fintech, entity owning accounts, balance (ledger, average, peak), insured amount = min(balance, 250K per entity per bank) unless reciprocal/sweep, uninsured amount, account purpose, authorized signers, cash dominion status.
2. Compute metrics: uninsured exposure per bank; % of total liquidity per bank; number of independent banks; insured %; days to move funds (T+0 wire vs T+1 ACH).
3. Score each bank (quarterly; free data from FFIEC Call Reports / FDIC BankFind / Federal Reserve NIC):
   - Uninsured deposits % of total deposits (Call Report RCON, Schedule RC-O): green <30%, amber 30-50%, red >50% [K thresholds; SVB 94%].
   - CET1 ratio: well-capitalized floor 6.5% (regulatory); company policy minimum 9% (green >=10%, amber 8-10%, red <8%) [K].
   - Tier 1 leverage ratio: well-capitalized >=5%.
   - Unrealized losses on AFS+HTM securities as % of CET1 capital (i.e., "marked CET1"): amber >25%, red >50% [K]. Compute: (CET1 capital - HTM/AFS unrealized losses)/RWA = adjusted CET1.
   - Loans/deposits ratio >95%, deposit concentration in one volatile industry (crypto, venture/tech, CRE), deposit growth >30% yoy, brokered deposit reliance >20%.
   - Rating (Moody's/Fitch/KBRA if rated), CDS/equity price drop >30% in 30 days (public banks), regulatory orders (OCC/FRB/FDIC enforcement actions page).
   - Any red = reduce exposure to insured-only within 5 business days; two ambers = cap at 25% of liquidity.
4. Set limits (policy):
   - Minimum 2 banks with live operating accounts, ideally one G-SIB/large regional (>$100B assets) for deposits and one relationship/lending bank. Exposure above insurance: no more than the lesser of $5M or 25% of total liquidity at any one bank unless it is G-SIB/D-SIB or covered by reciprocal sweep or collateralized.
   - Payroll account: separate, funded T-1 from the main account, balance minimal.
   - MMF/Tier 2: 100% outside the operating bank, at a fund company or broker with SIPC coverage and excess SIPC.
   - Credit/lender bank: keep its minimum covenant cash there but not excess.
5. Contingency liquidity plan ("if the bank fails Friday"): pre-opened and KYC-complete second bank account with online wires enabled; a 5-business-day cash buffer outside the primary bank (payroll + critical vendors); standing instructions for payroll provider and tax payments (EFTPS) to switch accounts; list of customers to be notified of new remit-to; test annually. Document RTO (recovery time objective) of 1 business day.
6. Quarterly review memo to CFO/CEO; annual to board.

**Decision rules:** if uninsured balance at a single bank > $250K and the bank scores amber/red -> reduce within 5 days; if client has VC-style concentrated deposits at a tech-focused bank -> sweep or move to MMF; don't chase 10-20bp when uninsured exposure > 1 month of opex.

**Deliverables:** Counterparty map workbook with auto-scored health columns and a one-page "Bank Risk Dashboard"; contingency checklist.

**Red flags:** all cash at one bank because of lender relationship; lender requires cash dominion at a weak bank; payroll provider tied to one bank; fintech program banks undisclosed; "insured up to $X" claims where $X depends on third-party sweep that has a waiting period; treasuring "FDIC coverage per account" (it is per depositor per category).

**Sources:** fdic.gov/deposit-insurance; FDIC "Options for Deposit Insurance Reform" (May 2023); FFIEC CDR / FDIC BankFind (banks.data.fdic.gov); IntraFi (intrafi.com); Federal Reserve "Review of the Federal Reserve's Supervision and Regulation of Silicon Valley Bank" (April 2023); ABA Banking Journal Mar 2026; Semafor 3/25/26 (deposit insurance bills).

---

### 2.4 `payment-fraud-controls`

**Purpose:** reduce BEC/ACH/wire/check fraud loss probability and impact via layered controls; incident playbook.

**Fraud stats (cite in board materials):**
- FBI IC3 2024 Internet Crime Report (published Apr 2025): total reported losses $16.6B (+33% vs 2023); BEC: 21,442 complaints, ~$2.77B losses (2023: ~$2.9B); investment fraud $6.57B [V via Axios/Infosecurity; primary PDF ic3.gov/AnnualReport/Reports/2024_IC3Report.pdf not opened]. IC3's 2025 report (released ~Apr 2026) was not located this session [U] - update before use.
- AFP 2025 Payments Fraud and Control Survey (data for 2024): 79% of organizations experienced attempted or actual payments fraud; checks the most-targeted method (63%); wires most targeted by BEC (63%). AFP 2026 survey (data for 2025, 465 treasury practitioners, Jan 2026): 76% experienced fraud; checks 58%, ACH debits 30%, wires 25%; 74% affected by BEC (up from 63% in 2024) [V via web search of AFP press releases/Truist highlights; full report member-only].
- Nacha/IC3 cumulative BEC: ~$8.5B lost over three years (Nacha citing IC3, Apr 2025) [V].

**Control stack (design checklist, ordered by value):**
1. Vendor/payee master-data change control (stops most BEC): any change to bank details requires out-of-band callback to a pre-existing phone number (not from the email), documented by someone other than the requester; 24-48 hour hold on first payment to new/changed bank details for payments > $5K; vendor master changes have maker-checker (AP clerk cannot approve own change); quarterly vendor-master review.
2. Dual approval on money out: wires/ACH batch creation vs release by different users; thresholds example (adjust to size): < $10K 1 approver; $10K-$100K 2 approvers; > $100K 2 approvers including CFO/owner; any international wire or new beneficiary needs 2 approvers regardless of amount; daily limits per user and per account at the bank.
3. Positive pay (checks): issue file uploaded daily; payee positive pay for checks over $1K; exceptions reviewed by 10 am same-day (decision window is typically same-day). Reverse positive pay if bank doesn't offer payee match. Convert to ACH/virtual card where possible (checks are the most-targeted method).
4. ACH debit controls: ACH debit block on all accounts except one designated collection/debit account with debit filter (allow-list by Company ID/ODFI); disable ACH credits-originated by default for users without need; use ACH "positive pay" and return-code monitoring; unauthorized corporate (CCD) debits must be returned within 2 banking days (Nacha rule for non-consumer unauthorized returns - R29) - so reconcile daily [K].
5. Online banking hygiene: hardware/app MFA for all users; unique credentials; dedicated payment device or browser profile; IP allow-listing where supported; removal of ex-employees same day; quarterly user entitlement review; alerts on new payee, limit change, user addition.
6. Segregation of duties: person who sets up vendors does not pay; person who reconciles bank does not initiate payments.
7. Invoice fraud: 3-way match; vendor domain look-alike checks; "urgent CEO wire" policy: no wire on email/SMS/Slack authorization alone; executives' own requests also verified by phone.
8. Daily bank reconciliation / positive review of cleared items (ties to cash reconciliation skill); alert thresholds for transactions >$X.
9. Insurance backstop: crime/social-engineering coverage and cyber (see 2.18); note policy conditions often require callback verification as a condition of coverage - ensure the control exists or coverage is void.
10. Training: quarterly phishing simulation; annual targeted training for AP/Finance; 5-question "BEC test" posted.

**Incident playbook (BEC wire sent):** within 1 hour: call bank wire dept and request recall/SWIFT gpi recall; file IC3 complaint and request FBI Financial Fraud Kill Chain (works for international wires >$50K sent within ~72 hours; IC3 cites ~66% recovery for FFKC cases in some reports) [U]; notify cyber/crime carriers within carrier notice window (often 30 days or "as soon as practicable"); preserve email headers; reset credentials; notify counsel; for ACH: ODFI recall via Nacha rules only for limited reversal reasons (wrong amount, duplicate, wrong account) - fraud-based recall not guaranteed.

**Deliverable:** Payment Control Matrix (control, owner, frequency, test evidence, gap status), scored maturity (0-3) per control; bank configuration checklist; 1-page incident runbook.

**Red flags:** bank-detail change accepted by email; check stock unlocked; ACH debit permitted on main operating account; single user with create+release; "approvers" using shared credentials; no daily positive pay review; vendor emails from free domains.

**Sources:** IC3 2024 report (ic3.gov); AFP Payments Fraud and Control Survey 2025/2026 (financialprofessionals.org/training-resources/resources/survey-research-economic-data/details/payments-fraud); Nacha Operating Rules (nacha.org); FBI IC3 Recovery Asset Team/FFKC description (ic3.gov PSA).

---

### 2.5 `debt-financing-selector`

**Purpose:** match need (working capital, growth capex, acquisition, refinancing, bridge) to instrument; normalize offers to all-in cost; identify terms to negotiate.

**Instrument cheat-sheet (typical LMM ranges; rates move - show as spread to SOFR/Prime) [K unless marked]:**

| Instrument | Sizing | Pricing | Term | Key covenants/terms | Best for |
|------------|--------|--------|------|---------------------|----------|
| Cash-flow revolver (bank) | 0.5-1.0x EBITDA or 10-25% of revenue; borrowing base optional | SOFR+2.25-4.0% (or Prime-based); unused fee 0.25-0.50% | 1-3 yrs, annual renewal or 3-yr | Leverage, FCCR/DSCR, clean-up period (30 days/yr sometimes), BBC if asset based | Seasonality, timing gaps |
| ABL revolver | Borrowing base: 80-90% eligible AR; inventory 50-65% of cost or 85% of NOLV (see 2.6) | SOFR+2.0-3.5% bank ABL; non-bank/finance co 5-10% above; plus 0.25-0.5% unused; field exam fees $1-2K/day | 2-5 yrs | Springing FCCR 1.0x when availability < 10-12.5% of line; dominion of funds; monthly/weekly BBC | Asset-heavy, fast growth, thin earnings |
| Senior term loan (bank) | 2.0-3.0x EBITDA senior (bank) | SOFR+2.5-4.5% | 5-7 yrs, 10-25 yr amortization (real estate) | Leverage <=3.0x, FCCR >=1.15-1.25x, capex limit, distributions limit | Equipment, buyouts, refinancing |
| Unitranche/non-bank | 3.0-5.0x total | SOFR+5.5-8.0%, OID 1-3%, call protection 102/101 | 5-6 yrs | Maintenance covenants looser (30-40% cushion), financial reporting heavier | Sponsor/larger LMM deals |
| Mezzanine/sub debt | 1.0-2.0x layered above senior to 4.5-5.0x total | 12-16% (cash 8-12% + PIK 2-4%), plus warrants/equity kicker | 5-7 yrs bullet | Intercreditor/subordination | Acquisition gaps |
| SBA 7(a) | Max $5M; guarantee 85% (<= $150K) / 75% (> $150K) [K] | Variable: Prime + up to 3.0% for loans > $350K; Prime+4.5% $250-350K; +6.0% $50-250K; +6.5% <=$50K (max spreads) [K] | up to 10 yrs (working capital/equipment), 25 yrs (real estate) | 100% owner guarantee for 20%+ owners; life insurance assignment; min DSCR 1.15x (SOP 50 10 8), SBSS 165+ for small loans; equity injection 10% for startups/change of ownership [V partly] | Acquisitions, owner-occupied RE, equipment, working capital for qualifying small businesses |
| SBA 504 | Typically 50% bank first lien / 40% CDC (SBA debenture, fixed rate) / 10% borrower (+5% for special-purpose property, +5% for new business) | CDC debenture fixed ~ 10-yr Treasury + spread; bank portion market | 10/20/25 yr | Owner-occupied RE and long-lived equipment; job-creation/public-policy goals; $5M/$5.5M debenture historically | Real estate and heavy equipment |
| Venture debt | 20-35% of last equity round or 3-6 months burn | Prime + 2-6% (floor), 9-14% all-in; warrants 5-15% coverage (of loan amount) at last-round price; end-of-term fee 4-8% of principal | 36-48 months with 6-12 months interest-only | MAC clause, investor-abandonment clause, minimum cash (often 1-3 months burn or 3x monthly debt service), performance-to-plan covenants, negative pledge on IP, reporting | VC-backed, pre-profit |
| Revenue-based financing (RBF) | 1-3 months revenue or 4-8% of ARR | Factor 1.08-1.5x repaid via 2-10% of monthly revenue, effective APR 15-80%+ | 6-24 months | Daily/weekly sweeps from receipts; sometimes UCC lien and personal guarantee; cross-default | Recurring-revenue or e-comm bridge, avoid dilution |
| Equipment finance / leases | 80-100% of hard cost | Fixed ~ 5-yr Treasury/swap + 2.5-5% | 3-7 yrs | Purchase-money security interest on equipment only; $1 buyout vs FMV buyout; Section 179/bonus tax benefit | Machinery, vehicles, medical |
| Seller note | 10-30% of purchase price | 5-8%, often subordinated, standstill | 3-7 yrs | Offset rights for indemnity | M&A |

SBA program details to confirm at use time: SBA SOP 50 10 8 effective June 1, 2025 (restored 10% equity injection for startups and changes of ownership; required 100% US citizen/LPR ownership of businesses; procedural notice 5000-872764 (Sept 30, 2025) eased equity injection for certain business-expansion transactions); SOP 50 10 8.1 effective Oct 1, 2026 reportedly raises DSCR for most change-of-ownership deals from 1.15x to 1.25x and addresses equity injection - sources conflict, read the SOP text [V partial: web search results from SBA news releases 25-45, 26-52, 26-69, Procedural Notice 5000-872764, NAGGL, Piliero Mazza]. SBA announced a combined 7(a)+504 cumulative limit of $10M (7(a) up to $5M then 504 up to $5M) effective July 4, 2026 (SBA news release 26-52 / 26-69; policy notice 5000-879058) [V]. FY2026 guarantee/upfront fee schedule and annual service fees: sources conflict (reinstated 504 fees for non-manufacturers; manufacturers waived) [U] - pull the SBA fee notice for the fiscal year in which the loan is approved.

**Process:**
1. Define the need: amount, use of proceeds, expected payback source, timing; run base/downside cash flow (13-week + 24-month).
2. Capacity test: Debt/EBITDA (total and senior), DSCR = cash flow available / (interest + scheduled principal), liquidity after funding. Rule of thumb: pro-forma total leverage <=3.5x for bank markets (<=4.5x with non-bank), DSCR >=1.25x at base and >=1.0x at 20% EBITDA haircut.
3. Match tenor to asset life (match principle): working-capital -> revolver; equipment -> equipment loan/lease over useful life; real estate -> 504/CRE term loan; growth/acquisition -> term loan or unitranche; no debt financing for recurring operating losses unless bridge to defined event.
4. Solicit 3-5 term sheets (relationship bank, regional bank, SBA preferred lender, non-bank). Use a standard term-sheet comparison matrix: amount, rate formula, floors, fees (origination, closing, unused, exit, prepayment), collateral, guarantees, covenants (definitions!), reporting, restricted payments, cash dominion, MAC/MAE, events of default, cure rights, cross-default, change-of-control, key-person, amendment fees, assignment, legal costs.
5. Compute all-in annual cost = (interest + fees amortized over expected life + warrant value + monitoring fees)/average drawn. Venture debt IRR: include end-of-term fee and warrant coverage valued at Black-Scholes or 1-3% of loan; RBF: effective APR = (factor - 1)/(avg life in years) with avg life from sweep schedule (e.g., 1.25x repaid evenly over 9 months => avg life 4.5 months = 0.375 yr => APR ~ 67%).
6. Negotiate: covenant cushion >= 25-30% to base case; add equity cure (2 in any 4 quarters; 5 life of loan), add-backs list for EBITDA (non-recurring, owner comp normalization, transaction costs capped at 10-15% EBITDA), cash netting for leverage test, MAE definition limited to "material adverse effect on ability to repay", no cross-default to subordinated debt below $X threshold, restricted payment basket for S-corp/LLC tax distributions (customary: unlimited tax distributions), permitted acquisitions basket, annual capex basket with carry-forward, 30-day clean-up period for revolver, no prepayment penalty after year 1-2 (step-down 3/2/1), floating rate floor 0%, accordion.
7. Closing checklist: corporate authority, UCC/lien search, perfection (control agreements DACA for deposits), insurance endorsements (lender loss payee/additional insured), landlord waivers, opinion, KYC/beneficial-ownership, payoff letters, subordination/intercreditor, flood certs, environmental (RE), appraisal/field exam.
8. Post-closing: load covenants into tracker (2.7), reporting calendar (2.8).

**Decision rules:** do not accept personal guarantees from non-controlling owners; SBA requires 20%+ owners; try to limit guarantees with burn-off after 24 months of covenant compliance; avoid cross-collateralization of unrelated entities in a holdco without consolidated-group modeling; avoid financing that requires blanket dominion if excess availability is plentiful; prefer lender whose covenant package is "incurrence" vs "maintenance" for non-bank.

**Red flags:** MAC clause allowing lender to call line at discretion; investor-abandonment clauses; rate floors above market; confession of judgment; daily ACH sweeps from RBF in addition to bank dominion; stacking RBFs ("loan stacking" defaults); cross-defaults across affiliates; success fees on revolvers; prepayment fee on refinancing at change of control.

**Sources:** SBA SOP 50 10 8 / 8.1 (sba.gov/document/sop-50-10); SBA news releases (sba.gov/sba-newsroom); NAGGL SOP summaries; practitioner terms from Silicon Valley Bank/Hercules/Trinity venture debt term-sheet explainers and Cooley GO / Fenwick term-sheet guides [K]; LSTA/ABL Advisor for ABL terms.

---

### 2.6 `abl-borrowing-base`

**Purpose:** compute and sanity-check the borrowing base certificate (BBC); prevent overadvance and eligibility surprises; field-exam readiness.

**Inputs:** AR aging (by invoice, with invoice date, due date, customer, country, terms), inventory perpetual by category (raw/WIP/finished) and cost, NOLV appraisal %, credit memos, contra/AP-by-customer, deferred revenue/ progress billings, loan agreement eligibility definitions, outstanding revolver + LCs, reserves list.

**Formula:**
Borrowing Base = (Advance% x Eligible AR) + (min[Inv advance% x Eligible Inventory at lower of cost or market; 85% x NOLV% x Eligible Inventory]) - Reserves, capped by the inventory sublimit.
Availability = min(Commitment, Borrowing Base) - Revolver outstanding - LC exposure - (minimum availability block if any).

**Standard eligibility exclusions (AR) [K]:** invoices > 90 days from invoice date or > 60 days past due; cross-aging (if >50% (sometimes 25%) of a debtor's balance is ineligible, entire debtor ineligible); concentration over 20-25% of eligible AR per debtor (excess ineligible; investment-grade debtors up to 30-50%); contra/offset accounts (customer also a vendor - net AP); affiliate/employee; foreign (unless insured/LC); government (Assignment of Claims Act); bill-and-hold, progress billings, retainage, consigned; credit-impaired/bankrupt debtors; disputed/credit memos pending; finance-charge invoices; non-qualifying currency.
**Inventory eligibility:** exclude WIP (often), obsolete/slow-moving (> 12 months no sales), in-transit (unless documented), consigned, damaged, third-party warehouses without bailee waivers, packaging/supplies; advance rate 50-65% of cost or 85% of NOLV (whichever lower); inventory sublimit often 50% of borrowing base or fixed $ amount.
**Reserves:** dilution reserve if dilution (credits, discounts, returns/ gross sales) > 5% (reserve = excess dilution points, or reduce AR advance rate by 1% per 1% over 5%); rent reserve (3 months for off-site locations without landlord waiver), priority payables (payroll taxes, PACA/PASA), bank-product reserve (swap exposure, cards, ACH), customs/duties.

**Process (monthly or weekly if availability tight):**
1. Tie AR aging to GL AR control; tie inventory sub-ledger to GL. Exceptions list.
2. Compute ineligibles by category from the lender definitions (not generic); keep the definition table in the model.
3. Compute dilution trailing 12 months/ 3 months; compare to 5% trigger.
4. Roll forward collateral: beginning eligible + sales - collections - credits +/- adjustments = ending; ties to aging.
5. Calculate availability, excess availability %, and compare to springing-covenant trigger (e.g., availability < max(10% of line cap, $X)).
6. Submit BBC with signed officer certificate; deliver the AR aging, AP aging, inventory report, and cash/collection reports; record results in the tracker; project availability for next 13 weeks (link to cash-flow model).
7. Field exam prep: annual (semiannual if availability <20% or watch-list), 1-3 weeks on-site. Be ready with: reconciled AR roll-forward, dilution analysis, credit memo log, cut-off tests, customer concentration/credit insurance, inventory count/cycle count results, NOLV appraisal (annual, sometimes twice), lender-approved inventory categories, AP aging and stretch analysis, tax filings/payroll tax compliance proof.

**Worked example:** Eligible AR $4.0M x 85% = $3.40M; eligible inventory $3.0M x min(60% x cost, 85% x 70% NOLV = 59.5%) = $1.785M (sublimit $2.0M OK); reserves $0.20M (rent $0.12M, dilution $0.08M). BB = $4.985M. Commitment $6.0M => cap at $4.985M. Revolver $3.5M + LCs $0.25M => availability $1.235M = 24.8% of BB. Springing FCCR (1.0x) triggers if availability < $0.6M.

**Red flags:** ineligibles shrinking without explanation; sudden increase in AR > 60 days; large credits after quarter-end (dilution); customer concentration >25%; inventory build with sales decline; BBC late; revolver at max availability for >60 days (liquidity trap).

**Sources:** SVB/Wells ABL guides; Commercial Finance Association (CFA) and Secured Finance Network (SFNet) ABL primer; typical credit agreement definitions [K]; bankruptcy/UCC Art. 9 for PACA [K].

---

### 2.7 `covenant-design-and-compliance`

**Purpose:** (a) negotiate definitions/levels; (b) compute tests each quarter with forecasts; (c) detect breach 2-3 quarters ahead; (d) manage waiver/cure.

**Formulas (always use the credit agreement's definitions; these are the common forms) [K]:**
- DSCR (bank/SBA) = (Net income + D&A + interest expense + non-cash charges - unfinanced capex - cash taxes - distributions [if defined]) / (cash interest + scheduled principal payments). Common minimum 1.15-1.25x (SBA 7(a) acquisitions 1.15x; SOP 50 10 8.1 reportedly 1.25x for change of ownership [U]).
- FCCR = (EBITDA - unfinanced capex - cash taxes - distributions) / (cash interest + scheduled principal [+ capital lease payments + rent in some versions]). Minimum 1.10-1.25x; ABL springing at 1.0x.
- EBITDA (covenant) = Net income + interest + taxes + D&A + permitted add-backs (non-cash comp, transaction costs, extraordinary/non-recurring items capped at 10-15% of EBITDA, run-rate synergies capped 15-25% with 12-18 month look-forward) - income from extraordinary items; Pro-forma for acquisitions/dispositions.
- Senior (secured) leverage = (First-lien debt incl. capital leases and drawn revolver, net of unrestricted cash up to cap) / TTM EBITDA; common maximum 2.5-3.5x in bank deals, stepping down 0.25x annually.
- Total leverage = total funded debt (incl. sub debt, seller notes, earnouts if debt-like) / TTM EBITDA; common maximum 3.5-4.5x (LMM bank) and 4.5-5.5x (non-bank/sponsor); cushion typically set 25-35% below sponsor model EBITDA.
- Interest coverage = EBITDA / cash interest; minimum 2.0-3.0x.
- Minimum liquidity = unrestricted cash + undrawn availability; typical floors: $500K-$2M or 1-3 months operating expense; venture debt: minimum cash 1-3x monthly debt service or 3-6 months burn.
- Tangible net worth / equity covenants; capex limits (e.g., not more than 110% of budget); distributions (S-corp tax distributions allowed + other only if pro forma FCCR >= 1.25x and no default) [K].
- Borrowing base availability (springing) per 2.6.

**Headroom math (include in every test):**
- Compliance Headroom % = (Actual - Required)/Actual for minimum tests; (Required - Actual)/Required for maximum tests; "EBITDA cushion" = 1 - (EBITDA at breach / current EBITDA).
- Example (all $M): EBITDA 4.0; unfinanced capex 0.5; cash taxes 0.3; distributions 0.4; cash interest 0.6; scheduled principal 0.8 => FCCR = (4.0-0.5-0.3-0.4)/1.4 = 2.00x. Required 1.25x => breakeven numerator 1.75 => EBITDA 2.95 => cushion 26%. Total debt 12.0 => 3.0x vs 3.75x max: breakeven EBITDA = 12/3.75 = 3.20 => cushion 20%. Binding test = leverage (20%).
- Cushion rules: at closing >= 25% for each ratio vs lender case; flag "yellow" at < 15%, "red" at < 8% or if a 13-week/4-quarter forecast crosses the line in any quarter.

**Quarterly process:**
1. Calendar: month-end close by BD10; covenant calc by BD15; CFO review; compliance certificate by lender deadline (commonly 30 days after month-end for monthly financials, 45 days quarter-end, 90-120 days audited annuals). Put dates on the tracker with T-10 days alerts.
2. Prepare "Covenant Calculation Workbook": GL-tied trial balance -> adjustments (add-backs, pro forma) -> TTM roll (4 quarters) -> ratio tests -> comparison to agreement section references. Every add-back must reference the agreement definition and have support.
3. Compliance certificate content: financial statements attached (GAAP or tax-basis per agreement, consistency statement), computations with schedule, statement that no Default/Event of Default exists (or description and steps), list of subsidiaries changes, litigation notice, insurance confirmation, material contracts, officer signature (CFO or CEO as defined), date.
4. Forward test: run base/downside/severe-downside through 4 quarters (13-week for liquidity); identify first quarter with cushion <10% => trigger "covenant watch".
5. Early-warning response ladder: Watch (cushion 10-15%) -> pre-emptive actions (reduce capex/distributions, accelerate collections, defer hires; talk to lender informally); Alert (<8% or forecast breach in <=2 quarters) -> engage lender 60-90 days before breach with a reset proposal/waiver, 3-year plan, 13-week cash; Breach -> notice within agreement's time (often 5 business days of knowledge), evaluate equity cure (if allowed; amount counted as EBITDA, cap not >= amount needed, no more than 2 consecutive/4 total), request waiver (fee 10-50 bps + legal), amendment (reset levels with margin step-up 25-100 bps).
6. Cross-default mapping: list all agreements (loans, leases, swaps, SBA, supplier credit, earnouts) and whether covenant default triggers others; separate tab.

**Decision rules:** breaching a covenant often changes debt classification under ASC 470-10-45: if debt is callable at balance sheet date due to breach and no waiver > 12 months, classify as current unless waiver obtained meeting ASC 470-10-45-11 (lender waives for > 1 year or it's probable the breach will be cured within a grace period) [K]; going-concern evaluation under ASC 205-40 within one year of issuance. Always quantify with auditor early (see audit-related skill).

**Deliverables:** `Covenant-Compliance-Workbook.xlsx` (definition table, TTM calc, ratio tests, headroom, forward scenarios), `Compliance-Certificate-draft.docx`, one-page Covenant Dashboard (traffic lights), alerts calendar.

**Red flags:** using management EBITDA instead of covenant EBITDA; ignoring pro-forma acquisition adjustments; counting disallowed add-backs; leverage tests on gross debt when agreement allows netting (and vice versa); equity cure not planned; covenant "reset" step-downs not modeled; missing the deadline for the certificate (itself a default in many agreements); covenant tested on consolidated entity while the borrower is a subsidiary.

**Sources:** Credit agreement definitions; LSTA model credit agreement provisions; ASC 470-10-45; ASC 205-40; Fundamentals from commercial-bank policy manuals (OCC Comptroller's Handbook "Loan Portfolio Management", "Commercial Loans") [K].

---

### 2.8 `lender-reporting-package`

**Purpose:** produce a consistent lender package that earns trust and cheaper terms; manage refinancing triggers.

**Package contents (monthly unless noted):**
1. Cover memo (1 page): headline metrics vs budget and prior year, covenant status, liquidity, key events, outlook for next quarter, asks.
2. Financial statements: income statement, balance sheet, cash flow (indirect), with prior month/YTD/PY comparisons; consolidated + by-entity if multi-entity.
3. AR aging, AP aging (with stretch >60 days), inventory report, backlog/bookings (if relevant), customer concentration top 10.
4. Compliance certificate (quarterly/annual) and covenant workbook (see 2.7).
5. Borrowing base certificate (monthly/weekly) if ABL (2.6).
6. 13-week cash forecast (from cash model) when availability < threshold; plus 12-month rolling forecast quarterly; annual budget within 30-45 days before fiscal year.
7. Debt schedule and amortization table; interest rate swap/cap schedule; sources/uses vs plan (acquisitions).
8. Insurance certificates (annual), tax returns (annual, within 30 days of filing), personal financial statements of guarantors (annual), annual CPA-reviewed or audited statements (within 90-120 days).
9. Management call (quarterly, 30-45 min): agenda = results, variance explanations, covenant, pipeline, capex, risks, asks.

**Calendar template:** BD10 close; BD15 package draft; BD18 CFO/CEO review; BD20 delivery (earlier than contractual deadline by >= 5 days). Tracker with owner, due date, delivered date, lender confirmation.

**Refinancing triggers (monitor monthly):**
- Maturity < 12-18 months (start process 9-12 months before maturity; ASC 470 current classification at 12 months).
- Total leverage fell >= 0.5x below closing level for 2 quarters -> repricing/step-down.
- Pricing grid: margin step-down thresholds (if leverage < X, margin -25bp) - confirm lender applies automatically.
- Covenant cushion <15% or amendment fee costs > 12 months of refinancing savings.
- Market spread tightening > 50bp vs. current margin; or incumbent lender moves to non-relationship (watch list).
- Business events: acquisition, major capex, ownership change (change-of-control default), SBA loan eligible for refinance with conventional (compare prepay penalty: SBA 7(a) prepay fee 5/3/1% in first three years on loans >=15-year term) [K].
- Breakeven analysis: NPV of savings (rate savings x balance x years) vs (prepayment penalty + swap breakage + new fees + legal); refinance if payback < 18 months.

**Red flags:** surprises first discovered by lender; late/amended statements; unexplained add-backs; reporting on a different basis (GAAP vs tax) than the agreement; unreconciled intercompany; QoE-style adjustments not documented.

---

### 2.9 `interest-rate-hedging`

**Purpose:** decide whether and how to fix/cap floating-rate debt; document for hedge accounting where valuable.

**Instruments:**
- Pay-fixed/receive-SOFR interest rate swap: converts floating term loan to fixed. Bank usually bundles with loan (swap with lender, cross-collateralized, no separate margin posting but credit-line usage). Market quote = swap rate + credit spread (typically 25-75bp credit/ credit charge embedded). Termination = mark-to-market payable/receivable (can be large if rates fall).
- Cap: buy upper-limit strike; upfront premium (paid at inception; cost ~ 1-3% of notional for 2-3 year, 100-200bp OTM caps in normal vol - illustrative [K]); no termination liability; retains downside rate benefit.
- Collar: buy cap/sell floor; zero-cost possible but gives up lower rates.
- Fixed-rate term loan as alternative (bank prices embedded).

**Decision framework (numbers):**
1. Quantify exposure: floating debt x 100bp = annual interest sensitivity (e.g., $10M => $100K per 100bp). Compare to EBITDA and FCCR: hedge if +200bp shock reduces FCCR below covenant minimum or consumes >10% of EBITDA.
2. Target hedge ratio: 50-75% of floating term debt for 3-5 years (hedge less than final maturity if prepayment likely; match amortization schedule with amortizing notional).
3. Choose swap if: (a) rates in forward curve are at/below implied cost you can tolerate; (b) amortization certain; (c) lender relationship benefits; Choose cap if: prepayment/exit probability >50% in 2-3 yrs, or upside flexibility valued.
4. Compare "break-even": swap fixed rate vs forward curve average; pay swap if you believe rates won't decline > 75bp; note swaps are not a bet on direction - justify via risk reduction.
5. Document: ISDA Master with Schedule (or lender's loan-agreement-embedded hedge terms), credit support (none or within loan collateral), legal entity, board resolution authorizing hedging (see policy), designation memo.

**ASC 815 for private companies (simplified hedge accounting):** ASU 2014-03 (codified at ASC 815-20-25-131 to -25-139) permits private companies to use the "simplified hedge accounting approach" for a receive-variable, pay-fixed interest rate swap that hedges variable-rate borrowing if criteria met: (a) swap and debt have same terms (notional, index, reset/pay dates, maturity), swap fair value at inception ~zero (or if not, reasonable), (b) debt and swap settled in same period, (c) the entity is not a public business entity, (d) hedge documentation completed by the date annual financial statements are available to be issued (ASU 2017-12 extends timing for qualitative effectiveness assessment for non-public entities: initial quantitative test deferred to when the next interim/annual statements are available) [K]. Benefits: avoid ineffectiveness; swap measured at settlement value (can ignore nonperformance risk) and reported in OCI; effectively fixed interest expense. If criteria not met, either use shortcut method if still allowed (not for private companies after ASU 2014-03? actually shortcut remains but with strict criteria) [U] or mark-to-market through earnings (volatile) [U]. Check current ASC text.
Tax: hedge identification (Treas. Reg. 1.1221-2) same-day identification for ordinary treatment [K].
6. Monitor: monthly MTM from bank, covenant impact (swap breakage in leverage definition? usually excluded), quarterly hedge effectiveness memo (if not simplified), counterparty credit.

**Red flags:** swap with notional > outstanding debt after prepayment (over-hedge => speculative, MTM P&L); breakage costs not disclosed in term sheet; swap cross-default and cross-collateral into revolver; hedge accounting designation after the deadline (defaulted to MTM); mismatched index (Term SOFR vs. daily simple SOFR) breaking simplified approach.

**Sources:** FASB ASC 815-20-25-131 to -139; ASU 2014-03, ASU 2017-12; ISDA docs; Treas. Reg. 1.1221-2; CME/ARRC SOFR conventions.

---

### 2.10 `equity-fundraising-playbook`

**Purpose:** run the finance side of a raise (priced round, convertible, minority growth equity, family office, PIPE-like for private co).

**Readiness checklist (T-minus 90 days):**
- Financials: 3 years GAAP (or at least accrual-basis, reviewed/audited) + monthly TTM, QoE-lite for >$10M raise, revenue and margin by customer/product, ARR/MRR bridge (SaaS), cohort retention (logo and net dollar), CAC payback, burn multiple (net burn / net new ARR), runway.
- Model: 3-statement, 5-year, driver-based, scenarios (base/upside/downside), unit economics, use-of-funds with milestones/runway-to-next-round (target 18-24 months of runway post-close).
- Legal/cap: cap table reconciled to stock ledger (Carta/Pulley/Excel), board consents, option grants and 409A, IP assignment (PIIAs), entity docs, litigation/contingencies, tax filings.
- Data room structure (numbered folders): 01 Corporate; 02 Cap table & securities (stock ledger, SAFEs/notes, option plan, 409A); 03 Financial (audited/reviewed statements, monthly P&L/BS/CF, budgets, forecast, KPI pack, AR/AP agings, debt schedule); 04 Tax; 05 Commercial (top-20 customer contracts, pricing, pipeline); 06 Product/IP (patents, open-source scan, security audits SOC 2); 07 HR (org chart, comp, employment agreements, benefits, contractor classification); 08 Legal (litigation, insurance, leases, regulatory); 09 Debt & liens; 10 Data/security/privacy; 11 Investor materials (deck, memo). Use permissioned viewers (Carta Data Room, Dropbox, DocSend); watermark; Q&A log; maintain index with last-updated dates.

**Process:**
1. Define raise: amount = (plan burn x months to next milestone) + 20-25% buffer; instrument; target valuation reasoning; use-of-funds.
2. Prepare materials: deck (12-15 slides), 1-page financial summary, model, data room, reference list.
3. Build target list 40-60 investors; staged outreach; CRM tracker (stage, last contact, next step, indicated interest, diligence status); target 20-30 first meetings, 8-12 second meetings, 3-5 term sheets (VC conversion rates ~ 1-3% of outreach to term sheet [K]).
4. Run the process in a compressed 4-8 week window; create competitive tension; set deadline for term sheet.
5. Evaluate term sheets (2.12), select lead, negotiate; sign with no-shop (30-45 days).
6. Confirmatory diligence: respond to requests within 24-48 hours; maintain Q&A log; disclosure schedule.
7. Closing: definitive docs (NVCA model documents: SPA, Certificate of Incorporation, Investors' Rights Agreement, Voting Agreement, ROFR/Co-Sale, Management Rights letter; free at nvca.org), closing checklist, wire instructions verification (callback), funds flow memo, post-closing: update cap table, issue stock certificates/ledger, file Form D within 15 days of first sale (Reg D 506(b)/(c)) and state blue-sky notices, new 409A within weeks, adopt pool increase, update insurance (D&O), board package cadence.
8. Post-close investor reporting: monthly (early-stage/VC) or quarterly (LMM/growth) update: headline, KPIs vs plan (revenue, ARR, gross margin, burn, runway, headcount), cash balance, wins, misses, asks, next quarter priorities, hiring plan; send by BD10-15 after close; one page + dashboard; yearly annual meeting and audited financials within 120-180 days. Template sections: TL;DR / Metrics table / Highlights / Lowlights / Asks (specific intros) / Runway.
9. Alternatives for LMM: minority growth equity from family offices/PE (20-40% stake, preferred with 1.0x participating or 8-12% PIK), preferred equity (10-14% coupon, redemption), mezz (see 2.5), employee stock/ESOP; note S-corp limitation: only one class of stock - preferred equity, SAFEs, and certain convertible notes can terminate S status (Treas. Reg. 1.1361-1(l)); consider conversion to LLC/C-corp or use debt-like structures [K].
10. Securities-law hygiene: general solicitation only under 506(c) with verified accredited investors; Rule 506(b) 35 non-accredited limit; bad-actor questionnaires; no promises of returns.

**Metrics/benchmarks:** runway targets 18-24 months; seed round dilution 15-25%, Series A 18-25% (Carta data, Q-by-Q; verify current) [U]; pool 10-15% post-money at Series A; investor update response; time to close 60-120 days.

**Red flags:** cap table errors; unissued promised equity; messy 409A; investor can't verify financials; revenue recognition inconsistent (cash vs accrual); unsupported ARR; hidden liabilities; "SAFE stacking" with different caps; a data room that is empty at term sheet.

**Sources:** NVCA model legal documents (nvca.org/model-legal-documents); SEC Form D & Reg D (sec.gov); Y Combinator SAFE docs (ycombinator.com/documents); Carta State of Private Markets reports (carta.com/data); investor-update templates (First Round Review; Sequoia; Mostly Metrics for CFO KPIs).

---

### 2.11 `cap-table-safe-dilution-modeling`

**Purpose:** compute conversions, dilution, ownership post-round; model scenarios; flag 409A/QSBS interplay.

**Inputs:** fully diluted share count by class, option pool (granted, available), SAFEs/notes (amount, cap, discount, MFN, pre/post-money, interest, dates), new round (pre-money, raise, pool top-up target %), strike prices, vesting.

**Formulas:**
- Pre-money vs post-money: Post = Pre + New money. Price per share = Pre-money / pre-money fully diluted shares (including any pool increase to be created pre-closing: the "option pool shuffle" - pool top-up shares sit in pre-money, diluting existing holders, not new investors).
- New investor ownership = New money / Post-money.
- Post-money SAFE (YC standard since 2018): ownership = Purchase amount / Post-money valuation cap, measured before the priced round and including all converting SAFEs (so SAFE dilution is borne by founders/pre-existing holders, not other SAFEs). Conversion price = Post-money cap / Company Capitalization (includes issued shares, options/promised options, unissued pool, and all converting SAFEs/notes). SAFE shares = purchase / min(cap price, discount price, [MFN]).
- Pre-money SAFE (old): conversion price = cap / pre-money capitalization (excludes the SAFE shares themselves) => stacked SAFEs dilute each other; harder to model.
- Convertible note: shares = (principal + accrued interest)/conversion price; conversion price = min(cap price, price x (1 - discount)). Interest simple 4-8% typical; maturity 18-24 months; discount 15-25%.
- Dilution = 1 - (old shares / new total shares) or for a holder: new % = old shares/(new total).

**Worked example (verify in spreadsheet):** Existing FD shares 8,000,000 (founders+pool). $1M post-money SAFE at $10M cap => SAFE ownership 10% of pre-round capitalization => SAFE shares = 8,000,000 x 0.10/0.90 = 888,889; price $1.125. Series A: $5M at $20M pre-money, pool top-up 1,000,000 shares in pre-money. Pre-money FD = 8,000,000 + 888,889 + 1,000,000 = 9,888,889; price = $20M/9,888,889 = $2.0225; new shares 2,472,222; total 12,361,111. Ownership: Series A 20.0%; SAFE 7.19%; original holders 64.72%; pool top-up 8.09%. (If SAFE discount 20% on $2.0225 = $1.618 > cap price $1.125, SAFE converts at the cap.) Note: a $0.5M, 6% simple, 18-month note converting at 20% discount: interest $45K; shares ~ 545,000/1.618 = 336.8K.
- Effective valuation check: SAFE cap price $1.125 vs Series A $2.0225 => 44% discount.
- Founder dilution through the Series A here: 8,000,000 -> 64.7% (from 100% of FD pre-SAFE).

**409A interplay [K]:** options must be struck at FMV of common on grant date to avoid IRC 409A penalties (20% additional tax + interest on the optionee). Safe harbor: independent appraisal by qualified appraiser valid for up to 12 months, but invalid after a material event (priced round, term sheet, M&A offer, major contract, significant financing). Typical common-to-preferred ratio: seed 20-35%; Series A 25-40%; later stage 40-60%+ [K, Carta/Aranca-type data, verify]. Process: obtain new 409A within 30-45 days after closing a priced round or before any option grant after material events; freeze grants between term sheet and new valuation; record Board approval of strike.

**QSBS §1202 (for post-July 4, 2025 stock; OBBBA) [V/K]:** For qualified small business stock issued after July 4, 2025: gain exclusion 50% after 3 years, 75% after 4 years, 100% after 5 years (previously 100% only after 5 years for stock issued after 9/27/2010); per-issuer exclusion cap increased from $10M to $15M (or 10x basis; indexed to inflation after 2026); aggregate gross assets test raised from $50M to $75M (indexed). C-corp only. Check: stock issued before July 5, 2025 remains under old rules. Cap table flags: LLC to C-corp conversion timing, redemptions within 2 years of issuance (significant redemptions disqualify), original issuance requirement, active business test (excludes services in health, law, finance, consulting, hospitality). Source: IRC §1202 as amended by Pub. L. 119-21 §70431 [verify section number]; IRS/Big-4 OBBBA summaries.

**Process:** build the dilution table by round; run scenarios (pool at 10/15/20%; raise at 3 valuations); show founders' ownership, option pool remaining months of hiring runway, preference stack total; produce exit waterfall (link to 2.12); produce SAFE-note summary schedule with automatic conversion triggers (equity financing >= $X; liquidity event; dissolution).

**Red flags:** SAFEs with different forms (pre vs post) in one stack; MFN SAFEs creating retroactive repricing; side letters granting pro-rata; pool refresh pre-vs-post confusion; excess SAFE total > 25-30% ownership; "uncapped" SAFEs; stock issued before founders' vesting; Section 83(b) elections missed (30-day deadline) [K]; options granted before 409A.

**Tools:** Carta (cap table; MCP available in this environment: `cap_table__get__company`, `list__securities`, scenario modeling), Pulley, Excel/Google Sheets; Y Combinator SAFE docs.

---

### 2.12 `term-sheet-economics`

**Purpose:** quantify the economics and control of a priced-round or preferred-equity term sheet; produce an exit waterfall.

**Economic terms and math:**
- Liquidation preference (LP): 1x non-participating is NVCA/market standard; investor receives greater of (LP) or (as-converted share). Conversion breakpoint (non-participating): exit where ownership% x Exit = LP. Example: Series A $5M invested, 20% as-converted: converts above $25M exit.
- Participating preferred: investor receives LP plus pro-rata share of remainder; "capped participation" (e.g., total return cap of 2-3x of investment) then converts when as-converted exceeds the cap. Example at $10M exit: non-participating = max($5M, 20% x $10M = $2M) = $5M; uncapped participating = $5M + 20% x ($10M - $5M) = $6M.
- Seniority: standard (pari passu among series) vs stacked (last-in-first-out); multiple (>1x e.g., 1.5-2x) is a red flag in non-distressed deals.
- Dividends: non-cumulative at board discretion (standard); cumulative 6-10% (accrues to LP) is investor-favorable.
- Anti-dilution: broad-based weighted average (standard): CP2 = CP1 x (A + B)/(A + C), where A = shares outstanding (fully diluted) before issue, B = shares that would have been issued at CP1 for the new consideration, C = shares actually issued. Example: Series A price $2.00; FD shares 20,000,000; down round issues 2,000,000 shares at $1.00 ($2.0M): B = 1,000,000; CP2 = 2.00 x 21/22 = $1.909; conversion ratio 1.0476x (5,000,000 pref -> 5,238,095 common). Full ratchet: CP2 = $1.00 (ratio 2.0x, 10,000,000 common) - avoid. Narrow-based (excludes options) gives more protection to investor.
- Pay-to-play, redemption rights (after 5-7 years at LP + accrued dividends), drag-along thresholds, ROFR/co-sale, pro-rata, information rights, protective provisions (veto over new senior securities, debt > $X, sale), board composition (2-1-2 typical at Series A: 2 common, 1 or 2 investor, 1 independent), option pool in pre-money, no-shop 30-45 days, founder vesting resets, "warrant coverage" in preferred.
- Control terms matter as much as price: compare a $20M pre with participating 2x vs $17M pre with clean 1x non-participating by running the waterfall at exits of $15M, $30M, $60M, $100M, $250M. Show proceeds to common, to each series, and effective founder ownership of proceeds.

**Waterfall build (steps):**
1. List securities in seniority order with LP, participation, conversion price, shares, caps.
2. For each exit value, decide each class's convert/not-convert by iteration (Nash: each non-participating class converts if as-converted payout > LP; iterate from lowest LP/share price).
3. Pay in order: senior prefs, then junior prefs, then participating residual with caps, then common.
4. Output payout table and % of proceeds by holder; chart the break points.
5. Include management carve-out and transaction fees; net debt deducted from enterprise value.

**LMM equivalents:** preferred equity with 8-12% PIK/cash coupon, 1.5-2.0x MOIC floor on redemption, board observer, EBITDA-based covenants, redemption at year 5-7; minority growth equity with put rights; evaluate IRR (target 20-25% for investor) via XIRR and compare to cost of debt.

**Red flags:** super-senior preferences with participation and cumulative dividends stacked; broad "material adverse" conversions; full ratchet; redemption rights combined with no ability to pay; drag-along lacking common-holder approval; veto rights on budgets; D&O indemnification absent; option pool shuffle > 15% pre-money.

**Sources:** NVCA Model Term Sheet and Certificate of Incorporation (nvca.org); Cooley GO / Wilson Sonsini term sheet guides; Venture Deals (Feld & Mendelson) [K]; Carta articles on liquidation preference.

---

### 2.13 `fx-risk-policy`

**Purpose:** quantify and manage FX exposure for US companies with foreign customers/suppliers/subsidiaries.

**Exposure types:**
- Transaction exposure: receivables/payables/intercompany loans in foreign currency; revalued through P&L each period (ASC 830-20). Measure net exposure by currency, by month.
- Translation exposure: foreign subsidiary with non-USD functional currency; financials translated at period-end (balance sheet) and average (income statement) rates; difference goes to CTA in OCI (ASC 830-30). If functional currency is USD (remeasurement), gains/losses hit P&L. Intercompany loans of a long-term investment nature: FX to OCI (ASC 830-20-35-3).
- Economic exposure: competitive/pricing effect of currency (e.g., suppliers priced in CNY).
- Check: determine functional currency using ASC 830-10-55 indicators (cash flow, sales price, expense, financing, intercompany).

**Process:**
1. Exposure map by currency: forecast net inflow/outflow 12 months; AR/AP balances; intercompany; debt; units.
2. Sensitivity: +/-10% move x unhedged net exposure = EBITDA impact; compare to EBITDA margin and covenant cushion (2.7). Set materiality threshold: manage if 10% move changes EBITDA > 3-5% or > $250K.
3. Natural hedges first: invoice in USD; local-currency costs offset local revenue; match currency of debt to cash flows; multi-currency bank accounts (net by currency, convert quarterly), supplier netting; price adjustment clauses (FX collars in contracts, re-pricing at +/-5% move); currency surcharges.
4. Financial hedges for residual: forward contracts (no premium; forward points = spot x (r_USD - r_foreign) x t; fixed rate for a future date); layered program: hedge 75-100% of forecast exposure 0-3 months, 50-75% 4-6 months, 25-50% 7-12 months; rolling monthly; use options/collars only for uncertain/bid exposures (cost 1-3%); don't hedge beyond 12-18 months in SMBs.
5. Hedge accounting (ASC 815): cash flow hedge for forecasted transactions (OCI until transaction hits P&L), or forgo hedge accounting and offset with balance sheet remeasurement (forward MTM on AR/AP naturally offsets revaluation - "natural accounting offset" - when hedge a recognized receivable/payable) [K].
6. Policy sections: objectives (reduce volatility, not speculate); exposure measurement and reporting frequency; hedge ratios; permitted instruments (spot, forwards <=12 mo, plain options); counterparties (relationship bank(s) with investment-grade rating, max exposure per counterparty); limits (max notional $X, max tenor); authorization (CFO executes, CEO/board approval for > $X); documentation (ISDA or bank FX line; hedge designation memo); reporting (monthly MTM and hedge effectiveness); prohibited (no speculation, no unhedged positions beyond VaR limit).
7. Operational: bank FX credit line (settlement and pre-settlement risk limits), 1-2 quote comparison for > $100K trades (target spread <= 0.15-0.5% for majors for SMB trades through relationship; fintech platforms (Wise Business, Airwallex, Convera, Corpay) can be 20-60bp for small flows) [U], trade confirmations, settlement cut-offs, dual approval for wires.

**Decision rules:** hedge only if exposure persists (>3 months), is forecastable (>70% confidence), and the effect is material; use layering to avoid timing risk; compare cost of forward points (carry) vs. exposure (for USD vs high-rate currency e.g., MXN/BRL forward points can be 4-8% annualized => expensive to sell the currency forward) [K].

**Red flags:** sales in EUR with COGS in USD and no policy; intercompany loans not designated long-term (P&L noise); FX losses recorded in COGS; forward program never reconciled to GL; hedging beyond exposure (speculation).

**Sources:** FASB ASC 830, ASC 815; AFP FX risk management guide; treasury bank guides (JPM, Citi) [K].

---

### 2.14 `cost-of-capital-hurdle-rates`

**Purpose:** compute defensible private-company WACC, set hurdle rates, evaluate projects with ROIC/EVA.

**WACC build-up (CAPM + size + company-specific) [V for Kroll items]:**
- Cost of equity (build-up) = Rf + beta x ERP + size premium + company-specific risk premium (CSRP).
- Rf: Kroll currently uses the spot 20-year US Treasury yield, with a normalized floor "higher of 3.5% or spot" per May 2026 update (confirm in current Kroll PDF) [V partial]; 
- ERP: Kroll recommended US ERP 5.0% (lowered from 5.5% on June 5, 2024; reaffirmed March 2026 and September 2, 2026) [V: Kroll Sept 8, 2026 update; BV Resources].
- Beta: industry unlevered beta (Damodaran annual dataset: pages.stern.nyu.edu/~adamodar; or Kroll/Bloomberg), relever: beta_L = beta_U x [1 + (1 - t) x D/E] using target capital structure (industry median D/(D+E)).
- Size premium: Kroll CRSP Deciles Size Study (e.g., decile 10 ~ 4-6%; sub-decile 10z ~ 8-12%) - pull the current Cost of Capital Navigator; micro-cap companies (<$300M equity) use decile 10 or 10b; flag [U] exact current values.
- CSRP: 0-5% for concentration (customer >30%), key-person dependence, thin management, small scale; document each point; cap at 5% unless distress.
- Cost of debt (pre-tax) = current marginal borrowing rate (SOFR + spread on actual or quoted facility); after-tax = Kd x (1 - t); for pass-through entities consider owner-level taxes or assume C-corp equivalent (valuation convention).
- WACC = E/(D+E) x Ke + D/(D+E) x Kd(1 - t); use target weights, not book.
- Example (illustrative): Rf 4.5%, beta_L 1.1, ERP 5.0%, size 4.7%, CSRP 2% => Ke = 4.5 + 5.5 + 4.7 + 2 = 16.7%; Kd 8.0% pre-tax, 25% tax => 6.0%; target D/(D+E) 25% => WACC = 0.75 x 16.7 + 0.25 x 6.0 = 14.0%.
- Cross-check: LMM buyers' IRR hurdles typically 20-30% levered equity, 12-18% unlevered; private company WACC typically 11-18% [K].

**Hurdle rate rules:** hurdle = WACC + project risk premium: maintenance/cost-saving 0-2%; expansion in core 2-4%; new product/market 4-8%; acquisitions 4-8% + synergy haircut. Practical LMM hurdles: 20-25% IRR for growth capex; payback <= 3 years for equipment, <= 5 years for facilities. Always use after-tax, incremental, cash-flow-based NPV/IRR; include working capital build and tax effects (bonus depreciation: 100% for qualifying property acquired after Jan 19, 2025 under OBBBA; §179 limit $2.5M with $4M phase-out threshold for tax years beginning after 2024 [K, verify]); sensitivity on volume, price, delay.

**ROIC:** NOPAT = EBIT x (1 - t_cash); Invested capital = (NWC operating + net PP&E + capitalized intangibles/goodwill) [operating approach] = (debt + equity - excess cash) [financing approach]; ROIC = NOPAT / average invested capital; spread = ROIC - WACC; EVA = spread x invested capital. Benchmark: ROIC > WACC + 3-5 points is value-creating; <WACC for 2 years -> remediation or divest. Segment-level ROIC for holdco portfolio ranking (capital allocation by ROIC and growth runway).

**Decision flow:** (1) rank uses of cash: pay off revolver (return = interest rate) > high-ROIC reinvestment (IRR > hurdle) > tuck-in M&A (IRR > hurdle after integration) > debt paydown of term loan > dividends/distribution > buybacks (if price < intrinsic); (2) compare to alternative: T-bill yield as floor; (3) leverage cap per covenants.

**Deliverables:** `WACC-Buildup.xlsx` (sourced inputs with date-stamped table), Capital Project Evaluation memo (NPV/IRR/payback/MOIC, scenario table), ROIC dashboard by entity/segment.

**Red flags:** using CAPM without size premium for $20M-EBITDA-company (understates cost); mixing nominal Rf and real cash flows; using historical beta of tiny comps; ignoring that the company's own borrowing rate exceeds a "WACC"; treating hurdle as pretax; double-counting synergies.

**Sources:** Kroll Cost of Capital Navigator and Recommended US ERP page (kroll.com/en/reports/cost-of-capital/recommended-us-equity-risk-premium-and-corresponding-risk-free-rates) [V]; Damodaran datasets (pages.stern.nyu.edu/~adamodar); McKinsey "Valuation" (Koller et al., 8th ed.); AICPA/ASA/ IBA Business valuation standards (SSVS No. 1).

---

### 2.15 `distributions-and-payout-policy`

**Purpose:** compute and approve owner/tax distributions, dividends, redemptions with tax, legal, and covenant checks.

**S-corp:** (IRC §1361/1366-1368)
- Single class of stock: distributions must be pro rata by shares; non-pro-rata timing differences OK if governing provisions provide identical rights (Treas. Reg. 1.1361-1(l)(2)); Rev. Proc. 2022-19 provides relief for disproportionate distributions (correct with catch-up distributions; no automatic termination) [K].
- Tax distribution = Allocated taxable income per shareholder x assumed tax rate; assumed rate = highest combined federal + state individual rate (e.g., 37% + state; include 3.8% NIIT only if applicable to passive owners) after QBI deduction §199A (20% of QBI, permanent under OBBBA, with enhanced phase-in range and 1,000 min deduction for active QBI >= $1,000 [K]) -> effective top federal ~ 29.6%+. Formula: Estimated quarterly distribution = (YTD estimated taxable income x blended rate) - prior tax distributions; pay 4/15, 6/15, 9/15, 1/15 (estimated tax dates).
- Basis limit: distributions in excess of stock basis taxable as capital gain; AAA tracking needed if C-corp E&P exists; maintain shareholder basis schedules; loans from shareholders count to debt basis.
- Reasonable compensation (see payroll skill): ensure salary supports distributions (IRS scrutiny).
- PTET (pass-through entity tax) election: entity pays state income tax federal-deductible; with SALT cap workaround (OBBBA: individual SALT cap $40K for 2025, rising 1%/yr to 2029, phases to $10K for MAGI > $600K) [K, verify]. Evaluate annually; entity-level payments must be funded by cash (include in distribution policy).

**LLC taxed as partnership:** distributions per operating agreement (tax distributions clause: quarterly estimated tax at assumed rate x allocated net taxable income, treated as advances against future distributions); §704(b) capital accounts; guaranteed payments; self-employment tax; waterfall for preferred/promote; ensure mandatory tax distributions respect lender covenants (restricted-payments baskets) and available liquidity.

**C-corp:** dividends from E&P; double tax; qualified dividend 20% + 3.8% NIIT; board declaration (solvency test under state law); redemptions (§302 treatment; QSBS redemption rules 1202(c)(3)); stock buyback excise tax 1% applies only to public companies (not SMB) [K].

**Process (quarterly):**
1. Pre-check liquidity: Tier 1+2 per policy, after distributions; 13-week cash forecast with distribution scenario.
2. Covenant check: restricted payments conditions (e.g., pro forma FCCR >= 1.25x; availability >= 15%; no default).
3. Calculate tax distribution: YTD taxable income estimate (book-to-tax adjustments: bonus depreciation, inventory method, prepaid, §174A R&E, §163(j) limitation) x blended rate; reconcile to estimated tax paid by shareholders; true-up in Q1 after return.
4. Approval: board/managers written consent; Pro rata schedule by owner; wire details verified.
5. Record: equity entries, distribution register, basis/AAA update; K-1 tie out.
6. Dividend/buyback decisions: payout ratio rule (e.g., total distributions <= 50-60% of FCF after debt service, retain growth capital); buyback only if leverage after redemption <= covenant - 0.5x and ROIC alternative < price/intrinsic value.

**Red flags:** distributions in excess of basis with no tracking; disproportionate distributions to owners in S-corp; distributions made while in covenant default; funding tax distributions from revolver while at max availability; paying state PTET without cash planning; classifying distributions as compensation/loan without docs.

**Sources:** IRC §§1361-1368, 199A, 1202; Treas. Reg. 1.1361-1(l); Rev. Proc. 2022-19; IRS Pub 535; OBBBA (Pub. L. 119-21) summaries by AICPA/Big 4 [K - verify specific figures before client use]; PTET state-by-state guides (AICPA/ Tax Foundation).

---

### 2.16 `holdco-cash-management`

**Purpose:** manage cash and intercompany flows across a holdco and opcos legally and tax-cleanly.

**Structures:** (a) holdco (C-corp/LLC) with opco subsidiaries; (b) multi-opco flat under common owners; (c) PE-style buy-and-build.

**Mechanisms (with rules):**
1. Upstream dividends/distributions: from opco to holdco after opco-level minimum cash and covenant tests. C-corp consolidated group: intercompany dividends eliminated; 100% DRD for affiliated group members (IRC §243(a)(3)) [K]. Pass-throughs: distributions pro rata; S-corp holdco (QSub election §1361(b)(3)) makes subs disregarded.
2. Management fees: documented agreement, services actually provided, arm's-length pricing (cost-plus 5-10% or % of revenue 1-5%), invoice monthly; deductible at opco, income at holdco; watch state sales tax on services in some states, covenant restrictions on payments to affiliates (usually capped e.g., 3-5% of revenue or subordinated if default), and effect on QSBS/S-corp.
3. Intercompany loans: written promissory note, stated rate >= applicable federal rate (AFR, IRC §7872; below-market loans impute interest), maturity, repayment, board approvals; classify as debt (not equity) by following debt-equity factors; eliminate on consolidation; track balances in due-to/due-from ledger monthly; settlement, with interest accrual and withholding if foreign; cross-guarantees require lender consent.
4. Cash pooling: notional (offset) vs physical sweep (zero-balance accounts): ZBA sweeps from subsidiary accounts to header at day-end - but legal-entity separateness requires intercompany loan documentation of each sweep; lender-collateral issues with commingled cash; use "target balance" sweeps: opco keeps min cash = 2 weeks disbursements + covenant requirement; excess above 1.5x target swept weekly.
5. Funding of opcos: capital contribution (equity) vs loan - choose loan for flexibility; equity if opco risks insolvency; keep a "funding committee" rule: any opco funding > $X approved by holdco CFO.
6. Holdco expenses & debt service: holdco debt (e.g., acquisition notes) serviced from upstream cash; test "structural subordination" - holdco creditors rank behind opco creditors; ensure upstream ability (restricted payment baskets at opco lenders: e.g., allow distributions for holdco debt service if FCCR >= 1.15x).
7. Control: separate bank accounts per legal entity; no commingling; consolidating TB with intercompany eliminations; monthly intercompany reconciliation (balance, interest, fees must match to the cent); year-end confirmation signed by both sides; transfer pricing memo (domestic, state nexus implications, e.g., combined reporting).
8. Reporting: weekly holdco liquidity dashboard: cash by entity, forecast 13 weeks consolidated and by entity, intercompany balances, covenants by borrower group, upcoming upstream/downstream flows.

**Decision rules:** if two opcos have different lenders -> do not mix cash across them without consent; if a subsidiary guarantees holdco debt, track guarantor group covenants; do not up-stream cash from an opco in default; fraudulent transfer risk: do not upstream when opco insolvent/unreasonably small capital (UVTA).

**Red flags:** intercompany balances that never settle (recharacterization risk); loans with no interest/note (imputed interest, potential distribution); owner using opco cash for holdco personal expenses; "plug" accounts in consolidation; mixing fiscal periods; lender consent missing for affiliate loans; state tax nexus created by management fees.

**Sources:** IRC §§243, 7872, 1361(b)(3), 482; Treas. Reg. 1.482-9 (services) ; lender restricted payments clauses [K].

---

### 2.17 `erm-risk-register`

**Purpose:** SMB enterprise risk register aligned to COSO ERM (2017: governance & culture, strategy & objective-setting, performance, review & revision, information/communication/reporting).

**Process:**
1. Define risk appetite and tolerance (numbers): e.g., "Do not breach covenant (headroom >= 15%)"; "Single customer <= 25% revenue"; "Minimum liquidity >= 3 months opex"; "Single-vendor critical dependency <= 40% COGS"; "Cyber RTO <= 24h".
2. Build the register: ID, risk statement (cause -> event -> consequence), category (strategic, operational, financial, compliance, cyber, people, reputational, ESG), owner, inherent likelihood (1-5) x impact (1-5), velocity (days/months), controls existing, control effectiveness (Effective/Partial/Ineffective), residual score, KRI + threshold, mitigation plan with date and owner, risk response (accept, reduce, transfer via insurance, avoid), insurance link, last review date.
3. Scales: Likelihood 1 = <5% in 12 months ... 5 = >60%; Impact in $ relative to EBITDA: 1 <1%; 2 1-3%; 3 3-8%; 4 8-20%; 5 >20% of EBITDA or covenant breach/ going concern. Score >= 15 = critical (monthly review), 8-14 = high (quarterly), <8 monitor.
4. Seed list for LMM (10-20 risks): customer concentration; key-person (owner/CFO/lead engineer); supplier/single-source; cyber/ransomware; payment fraud/BEC; bank counterparty; covenant breach/refinancing; interest-rate; FX; wage/labor inflation & turnover; regulatory/licensing; data privacy; product liability; pandemic/BI; litigation; tax (sales tax nexus); insurance gaps; succession; technology obsolescence; ESG/lender requirements; reps & warranties (M&A).
5. KRIs: AR >60 days %, top-1/top-5 customer %, covenant cushion %, liquidity months, uninsured cash %, phishing click rate, patch compliance, turnover rate, DSO trend, gross margin trend, safety incidents, open audit findings, customer churn.
6. Cadence: management review monthly (top 10), board/owner quarterly; full refresh annually; trigger refresh on events (acquisition, new debt, key loss).
7. Output: heat map (5x5), top-10 table with owner/actions, one-page board report: top 5 risk movements, KRI breaches, mitigation progress, insurance coverage cross-reference.

**Red flags:** register with no owners/dates; all risks "medium"; no link to financial thresholds; stale > 12 months; risks not tied to insurance/controls; board never sees it.

**Sources:** COSO ERM Integrating with Strategy and Performance (2017) coso.org; ISO 31000; AICPA small-business risk guides; NACD risk oversight [K].

---

### 2.18 `insurance-program-review`

**Purpose:** audit coverage, benchmark price/limits, close gaps, manage renewal.

**Coverage inventory and decision rules (benchmarks are broad practitioner ranges, not quotes [U/K]; use broker market for actuals):**

| Coverage | What to check | Limit rule of thumb | Typical annual premium for LMM (illustrative) |
|----------|---------------|---------------------|-----------------------------------------------|
| General liability | Occurrence form, additional insured, per-project aggregate | $1M/$2M + umbrella | $1.5K-$10K small; scales with revenue/payroll |
| Umbrella/excess | Follow-form over GL/auto/employers liability | $5M-$10M for $10-100M revenue; contract requirements | $3K-$25K per $5M |
| Property/BI | Replacement cost vs ACV; coinsurance 80-100%; BI limit = 12 months gross earnings (net income + continuing expenses); extended period of indemnity 90-180 days; waiting period 72 h; contingent BI for key suppliers/customers; flood/quake separate | Insure to value (appraisal every 3 yrs) | 0.1-0.5% of TIV (varies by class and region) |
| D&O (private company) | Entity coverage, side A/B/C, investigation costs, M&A tail (6-yr run-off) | $1M-$5M; VC-backed $2M-$10M | $2K-$10K for $1M non-VC; $10K-$50K+ VC-backed (depends on funding) |
| EPLI | Wage/hour exclusion, third-party | $1M | $1.5K-$10K/10-50 employees |
| E&O / professional liability | Claims-made; retro date; prior acts | $1M-$5M per claim; sized to largest contract fee x 5-10 | $1.5K-$15K |
| Cyber | First-party (breach response, BI, extortion), third-party liability, regulatory, funds transfer fraud; MFA/EDR/backup requirements; waiting period 8-12 h; sublimit for social engineering, dependent BI | $1M-$5M; ~ 0.5-2% revenue for loss exposure; or 12 months of revenue at risk for e-commerce | $1.5K-$5K per $1M limit for small; $10K-$40K for $5M limit mid-market [U] |
| Crime/fidelity | Employee theft, forgery, computer fraud, funds transfer fraud, social engineering (often only $100K-$250K sublimit; need endorsement; verification condition) | Employee theft: 3 months of avg cash; social engineering $250K-$1M | $1K-$5K |
| Key person | Term life/disability on key execs payable to company; lender collateral assignment; size = 2-5x annual comp or value of EBITDA contribution x multiple of years to replace | $1M-$5M per person | Age-dependent (e.g., $1M 20-yr term at age 45 ~ $1K-$2K) |
| Workers' comp | Experience mod (EMR; > 1.0 = worse); class codes; audits | Statutory | % of payroll by class code |
| Auto/fleet | Hired & non-owned | $1M CSL | |
| Product liability/recall | Contaminated products, recalls | $2M-$5M | |
| Fiduciary/ERISA bond | Required 10% of plan assets (ERISA fidelity bond) | $500K max | |

**Process (annual, start 120 days pre-renewal):**
1. T-120: kick-off; pull current policies, schedule of locations, payroll/revenue by class, loss runs (5 years), safety/cyber controls, contracts with insurance requirements, lender requirements (loss payee, additional insured, minimum limits).
2. T-100: broker market strategy; for programs > $100K premium, go to market every 3 years; request competing quotes from 3-5 carriers; review alternate structures (higher retention/deductible: raising deductibles from $2.5K to $10K saves 10-20% on package premium [U]).
3. T-90: gap analysis vs risk register (2.17): compare top risks to coverage; compute "loss scenarios" (ransomware = 3 weeks downtime x daily contribution margin + IR costs + notification costs; BEC = $250K wire; key-person death = EBITDA x years to replace; fire = 6-12 months BI).
4. T-60: receive quotes; compare in matrix: limits, retentions, exclusions (war, infrastructure, prior acts, wage/hour, contingent BI), conditions (MFA, backups, callback verification), claims-made vs occurrence, defense inside/outside limits, panel counsel, notice requirements, cancellation terms, premium + taxes + broker fees.
5. T-30: bind; confirm endorsements, certificates (COIs) for lenders and customers; update contract-compliance tracker; set calendar for mid-term review (claims-made notice dates; cyber attestation).
6. Post-bind: claims protocol (who calls carrier within notice period; cyber hotline), annual cyber control attestations (MFA on email/remote/admin, EDR, offline backups, patching, training), pre-incident vendor list, tabletop exercise.

**Cyber/payment-fraud claim context:** IC3 2024: BEC $2.77B across 21,442 complaints (avg ~ $129K per complaint) [V calc: 2.77B/21,442]; AFP 2026 survey 74% affected by BEC (see 2.4). Social engineering sublimits are the most common gap: many crime policies cover only $100K-$250K; cyber policies may exclude voluntary transfers.

**Decision rules:** buy up limits when (limit)/(largest plausible loss) < 50%; consider captive/higher retention only when annual premium > $250K and loss history stable; for key-person: purchase if EBITDA depends on <= 2 people, lender requirement, or buy-sell funding; D&O: required once outside investors/lenders; keep 6-year tail on sale; confirm insured-vs-insured exclusion implications for holdco subsidiaries.

**Red flags:** claims-made policy with lapsed retro date; underinsured property (coinsurance penalty); BI limit lower than 6 months margin; cyber warranty (MFA) not true on application (rescission); crime policy lacking funds-transfer-fraud coverage; named insured missing entities (holdco structure); no COIs on vendors (subcontractor risk); last market review > 4 years.

**Deliverables:** Insurance Schedule (policy, carrier, limit, retention, premium, expiry, named insureds, additional insured/loss payee), Gap Analysis memo, Renewal Timeline, Quote Comparison matrix.

**Sources:** IC3 2024; AFP 2025/2026 surveys; IRMI and Marsh/Aon/WTW market reports (e.g., Marsh Global Insurance Market Index quarterly; Marsh US D&O pricing; WTW Directors and Officers survey) [K, not fetched]; ERISA §412 (fidelity bond); NAIC.

---

## 3. EXISTING SKILLS / REPOS FOUND

| Repo / source | URL | What it is | Borrow | Gap |
|---|---|---|---|---|
| Neyam-OpenSc/claude-skills-executive-suite | github.com/Neyam-OpenSc/claude-skills-executive-suite | 55 skills (CEO/CFO/CTO/CMO/COO) for startups | CFO role framing; orchestration pattern | Startup-level generality; no treasury policy, covenant, IPS, FX, insurance detail |
| silenceminds/TeamOfOne | github.com/silenceminds/TeamOfOne | 790 skills incl. CFO for solo founders | Pipeline/skill naming conventions | Breadth over rigor; no LMM debt/covenant work |
| FoundationalResearch/creditanalysis | github.com/FoundationalResearch/creditanalysis | Credit analysis, covenant review skill | Lender-side covenant/credit analysis view (good for modeling lender expectations) | Lender-side not borrower-side; no compliance-certificate workflow |
| EodHistoricalData/eodhd-claude-skills | github.com/EodHistoricalData/eodhd-claude-skills | Market-data MCP + financial analyst agent | Data-pull pattern for yields/rates | Not corporate treasury |
| m-binimran/finance-pack | github.com/m-binimran/finance-pack | Claude pack: data-integrity guardrails, citation, MNPI/PII | Guardrails pattern (citations, projection labeling) | No treasury/debt content |
| zayrhabeeb/macro-toolkit | github.com/zayrhabeeb/macro-toolkit | Yield curve/FRED/Treasury APIs | Pull SOFR/T-bill/curve data from FRED/Treasury | Macro not corporate |
| anthropics/financial-services-plugins (and forks) | github.com/anthropics/financial-services-plugins | Official FS plugins (IB, PE, financial-analysis: DCF, LBO, comps) | LBO/DCF skills for WACC/hurdle checks; xlsx-author for workbook style | Not corporate treasury/covenants/IPS |
| Local environment skills | - | `cash-flow-model-builder`, `cash-reconciliation-reporting`, `cfo-cash-dashboard`, `small-business:cash-flow-snapshot`, `finance:*`, `advisory:cashflow`, `financial-analysis:lbo-model/dcf-model` | Reuse as upstream data sources (liquidity floor, forecast, recon) | None covers IPS, bank risk, covenants, ABL, FX, insurance |
| Connectors available in environment | Mercury MCP (`getAccounts`, `getTreasury`, `getTreasuryTransactions`, `getAutoTransferRules`, `getCashflowSummary`); Carta MCP (`cap_table__get__company`, `list__securities`, `cap_table_chart`, `open_loan_ops_hub`); Ramp MCP (accounts, funds); QuickBooks (cash flow, loan offers `qbo_lending_*`) | Direct data for balances/yield, cap table, loan offers | Use in skills 2, 3, 11 | Confirm per-client availability |

Conclusion: no public skill covers treasury policy/IPS, bank-counterparty scoring, covenant compliance certification, ABL BBC, FX policy, private-co WACC, or insurance gap analysis. All 18 proposed skills are original.

---

## 4. OPEN QUESTIONS / UNVERIFIED ITEMS

1. AFP Liquidity Survey 2024/2025 allocation percentages: only the safety/liquidity/yield split (61/35/5, secondary source, adds to 101%) and the Government/Treasury MMF share (20.4%, Crane Data citing AFP, +0.6pp vs 2024) were found; bank-deposit share and other allocation lines are member-only; 2026 AFP Liquidity Survey says 46% of organizations increased US cash holdings (March 2026). Need AFP full reports.
2. FBI IC3 2025 annual report (should be published ~April 2026) not retrieved; 2024 figures taken from secondary press; primary PDF not opened.
3. AFP Payments Fraud survey: only press-release level data; BEC 74% (2025 data) and wires/checks percentages from AFP/Truist highlights.
4. SBA: FY2026 (Oct 2025-Sept 2026) and FY2027 guarantee/service fee tables; SOP 50 10 8.1 (effective Oct 1, 2026) details on equity injection and DSCR 1.25x; final $10M combined limit mechanics; max rate spreads (confirm current SOP table).
5. Fintech sweep programs (Mercury Vault/Treasury, Brex, Rho): current coverage limits, program banks, legal wrapper - vendor-reported; read the current agreements.
6. Kroll size premium values (CRSP deciles) and current normalized risk-free rate: confirm in Kroll Cost of Capital Navigator (subscription). 5.0% ERP verified.
7. OBBBA numeric details (SALT cap, §179 $2.5M/$4M, §199A min deduction, §1202 tiers/$15M/$75M, bonus depreciation 100% for property acquired after Jan 19, 2025): from memory of enacted law and standard summaries; not re-verified against the Statute/IRS pages in this session - verify before client use.
8. Insurance premium benchmarks: ranges are practitioner approximations (Insureon/Embroker/Marsh-style), not sourced quotes; replace with current broker market data.
9. ASC 815 private-company simplified method eligibility details after ASU 2017-12 and ASU 2018-16: confirm against ASC text; also whether shortcut method remains available for private cos.
10. FDIC deposit insurance reform: status after March 2026 bill introductions (hearing June 4, 2026); no enactment found.
11. FBI Financial Fraud Kill Chain recovery rates and eligibility thresholds - confirm via IC3 PSA.
12. Venture debt and ABL market terms (spreads, warrant coverage) are from practitioner convention; update with a current lender survey.
13. Prime rate / SOFR / T-bill levels as of December 2026 not fetched; skills should pull live rates (FRED/Treasury) at runtime.
