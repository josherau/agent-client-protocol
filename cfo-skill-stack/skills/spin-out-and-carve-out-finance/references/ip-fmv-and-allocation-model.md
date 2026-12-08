# IP FMV and allocation model (reproduces the SKILL.md worked examples)

All inputs are hypothetical `[Est]`; USD. Replace each with client data and re-run. Verify law-dependent values at the cited primary source before use.

## 1. Allocation script (Python)

```python
pools = {"Finance": 1_200_000, "IT": 2_400_000, "HR": 900_000, "Facilities": 3_000_000}
drivers = {"Finance": 9_000_000/120_000_000, "IT": 40/800, "HR": 40/800, "Facilities": 6_000/150_000}
allocated = {k: pools[k]*drivers[k] for k in pools}
allocated["Legal"] = 90_000            # specific identification (time records)
standalone = {"Finance": 260_000, "IT": 210_000, "HR": 80_000, "Facilities": 150_000, "Legal": 120_000}
dis_synergy = sum(standalone.values()) - sum(allocated.values())   # 355,000
```

Expected: allocated 465,000; stand-alone 820,000; dis-synergy 355,000; carve-out operating income 2,235,000 (24.8%); stand-alone pro forma 1,880,000 (20.9%).

## 2. Relief-from-royalty script (Python)

```python
rev = [9.0, 12.0, 15.0, 18.0, 20.0]      # USD millions, years 1-5
roy, tax, r, g = 0.10, 0.25, 0.20, 0.03
cf = [x*roy*(1-tax) for x in rev]
pv = sum(c/(1+r)**t for t, c in enumerate(cf, 1))
tv = cf[-1]*(1+g)/(r-g)
fmv = pv + tv/(1+r)**5                   # 6.745 -> USD 6.75M
```

Sensitivity (USD M): royalty 8% 5.40; 10% 6.75; 12% 8.09. Discount rate 18% 7.76; 20% 6.75; 22% 5.95.

## 3. Equity and undervaluation script

```python
cash = 5.0
def parent_pct(ip): return ip/(ip+cash)
fmv_post = fmv + cash                    # 11.745
shifted = fmv - parent_pct(3.2)*fmv_post # 2.16
insider = 0.40*shifted                   # 0.86 if an insider vehicle buys 40% of the cash shares
```

## 4. FMV file checklist (one page per asset)

| Item | Evidence | Done |
|---|---|---|
| Asset description and legal status (issued, pending, trade secret, copyright) | Counsel schedule | |
| Ownership chain and any government or grant rights (Bayh-Dole, funder licences) | Grant files, `grants-and-federal-awards-finance` | |
| Method and why (Reg. §1.482-4 hierarchy) | Memo | |
| Realistic alternatives for each party (licence, build, buy, no deal) | Memo | |
| Inputs: revenue, margin, royalty benchmark, discount rate, life, terminal value, each tagged `[Data]` or `[Est]` | Model | |
| Range and sensitivity | Model | |
| Independent appraiser name, independence statement, date, standard of value | Appraisal report | |
| Board approval before the transfer, conflict-free vote, minutes | Minutes | |
| Form of consideration and tax form memo | Tax memo | |
| Periodic review date for any multi-year licence | Calendar | |

## 5. TSA schedule template

| Service | Scope and volume | Cost basis | Markup % and source | Monthly fee USD | Term | Exit plan and date | Cliff USD per year |
|---|---|---|---|---|---|---|---|
