# Second-Floor Relocations, Vouchers, Short-Term Turnovers & Transitional Housing

**Property:** Board of Trade Lofts (formerly Board of Trade Condominiums), 127 W 10th St, Kansas City, MO 64105 (10th & Wyandotte).
**Status:** Public-records extraction, as of 2026-12-06. Every quantitative claim below is traceable to a raw file in [`raw/`](raw/).

## 1. What the records establish about the "short-term / monthly turnover" hypothesis

- KCLoftCentral/Embassy Properties, whose leasing and management offices are physically at **127 W 10th St** (the management office address is 127 W 10th St, #201), advertises **flexible lease terms starting at 6 months and up to 18 months**, with an extra fee for leases under 12 months; after the initial term a resident may continue **month-to-month at a higher rate for up to 3 months**; and it offers **"a limited selection of furnished apartments … through our condo investor division"** (816-474-2299 ext. 1572).[11] Those are the exact mechanisms that produce monthly/individual-unit turnovers without being a legal "short-term rental."
- Under KCMO's June 15, 2023 ordinance (Ch. 56 Art. VIII), an STR is a rental of **less than 30 consecutive days**; non-resident STRs in multi-family structures are capped at **12.5% of the structure's dwelling units**, registrations are first-come-first-served, and operating unregistered carries **$200–$1,000 ordinance violations per day**.[1][2]
- The city publishes registered STRs through the **Parcel Viewer "Short Term Rental" (green house) layer**, not through a Socrata dataset.[1][3] I pulled that ArcGIS layer directly (`NPD/ShortTermRental/MapServer/0`): **972 registered STR permits citywide**, **zero** with an address at 127 W 10th St, **zero** on any of the 176 condominium PINs (251336–251511) from the parcel layer, **zero** within 500 m of the building, and **zero** on any 64105-address registration checked. Raw: [`raw/str_permits_all.json`](raw/str_permits_all.json), [`raw/str_permits_within_500m.json`](raw/str_permits_within_500m.json), [`raw/str_permits_target.json`](raw/str_permits_target.json); reproducible query: [`raw/fetch_str_permits.py`](raw/fetch_str_permits.py).
- **Conclusion, stated narrowly:** no evidence of a *registered* STR at this address. Short-duration occupancy, if any, is being achieved through ordinary 6–18 month leases, 3-month month-to-month extensions, and investor-unit furnished leases — all outside KCMO's <30-day STR definition.[1][11] A tax-abated condo regime with individually deeded units (169/176 owned by Bot LLC per `01-parcels-and-llcs/`) makes unit-by-unit turnover structurally possible; whether any specific unit is being operated as an unregistered STR **remains unverified**.

## 2. Emergency relocation / voucher / master-lease public records

### 2.1 City vendor payments, 2023–2026 (Socrata)

Pulled and saved in [`raw/vendor_payments_queries.json`](raw/vendor_payments_queries.json) (2023 `4fvj-uyvc`, 2024 `39kh-2k2z`, 2025 `u8bc-eqh2`, 2026 `w3zd-mhbv`):

- No city payment in any of the four years matches `%BOT LLC%`, `%BOARD OF TRADE%`, `%LIBRARY LOFT%`, `%KC LOFT CENTRAL%`, `%NORTH LAWN%`, or `%CSC%`. **No relocation, voucher, or laundry contract to this building is visible in KCMO's vendor-payment data.**
- The only "Relocation Assistance" lines are small landlord payments: e.g. BANNISTER GARDENS APARTMENTS $3,584.50 (2023-08-18) and $374.50 (2023-08-25), CHRISTOPHER DENSON $1,308.85 (2023-01-17).
- The dominant "relocation" spend is **not housing-code displacement**: it is **ADHOC GROUP AGAINST CRIME / "Victim-Witness Relocation Prog"** payments (e.g. $10,033.13 on 2023-12-28; $26,081.27 on 2024-07-03; $16,033.41 on 2026-01-28). Missouri's victim/witness statute expressly allows temporary relocation funds, and KCPD publicly restated that option after the October 2026 downtown shooting near 10th & Baltimore.[15] The 2025 "relocation" rows are **water-main relocations** (infrastructure contractors), not people.
- Downtown-adjacent housing flows that *do* appear: **9TH AND CENTRAL LLC $2,800,000 "Housing Trust Fund Projects" (2025-11-21)** and 600 CENTRAL APARTMENTS LLC $8,912.85 in water refunds (2026-03-04). Neither names Board of Trade as a payee.

### 2.2 Comparable condemnations and tenant-relocation actions (news record)

- **North Lawn Apartments:** after units were condemned, Kansas City reached a relocation deal with tenants in August 2026.[17] Reporting documented residents' rent and moving costs as a central dispute.[18]
- A **federal court halted a Kansas City tenant housing program**, showing thatKC's tenant-assistance machinery is itself contested.[19]
- **Healthy Homes:** reporting on Quality Hill Towers showed the inspection/relocation pipeline being used on downtown multi-family housing,[20] and a November 2026 audit found the city's Healthy Homes program **missed required inspections and landlord checks**.[21] This matters because the 2024–2026 Healthy Homes complaints at Board of Trade (see `03-health-and-311/`) may not have generated complete files.
- **Missouri DMH** publishes a rental-assistance/tenant-based pathway through its housing unit,[22] but no state contract, DMH voucher, or master-lease document naming 127 W 10th St was located.

### 2.3 Named transitional-housing / rapid-rehousing organizations

Searches covering **SAVE Inc., Restart, KC Transitional Housing, Community LINC, Lotus Care, KCLoftCentral, "rapid rehousing", "master lease", "DMH" and 127 W 10th / Board of Trade** returned no contract, lease, or payment naming this building. Search corpus: [`raw/web_search_str_transitional.json`](raw/web_search_str_transitional.json). **This is a coverage gap, not proof that no arrangement existed** — nonprofit master leases and state DMH facility placements are frequently not published in KCMO's open data or vendor-payment feeds.

## 3. Evidentiary bottom line

| Hypothesis | Public-record result |
|---|---|
| Registered STR / Airbnb at 127 W 10th | **Zero** registered permits on address, all 176 PINs, or within 500 m[3] |
| Monthly/short-term corporate or investor turnovers | **Documented policy**: 6–18 month leases, 3-month month-to-month, furnished investor units[11] |
| City/state-paid relocation of Board of Trade tenants (e.g. 2nd floor) | **No record found**; no payment to any BOT-affiliated payee in 2023–2026 |
| Transitional-housing / nonprofit master lease at building | **No record found**; search corpus retained |
| Victim-witness relocation as adjacent explanation | **Documented** in city payments and KCPD statement after 10th & Baltimore homicide[15] |

## Sources

[1] https://www.kcmo.gov/programs-initiatives/str
[2] https://bizcare.kcmo.gov/short-term-rental-guide
[3] https://maps.kcmo.org/apps/parcelviewer
[11] https://kcloftcentral.com/frequently-asked-questions
[15] https://fox4kc.com/news/one-person-dead-after-shooting-in-downtown-kansas-city
[17] https://www.kctv5.com/2026/08/29/kansas-city-reaches-relocation-deal-north-lawn-tenants-after-units-condemned
[18] https://www.kcur.org/housing-development-section/2026-08-31/kansas-city-north-lawn-residents-rent-moving-costs
[19] https://fox4kc.com/news/federal-court-halts-kansas-city-tenant-housing-program
[20] https://thebeaconnews.org/stories/2025/01/14/kansas-city-healthy-homes-quality-hill-towers
[21] https://www.kcur.org/housing-development-section/2026-11-20/kansas-city-audit-finds-healthy-homes-program-misses-required-inspections-and-landlord-checks
[22] https://dmh.mo.gov/housing/unit/rental-assistance
