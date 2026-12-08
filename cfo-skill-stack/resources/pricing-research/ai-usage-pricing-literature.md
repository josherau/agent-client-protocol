# AI / usage-based / platform + service pricing: practitioner and research literature

Prepared 2026-12-08. Evidence tiers: **[FETCHED-SEARCH]** = content seen in a search result excerpt this session (the publisher host was not fetchable from this sandbox, so full text was NOT read); **[KNOWLEDGE]** = established framework from the author's published books or papers, stated from background knowledge and NOT re-fetched. Treat every number here as SECONDARY unless it is a statute. Full page-level verification needs the user to allow the publisher hosts (bvp.com, stripe.com, mckinsey.com, a16z.com, growthunhinged.com, simon-kucher.com).

Framing for this engagement: platform = "rails" (infrastructure on every unit); service = "reads" (human or AI interpretation per unit). Each section ends with a **Decision rule** for that split.

## 1. Value metric selection
- Stripe: define the *value metric* before the *charge metric*; successful AI monetization starts one step earlier than choosing how to bill. Stripe, "A framework for pricing AI products", https://stripe.com/us/blog/a-framework-for-pricing-ai-products [FETCHED-SEARCH]. Date not captured.
- Ramanujam and Tacke, *Monetizing Innovation* (Wiley, 2016): have the willingness-to-pay conversation while the product is still a concept; "design the product around the price"; four failure modes (feature shock, minivation, hidden gem, undead). First Round Review adaptation: https://review.firstround.com/its-price-before-product-period/ [FETCHED-SEARCH].
- Ibbaka (Steven Forth): price on the *job* the agent performs; outcome pricing is relevant mainly when the agent takes an action on the customer's behalf so value can be evaluated. https://impactpricing.com (Impact Pricing podcast) [FETCHED-SEARCH].
- Nagle, Müller, Gruyaert, *The Strategy and Tactics of Pricing* (7th ed., Routledge): price = economic value (next-best alternative reference price + differentiation value); segment, then fence. https://www.routledge.com/9781032016825 [FETCHED-SEARCH, TOC only].
- **Decision rule:** the value metric must (a) scale with value the buyer perceives, (b) be countable without dispute, (c) track your cost-to-serve loosely. For a diagnostic read the natural value metric is "interpreted study delivered"; the platform fee should be tied to something else (connected devices/sites/capacity), never to reads, or it double-charges the same unit.

## 2. Hybrid platform fee + usage
- Stripe survey: 56% of AI-company leaders use a hybrid subscription + usage model; 38% pure usage. Hybrid suits variable usage; pure usage without spend controls causes bill-shock and renewal risk. Stripe guide, https://stripe.com/guides/pricing-ai-products-lessons-from-leading-ai-companies [FETCHED-SEARCH].
- Kyle Poyar, "2025 State of B2B Monetization" (survey April-May 2025, 240+ companies, typical $1-20M ARR): hybrid 27% to 41% in 12 months; flat-fee 29% to 22%; seat-based 21% to 15%; 3 in 4 changed pricing in the past year; outcome-based primary model only 5% today, 25% expect by 2028. https://www.growthunhinged.com/p/2025-state-of-b2b-monetization [FETCHED-SEARCH, report partly paywalled].
- Bain: of 30+ SaaS vendors adding gen-AI, most adopted hybrid; most lack telemetry/billing/finance infrastructure for usage models. https://www.bain.com/insights/per-seat-software-pricing-isnt-dead-but-new-models-are-gaining-steam/ [FETCHED-SEARCH].
- **Decision rule:** base fee covers the fixed cost and risk of keeping rails live (onboarding, integration, uptime, compliance), is charged regardless of reads, and is sized so that a customer who does zero reads still covers its allocated fixed cost. Usage covers variable cost plus margin. Include a minimum commit if the base is waived.

## 3. Credits / prepaid drawdown
- Chargebee: prepaid credits pull cash forward and add an abstraction layer over messy compute cost. https://www.chargebee.com/resources/pricing-labs/prepaid-credit-pricing-guide/ [FETCHED-SEARCH, vendor].
- HubSpot (citing PricingSaaS): credit models among top-500 AI/SaaS grew 126% in 2025 vs prior year; (citing Bain) about 65% hybrid. Vendor blog, SECONDARY; verify before quoting. https://blog.hubspot.com/website/ai-credits-buyers-guide [FETCHED-SEARCH].
- **Decision rule:** credits fit when reads come in different sizes (e.g. standard vs complex study) and you want one wallet. Fix expiry and breakage policy in the contract; breakage is revenue only if recognised per ASC 606 expected-breakage rules (not researched here). In healthcare, credits purchased by a referral source are still remuneration analysis territory; see the legal guardrails file.

## 4. Outcome-based pricing
- Intercom Fin: $0.99 per resolved conversation (Fin Voice $1.99); one outcome billed per conversation; resolution = customer confirms or exits without further help. https://fin.ai/en/pricing , https://stripe.com/customers/fin-ai [FETCHED-SEARCH, vendor primary for price].
- Bessemer, "The AI pricing and monetization playbook" https://www.bvp.com/atlas/the-ai-pricing-and-monetization-playbook : outcome pricing raises deal-sizing questions; workflow pricing works when complexity range is bounded enough to avoid margin erosion [FETCHED-SEARCH, excerpt via search tool].
- CRV arithmetic: at $0.99 per outcome one attempt per success leaves ~45% gross margin; two attempts per success is underwater. https://www.crv.com/content/ai-pricing-models [FETCHED-SEARCH, SECONDARY].
- Bain: only ~10% of AI/hybrid meters are outcome-based; support is the main home. https://www.bain.com/es-es/insights/ai-pricing-a-reality-check-on-effort-usage-and-outcomes/ [FETCHED-SEARCH].
- **Decision rule for "per finding":** define the billable event unambiguously and from inputs the vendor cannot manipulate. In diagnostics, never price per *positive* finding paid by a referral source: it rewards positives, invites upcoding-style incentives, and is hard to square with the AKS (see legal file). Price per *completed read* regardless of result; carry any outcome upside in a separate, FMV-tested, written outcomes arrangement (42 CFR 1001.952(d)(2) exists for this).

## 5. Seat to usage migration
- Gartner/Forrester commentary and Bain: seat unbundled from execution; hybrid (per-user + AI usage) most common; agents are not consistent units of work (same per-action price, very different retries). https://www.techtarget.com/news/AI-agents-are-changing-the-math-on-software-spending/846341/ [FETCHED-SEARCH].
- **Decision rule:** a per-seat meter makes no sense for a read service where the buyer's people do not touch the output. Seats may still price the *workspace* (reviewers, admins).

## 6. AI gross margin and inference cost-to-serve
- a16z (Casado, Bornstein, Feb 2020), "The New Business of AI": AI company gross margins often 50-60% vs 60-80%+ for SaaS; drivers: cloud infrastructure and human-in-the-loop support. https://a16z.com/the-new-business-of-ai-and-how-its-different-from-traditional-software/ [FETCHED-SEARCH].
- a16z later: app margins from ~50-60% up to 90% in a few cases (2023); inference cost per token fell 10x-100x+ in 18 months ("Questioning margins is a boring cliché"). https://a16z.com/questioning-margins-is-a-boring-cliche [FETCHED-SEARCH].
- Bessemer founder edition: AI 50-60% gross margin vs 80-90% classic SaaS (founder-edition PDF https://www.bvp.com/assets/uploads/2026/02/The-AI-pricing-playbook-for-founders-5-min-read-for-founders.pdf) [FETCHED-SEARCH, excerpt only].
- Poyar survey: internal costs and margins were the most-cited input to AI pricing.
- **Decision rule:** for a service that includes a clinician in the loop, cost-to-serve is dominated by human minutes, not inference. Model contribution margin per read at p50 and p90 handling time, with the human-review rate as the key sensitivity. Never let the price floor sit below fully loaded p90 cost.

## 7. Price fences, good/better/best, minimum commits, overage, ramp deals
- Nagle: four fence types (buyer identification, purchase location, time of purchase, purchase quantity) [FETCHED-SEARCH TOC; framework KNOWLEDGE].
- Simon-Kucher software study (500+ execs): only 35% of SaaS firms apply annual escalators on multi-year contracts; most leave 11-17% of revenue unrealised by weak selling/contracting/pricing process (SK's own survey, not independent). https://www.simon-kucher.com/en-us/pricing [FETCHED-SEARCH].
- **Decision rule:** volume tiers are a quantity fence; reward committed volume, not referral volume (healthcare caveat). Overage at a rate at or above the committed rate, never lower. Ramp deals: pre-agree step-ups in writing, with the rate card fixed for the term.

## 8. Rate-card governance and no-discount policy
- Simon-Kucher "Four pricing mistakes you're probably making": lack of seller price accountability, 2-5% revenue cost in one project (anecdotal). https://www.simon-kucher.com/en/insights/four-pricing-mistakes-youre-probably-making [FETCHED-SEARCH].
- **Decision rule:** one published rate card; discounts only by pre-set volume tier or term; any exception needs finance sign-off and a written reason. In healthcare a "no side deals" rule is also a compliance control: every concession must be in the one signed agreement (AKS safe harbors require the writing to cover all arrangements).

## 9. Price as positioning
- Ramanujam/Nagle frameworks: low price signals low value to buyers who cannot assess quality directly [KNOWLEDGE]. Buyers of clinical interpretation cannot cheaply assess read quality, so a very low per-read price can read as low quality or as a non-FMV inducement.
- **Decision rule:** if the CFO hears "$10 is nothing to us" from a large buyer, test whether the price is below the buyer's internal cost of the same task (under-pricing) or below the reserve price at which they stop scrutinising. Probe with Van Westendorp "too cheap" question before moving.

## 10. Two-sided / network pricing ("interchange vs issuer")
- Rochet and Tirole, "Cooperation among competitors: some economics of payment card associations", RAND J. Econ. 33(4), 2002, pp. 549-570 https://econpapers.repec.org/RePEc:rje:randje:v:33:y:2002:i:winter:p:549-570 ; and "Two-sided markets: a progress report" (2006). Optimal platform pricing is skewed toward the side with higher elasticity and lower cross-side externality; the fee depends on cost split and elasticities on each side [FETCHED-SEARCH, abstracts].
- **Decision rule:** if the platform has two paying sides (e.g. device/site operator sending studies and clinician network reading them), price the side that is price-sensitive and whose presence attracts the other low or zero. In healthcare, "zero" on the referral-source side is exactly the AKS "free platform" problem. Any subsidy must be justified under a safe harbor or by separate FMV consideration.

## 11. Land and expand
- Common pattern: low-friction entry, expand by sites/volume; Poyar and Bessemer both stress usage as the expansion engine [KNOWLEDGE + search excerpts].
- **Decision rule:** a pilot must have a written end date, a pre-agreed conversion price, and a paid component. Free pilots to referral sources are the highest AKS-risk pattern.

## 12. Willingness-to-pay methods
- Van Westendorp (1976): four thresholds (too cheap, bargain, expensive, too expensive); good for range finding; ignores competitors. Gabor-Granger: sequential price points, demand curve and revenue-max price. Conjoint: price traded against features; the only one of the four giving WTP in feature context. MaxDiff: ranks features, no prices; often precedes conjoint. https://conjointly.com/blog/gabor-granger-or-van-westendorp/ , https://conjointly.com/blog/conjoint-vs-maxdiff-analysis/ [FETCHED-SEARCH, vendor explainers].
- Caveat: stated WTP overstates revealed WTP; B2B has multi-stakeholder procurement that surveys miss [KNOWLEDGE].
- **Decision rule:** small-n B2B (tens of buyers): 8-12 structured value interviews (Ramanujam's WTP talk) plus Van Westendorp per segment; use conjoint only with 100+ qualified respondents.

## 13. Pricing pilots and B2B A/B tests
- B2B cannot randomise list price across visible peers without fairness and, in healthcare, FMV/discrimination risk. Alternatives: staggered cohorts by new-customer date, different packaging for new cohorts, geographic holdouts [KNOWLEDGE].
- **Decision rule:** test packaging and fences, not the same service at two prices to similar buyers; document the rationale for each price (FMV file).

## 14. Price communication and grandfathering
- Poyar: public pricing transparency "hasn't spread as expected" in B2B.
- Simon-Kucher: firms realise less than half of announced increases on average (SK claim, secondary).
- **Decision rule:** give notice per contract; grandfather for the contract term only, with a dated sunset; apply annual escalators at signing (CPI-linked or fixed %).

## 15. Value of getting price right
- McKinsey, "The power of pricing" (McKinsey Quarterly, 2003): a 1% price rise with constant volume lifts operating profit ~8% for a typical S&P 1500 company; later piece cites 8.7% for the Global 1200; distribution research cites a larger effect (a 22% EBITDA-margin figure was in the excerpt). https://www.mckinsey.com/capabilities/operations/our-insights/the-power-of-pricing , https://www.mckinsey.com/capabilities/growth-marketing-and-sales/our-insights/using-big-data-to-make-better-pricing-decisions [FETCHED-SEARCH]. Caveat: depends on margin structure; for a low-margin AI service the multiplier is larger, for a high-margin one smaller.

## Not covered (gaps)
Metronome and Orb usage-pricing reports, OpenView's usage-based pricing report, BCG, and Professional Pricing Society material did not surface in the searches run; no claims are made about them. Ibbaka's specific "Agent Pricing Layer Cake" contents were not retrieved.
