# Capital Structure Design III: Pick Your Poison

- **Date:** 2025-08-16
- **Newsletter:** Secret CFO (Playbook, Capital Structure Design series, part 3 of 5)
- **Gmail display_url:** https://mail.google.com/mail/u/0/#inbox/198b3258c295253b
- **Tags:** debt capacity, DSCR, leverage ratio, interest cover, debt stacking, lender types, special situations funds, public bonds, debt as discipline
- **Issue character:** Playbook, technical, with a worked three-business example (tables not reproduced) and a lending-products overview. Sponsor blocks omitted (Tipalti AP automation; OnlyExperts). Public-debt and hedge-fund anecdotes included in summary form.

## Core argument
Debt capacity is set by what lenders' credit ratios allow, and cash-flow volatility cuts that capacity sharply. Model debt capacity on a rolling basis inside the unfunded model. Then stack several facilities that match the capital requirement profile, and pick lenders whose appetite fits each slice. Debt is also a discipline device, but terms can convert a loan into ownership, so read the terms.

## Playbook / framework
**Debt capacity: "think like a bank".** Debt capacity is the maximum debt the business can realistically carry, limited by credit ratios:
- Maximum loan-to-asset value (collateral), like a mortgage.
- Maximum leverage = Net Debt / EBITDA.
- Minimum DSCR (debt service coverage ratio) = Cash flow available for debt service / total debt service cost.
- Minimum interest cover = EBITDA / interest cost.

**Back-solve formulas used in the worked example:**
- DSCR cap = (CFADS / DSCR target) x annuity factor.
- Interest coverage cap = (EBITDA / minimum coverage) / interest rate.
- Annual payment = debt / annuity factor.

**Worked example (three identical businesses except earnings volatility):**
- Business 1: stable EBITDA, downside risk 20%. Debt limited by DSCR.
- Business 2: volatile EBITDA, downside risk 50%. Limited by DSCR and interest cover. Most expensive debt and tightest terms.
- Business 3: growing and stable, no real downside. Cash flow is not the constraint; collateral is.
- Results: Business 3 keeps about 1.5x DSCR even in the downside and is an "easy lend". Business 2 falls to 0.44x DSCR in the downside and could raise about $180M, roughly $100M less than the otherwise identical stable business.
- Lesson: cash-flow volatility is a direct cost in debt capacity.

**Practice:** run debt capacity monthly or quarterly on a rolling 12-month basis in the unfunded model. Plot it against the capital requirement profile (from the previous issue) to see which "slices" of debt fit, and when. Expect step changes when one constraint unlocks and the next binds.

**Debt capacity versus bank capacity:** each lender has its own appetite, internal rating, sector limits and macro view. Matters most for large deals needing club deals or syndicates.

**Stacking debt (match facilities to needs):**
- Sticky structural debt: long-term senior facility (costs flexibility, cheaper, simple).
- Seasonal working capital: revolver, drawn when needed, supplemented by inventory or invoice finance.
- Uncertain capex: asset-backed facility (equipment leases) kept in reserve to trigger when ready.
- MBO or large acquisition: long-term loan, unitranche, or bond.

**Lender types:** a commercial bank does not want to own your business; a special situations fund may be a "Trojan horse" designed to convert to ownership (loan-to-own). The author's own experience: emergency funding from a hedge fund at nearly 20%, with fixed charges on anything of value, floating charge over receivables, full share pledges, cash sweep, aggressive covenants and monthly board-level reporting. Refinanced as soon as affordable.

**Creative credit:** large tech issuers use private-credit structures for hard-asset data centres. Example mentioned: a $29bn deal.

**Key lending terms:** the author notes most CFOs are not well-versed in security and structures, and defers them to a separate series.

**Debt is discipline:** fixed obligations force focus. Private equity loads portfolio companies with 4 to 5 times EBITDA in debt. Modest debt layers can help instil public-company habits before an IPO.

**Public debt:** the bond market opens once raising $250M or more. Investment-grade (BBB or better) gives large tranches at lower rates; high-yield serves sub-investment-grade issuers. High-yield issuers file quarterly results in a 10-Q-like format, hold bondholder calls, and face forensic credit analysts. There is a bond price instead of a share price.

**Numbers in this issue:** DSCR about 1.5x (stable business, downside); 0.44x (volatile, downside); $180M (volatile business capacity, about $100M less); 20% and 50% downside risk assumptions; nearly 20% expensive emergency loan; 4 to 5 times EBITDA PE leverage; $250M threshold for public bonds; BBB investment-grade floor; $29bn private-credit example. Currency USD by context.

## Questions he asks / tests he applies
- What is the debt capacity under the base case and the downside, on each of the four credit ratios?
- Which constraint binds, and what happens to capacity if I unlock it?
- Does each debt slice match its use (structural, seasonal, uncertain capex, MBO)?
- Which lenders fit which slice, and what is their appetite for my credit?
- Do the terms convert the loan into ownership?
- Can the business carry the public-company discipline a bond brings?

## US fractional CFO application
- The four credit ratios and the DSCR-based capacity test are standard US lender tests. The DSCR back-solve is directly usable by US fractional CFOs preparing for a bank or private-credit conversation.
- The revolver, ABL and asset-backed stacking maps to US lending products. Terms such as "unitranche" and "club deals" are US and European market practice.
- Loan-to-own risk from special situations funds is relevant to US distressed-company work.
- Public bond discussion applies only above the $250M threshold, which is beyond most fractional clients.

## Maps to skills
- `debt-financing-selector`: debt options, sizing and all-in cost, the core of this issue.
- `covenant-compliance-tracker`: leverage, DSCR and interest-cover calculations and headroom.
- `abl-borrowing-base`: the asset-backed facility and borrowing-base mechanics for seasonal working capital.
- `lender-reporting-package`: the monthly or quarterly lender package once debt is in place.
- `scenario-stress-test`: base and downside debt-capacity tests.
- `working-capital-diagnostic`: the seasonal working-capital profile that sizes the revolver.
- `interest-rate-hedging`: floating-rate exposure on the stacked facilities.

## Gaps or disagreements
- The stack covers debt sizing and covenants but not the back-solved debt-capacity method in this form. Consider adding it to `debt-financing-selector`.
- The "loan-to-own" warning on special-situations lenders is not in the stack; worth a line in `debt-financing-selector`.
- No contradictions with the stack.
