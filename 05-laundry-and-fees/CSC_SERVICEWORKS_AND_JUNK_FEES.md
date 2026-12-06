# CSC ServiceWorks Fees & Board of Trade Tenant Reviews

**As of:** 2026-12-06. Raw web extracts, search corpora and consumer-review captures are in [`raw/`](raw/).

## 1. CSC ServiceWorks — the fee architecture

- **Administrative fee, 9.75%:** in May 2017 CSC ServiceWorks CEO Mark Hjelle sent leasing clients a letter imposing an "Administrative Fee" of **9.75% of gross collections** — "approximately 10 cents per day, per machine" — justified as taxes, vandalism and administrative costs, with supporting breakdowns for billing/refund processing, website maintenance, clothing-claim possession and commission-check processing.[4][9] Property managers said the fee was **not in their leases**; CSC did not answer requests for comment.[4][9] A trade publication reported the announcement came **without warning**.[8]
- **Landlord class actions:** *Hochman v. CSC ServiceWorks, Inc.*, E.D.N.Y. No. **2:21-cv-03595** (filed 2021-06-25) alleges a scheme to defraud thousands of customers through the unauthorized 9.75% fee.[4][24] The earlier *RBB, LLC / 1050 W Columbia Condominium Association v. CSC Service Works* settlement (Cook County Cir. Ct. No. 2019-CH-07319) gave class members **50% reimbursement** of administrative fees paid, with the fee rate **frozen at 9.75% for two years** after final approval (~2024-05-27); CSC also forgave **$45.5 million** in unpaid minimum-base deficits and **$152 million** in uncompensated laundry costs.[4][5][7][10]
- **Consumer-side "junk fees" and app friction:** BBB complaints report a **$0.25 extra charge for wash and dry when a customer does not open an account with the vendor** ("each time I do laundry I pay an extra 25 cents for wash and dry (.50/load)"), plus billing disputes and difficulty obtaining refunds.[6] Trustpilot reviews describe the debit card being charged an additional **$0.25** for four machine uses and "overcharged"; reviews repeatedly complain of price increases, failed machine starts, missing credits, and payments that do not activate equipment.[7] Community threads report price increases of **25%** and washer/dryer prices far above nearby laundromats.[5] (Search-result summaries are retained in [`raw/web_search_results.json`](raw/web_search_results.json); the consumer pages themselves are in [`raw/csc_trustpilot_reviews.md`](raw/csc_trustpilot_reviews.md).)
- **"Price doubling":** the evidence supports **unilateral, large price increases and per-transaction app/non-app surcharges**, but **not** a verified across-the-board doubling attributable to this building. BBB's own response refers to "recent price increases" without publishing a before/after schedule.[6] Treat any 2× claim as unverified until a dated price sheet or lease exhibit is obtained.
- **No AG action found:** queries for a state attorney-general enforcement action against CSC ServiceWorks returned no authoritative case; the matters located are private class actions and BBB/Trustpilot complaints. Absence of an AG case is not proof none exists.

## 2. Does CSC ServiceWorks serve Board of Trade Lofts?

**Unverified.** No laundry lease, vendor payment, or CompassKC record naming CSC ServiceWorks or this address was located: KCMO vendor payments 2023–2026 returned **0 rows** for `%CSC%` (see `02-relocation-contracts/raw/vendor_payments_queries.json`). Tenant reviews at this building do not name the laundry operator. The company conduct above is therefore **industry/vendor context**, not a finding about this property.

## 3. Tenant reviews and complaints — Board of Trade Lofts

- Building-specific review searches were run across Google, Yelp, Apartments.com, Birdeye, Reddit and news; the full query/hit log is [`raw/web_search_results.json`](raw/web_search_results.json) and the later batch is in the same folder's search corpus. **Reddit's `.rss` endpoint returned HTTP 404/429 from this host**, so no `r/kansascity` thread was retrieved; r/kansascity discussion of the building remains **unverified**, not "nonexistent."
- A Birdeye profile titled **"Old Board of Trade Lofts"** (8 reviews, marked closed/unclaimed) includes a 1-star review: *"Be cautious if you're considering leasing here. There have been several break-ins and individuals who appear high were wandering the halls. Although the leasing agents seem nice, management has not enhanced security. Also areas of the building are not maintained."* The profile's map coordinates (**39.10270309, -94.59503174**) place it roughly 0.8 km west of 127 W 10th St, so **do not attribute this review to the subject building** without further verification.[13] Raw capture: [`raw/board_of_trade_lofts_birdeye_reviews.md`](raw/board_of_trade_lofts_birdeye_reviews.md).
- KCLoftCentral/Embassy Properties' own FAQ confirms the management office is at **127 W 10th St, #201**, that leases run 6–18 months with a fee for sub-12-month terms, and that residents can go month-to-month for up to 3 months at a higher rate.[11] These policies are the documentary basis for "monthly/short-term turnover" in Layer 2 — not the unverified STR theory.
- Verified building-specific complaints in public records are in Layer 3: repeated **mold** (2024, 2025, 2026), **water**, **pests/rats**, **hot tub cleanliness**, and a **blocked emergency fire exit** — see `03-health-and-311/KC_311_HEALTH_AND_CODE_VIOLATIONS.md`.

## 4. Evidentiary bottom line

| Claim | Status |
|---|---|
| CSC unilaterally added a 9.75% fee to landlords' gross collections in May 2017 | **Documented**[4][9] |
| Class actions, 50% reimbursement, fee freeze, large debt forgiveness | **Documented**[4][5][7][10] |
| $0.25 non-app/transaction surcharge; app payment failures; price-increase complaints | **Documented in consumer complaints**[6][7] |
| Unilateral "price doubling" at Board of Trade Lofts | **Unverified** |
| CSC contract at 127 W 10th St | **Unverified — no record found** |
| r/kansascity thread about building | **Not retrievable this session (404/429)** |

## Sources

[4] https://www.classaction.org/news/csc-serviceworks-sued-over-alleged-sky-high-unauthorized-admin-fees
[5] https://www.cozen.com/news-resources/publications/2020/if-your-condo-or-coop-utilizes-csc-serviceworks-inc-act-now-for-class-action-benefits
[6] https://www.bbb.org/us/ny/melville/profile/laundry-equipment/csc-serviceworks-inc-0121-73322/complaints
[7] https://www.trustpilot.com/review/cscsw.com
[8] https://propertymanagerinsider.com/csc-serviceworks-new-fee
[9] https://www.habitatmag.com/Publication-Content/Bricks-Bucks/Laundry-Fee
[10] https://automaticlaundry.com/csc-amended-class-action-settlement
[11] https://kcloftcentral.com/frequently-asked-questions
[13] https://reviews.birdeye.com/old-board-of-trade-lofts-156793690344453
[24] https://www.classaction.org/media/hochman-v-csc-serviceworks-inc.pdf
