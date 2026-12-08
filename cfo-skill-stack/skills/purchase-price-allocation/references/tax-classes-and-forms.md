# Tax allocation: classes I-VII, forms and deadlines

Contents: 1 Seven classes · 2 Forms and deadlines · 3 Buyer vs seller tension · 4 Items to verify

## 1 Seven classes (IRC §1060; Treas. Reg. §1.338-6 residual method; Form 8594 Part II)

| Class | Assets | Allocation rule |
|---|---|---|
| I | Cash and general deposit accounts | Face value |
| II | Actively traded personal property, CDs, foreign currency, US government securities | FMV, up to total |
| III | Accounts receivable, mark-to-market assets, debt instruments | FMV, up to total |
| IV | Inventory and stock in trade | FMV |
| V | All other assets: equipment, land, buildings, furniture | FMV |
| VI | §197 intangibles other than goodwill and going concern: customer lists, non-competes, licenses, trade names, workforce | FMV |
| VII | Goodwill and going concern value | Residual |

Allocate in order I to VII; no class receives more than its FMV, less amounts already allocated to prior classes; the residual falls to Class VII.

## 2 Forms and deadlines

| Form | Who | When |
|---|---|---|
| Form 8594 Asset Acquisition Statement | Buyer and seller, each | Attached to the return for the year of sale; supplemental 8594 for later increases or decreases (earnout, true-up) |
| Form 8023 (§338(h)(10) election) | Buyer and S-corp shareholders | Not later than the 15th day of the 9th month beginning after the month in which the acquisition date occurs (Treas. Reg. §1.338(h)(10)-1(c)(3)) |
| Form 8883 | Old target and new target | Old target: with the return reporting the deemed sale (the final return ending on the acquisition date); new target: with its first return |

Rev. Proc. 2011-29 (§4.01): safe-harbor election to treat 70 percent of a success-based fee as not facilitating the transaction. Facilitative costs capitalized under Treas. Reg. §1.263(a)-5.

## 3 Buyer vs seller tension

Seller prefers allocation to Class VII goodwill (capital gain) and away from Class IV inventory and recapture assets in Class V (ordinary income, §1245). Buyer prefers Class V (faster recovery: bonus depreciation, §179) over Class VI/VII (§197, 15-year straight-line). The purchase agreement should fix the allocation schedule and bind both parties; disputes go to an independent accountant. Mismatched Forms 8594 attract IRS notice. [unverified at primary source: no IRS publication located that states mismatched Forms 8594 trigger a notice]

## 4 Items to verify before use (not verified this session)

- Bonus depreciation: 100% for property acquired after 2025-01-19 (IRC §168(k); P.L. 119-21 §70301; a binding written contract before that date means not acquired after it). Verified in the USC cache (release point 119-154); confirm placement with `fixed-asset-tax-depreciation` and `ma-tax-structuring`.
- §179 limit USD 2.5M with USD 4M phase-out start for taxable years beginning in 2025 (Rev. Proc. 2025-32 §3, modifying Rev. Proc. 2024-40); for taxable years beginning in 2026 the limit is USD 2,560,000 with phase-out beginning above USD 4,090,000 (Rev. Proc. 2025-32 §4.24). Cross-check `ma-tax-structuring/references/rates-2026.md`.
- Form 8594 applies to actual asset acquisitions where goodwill or going concern value could attach and the purchaser's basis is determined only by the amount paid (Form 8594 instructions, Purpose of Form); deemed asset purchases under §338, including (h)(10), are reported on Form 8883 instead (Form 8883 instructions, Purpose of Form).
