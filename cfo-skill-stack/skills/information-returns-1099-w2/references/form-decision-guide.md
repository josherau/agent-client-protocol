# Form decision guide

Contents: 1 Population build; 2 Payee classification questions; 3 Box guide; 4 W-9 and TIN workflow; 5 Backup-withholding ledger template.

## 1. Population build
Start from cash paid in 2026 by payee. Remove: payroll (W-2), payments by credit or debit card or payment platform (reported by the processor on 1099-K), payments to corporations (unless an exception applies), reimbursements under an accountable plan, payments to the U.S. government. Add: any payment through a related-party or third-party that you control (agent payments). Leave a reason code for every removal.

## 2. Classification questions (ask in order)
1. Is the payee a foreign person? Yes: W-8 path and 1042-S.
2. Is the payee an employee? Yes: W-2 (route to `payroll-tax-compliance` for classification).
3. Was the payment made by card or platform? Yes: exclude; the processor files 1099-K.
4. Is the payee a corporation? Yes: no 1099-MISC/NEC unless attorney fees or gross proceeds, medical and health care payments, fish for resale or substitute payments.
5. Does the amount reach the threshold for the box (USD 2,000; USD 600 for MISC box 10; USD 10 for royalties)? No: no form, but keep the W-9.

## 3. Box guide
1099-NEC box 1a nonemployee compensation; box 1b cash tips; box 4 federal income tax withheld [U]. 1099-MISC box 1 rents; box 2 royalties; box 3 other income; box 10 gross proceeds paid to attorneys. See the instructions for box numbers on the current form before filing.

## 4. W-9 and TIN workflow
Request W-9 at vendor onboarding (before first payment); validate name and TIN with TIN Matching; re-solicit annually while a TIN is missing; record the date, method and who obtained it; if a CP2100 arrives, send the B notice within 15 business days and start withholding after the 30th business day.

## 5. Backup-withholding ledger

| Payee | TIN status | Trigger and date | Payments after trigger (USD) | 24% withheld (USD) | Deposit date | 945 included |
|---|---|---|---|---|---|---|
