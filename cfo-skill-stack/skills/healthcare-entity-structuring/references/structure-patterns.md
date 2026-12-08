# Structure patterns and the per-read model (reproduces the SKILL.md worked example)

Contents: 1. Patterns · 2. Per-read FMV script · 3. Sensitivities · 4. Documents checklist.

Hypothetical inputs `[Est]`, USD; CPT amounts are verified CMS values (CY2026). Counsel signs off.

## 1. Patterns

| Pattern | Money flows | Use when | Watch |
|---|---|---|---|
| Friendly PC plus MSO | Payer pays PC; PC pays readers; PC pays MSO a fixed FMV fee | A licensed physician entity can own the practice and sign reads | MSO fee fixed, cost-built; owner has real clinical control |
| PC bills, readers contract with PC | Payer pays PC; PC pays readers per read | Volume varies; readers want flexibility | Classification file; per-read fee tested |
| Provider customer bills, we sell reads | Provider pays us a fixed fee; we pay readers per read | Hospital or clinic bills in its own name | Price tests in the pricing skill; readers' licences |
| Technology company bills under reassignment | Payer pays the company; the company pays readers; keeps spread | Rare; only with counsel, enrollment and licence cleared | CPOM, joint overpayment liability, spread FMV |

## 2. Per-read FMV script (Python)

```python
cf = 33.4009                                   # CY2026 non-qualifying APM conversion factor
work, pe, mp = 0.17, 0.07, 0.01                # CPT 93010 RVUs (CMS RVU26A)
total = (work + pe + mp) * cf                  # 8.35  (verified national amount)
effort = (work + mp) * cf                      # 6.01  physician-effort reference
secs, hourly_lo, hourly_mid, hourly_hi = 75, 250, 300, 350       # [Est]
band = [secs / 3600 * h for h in (hourly_lo, hourly_mid, hourly_hi)]   # 5.21, 6.25, 7.29
fee = 6.00
share_of_total = fee / total                   # 0.719
eff_hourly = fee * 3600 / secs                 # 288
reads = 120_000
annual_fee = fee * reads                       # 720,000
hours = reads * secs / 3600                    # 2,500
spread = total - fee                           # 2.35 per read (billing-entity variant)
annual_spread = spread * reads                 # 282,000 if all reads billed at the national amount
```

## 3. Sensitivities

| Variable | Change | Result |
|---|---|---|
| Reader time | 75 to 90 seconds | Time-based fee at USD 300 per hour = 7.50; the band widens to 6.25 to 8.75 |
| Hourly FMV | 300 to 250 | Fee USD 6.00 is 15% above the time-based fee 5.21; needs another reason |
| Fee | 6.00 to 9.00 | Above the 7.29 band top and above 8.35; implied USD 432 per hour; valuation needed |
| Conversion factor | CY2027 USD 32.6286 | 93010 falls to USD 8.16; physician-effort reference 0.18 × 32.6286 = 5.87; re-anchor in January |

## 4. Documents checklist

Signed one-year reader agreement with scope, per-read fee, turnaround service level and no other compensation; MSO agreement with fixed fee and cost build; time study; three market quotes or a valuation; classification file; licence and registration matrix by state; enrollment and reassignment records; commercial-reasonableness memo; counsel opinion and gate log; board approval.
