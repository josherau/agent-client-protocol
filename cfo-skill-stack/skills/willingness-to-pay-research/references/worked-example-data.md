# Worked example data: Van Westendorp and Gabor-Granger with 30 buyers

Contents: 1. Respondent data · 2. Curve counts · 3. Gabor-Granger rule · 4. Bootstrap · 5. Reproduce.

All data are hypothetical `[Est]`, built to illustrate the arithmetic in `SKILL.md`. They are not benchmarks. Unit: one completed unit of a B2B per-unit service, price in USD per unit. Unit p90 variable cost USD 7.00; minimum CM 40%; haircut 40%.

## 1. Respondent data (USD per unit)

TC = too cheap, C = cheap, E = expensive, TE = too expensive. Every row is ascending (TC < C <= E < TE); no respondent is dropped.

| Buyer | TC | C | E | TE |
|---|---|---|---|---|
| 1 | 6 | 8 | 11 | 14 |
| 2 | 6 | 9 | 12 | 16 |
| 3 | 6 | 9 | 12 | 16 |
| 4 | 6 | 9 | 13 | 17 |
| 5 | 6 | 9 | 13 | 17 |
| 6 | 7 | 10 | 14 | 18 |
| 7 | 7 | 10 | 14 | 18 |
| 8 | 8 | 11 | 15 | 20 |
| 9 | 8 | 11 | 15 | 20 |
| 10 | 8 | 11 | 15 | 20 |
| 11 | 8 | 12 | 16 | 21 |
| 12 | 8 | 12 | 16 | 21 |
| 13 | 8 | 12 | 16 | 21 |
| 14 | 8 | 12 | 17 | 22 |
| 15 | 8 | 12 | 17 | 22 |
| 16 | 8 | 12 | 17 | 22 |
| 17 | 9 | 13 | 18 | 23 |
| 18 | 9 | 13 | 18 | 23 |
| 19 | 9 | 13 | 18 | 23 |
| 20 | 10 | 14 | 19 | 25 |
| 21 | 10 | 14 | 19 | 25 |
| 22 | 10 | 14 | 20 | 26 |
| 23 | 10 | 14 | 20 | 26 |
| 24 | 10 | 15 | 21 | 27 |
| 25 | 10 | 15 | 21 | 27 |
| 26 | 11 | 16 | 22 | 29 |
| 27 | 12 | 17 | 23 | 30 |
| 28 | 12 | 17 | 24 | 31 |
| 29 | 12 | 18 | 25 | 32 |
| 30 | 14 | 19 | 27 | 35 |

## 2. Curve counts (of 30) at selected grid prices

Definitions: too cheap(p) = count(TC >= p); not cheap(p) = 30 - count(C >= p); not expensive(p) = 30 - count(E <= p); too expensive(p) = count(TE <= p).

| Price USD | Too cheap | Not cheap | Cheap | Expensive | Not expensive | Too expensive |
|---|---|---|---|---|---|---|
| 8 | 23 | 0 | 30 | 0 | 30 | 0 |
| 10 | 11 | 5 | 25 | 0 | 30 | 0 |
| 11 | 5 | 7 | 23 | 1 | 29 | 0 |
| 12 | 4 | 10 | 20 | 3 | 27 | 0 |
| 14 | 1 | 19 | 11 | 7 | 23 | 1 |
| 16 | 0 | 25 | 5 | 13 | 17 | 3 |
| 18 | 0 | 28 | 2 | 19 | 11 | 7 |
| 19 | 0 | 29 | 1 | 21 | 9 | 7 |
| 20 | 0 | 30 | 0 | 23 | 7 | 10 |
| 22 | 0 | 30 | 0 | 26 | 4 | 16 |

Crossings (linear interpolation between USD 1 grid points): PMC 10.75, PME 19.40, OPP 14.00, IPP 14.57 (cheap and expensive cross between USD 14 and 15: at 14, 11 - 7 = +4; at 15, 8 - 10 = -2; 14 + 4 / (4 + 2) = 14.67 by rounded counts; the unrounded script value is 14.57 `[Calc]`).

## 3. Gabor-Granger rule used to generate responses

Each buyer was assigned: definitely yes if price <= their E value; probably yes if E < price <= (E + TE) / 2; otherwise no. Intent = (definitely + 0.5 x probably) / 30; adjusted = intent x 0.60.

| Price USD | Definitely | Probably | Intent % | Adjusted % | Revenue index | Contribution index |
|---|---|---|---|---|---|---|
| 10 | 30 | 0 | 100.0 | 60.0 | 600 | 180 |
| 12 | 29 | 1 | 98.3 | 59.0 | 708 | 295 |
| 14 | 25 | 4 | 90.0 | 54.0 | 756 | 378 |
| 16 | 20 | 5 | 75.0 | 45.0 | 720 | 405 |
| 18 | 14 | 6 | 56.7 | 34.0 | 612 | 374 |
| 20 | 9 | 5 | 38.3 | 23.0 | 460 | 299 |
| 22 | 5 | 6 | 26.7 | 16.0 | 352 | 240 |
| 24 | 3 | 4 | 16.7 | 10.0 | 240 | 170 |

Indices are per 100 buyers in USD. Revenue index = price x adjusted % ; contribution index = (price - 7.00) x adjusted %. Revenue-max USD 14; contribution-max USD 16. The grid starts at USD 10 so the revenue maximum is interior; if the maximum sits on the first grid price, extend the grid downward.

## 4. Bootstrap for the Van Westendorp crossings

Resample the 30 buyers with replacement 2,000 times (Python `random`, seed 20261208), recompute the four curves on the USD 1 grid, and take the crossings. Resamples with a missing crossing are dropped (none were). 5th and 95th percentiles: PMC 10.00-12.00; PME 17.44-20.75; OPP 13.00-15.00.

## 5. Reproduce

```python
import random
def crossings(TC, C, E, TE, grid=range(4, 41)):
    m = len(TC); g = list(grid)
    tc = [sum(x >= p for x in TC) for p in g]
    nc = [m - sum(x >= p for x in C) for p in g]
    ne = [m - sum(x <= p for x in E) for p in g]
    te = [sum(x <= p for x in TE) for p in g]
    def cross(a, b):
        for i in range(len(g) - 1):
            d0, d1 = a[i] - b[i], a[i + 1] - b[i + 1]
            if d0 >= 0 and d1 <= 0:
                return g[i] if d0 == d1 else g[i] + d0 / (d0 - d1)
    return cross(tc, nc), cross(ne, te), cross(tc, te)   # PMC, PME, OPP
```
