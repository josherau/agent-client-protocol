# Lever economics: worked examples for the tax lens

Contents: 1. Rules for these examples · 2. Operating levers · 3. Exit and capital levers · 4. Never-list economics · 5. Screen template

As of 2026-12-08. Every example comes from the tax strategy atlas (`resources/tax-strategy-atlas/building-blocks-*.md`), at the atlas assumed rates. They illustrate arithmetic, not advice. Use the client's own rates from CLIENT.md before showing a USD figure to a client.

## 1. Rules for these examples

- Atlas assumed rates: 37% ordinary, 20% LTCG, 3.8% NIIT (§1411), 25% unrecaptured §1250, 28% on the taxable part of §1202 gain, 21% C corporation.
- [Calc] = arithmetic on stated inputs; [Est] = an atlas author estimate.
- A deduction that only shifts timing is shown nominal here; value it at PV with the formula in SKILL.md.

## 2. Operating levers

| Lever | Inputs | Arithmetic | Result | Atlas entry |
|---|---|---|---|---|
| Augusta Rule §280A(g) | 12 meeting days at USD 1,500/day comparable venue rate; owner at 37% | 12 × 1,500 = 18,000 deducted by the S corp, excluded by the owner; 18,000 × 37% | USD 6,660/yr [Calc]; lost entirely on the 15th rental day | Ops, Augusta Rule |
| Hire your children §3121(b)(3) | Sole prop at 37% pays a 16-year-old USD 15,000 for 600 documented hours | 15,000 × 37% = 5,550 business saving; child's standard deduction lesser of 16,100 and 15,000 + 450 = 15,450, so child tax 0 | USD 5,550 income tax plus FICA avoided [Calc] | Ops, hiring your children |
| §45S paid leave | USD 40,000 of leave paid at 100% of wages | 12.5% + 0.25 × 50 = 25%; 25% × 40,000 | USD 10,000 credit [Calc] | Ops 3.3 |
| §45F child care | Small business spends USD 1,000,000 on a facility | 50% × 1,000,000 = 500,000, below the USD 600,000 cap | USD 500,000 credit [Calc] | Ops 3.5 |
| §41 ASC | QREs USD 800,000; prior 3-yr average USD 400,000 | Base 50% × 400,000 = 200,000; 14% × (800,000 − 200,000) | USD 84,000 credit [Calc] | Ops, research credit |
| NOL §172 | C corp NOL carryforward USD 1,000,000; taxable income USD 800,000 | 80% × 800,000 = 640,000 used; 160,000 × 21% = 33,600 vs 168,000 | USD 134,400 saved; USD 360,000 carries forward [Calc] | Ops, NOL |
| Equipment §179 / bonus | USD 400,000 machine, owner at 37% | 400,000 × 37% | USD 148,000 deferral (PV only); recaptured at ordinary rates on sale (§1245) [Calc] | Ops §179; Capital §1245 |

## 3. Exit and capital levers

| Lever | Inputs | Arithmetic | Result | Atlas entry |
|---|---|---|---|---|
| QSBS §1202 at 4 years | Stock acquired Aug 2025, USD 12,000,000 gain in Aug 2029 | 75% excluded = 9,000,000; 3,000,000 × (28% + 3.8%) = 954,000 vs 12,000,000 × 23.8% = 2,856,000 | USD 1,902,000 saved; USD 2,856,000 at 5 years | Capital §1202 |
| §1045 rollover | QSBS held 8 months, gain USD 1,500,000, USD 2,000,000 reinvested in 60 days | 1,500,000 × 23.8% | USD 357,000 deferred | Capital §1045 |
| §338(h)(10) step-up | Price USD 10,000,000, asset basis USD 3,000,000, buyer at 25% | 7,000,000 ÷ 15 = 466,667/yr; 7,000,000 × 25% | USD 1,750,000 nominal to the buyer | Capital §338(h)(10) |
| §1245 recapture | Asset expensed (USD 600,000 cost) sold for USD 400,000 | 400,000 × 37% = 148,000 vs 400,000 × 20% = 80,000 | USD 68,000 extra tax at sale | Capital §1245 |
| IC-DISC | S corp exporter: USD 20,000,000 export sales, USD 4,000,000 CTI | 50% commission = 2,000,000; × 37% = 740,000 saved; dividend × 23.8% = 476,000 | About USD 264,000/yr net [Est: assumes qualified-dividend rates] | Capital IC-DISC |
| FDDEI §250 | C corp, USD 5,000,000 FDDEI | 5,000,000 × 33.34% = 1,667,000; × 21% | USD 350,070 saved; effective rate about 14.0% | Capital §250 |
| CRT §664 before a binding sale | USD 5,000,000 stock, USD 500,000 basis, 5% CRUT | 4,500,000 × 23.8% | USD 1,071,000 of immediate tax avoided, deferred through payouts; year-1 payout USD 250,000 | Capital CRT |
| Disguised sale trap §707 | Property worth USD 2,000,000, basis 500,000; USD 1,000,000 cash within 18 months | 50% sold; 750,000 gain × 23.8% | About USD 178,500 tax triggered | Capital §707 |

## 4. Never-list economics

| Pitch | Inputs | Pitched benefit | Reasonable worst case |
|---|---|---|---|
| Syndicated conservation easement | USD 200,000 in; USD 600,000 deduction allocated (3.0 ×, above 2.5 ×) | 600,000 × 37% = USD 222,000 | 222,000 tax + 40% penalty 88,800 (§6662(h)(2)(D)) = USD 310,800 plus interest, against a USD 200,000 outlay; no reasonable-cause defense |
| Micro-captive | USD 1,500,000 premium/yr at 21% | USD 315,000/yr | If listed (loss ratio under 30%): §6707A up to USD 200,000/yr for a corporation, §6662A 30% × 315,000 = USD 94,500, statute open (§6501(c)(10)) |
| Any listed transaction, natural person | USD 1,000,000 tax decrease, no Form 8886 | USD 1,000,000 | §6707A USD 100,000 cap + §6662A 30% = USD 300,000 if disallowed + open statute |

## 5. Screen template

| Lever | Tier | PV saving [Calc] | Implementation cost [Data: quote] | P(challenge) [Est] | Tax + penalty + interest + fees if lost | Expected defense cost | Ratio | Pursue / park / drop |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

Ratio = PV saving ÷ (implementation cost + expected defense cost); pursue at 2 or more [H]. AVOID tier is dropped whatever the ratio.
