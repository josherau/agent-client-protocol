# Is receivables financing bad for you?

- **Date:** 2026-10-22
- **Sender / newsletter:** The Boardroom Brief (Secret CFO Network); byline Tim Cooper
- **Gmail viewUrl:** https://mail.google.com/mail/#all/thread-f:1879761370352383033 (thread 1a164101c65af439; account-selector parameter removed)
- **Tags:** receivables financing, factoring, invoice discounting, hidden leverage, fraud and controls, board risk
- **Issue character:** Reported feature (part one of two; the guardrails follow-up is the 2026-11-13 issue). Mixed UK/US sources. Sponsor block omitted.

## Core argument
Receivables financing (RF) is abundant, quick and useful as a timing tool for steadily growing businesses with diversified customers, but it hides leverage, creates dependency and fails badly when used to plug structural losses or when controls bend. Whether it is "bad" depends entirely on the use and the discipline around it.

## Playbook / framework
**Structures (his definitions):**
- Invoice discounting: lender advances roughly 70% to 90% of invoice value; you keep collecting and repay with interest and fees. Usually needs higher turnover and a proven collection record. Can be set up as a longer-term line secured on receivables.
- Factoring: provider buys the invoices, usually below face value, and collects. Removes collection burden but cedes customer contact, and customers paying a lender may signal weakness.
- Recourse vs non-recourse: with recourse you buy back unpaid invoices plus fees and interest. Balance-sheet treatment (debt or not) depends on the precise terms. "Invoice financing" covers both discounting and factoring.
- Warning: lenders design products around the accounting treatment that is presentationally convenient, so improved-looking collections can really be growing debt.

**When it fits:** fast growth, seasonality smoothing, large customers on long terms (a UK giftware wholesaler grew from zero to GBP 15 million using it against retailers paying in 60 to 120 days), no credit history (lenders look at customer credit instead). Fits businesses with steady growth, diversified customers and manageable seasonality.

**Failure patterns (insolvency lawyer and practitioner quotes):**
- Receivables fall out of the borrowing base once overdue, and recourse lenders force buy-backs with fees exactly when cash is tightest.
- Stacked liens: legacy disaster loans or merchant cash advances already secured on receivables; pledging them again without releasing the first lien can trigger default.
- Using RF to fund structural losses (the "leaking bath" image).
- Not reading the small print; off-balance-sheet obligations are "time bombs".
- Accidental fraud: raising a second invoice to cover a missed delivery on the first, then a third, and so on. The fix is to tell the lender and ask for flexibility.
- Case story: a CFO inherited USD 30 million of RF across subsidiaries, maxed out on million-dollar invoices in several countries, settled invoices not remitted to the bank, staff who understood the facility gone, uneven controls. Lenders were repaid but the sale price took a hit.

**Market and cautionary data points cited:** factoring volume about EUR 4 trillion in 2025 (record, strong US and Canada growth, per trade body FCI). 2025 collapses attributed to RF problems: Stenn (UK), a telecoms-linked fraud with over USD 500 million of lender exposure (fabricated invoices), First Brands (about USD 6.1bn on-balance-sheet debt plus about USD 2.3bn off-balance-sheet factoring, double-pledged and fabricated invoices, collections not forwarded), and Carillion in 2018 (more than GBP 700 million reverse factoring masking indebtedness). Treat these as his reported claims; I have not independently verified them.

**"Reading the room" watch-outs before proposing RF to the board:** falling sales shrink capacity; seasonality (receivables lowest when need is highest); customer concentration limits leave part of the ledger unfunded; eligibility exclusions (overdue, disputed, overseas, intercompany); customer payment delays age invoices out; recourse means bad-debt risk may stay with you.

## Questions he asks / tests he applies
- Is this timing (working-capital gap) or structural loss?
- What is excluded from eligibility, and what happens to availability if sales fall, the largest customer pays late, or concentration limits bite?
- Is leverage visible to readers of the accounts, or hidden by structure?
- Do the people who understand the facility rules still own it, and are controls uniform across subsidiaries?

## How to use it as a US fractional CFO
- In diligence or client onboarding, ask for every facility, UCC-1 lien search results and MCA agreements; check blanket liens and intercreditor issues before adding any receivables facility.
- Test US GAAP classification: ASC 860 (sale vs secured borrowing), and disclosure of supply-chain finance programs (ASU 2022-04) for reverse factoring. Lenders and buyers (QoE) will adjust for off-balance-sheet factoring in net debt, so show it in leverage and covenant calculations.
- The fraud patterns (double pledging, unremitted collections, early invoicing) inform lockbox, remittance and invoice-integrity controls for any client with a borrowing base.
- UK terms (invoice discounting vs factoring split, FSCS-type context) are background; US lenders use ABL / factoring vocabulary.

## Maps to skills
`abl-borrowing-base`, `debt-financing-selector`, `ar-credit-collections`, `internal-controls-design`, `payment-fraud-controls`, `covenant-compliance-tracker`, `quality-of-earnings`, `working-capital-diagnostic`.

## Gaps or disagreements
- The 2026-11-13 issue gives the guardrails (60% draw of an 80% advance, reserves, exit plan); this issue is the risk case. Read together.
- Mostly qualitative: no new numeric rules beyond 70-90% advance range and the cited market figures. I did not re-read the individual SKILL.md files for this issue; see the 11-13 file for the verified overlap with `abl-borrowing-base`.
- Tim Cooper's references to collapse figures are journalistic and unverified here.
