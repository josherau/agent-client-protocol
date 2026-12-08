# How you got here: Tackling CFO Tech Debt II (Playbook)

- **Date:** 2026-03-14
- **Newsletter:** Secret CFO (The Secret CFO's Playbook, "Tackling CFO Tech Debt", part II of four)
- **Gmail display_url:** https://mail.google.com/mail/u/0/#inbox/19cec668ee0f8896
- **Tags:** CFO tech debt, history of finance technology, ERP, spreadsheets, RPA, AI, master data, process flows
- **Issue character:** Historical framework with a seven-era timeline and an eight-question homework list. Sponsor: Maximor (AI agents for close), block omitted. Includes a Quartz-watch analogy.

## Core argument
Each era of finance technology left something behind in the stack. Tech debt does not sit in reconciliations or FP&A-to-ERP links. It sits where the system's model of the business diverges from reality: master data and core process flows (procure-to-pay, order-to-cash, inventory). Earlier tools needed clean, structured inputs. AI is the first to accept messy human inputs, but it only helps if the last 10% of the process gap is closed.

## Playbook / framework
**Seven eras of finance technology:**
1. Manual ledgers (from about 1500): double-entry codified by Luca Pacioli.
2. Electronic calculator (1960s onward): faster arithmetic, still backward-looking.
3. Spreadsheet (from 1979): VisiCalc, then Lotus 1-2-3 and Excel. Enabled forecasting and FP&A.
4. ERP (from 1992): SAP R/3 connected the GL, sub-ledgers and operations. Most firms ended up with edge cases left to finance.
5. Patchwork era (2000s onward): FP&A and consolidation tools layered on the ERP, SaaS point solutions, and a data warehouse with many "truths" (often an .xlsx on a shared drive).
6. Automation era (2010s onward): RPA bots treated symptoms (supplier statement, intercompany and bank reconciliations) rather than causes.
7. AI era (from ChatGPT, November 2022): natural-language processing takes messy inputs and structures them.

**Where tech debt really lives:** where business processes and the system fail to reflect what is bought, made and sold. Most businesses reached about 90% of the ERP's design; the remaining 10% blocks the downstream benefits.

**Homework (eight diagnostic questions):**
1. Where does a real-world business event happen that your systems do not capture at source? Tech issue or process issue?
2. How well do you capture expenditure at commitment, versus at invoice or payment?
3. Does your chart of accounts and dimension structure reflect how the business is run today?
4. Where do spreadsheets act as shadow software or integrations?
5. How well does finance understand the shop-floor operation?
6. Do close feedback loops fix exceptions at process level, or only at accounting level?
7. What share of sales invoices go out right first time, and how often are credits issued?
8. How often are you surprised by inventory or service WIP adjustments?

**Quartz analogy:** technology can be real for decades before it becomes useful. The Swiss share of the watch market fell from over 50% in the 1960s to 24% by 1978.

## Questions he asks / tests he applies
- Does a business event get captured at source, or reconstructed later by finance?
- Is the problem a tech gap or a process gap?
- Does your close fix causes or only symptoms?
- How many "truths" exist, and where do they live?

## US fractional CFO application
- The eight homework questions are a usable discovery questionnaire for US mid-market clients, particularly questions 6 to 8 on close feedback and invoice accuracy.
- The historical timeline is context only. US clients on NetSuite, QuickBooks or Sage Intacct face the same patchwork pattern.
- The Maximor sponsor claims (such as a guaranteed 5-day close) are vendor marketing and are not evidence.

## Maps to skills
`finance-stack-selector` (stage-based system choice), `close-process-design` (feedback loops in the close), `revenue-recognition-606` and `ar-credit-collections` (invoice accuracy, credits), `internal-controls-design` (source capture of commitments), `working-capital-diagnostic` (inventory adjustments), `finance-health-diagnostic` (tech and process scoring).

## Gaps or disagreements
- The history is narrative, not sourced in detail, and the Quartz analogy is illustrative.
- The stack has no skill for chart-of-accounts or master-data design; `finance-stack-selector` and `close-process-design` are partial fits.
