# Working capital benchmarks (as of 2026-12-07)

## Contents
1. Published surveys (verified via web 2026-12-07)
2. SMB industry ranges (practitioner estimates)
3. How to use, and what not to do

## 1. Published surveys

| Source | Edition / data year | Figure | Scope caveat | Status |
|---|---|---|---|---|
| Hackett Group, US Working Capital Survey | 2025 edition (Aug 2025; FY2024 data) | CCC improved 4% to 37 days; driven by payables (DPO +3%); DSO deteriorated for the second straight year; DIO slightly worse. One release gives DPO as 59 days. | 1,000 largest US non-financial companies; not an SMB benchmark | Reported (BusinessWire release 2025-08-18). DSO/DIO day counts not retrieved. [unverified at primary source: publisher sites (thehackettgroup.com, pwc.co.uk, jpmorgan.com, allianz.com) not reachable; figures from press snippets] |
| Hackett Group, North American Working Capital Survey | 2026 edition (FY2025 data) | CCC 38.4 days, down 0.2 days; all of the gain from payables; excess working capital up 12% to a record USD 1.94 trillion; receivables called the largest and fastest-growing source of inefficiency | Same sample type | Reported via press coverage. **Does not reconcile with the 37-day 2025 figure** (different sample or baseline); quote each edition on its own and flag the break. [unverified at primary source: publisher sites (thehackettgroup.com, pwc.co.uk, jpmorgan.com, allianz.com) not reachable; figures from press snippets] |
| Hackett Group, European Working Capital Survey | 2025 edition (Nov 2025; FY2024) | CCC 44.8 days (DSO 48.5, DIO 68.9, DPO 72.6), third straight yearly deterioration | Europe | Reported [unverified at primary source: publisher sites (thehackettgroup.com, pwc.co.uk, jpmorgan.com, allianz.com) not reachable; figures from press snippets] |
| Hackett Group, European Working Capital Survey | 2026 edition (FY2025) | CCC improved 1.8 days (4%); DPO fell 3.3 days | Europe | Reported (headline only) [unverified at primary source: publisher sites (thehackettgroup.com, pwc.co.uk, jpmorgan.com, allianz.com) not reachable; figures from press snippets] |
| PwC, Working Capital Study | 2025/26 (17,000+ companies, global) | Direction: DSO and DIO drifting back toward pandemic-era peaks; large companies offset by stretching DPO | Global, large-cap-weighted | Direction verified; **headline NWC days not retrieved. Verify current.** [unverified at primary source: publisher sites (thehackettgroup.com, pwc.co.uk, jpmorgan.com, allianz.com) not reachable; figures from press snippets] |
| J.P. Morgan, Working Capital Index | 2024 edition (FY2023) | Trapped working capital about USD 707 billion, up 40% vs pre-pandemic; S&P 1500 CCC lengthened 2.4 days; 67% reported longer DSO, 76% higher DIO | S&P 1500 | Reported. **2025 edition not located. Verify current.** [unverified at primary source: publisher sites (thehackettgroup.com, pwc.co.uk, jpmorgan.com, allianz.com) not reachable; figures from press snippets] |
| Allianz Research (global DSO/CCC note, 2026) | 2014-2025 | DIO explains almost 80% of the CCC level over 2014-2025; North America CCC shortened 2.2 days in 2025 | Global sector panel | Reported via search snippet [unverified at primary source: publisher sites (thehackettgroup.com, pwc.co.uk, jpmorgan.com, allianz.com) not reachable; figures from press snippets] |
| PYMNTS "24-Day Advantage" | 2025 | Top performers CCC 24.2 days vs bottom 44.4 | Vendor-sponsored; methodology unclear | `[Est]`, do not cite to a board without the primary report |

Decomposition of the Hackett 2025 / 2026 US figures into DSO and DIO: pull from the free-registration Hackett report before quoting; do not infer.

## 2. SMB industry ranges (practitioner estimates, `[Est]`)

Replace with RMA Annual Statement Studies or D&B BizMiner for the client's NAICS before quoting.

| Industry | DSO | DIO | Note |
|---|---|---|---|
| Professional services | 45-60 | n/a | Include unbilled WIP |
| Construction | 55-75 | n/a | Retainage inflates DSO; separate retainage receivable |
| Manufacturing | 40-55 | 60-90 | |
| Distribution | 35-50 | 45-75 | |
| SaaS | 30-50 | n/a | Annual billing; NWC typically negative from deferred revenue |
| Local services, B2C | <15 | n/a | |
| Local services, B2B commercial | 40-60 | n/a | |

Lender tie-in (`[Est]`, typical ABL practice): AR advance rate 80-90% on eligible AR (commonly under 90 days from invoice); inventory 50-65% of eligible cost. Use `abl-borrowing-base` for actual terms.

## 3. How to use

- Quote a survey as "Hackett 2026 NA survey, 1,000 largest US non-financials, FY2025: CCC 38.4 days." Never "industry CCC is 38 days."
- A company 20 days worse than a large-cap survey is not automatically inefficient: small companies lack bargaining power on both sides.
- Convention: confirm the survey's balance and day-count convention in the full report before comparing it with an ending- or average-balance calculation. The press releases do not state it.
