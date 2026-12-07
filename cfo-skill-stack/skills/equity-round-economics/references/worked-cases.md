# Worked cases and verification code

## Contents
1. How to use
2. Script: SAFE, pool, round
3. Script: waterfall solver
4. Script: anti-dilution
5. Verified outputs
6. Edge cases to model

## 1. How to use
Run the scripts on client inputs, paste outputs into the workbook, and keep the script with the deliverable. Python 3 standard library only. All outputs in section 5 were produced by these scripts on 2026-12-07.

## 2. Script: SAFE, pool, round

```python
fd, safe, cap = 8_000_000, 1_000_000, 10_000_000
s = safe / cap
safe_sh = fd * s / (1 - s)                  # post-money SAFE, SAFE is only converting item
pool_topup = 1_000_000
pre_fd = fd + safe_sh + pool_topup
price = 20_000_000 / pre_fd
new = 5_000_000 / price
total = pre_fd + new
# pool solve: S = pre-round FD incl. SAFE and existing unissued pool U; I = investor %, p = target unissued pool %
def pool_solve(S, U, I, p, raise_amt):
    T = (S - U) / (1 - p - I)
    N = p * T - U
    X = I * T
    return T, N, X, raise_amt / X
```

## 3. Script: waterfall solver

```python
def dist(exit_, classes, common, conv):
    # classes: {name: (preference, shares, participating)}; pari passu preferences
    pay = {n: 0.0 for n in classes}; pay['common'] = 0.0
    tot = sum(c[0] for n, c in classes.items() if n not in conv)
    take = min(exit_, tot)
    for n, c in classes.items():
        if n not in conv and tot: pay[n] += take * c[0] / tot
    rem = exit_ - take
    sh = common + sum(c[1] for n, c in classes.items() if n in conv or c[2])
    for n, c in classes.items():
        if n in conv or c[2]: pay[n] += rem * c[1] / sh
    pay['common'] += rem * common / sh
    return pay

def waterfall(exit_, classes, common):
    conv = set()
    for _ in range(20):
        pay = dist(exit_, classes, common, conv)
        for n in classes:
            if dist(exit_, classes, common, conv ^ {n})[n] > pay[n] + 1e-6:
                conv ^= {n}; break
        else:
            break
    return dist(exit_, classes, common, conv), conv
```
Limitations: uncapped participation only; add a cap by limiting the participating payout to cap × investment and letting the class convert when as-converted exceeds the cap; add fees, net debt and carve-out before calling; add seniority by paying classes in order instead of pari passu.

## 4. Script: anti-dilution

```python
def wa(cp1, A, new_money, C):
    B = new_money / cp1
    return cp1 * (A + B) / (A + C)
# broad: A = 20_000_000; narrow: A = 20_000_000 - 3_000_000 options
```

## 5. Verified outputs

| Case | Output |
|---|---|
| SAFE shares | 888,889; Safe Price 1.1250 |
| Series A price / new shares / total | 2.0225 / 2,472,222 / 12,361,111 |
| Ownership | A 20.00%, SAFE 7.19%, founders 56.63%, existing pool 8.09%, top-up 8.09% |
| Note USD 0.5M, 6%, 18 mo, 20% discount | 336,840 shares |
| Stacked post-money SAFEs (2 × USD 1.0M, USD 10M cap) | founders 80.0%, price 1.00 |
| Stacked pre-money SAFEs | founders 83.3%, price 1.25 |
| Pool solve (S 8,888,889; U 500,000; I 20%; p 10%) | T 11,984,127; N 698,413; price 2.0861 |
| Anti-dilution, broad / narrow (A less 3.0M options) / full ratchet | CP2 1.9091 / 1.8947 / 1.0000; common from 2,500,000 preferred: 2,619,048 / 2,638,889 / 5,000,000 |
| Waterfall 1x NP at 5/10/15/30/60/100 | common 0 / 4.000 / 9.000 / 21.843 / 43.685 / 72.809 |
| Waterfall 1x participating uncapped | common 0 / 3.138 / 7.061 / 18.202 / 40.045 / 69.169 |
| Offers A/B/C crossover | A beats B for common above USD 146.7M; B converts above USD 22.0M; C hits cap at USD 55M, converts above USD 75M |

## 6. Edge cases to model

- Unissued pool excluded from the waterfall (receives nothing); exercised options pay strike into proceeds (treasury method).
- Cumulative dividends accruing into the preference at 6-10% for N years.
- Stacked seniority (last in, first out) and pay-to-play.
- SAFE with MFN converting at a later SAFE's better terms.
- Discount-only SAFE (no cap) and uncapped SAFE in a high-valuation round.
- Down round after a post-money SAFE: SAFE converts at the lower of cap price and discount price on the new round price.
- Secondary sales and redemptions: route QSBS impact to `qsbs-1202-planning`.
