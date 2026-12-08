# Deal-structure patterns: compliant vs trap

Contents: 1. Rails + reads to a billing provider · 2. Equipment for service · 3. Pilots and trials · 4. MSO-PC · 5. Hospital value-based contract · 6. Nonprofit related party · 7. Channel and OEM.

Row numbers refer to VERIFIED lines in `resources/pricing-research/_claims.jsonl`. Every "compliant" pattern still passes through the counsel gates in SKILL.md.

## 1. Rails + reads to a billing provider

| | Compliant pattern | Trap |
|---|---|---|
| Platform | FMV platform fee per site, own invoice line, fixed for ≥ 1 year | Platform free "because reads pay for it" (row 11) |
| Reads | Fixed fee per completed read, whatever the result, methodology set in advance (row 9) | Fee as a % of the buyer's collections, or per positive finding |
| Tiers | Volume bands on units of our service bought; disclosed (row 4) | Bands on the buyer's Medicare volume or referrals |
| Writing | One master agreement covering every arrangement | Side letters, verbal credits |

## 2. Equipment for service

- **Compliant:** an equipment lease at FMV rent, at least one year, rent fixed in advance, covering all equipment (row 7); FMV excludes proximity-to-referral value (row 8). Reads on the standard rate card, on a separate invoice. If the lessor refers patients to the lessee, no per-click rent (row 20).
- **Trap:** "Device free with a 3-year read commitment of N per month." The device is a different good from the reads, given free to induce their purchase (row 11).
- **Alternative:** sell the device at FMV with standard financing terms offered to all buyers on the same criteria.

## 3. Pilots and trials

- **Compliant (lower risk):** written; 60-90 days `[Est]`; at least the cost floor paid; criteria applied uniformly to every eligible buyer in the segment and unrelated to referrals; conversion price fixed in the pilot agreement; data collected only for the evaluation.
- **Trap:** open-ended free reads to a referral source; "pilot extensions" granted by sales; a free pilot offered only to high-referral practices.
- No safe harbor for free trials was verified: gate G1.

## 4. MSO-PC

- **Compliant pattern:** the PC (licensed physicians) bills the professional read and sets clinical protocols. The MSO provides the platform, scheduling, billing support and technology for a flat monthly fee or a fixed per-unit fee at FMV, documented by valuation.
- **Trap:** the MSO takes a percentage of PC collections for referred patients (Fla. Stat. 458.331(1)(i), row 74); the vendor sets or overrides interpretations (licensure, row 78; delegation, row 80).
- **Pricing check:** the MSO fee must stand on its own FMV even if the PC earns nothing that month.

## 5. Hospital value-based contract

- **Value test (not a price formula):** downstream value per AI read = flag rate × conversion to confirmatory service × hospital contribution per episode. Illustrative inputs `[Est]`, not benchmarks: 5% × 60% × USD 400 = USD 12.00 per read. The hospital's own OPPS payment for 0764T is USD 150.50 (CY2027, row 63).
- **Compliant price:** a fixed fee per completed AI read, or per site per month, set in advance at FMV and below the documented value.
- **Optional outcome element:** a quality bonus on a clinical-evidence measure (for example, turnaround or concordance with confirmatory testing), set in advance, FMV, not tied to referral volume (row 10). Counsel gate G6.
- **Trap:** a fee per positive finding, per echo ordered, or a share of downstream DRG or APC revenue (rows 3, 6).

## 6. Nonprofit related party

- Before the first invoice: the conflict-free board or committee approves the price; it obtains 3+ comparables; minutes are written before the later of the next meeting or 60 days (rows 28-30).
- Fixed price or fixed formula only; no open-ended success fee (row 31).
- If our side is a disqualified person, the nonprofit paying above FMV is the excess-benefit risk (rows 25-27).

## 7. Channel and OEM

- A wholesale read rate to a channel that bills or resells: a published book, with the same eligibility for all channels and a resale floor.
- Watch for a channel that is also a referral source: the channel margin must buy a documented service (billing, support, collections), not access to patients (rows 1-3).
