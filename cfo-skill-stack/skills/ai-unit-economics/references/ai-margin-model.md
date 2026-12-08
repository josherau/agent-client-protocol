# AI margin model (reproduces the SKILL.md worked example)

All inputs hypothetical `[Est]`; USD. Replace with client data. Fee rates and law-dependent values: verify at the primary source (see SKILL.md Sources).

## 1. Script (Python)

```python
reads_month = 24_000; reads_year = reads_month * 12
api = (12_000*3.00 + 1_500*15.00) / 1_000_000      # 0.0585
gpu = 4_320 / reads_month                          # 0.18
qa = 0.03 * 5 * 3.00                               # 0.45
support = 0.25
other = api + gpu + qa + support                   # 0.9385
rev_low = 0.25 * 3.0 * 2.00                        # 1.50
rev_high = 0.60 * 7.5 * 2.00                       # 9.00
for price in (12.00, 9.50, 7.50):
    for R in (rev_low, rev_high):
        cm = price - R - other
        print(price, R, round(cm, 2), round(cm/price*100, 1))
    print("R_max at 40% CM", round(0.6*price - other, 2))
required_price = (9.00 + other) / 0.6              # 16.56
amort = 900_000/3/reads_year                       # 1.04 per read
overhead = (420_000 + 13_785 + 28_653/3) / reads_year   # 1.54 per read
qre = 1_800_000 + 0.65*400_000
credit = 0.14 * (qre - 0.5*1_400_000)              # 190,400
reduced = credit * (1 - 0.21)                      # 150,416
dtl = (900_000 - 300_000) * 0.21                   # 126,000
```

## 2. Reviewer-cost sensitivity at USD 12.00 (CM %)

| Reviewer cost per read USD | CM USD | CM % |
|---|---|---|
| 1.50 | 9.56 | 79.7 |
| 3.00 | 8.06 | 67.2 |
| 4.50 | 6.56 | 54.7 |
| 6.00 | 5.06 | 42.2 |
| 9.00 | 2.06 | 17.2 |

Ways to reach USD 9.00 per read at USD 2.00 per minute: 60% review × 7.5 minutes; 100% review × 4.5 minutes; 45% review × 10 minutes.

## 3. Regulated-overhead schedule (template)

| Item | USD per year | Basis |
|---|---|---|
| QMS staffing and internal audits | 420,000 `[Est]` | 1.5 FTE, audit programme |
| Annual establishment registration fee | 13,785 | FY2027 notice, FR Doc. 2026-15335 |
| 510(k) user fee amortised (3 years `[Est]`) | 9,551 | 28,653 ÷ 3 (FY2027 standard fee) |
| Certification surveillance, post-market surveillance, complaints | `[Est]` | Regulatory counsel |
| Total per year | 443,336 | |
| Per read at 288,000 / 144,000 / 72,000 reads | 1.54 / 3.08 / 6.16 | |

## 4. Cost-to-serve by customer (template)

| Customer | Reads per month | Price line | Review rate | Minutes | Reviewer USD per read | Other variable USD | Rails USD | Site cost USD | CM USD | CM % |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 1,000 | Standard 12.00 | 25% | 3.0 | 1.50 | 0.94 | 1,200 | 600 | 10,161.50 | 77.0 |
| B | 1,000 | Standard 12.00 | 60% | 7.5 | 9.00 | 0.94 | 1,200 | 600 | 2,661.50 | 20.2 |
