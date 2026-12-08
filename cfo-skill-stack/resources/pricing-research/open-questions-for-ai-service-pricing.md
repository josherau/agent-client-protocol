# Questions to answer before setting a rate card (AI diagnostic-read service)

Written from the viewpoint of a CFO who has priced healthcare and AI services for 30 years. A rate card should not be released until each question has an owner, an answer and evidence on file.

## A. Cost-to-serve
1. What is the fully loaded cost of one read at p50 and p90 handling time, split inference, human review, QA, support, cloud, and EHR/integration?
2. What share of reads need human review or escalation today, and what is the target? What does each extra percentage point cost?
3. What is the fixed cost of the rails (uptime, security, compliance, integration engineering) per active site, and at what site count does it cover itself?
4. How does cost change with volume (inference price drops, reviewer productivity)? Which cost is contractually locked (model vendor, cloud commits)?
5. What is the cost of a failed or repeated read, and who bears it (retries, re-reads, disputes)?
6. What is the cost of onboarding a site and how long to first read? Is it charged or amortised?
7. Gross-margin floor: below what price do we refuse the deal?

## B. Value and willingness to pay by segment
8. Who is the economic buyer in each segment (hospital, clinic, nonprofit, payer, device maker) and who is the user?
9. What does the buyer do today (in-house reader, tele-ECG vendor, no read) and what does that cost per ECG including delay and error?
10. What is the buyer's reimbursement per ECG and per AI add-on, and is the AI read billable at all in that setting?
11. What value metric do buyers accept as countable (read, site, device, patient panel)? Test with 8-12 interviews per segment.
12. What do buyers say is too cheap (quality signal) as well as too expensive? (Van Westendorp per segment.)
13. Which segments are price-insensitive but compliance-sensitive (e.g. nonprofits with related-party rules)?
14. What is the price of the next-best alternative and the differentiation value over it?

## C. Competition
15. Who else sells AI-ECG reads or algorithms at the target buyers, what do they charge (obtain quotes), and what do they bundle?
16. What would a buyer pay a tele-ECG overread group per read today (US quotes, not UK 2018 data)?
17. Could a device maker or EHR vendor bundle similar AI at zero marginal price?
18. How defensible is our read quality (validation data, FDA status of each algorithm)?

## D. Reimbursement
19. For each setting (office, hospital outpatient, Medicaid in target states, commercial), what is the actual paid amount for 93000, 93005, 93010 and for any AI add-on, in CY2026 and CY2027? (CMS files, not aggregators.) ANSWERED for Medicare national PFS/OPPS and for Florida Medicaid in healthcare-ai-pricing-and-reimbursement.md sections 1.2, 1.3 and 3 (93000 $15.36 CY2026 / $14.68 CY2027; 93010 $8.35 / $8.16); commercial payers and other states remain open.
20. Do 0764T/0765T or successor codes pay in each target setting (OPPS: yes, APC 5734 $135.93 CY2026; APC 1503 O1 $150.50 CY2027; PFS and Florida Medicaid: no payment line found), and who is the billing entity: the buyer, us, or the reading clinician?
21. Is our read a service the buyer bills (and thus must be priced under their billing ceiling) or a platform fee the buyer absorbs?
22. What did CY2027 PFS and OPPS final rules say about SaaS/AI payment, and does it change a 2027 contract? OPPS: SaMS policy, status indicator O1, new technology APCs, interim (91 FR 70612-20); PFS SaaS discussion not read end to end.
23. What is Florida Medicaid's actual rate for each code (AHCA schedule)? ANSWERED for 2026: 93000 $11.95, 93005 $5.34, 93010 $6.49, 92229 $36.37; 2027 schedule not yet published.
24. If CMS does not pay for the AI element, what is the buyer's reason to pay, and is it an operating-budget buyer?

## E. Legal
25. Does any buyer, reader, or referral source have an ownership or compensation tie to us or our affiliates? (AKS, Stark, 4958.)
26. Is every price element (platform, equipment, reads, data rights, support) at FMV, with an FMV file? Who signs off?
27. Is any item provided free or below FMV (platform, equipment, pilots, reads)? What safe harbor or analysis supports it?
28. Does any price vary with federal-program volume, collections or positive findings?
29. How is the legal structure split between professional reads and MSO/platform services in Florida (Fla. Stat. 458.331(1)(i), CPOM)? Counsel opinion required; statute text of 458.331(1)(i), 456.054 and 817.505 now verified (guardrails file section 4); Florida CPOM case law not verified.
30. For nonprofit counterparties, has an independent body approved the price with comparables and contemporaneous minutes?
31. Does the contract grant data rights for model training, and is it priced separately from services? BAA in place for all subprocessors?
32. Which states beyond Florida, and what do their CPOM, fee-splitting and fee-schedule rules say?

## F. Contract structure
33. What is the base fee, what does it cover, and is it payable even at zero reads?
34. What are the read tiers, the fence (units of vendor service only), the overage rate, the minimum commit, and the ramp?
35. Are prepaid credits offered, with expiry and breakage terms, and how will revenue be recognised?
36. What is the term, the price-escalator, the termination right, and the grandfathering rule at list-price changes?
37. How are service levels, turnaround, error and liability priced, and who carries malpractice and cyber exposure?
38. Is there one master agreement that covers every arrangement between the parties?
39. How is a read defined and metered (billable event, disputes, audit trail)?

## G. Governance
40. Who owns the rate card and who may grant exceptions? What is the written discount policy and approval matrix?
41. How are price decisions documented (value/cost model, FMV memo, comparables) and retained?
42. What is the review cadence (quarterly margin review, annual rate review against CMS rule changes and inference-cost changes)?
43. What metrics tell us the price is wrong (win rate, discount rate, realised vs list, gross margin per read, churn, usage per site)?
44. Who runs pricing pilots and A/B packaging tests, and what compliance review applies?
45. What is the escalation path when a deal asks for a concession that touches a legal guardrail?
