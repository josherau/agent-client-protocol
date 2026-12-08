# Early-pay math and card ranges

## Contents
1. Annualized discount return table (recomputed)
2. Virtual-card ranges and verification status
3. Terms-extension value table

## 1. Annualized discount return

Simple = d ÷ (1 − d) × 365 ÷ (N − D). Compounded = (1 + d ÷ (1 − d))^(365 ÷ (N − D)) − 1. Recomputed in Python on 2026-12-07.

| Terms | Days accelerated | Simple | Compounded |
|---|---|---|---|
| 2/10 net 30 | 20 | 37.2% | 44.6% |
| 1/10 net 30 | 20 | 18.4% | 20.1% |
| 2/10 net 45 | 35 | 21.3% | 23.5% |
| 2/10 net 60 | 50 | 14.9% | 15.9% |
| 1/15 net 30 | 15 | 24.6% | 27.7% |

Note: the research file lists 1/15 net 30 as 24.5% in one place and 24.6% in another; the recomputed value is 24.6%. On a 360-day basis 2/10 net 30 is 36.7%.

## 2. Virtual-card ranges (vendor-sourced, verified via search 2026-12-07)

| Item | Range | Source / caveat |
|---|---|---|
| Net rebate to payer, B2B virtual card | 1%-2% typical; mid-market 1.0%-1.5%; up to 2.0% at higher volume tiers; 1.25% used as a working assumption | Corpay blog (card-program vendor). No independent survey found. [unverified at primary source: vendor claim (Corpay, Visa); issuer/network terms not reachable from this environment] |
| Visa B2B virtual payments interchange | Single 2% rate from Oct 2025, replacing a tiered 0.80%-2% schedule (as reported by the vendor) | Vendor-cited; verify with the issuer [unverified at primary source: vendor claim (Corpay, Visa); issuer/network terms not reachable from this environment] |
| Share of AP eligible for card | 40%-70% of AP, by industry and vendor mix | Vendor-sourced |
| Supplier acceptance | Self-service enrollment 20%-35%; managed enrollment 40%-60%; some mid-market programs >70% (Visa 2024 research as cited by the vendor) | Vendor-cited |
| Supplier cost of acceptance | Research file: 2.5%-3.5% | `[Est]`; when the supplier surcharges, the net benefit can go negative |

Treat all as `[Est]` until the issuer's actual rebate schedule and supplier enrollment results are in hand. Confirm the headline rate in the card agreement (it can vary by transaction type, large-ticket rate, and cap).

## 3. Terms-extension value (one-time cash = days × annual COGS ÷ 365)

| Annual COGS (USD) | +5 days | +10 days | +15 days |
|---|---|---|---|
| 5,000,000 | 68,493 | 136,986 | 205,479 |
| 10,000,000 | 136,986 | 273,973 | 410,959 |
| 20,000,000 | 273,973 | 547,945 | 821,918 |

Annual benefit = cash × cost of capital (e.g., 9%).
