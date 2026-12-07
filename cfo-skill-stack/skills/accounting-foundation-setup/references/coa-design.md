# Chart of accounts design standard

## Contents
1. Principles
2. Numbering
3. Account attributes
4. Process
5. Red flags

## 1. Principles [H]
Accounts are nature; dimensions (department, class, location, project, entity) carry who, where and why. Target 120-250 accounts for a USD 10-50M company; over 400 signals bloat. Separate cost of revenue (hosting, support, implementation labor for SaaS; direct labor, materials, freight for product) from opex so gross margin is credible. Revenue by stream matching 606 disaggregation; contra-revenue for discounts and returns. Balance sheet: cash by bank account, restricted cash, AR trade/related-party/unbilled, allowance, capitalized commissions, capitalized software, ROU and lease liabilities (current/non-current), deferred revenue (current/non-current), accrued detail, due to/from affiliates one per counterparty, distributions and contributions by owner, equity classes. No "Miscellaneous" or "Ask accountant" in the final chart; both zero at close; a new account needs controller approval and a mapping. Same account number means the same thing across entities.

## 2. Numbering
1xxxx assets; 2xxxx liabilities; 3xxxx equity; 4xxxx revenue; 5xxxx COGS; 6xxxx opex; 7xxxx other; 8xxxx taxes; 9xxxx statistical/intercompany; 10-step gaps. Intercompany: 19xxx receivable, 29xxx payable with counterparty dimension; no manual suspense at close.

## 3. Account attributes
Type, normal balance, GAAP statement line, management reporting line, tax-return line, consolidation parent account, KPI link, reconciliation frequency (risk rating, `close-process-design`), owner.

## 4. Process
Export chart and 24 months activity; classify keep/merge/retire/rename; draft target chart plus old-to-new mapping; align to covenant definitions (accounts for non-recurring add-backs); test: mapped TB reproduces prior-year statements within USD 1; migrate (recode history preferred); lock changes behind approval; train AP/AR.

## 5. Red flags
Owner personal expenses in revenue/COGS accounts; personal spend in "Meals" instead of owner draws; intercompany in "Other assets"; all payroll in G&A; one vendor mapped to several accounts without a rule.
