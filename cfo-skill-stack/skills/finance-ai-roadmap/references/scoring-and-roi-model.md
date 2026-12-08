# Scoring and ROI model (reproduces the SKILL.md worked example)

All inputs hypothetical `[Est]`. Replace with the client's time sample and quotes.

## 1. Script (Python)

```python
import math
rate = 60  # loaded USD per hour [Est]
# name: (net hours/mo, error exposure 1-5, control uplift 1-5, AI risk 1-5, tool USD/mo, oversight h/mo, one-time USD)
uc = {
 "A AP capture and coding": (120, 3, 4, 2, 2200, 10, 26000),
 "B Card/bank categorisation": (80, 2, 3, 2, 400, 6, 6000),
 "C Reconciliation matching": (60, 4, 5, 2, 1500, 8, 18000),
 "D Flux commentary": (40, 3, 2, 4, 300, 15, 5000),
 "E Contract extraction": (30, 5, 4, 4, 900, 8, 15000),
 "F Accrual/JE suggestions": (50, 4, 4, 4, 1000, 12, 20000),
}
for k, (h, e, c, r, tool, ov, one) in uc.items():
    score = h*e*c
    net = h*rate - tool - ov*rate
    print(k, score, net, round(one/net, 1))
n = lambda p: math.ceil(math.log(0.05)/math.log(1-p))   # n(0.05)=59, n(0.02)=149
```

Expected: A 1,440 / 4,400 / 5.9; B 480 / 4,040 / 1.5; C 1,200 / 1,620 / 11.1; D 240 / 1,200 / 4.2; E 600 / 420 / 35.7; F 800 / 1,280 / 15.6. Phase 1 (A, B, C): net 10,060, one-time 50,000, payback 4.97 months. Phase 2 (D, F): net 2,480, one-time 25,000, payback 10.1 months.

## 2. Sensitivity (Phase 1, hours realised)

| Hours realised | Net benefit USD/mo | Payback (months) | Year-1 net (9 months live) USD |
|---|---|---|---|
| 100% | 10,060 | 5.0 | 40,540 |
| 75% | 6,160 | 8.1 | 5,440 |
| 50% | 2,260 | 22.1 | -29,660 |

Hours value scales with realisation (260 hours × realisation × USD 60); tool cost (USD 4,100 per month) and oversight (24 hours, USD 1,440 per month) are held constant. At 50% realisation payback is 22.1 months, past the 18-month rule: the kill condition for phase 1 is hours realised below about 53% (payback beyond 18 months) `[Calc]`.

## 3. Data-readiness scorecard (0 = absent, 1 = partial, 2 = ready)

| Item | Score | Evidence | Owner | Fix by |
|---|---|---|---|---|
| Chart of accounts consistent and mapped | | | | |
| Vendor and customer masters deduplicated | | | | |
| Documents in one repository with permissions | | | | |
| API or export access to ERP and bank feeds | | | | |
| Retention, privacy and approved-tool list defined | | | | |
| Total (below 6: phase 0 first) | | | | |

## 4. Control file template (one per use case)

| Field | Content |
|---|---|
| Use case and owner | |
| Input (IPE) and completeness and accuracy check | |
| Tool, model, prompt and rule version | |
| Reviewer, tolerance USD, comparison source | |
| Evidence retained (sign-off, timestamp, exceptions) and where | |
| Sample plan and move rule (100% to sampled) | |
| Change management and regression set | |
| Access and segregation | |
| Fallback procedure | |
| COSO 2013 principle numbers | |
