# Concentration model (reproduces the SKILL.md worked example)

All inputs are hypothetical `[Est]`, USD. Replace each with client data and re-run.

## Script (Python)

```python
shares = [78, 6.0, 4.0, 3.0, 2.5, 2.0, 1.5, 1.25, 1.0, 0.75]      # percentage points, sum 100
hhi = sum(s * s for s in shares)                                   # 6,160.6 -> 6,161
eff = 10_000 / hhi                                                 # 1.62 effective customers

rev, rp = 4_000_000, 3_120_000                                      # trailing 12 months
gm, opex, cash, p_loss, p_keep, mult = 0.70, 3_000_000, 6_000_000, 0.40, 0.60, 4.0
rev_at_risk = p_loss * rp                                           # 1,248,000
contrib_at_risk = rev_at_risk * gm                                  # 873,600
tp = rev - rp                                                       # 880,000
op_after = tp * gm - opex                                           # -2,384,000
runway = cash / (-op_after / 12)                                    # 30.2 months
ev_head = mult * rev                                                # 16,000,000
ev_adj = mult * (tp + p_keep * rp)                                  # 11,008,000
discount = 1 - ev_adj / ev_head                                     # 31.2%

units, price, lo, mid, hi, cost = 52_000, 60, 56, 62, 66, 18
exposure = (hi - price) * units                                     # 312,000 income per year
tax_at_21 = exposure * 0.21                                         # 65,520 (rate: IRC 11(b))
markup_related = (price - cost) / cost                              # 2.33
markup_unrelated = (mid - cost) / cost                              # 2.44
```

## De-concentration path

```python
rp_q = 780_000
tp_q = [220_000, 300_000, 400_000, 520_000, 680_000]               # Q4 2026 .. Q4 2027
share = [rp_q / (rp_q + t) for t in tp_q]                           # 78.0, 72.2, 66.1, 60.0, 53.4 %
new_acv = (tp_q[-1] - tp_q[0]) * 4                                  # 1,840,000
logos = new_acv / 100_000                                           # 18.4 -> 19
```

## Sensitivities (read, do not quote as forecasts)

| Variable | Change | Effect |
|---|---|---|
| Loss probability | 40% to 60% | Revenue at risk 1,872,000; contribution at risk 1,310,400 |
| Retention probability | 60% to 80% | EV 13,504,000 (discount 15.6%) |
| Third-party growth | One quarter late | Q4 2027 share 56.5% instead of 53.4% (third-party revenue 600,000 per quarter in Q4 instead of 680,000) |
| Advance rate | 85% to 80% | Availability with affiliates excluded 104,000 |

Before relying on any lender or valuation input, read the credit agreement and the buyer's term sheet; discount tables are market practice, not law.
