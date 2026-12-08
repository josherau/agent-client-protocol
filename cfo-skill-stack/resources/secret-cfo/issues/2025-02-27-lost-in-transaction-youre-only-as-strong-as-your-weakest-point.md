# Lost in Transaction: you're only as strong as your weakest point (payment fraud controls)

- **Date:** 2025-02-27
- **Newsletter:** Spotlight (special edition, produced with Brex)
- **Gmail display_url:** https://mail.google.com/mail/u/0/#inbox/195488c0dd36dd83
- **Tags:** payment fraud, vendor master data, authorization matrix, segregation of duties, P-card controls, vendor diligence, callback controls, deepfake fraud, incident response
- **Issue character:** framework (eight-step control checklist plus a five-step incident response list), with a fraud war story from the author's career. Sponsor: Brex (corporate cards and spend management); the sponsor's product copy and the Brex EVP's quotes are used as commentary, and the product pitch is omitted.

## Core argument
Payment controls are only as strong as their weakest point, and fraudsters target the last line of defence (vendor master data and bank details). Build a control culture with a live authorisation matrix, card or other protected payment methods, automated vendor and payment workflows, rigorous vendor diligence, extra care for global payments, awareness of AI-enabled impersonation, and a culture of healthy scepticism. When fraud happens, act fast: freeze, re-release on positive pay, define the blast radius and push for recovery.

## Playbook / framework
**Eight steps to reduce payment risk:**
1. **Drink your own champagne.** Walk through the new-vendor, master-data-change and payment processes yourself, live, not delegated. You get a firsthand feel for the risk and may spot high-risk vendors, overlaps and manual payments.
2. **Keep the authorisation matrix live.** It is the most important control on spend, payments and commitments; combine it with segregation of duties. Delegated authority should not exceed the trust you have in the person. Review levels at least quarterly and have the CFO sign off until satisfied. Keep internal approval workflows consistent with end-of-chain payment approvals (bill pay and bank). Common weakness: matrices set once and not updated when people leave or markets shift.
3. **Use payment methods with protections.** Pay by card where you can: spend limits by person, vendor, spend type, transaction and period; real-time visibility; a dispute route; issuers' fraud monitoring; rewards and float. A wire is gone once sent. Where a wire is necessary, apply compliance and approval procedures carefully.
4. **Automate vendor and payment workflows.** Workflow software gives an audit trail and system controls. Where one back-office person can change vendor master data alone, there is a major hole.
5. **Perform rigorous vendor diligence.** Know who you pay. When bank details or addresses change, understand why through a defined process. Forged documents, fake websites and multiple contacts are common. AI voice and video fakes make the callback an imperfect control.
6. **Give extra care to global payments.** Local regulations, customs and practices differ. Do not assume home-market norms apply. Use your auditor or another adviser with global presence to find a local contact, and set up local best practice before you need it. The author gives an example of a jurisdiction-specific compliance question that needs local expertise.
7. **Keep an eye on emerging fraud tech.** Voice cloning from public earnings calls, fake websites and fake credentials mean traditional failsafes (such as callback) are less reliable. Expect to spend more on voiceprint, biometric and real-time transaction monitoring tools.
8. **Build a culture of skepticism.** Payment fraud failures are usually execution failures, which are culture failures. Regular training makes it safe to call out threats. "Trust no one. Ever." (a quote from a fictional TV CEO, used as a joke).

**If fraud is found (incident response):**
1. Trigger a formal incident response and communicate clearly. The board will look to the CFO.
2. Stop all payments until under control. A second or third fraudulent payment is worse.
3. Put all payments on positive release: elevate sign-offs by one or two layers, verify every payment with a trusted vendor source, and rebuild the trusted vendor list.
4. Define the blast radius: time period, users, vendors, size and payment type, so the rest of the business is not held up longer than needed.
5. Pursue recovery at once. Settlement periods mean a payment caught in two days can often be pulled back; after ten days it may have dispersed. Call the bank and apply pressure. Check commercial crime insurance, though the author finds its exclusions limit its value.

**Author's experience:** twice in his career a team was caught by supplier-impersonation phishing: about $1.5m combined, with over 90% recovered each time. The fraud used social engineering and forged documents to change supplier bank details, and the control (callback or reviewer checks) was skipped on the day.

**Net-net:** the goal is a balance: over-locking payments can halt the business, so the CFO must manage payment risk in a way that helps growth.

**UK item:** the issue cites a deepfake scam at UK engineering firm Arup, reported as a £20 million loss (original currency kept, not converted).

## Questions he asks / tests he applies
- Have I personally walked through the vendor-change and payment process, live, in the last year?
- Is the authorisation matrix current, and does it match end-of-chain payment approvals?
- Can one person change vendor bank details alone?
- Would a callback catch an AI-cloned voice?
- If a fraudulent payment went out today, who triggers incident response and who calls the bank first?

## US fractional CFO application
- Carries over fully: the authorisation matrix, vendor master-data controls, callback and positive-pay approach, and the incident response steps apply directly to US SMB clients, many of whom rely on wires and small AP teams.
- Does not carry over: the global-payments and cross-border examples are for multinational groups; the US equivalent is a check with the client's bank on positive pay and ACH controls, and with the client's auditor or cyber insurer on coverage. The insurance-exclusions point is a reminder to read the policy.
- Flag (UK): Arup scam amount is in GBP as reported; no UK regulation is discussed.

## Maps to skills
`payment-fraud-controls` (vendor master and payment controls, positive pay, BEC defence), `internal-controls-design` (authorisation matrix, segregation of duties, delegation of authority, fraud-risk assessment), `saas-spend-audit` and `spend-and-vendor-optimization` (card programmes and vendor consolidation), `bank-counterparty-risk` (bank response and recovery), `erm-risk-register` (payment fraud on the risk register), `insurance-program-review` (crime cover and exclusions).
