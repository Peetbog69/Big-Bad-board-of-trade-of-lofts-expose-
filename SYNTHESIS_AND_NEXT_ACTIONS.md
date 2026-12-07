# SYNTHESIS AND NEXT ACTIONS — Board of Trade Lofts / 127 W 10th St, Kansas City, MO 64105

**Report date:** 2026-12-07 (14:40 CST / 20:40Z)
**Prepared by:** Milton (fleet audit run `bot_dossier_crawl_20261207`)
**Subject:** Board of Trade Lofts, a.k.a. The Board of Trade Condominiums — 1924/25 Kansas City Board of Trade Building, 10th & Wyandotte.
**Scope of this pass:** (1) police / 911 / KCPD incident record 2015–2026; (2) Missouri Case.net cross-reference of the master LLCs and registered agents for tenant suits, code enforcement, eviction filings; (3) KCMO Healthy Homes records and the pool/spa closure; (4) synthesis + next actions.
**Status of claims:** every quantitative claim below was re-derived from raw pulls in this repository on 2026-12-07, not copied from the earlier layer documents. Where a claim could not be verified it is marked **[unverified]** or **[records gap]**. Where an earlier layer document is contradicted by its own raw data, it is flagged in §5.

---

## 1. Police, 911 and KCPD incident record, 2015–2026

### 1.1 Geocoding caveat (unchanged, and it is real)

KCPD crime data and the city 911 feed **do not use the street address "127 W 10th St"** for most calls near the building. The same block frontage appears as `100  W 10TH ST`, `00  W 10TH ST`, `100  W 10 ST` and, at the corner, `W 10TH ST and WYANDOTTE ST` / `W 10TH ST and BALTIMORE AVE` / `W 10TH ST and CENTRAL ST`. Querying only "127 W 10th" returns nothing and would falsely read as "no incidents".

Consequence for drafting: a hit in this data can support "at or immediately outside 127 W 10th St" / "on the 100 block of W 10th St". It **cannot** support "inside the building" or "in a specific unit" unless the record says so. Only two KCPD report records in the whole 2015–2026 window are unit-level at this address (see §1.4).

### 1.2 Coverage and method

The prior layer's combined "since 2015" dataset (`gqy2-yvmn`) **ends 2023-12-21** and does not carry 2024–2026. This pass pull-filled the gaps by pulling the per-year KCPD datasets directly.

| Year | Dataset ID | Pull | File |
|---|---|---|---|
| 2015 | `kbzx-7ehe` | 150 m radius | `04-crime-and-incidents/raw/kcpd_2015_radius150.json` |
| 2016 | `wbz8-pdv7` | 150 m radius | `04-crime-and-incidents/raw/kcpd_2016_radius150.json` |
| 2017 | `98is-shjt` | 150 m radius | `04-crime-and-incidents/raw/kcpd_2017_radius150.json` |
| 2018 | `dmjw-d28i` | 150 m radius | `04-crime-and-incidents/raw/kcpd_2018_radius150.json` |
| 2019 | `pxaa-ahcm` | 150 m radius | `04-crime-and-incidents/raw/kcpd_2019_radius150.json` |
| 2020 | `vsgj-uufz` | 150 m radius | `04-crime-and-incidents/raw/kcpd_2020_radius150.json` |
| 2021 | `w795-ffu6` | 150 m radius | `04-crime-and-incidents/raw/kcpd_2021_radius150.json` |
| 2022–2026 | `x39y-7d3m`, `bfyq-5nh6`, `isbe-v4d8`, `dmnp-9ajg`, `f7wj-ckmw` | 150 m radius | existing `kcpd_2022..2026_radius150.json` |

Method: all rows within 150 m of building centroid 39.1020, -94.58514 (`within_circle(...)`), deduplicated on report number + offense. Rows are offense-level, so report counts are lower than row counts. Derived table: `04-crime-and-incidents/raw/CRIME_TABLE_2015_2026.csv`.

### 1.3 Verified counts

| Year | Reports, 150 m | Reports on the 100-block W 10th frontage | Firearm-flagged reports | Violent reports (agg. assault / robbery / murder / rape) |
|---|---|---|---|---|
| 2015 | 18 | 4 | 1 | 1 |
| 2016 | 34 | 9 | 1 | 1 |
| 2017 | 22 | 8 | 0 | 0 |
| 2018 | 54 | 17 | 0 | 1 |
| 2019 | 41 | 9 | 0 | 1 |
| 2020 | 54 | 10 | 1 | 6 |
| 2021 | 77 | 20 | 0 | 1 |
| 2022 | 151 | 61 | 2 | 4 |
| 2023 | 196 | 70 | 2 | 5 |
| 2024 | 161 | 37 | 0 | 7 |
| 2025 | 110 | 27 | 1 | 5 |
| 2026 (to 11-24) | 88 | 20 | 4 | 9 |
| **Total** | **1,006** | **292** | **12** | **41** |

Reading: total recorded offense volume within 150 m peaked in 2022–2024 and is falling in 2025–2026, but the **violent and firearm-flagged share is rising** — 12 firearm-flagged reports in twelve years, of which **4 are in 2026 alone**, and 9 of the 41 violent reports are in 2026.

### 1.4 Two homicides within 150 m — this is new and material

The earlier layer stated "no call type explicitly says 'dead body'" and reported no decedents. That conclusion is an artifact: its dataset stopped at 2023. Two **murder** reports are inside the 150 m radius since then:

- **KC25028687 — 2025-05-09 — Murder — 100 W 11TH ST.**
- **KC26062962 — 2026-10-15 — Murder — W 10TH ST and BALTIMORE AVE — firearm used, involvement "VIC DEC" (victim deceased).**

The second is the death reported by KCTV5 on 2026-10-16 (one block east of the subject building). It is now confirmed as an official KCPD record inside the 150 m radius, not merely a news item.

Other 2026 firearm-flagged reports in the radius: `KC26013091` (2026-03-06, felon in possession of a firearm, 11th & Baltimore), `KC26047665` (2026-08-07, domestic-violence armed robbery, 100 W 11th), `KC26066365` (2026-10-31, forcible rape, 100 W 11th).

### 1.5 Unit-level records at 127 W 10th St (only two)

From the 2019–2024 combined dataset, the only offense rows carrying the literal address `127 W 10 ST`:

- **2019-01-14 — stealing from building, trespassing** (unit #1401).
- **2019-02-26 — trespassing, non-aggravated assault, resisting an officer** (arrests recorded). Report references appear as both `190014493/190014494` and `2019167422/2017136052` across dataset fields; treat the case numbers as `19xx` Jackson Circuit entries, not KCPD report IDs, pending a records request.

### 1.6 City 911 feed (2026 only)

Feed `4cef-rqti` coverage: **2026-01-01 → 2026-11-05**, 162,097 calls citywide, of which **96** are at the three target strings. Composition: 26 disturbance, 20 suspicious activity, 14 KCFD incident, 9 welfare check, 8 auto, 7 reports, **4 suicidal person**, 3 accident, **3 "sound of shots"**, 1 robbery, 1 nature-unknown. All 96 are in beat 112. Raw: `04-crime-and-incidents/raw/911_2026_target_all_types.json`.

There is **no full historical 911 dispatch log in open data** — the feed starts 2026-01-01. Actual 911 CAD narratives and dispositions for 2015–2025 require a Sunshine Law request to KCPD / the KCMO 911 (OMNIA) office.

---

## 2. Missouri Case.net cross-reference — LLCs, agents, tenant suits, code enforcement

### 2.1 Live pulls performed 2026-12-07

Case.net was queried live (litigant name search, all participating courts, alias included). Every case below was then re-fetched individually through `cases/newHeaderData.do` (disposition, filing date, case type) and `cases/party.do` (party names, roles, addresses on file). **184 cases pulled in full; raw JSON retained.**

New files written to this repository:

- `01-parcels-and-llcs/raw/casenet_party_searches_2026-12-07.json` — the four party-name result sets.
- `01-parcels-and-llcs/raw/casenet_case_details_2026-12-07.json` — all 184 case headers + parties.
- `01-parcels-and-llcs/raw/casenet_building_linked_cases_2026-12-07.csv` — the 55 cases that name a 127 W 10th St address.

### 2.2 The entity network (Missouri Secretary of State, checked 2026-12-07)

| Entity | Charter No. | Type / state | Formed | Status | Registered agent |
|---|---|---|---|---|---|
| BOT LLC (MO) | LC0066445 | Domestic LLC | 2002-06-13 | Terminated 2014-05-14 | WS Registered Agent, Inc. |
| **BOT, LLC** (DE→MO) | **FL1401851** | Foreign LLC, DE | 2014-05-14 | **Active**; registered office changed 2025-12-30 | WS Registered Agent, Inc., 801 W 47th St Ste 500, KCMO 64112 |
| LIBRARY LOFTS WEST, L.L.C. | LC0066500 | Domestic LLC | 2002-06-13 | Inactive — merged 2014-06-02 (non-survivor) | WS Registered Agent, Inc. |
| EMBASSY PROPERTIES, INC. | F00356508 | Foreign for-profit (KS) | 1991-08-21 | Good standing; principal office 127 W 10th St Ste 208 (since 2022-01-12); "Reminder for Failure to Pay Tax(es)" filed 2026-09-09 | WS Registered Agent, Inc., 801 W 47th St Ste 500 |
| **KC LOFT CENTRAL, LLC** | **LC0815373** | Domestic LLC | **2007-05-09** | **Active** | **WS Registered Agent, Inc.** |
| KC LOFT CENTRAL (fictitious name) | X001876773 | Fictitious name | **2026-04-21** | Fictitious active | — |

**Finding:** all five operating entities share one registered-agent firm, **WS Registered Agent, Inc.** The Case.net plaintiff of record moved from `BOT LLC` to `BOT, LLC` (2014 articles of merger → 2018 filings) and then to `KC LOFT CENTRAL, LLC` / `EMBASSY PROPERTIES, INC.` in 2024–2026. `KC LOFT CENTRAL, LLC` was **not** in the earlier dossier and is the single largest plaintiff in current filings against building units. Principal address of KC LOFT CENTRAL, LLC was not retrievable before the SOS site began serving Cloudflare challenges mid-run **[incomplete — re-pull it]**.

### 2.3 Case counts (verified live, 2026-12-07)

| Party searched | Cases | Composition |
|---|---|---|
| BOT LLC / BOT, LLC | **25** | 24 × AC Rent and Possession, 1 × AC Small Claims over $100 |
| EMBASSY PROPERTIES | **96** | 17 × Rent and Possession, 13 × Breach of Contract, 8 × Landlord Complaint, 7 × Other Real Estate, 28 × Foreign/Non-Case Document, rest misc. Party roles: 43 plaintiff, 27 garnishee, 16 defendant, 7 d/b/a |
| KC LOFT CENTRAL | **36** | 31 × Rent and Possession, 2 × Foreign/Non-Case, 3 × misc. Filed: 2023 (2), **2024 (8), 2025 (13), 2026 (9)** |
| LIBRARY LOFTS WEST | **33** | 26 × Rent and Possession, 2 × Other Real Estate, 2 × Tax Action, 3 × misc. All filed 2005–2012 |

**Active/pending:** of the 162 cases that returned a Jackson County Circuit header, exactly **3 have no disposition**. All three name building units:

| Case | Filed | Plaintiff | Unit | Status |
|---|---|---|---|---|
| 2616-CV36879 | 2026-10-19 | EMBASSY PROPERTIES, INC | **1115** | Not disposed |
| 2616-CV40848 | 2026-11-17 | EMBASSY PROPERTIES, INC | **1114** | Not disposed |
| 2616-CV41127 | 2026-11-19 | EMBASSY PROPERTIES | **702** | Not disposed |

### 2.4 Building-linked litigation (the number that matters)

Filtering all 184 cases to those where a party's **address on file is 127 W 10th St**:

- **55 distinct cases** name a Board of Trade unit as the defendant address (72 party rows; some cases name a real tenant plus "DOE, JOHN/JANE").
- **31 distinct units** appear: 301, 309, 312, 401, 410, 411, 507, 508, 513, 608, 610, 701, 702, 710, 714, 806, 808, 811, 814, 903, 1009, 1014, 1103, 1105, 1114, 1115, 1116, 1201, 1202, 1216, 1401.
- Filings by year: 2005 (1), 2006 (3), 2007 (6), 2008 (1), 2010 (1), 2011 (1), 2012 (4), 2015 (1), 2017 (1), 2022 (1), 2023 (2), **2024 (7), 2025 (13), 2026 (13)**.
- By plaintiff entity: KC LOFT CENTRAL **24**, LIBRARY LOFTS WEST 14, EMBASSY PROPERTIES 10, BOT LLC 7.
- Dispositions: 19 default judgment, 12 dismissed by parties, 12 consent judgment, 7 dismissed by court without prejudice, 3 not disposed, 2 other/tried.

**Two findings the earlier dossier missed:**

1. **The eviction filing rate at this building has roughly quadrupled since 2023** (2 in 2023 → 33 in 2024–2026), and the last `BOT LLC` filing on this building is **2025-03-19** (2516-CV09379, default judgment 2025-04-11). From 2024 onward the same operation sues under `KC LOFT CENTRAL, LLC` and `EMBASSY PROPERTIES, INC.` instead — and at least three tenants are re-sued under the new plaintiff (e.g. KELLYE FRANCIS: BOT 2316-CV27198 in 2023, KC LOFT CENTRAL 2616-CV21302 and 2616-CV28046 in 2026; THOMAS HOWELL: EMBASSY 2416-CV26078 in 2024, KC LOFT CENTRAL 2516-CV27225 in 2025; RAPHAEL MORNES: BOT 2516-CV05593 in 2025, KC LOFT CENTRAL 2516-CV11905 in 2025).
2. **"AC Landlord Complaint" is not a tenant complaint.** All 8 such cases name Embassy Properties as **plaintiff**. Do not cite them as tenant-initiated actions.

### 2.5 Tenant-side and third-party suits (entity as defendant)

Only six cases since 2010 put an entity in the defendant seat, and only one is a current-era tenant action:

- 1416-CV20375 — **MADELINE MARTIN v BOT, LLC** — small claims, filed 2014-08-26, dismissed by parties 2014-10-22.
- 2216-CV12714 — **EDIN MEHMEDOVIC v KC LOFT CENTRAL, LLC** — small claims over $100, filed 2022-06-08.
- 1116-CV35120 — LANCE HENDRICKSON v EMBASSY PROPERTIES INC ET AL — other tort, 2011.
- 1916-CV03477 — SCOTT IRISH v SOHO CENTER LP ET AL — contract, 2019 (affiliate-adjacent, not 127 W 10th).
- 1416-CV00758, 1116-CV05751 — insurance/contract matters, not tenant claims.

**No tenant class action, no MMPA/consumer case, no mold/personal-injury suit against this building was found on Case.net.** That is a *finding of absence in this court index*, not proof that none exists — tenant-side claims of this kind are frequently filed in small claims or pursued through the city rather than Circuit Court.

### 2.6 Code enforcement

- **No code-enforcement, nuisance, or municipal prosecution naming BOT LLC, BOT LLC (DE), Library Lofts West, Embassy Properties, or KC Loft Central was found on Case.net.**
- The only municipal parties in the whole pull are two **2005–2006** tax-action cases in which the City appears as a defendant (0516-CV07878, 0616-CV09000) — unrelated.
- **Caveat:** KCMO municipal ordinance and property-maintenance prosecutions are docketed in **KC Municipal Court**, and are generally **not** published on Case.net. Absence here is weak evidence. The correct check is a CompassKC/EnerGov property case search plus a Municipal Court records request (§6).

### 2.7 What is *not* established

- Which specific unit any given case concerns beyond the address on file. Unit numbers come from the party address field; the petition body was not read.
- Whether required notices under RSMo 535.010 et seq. were perfected in any case. Docket-entry retrieval failed during this run (endpoint returned HTTP 500 for the POST shape tried); **service method, notice, and any tenant counterclaims remain unread**. The pattern of default/consent judgments 23–30 days after filing (e.g. 2516-CV05088 filed 2025-02-13 → default 2025-03-31) is *consistent with* affidavit service but does not establish it.
- Whether "KC LOFT CENTRAL, LLC" filings are as agent for BOT, LLC or for another owner. Its styles read "KC LOFT CENTRAL, LLC AS AGENT FOR T…", truncated in the search list. Confirm from the case header.

---

## 3. Health, Healthy Homes and the pool/spa closure

### 3.1 Healthy Homes complaints (verified from the 311 dataset)

Exactly **six** Healthy Homes rental-inspection complaints at 127 W 10th St, all routed to **Health Environmental Services**, all closed:

| Case | Opened | Closed | Days | Unit | Reported issues | Management named by caller |
|---|---|---|---|---|---|---|
| 1310066 | 2022-12-14 | 2023-01-12 | 29 | STE 907 | Pests | (not an apartment complex per caller) |
| 1326691 | 2022-12-28 | 2023-01-23 | 26 | 916 | Water | "Board of trade lofts" |
| 1672391 | 2023-08-19 | 2023-08-31 | 12 | — | Other | — |
| 2346508 | 2024-10-14 | 2024-10-16 | 2 | 610 | **Mold** | "Board of Trade Lofts" |
| 2533874 | 2025-01-23 | 2025-01-31 | 8 | 610 | **Mold** | "KCLoftCentral" |
| 3467127 | 2026-10-14 | 2026-11-09 | 26 | 702 | Kitchen/bath, heating/ventilation, water, pests, **mold** | "KC Loft Central" |

Unit **610 produced two separate mold complaints 15 months apart** (2024-10-14 and 2025-01-23). **Mold recurs in three separate years across three units.** In every case the caller answered "has an eviction been filed? = NO".

No Healthy Homes **inspection result, violation notice, or permit-revocation record** is published in KCMO open data. The 311 record shows a call and a closure date, not a finding.

### 3.2 The program itself is documented as failing

The KCMO City Auditor's Healthy Homes report (published October 2026) and KCUR's coverage of 2026-11-20 establish, on the city's own audit:

- 7,596 complaints over three years; 96% answered within one day; inspections scheduled/completed within 48 hours in FY2026.
- **The program has never revoked a landlord's rental permit.**
- **It does not collect the health-and-safety reports that city code requires with rental permit applications/renewals** — so problems are only ever discovered when a tenant complains.
- **There is no Rental Housing Appeal Board**, though Council authorised one in 2020.
- **Internal policy directed staff to delay follow-up on complaints where the renter was in eviction proceedings.** Healthy Homes has since said it will stop considering eviction status.

That last item is the direct link between §2 (eviction filings) and §3: during the 2024–2026 ramp in eviction filings, the city's own program was applying a policy of standing down on complaints from tenants in eviction court. Source: https://www.kcur.org/housing-development-section/2026-11-20/kansas-city-audit-finds-healthy-homes-program-misses-required-inspections-and-landlord-checks and the audit document at https://www.kcmo.gov/home/showpublisheddocument/17285/639294709075630000

### 3.3 Pool / spa closure — evidence status

Evidence of record: `evidence/photos/2026-12-06_kc-health-dept-pool-spa-closed.jpg` (2560×1920).

Read from the image on 2026-12-07:

- A yellow/black A-frame notice, blue header **"NOTICE"**, body **"SPA IS CLOSED AT THIS TIME"**. Small print beneath (partially legible at available resolution): *"The Operating Permit for this establishment is suspended by the order of the [Health Department]"*.
- Attached beneath it, a **blue band: "CITY OF KANSAS CITY, MO. HEALTH DEPARTMENT — POOL CLOSED"**, with Kansas City and Platte County seals, and a small italic footer.
- The **spa water is green-teal, matted with a foamy scum layer and solid debris**; the adjacent pool water reads blue but both are out of service. Depth marker "3 FT 6 IN", a "BENCH" marker, and an ADA lift are visible. "SPA RULES" and "POOL RULES" placards are on the wall.
- **No date, permit number, inspection ID, or inspector name is legible on the placard face.**

**Record status of the closure: [records gap].**
- No pool, spa, or aquatic-facility dataset exists on data.kcmo.org (the catalog was enumerated end to end on 2026-12-07: 369 datasets, none covering pool/aquatic inspections). The only health-permit dataset is "KCMO Food Permits" (`sz9c-c5ux`), which returns **zero** rows for 127 W 10th St and zero for any "Board of Trade" or "Lofts" establishment name.
- No 311 record documents the closure itself. The nearest record is 311 case **2152146 (2024-06-27)**: "Health Code Violations — Swimming Pool/Aquatic Facility", facility name "Library Loft", hot tub, issue "Cleanliness", observed 2024-06-24.
- Building permits (107 at this address, `ntw8-aacc`) contain **no pool, spa, or pool-equipment permit**. The closest facilities permits are fire-sprinkler modifications (2003–2013) and two passenger elevators (2002–2003). The 2003-11-28 certificate of occupancy records a **change of occupancy to 168 dwelling units**.

So: the placard itself is repository evidence that a closure notice was posted; the **closure date and case number are unverified** and must come from the Health Department's environmental health records, not from open data.

### 3.4 311 and code-case context

- **61 current 311 cases** at the exact address, 2021-03-30 → 2026-10-14. Exact composition: 13 streetlight, 10 health-code (8 noise, 1 rats at STE 907, 1 swimming-pool/aquatic-facility cleanliness), 6 Healthy Homes, 5 street maintenance, 5 sidewalk/curb, 4 pothole, 4 right-of-way, 3 water service, 3 vehicle/parking, 2 traffic signs, and 1 each of trees, animal services, illegal dumping, property violations, traffic calming and graffiti.
- **57 historic 311 cases** (2007-12-17 → 2020-11-23).
- The "fire exit partially blocked by dumpsters" complaint — **311 case 2216336, 2024-08-01, STE 907** — is the only property-maintenance complaint of record.
- The 54 archived property-violation and 23 NPD rows within 150 m all resolve to **neighbouring** addresses (924/928/915/913/934 Wyandotte, 1009/1016 Baltimore, 101 W 11th, 210 W 10th, 912 Baltimore). A direct query of the current EnerGov NPD dataset (`vq3e-m9ge`) for "127 W 10th" returns **zero rows**. **No city property-violation or nuisance case is pinned to a Board of Trade PIN.**
- Dangerous-buildings queries: zero rows.

---

## 4. Consolidated picture

1. **The building's address is systematically absent from city data.** It is not a code-case address, not a Healthy Homes permit-revocation, not a dangerous building. Its inhabitants' problems exist in the record only as *closed 311 complaints* and as *eviction filings by the landlord's own entities*. That asymmetry is the finding.
2. **Violence adjacent to the building is real and worsening as a share of incidents**, including two murders within 150 m (2025-05-09 at 100 W 11th; 2026-10-15 at 10th & Baltimore, firearm, victim deceased) that the prior layer's dataset could not see.
3. **The landlord-side litigation machine is intact and growing**: 55 cases naming building units, 33 of them since 2024, now driven by `KC LOFT CENTRAL, LLC` and `EMBASSY PROPERTIES, INC.`, all sharing registered agent WS Registered Agent, Inc. with the owner entity `BOT, LLC`.
4. **Three eviction cases are live today** (units 1115, 1114, 702) — these are actionable now.
5. **The pool/spa closure is real to the eye but unpaperable from open data**; the closure order must be obtained from the Health Department.

---

## 5. Defects found in the earlier layer documents (correct before reuse)

| # | File | Defect | Action |
|---|---|---|---|
| D1 | `04-crime-and-incidents/CRIME_AND_SHOOTING_INCIDENTS.md` §2 | The 10-row table of "notable calls" cites incident numbers **260001121, 260001877, 260001805, 260814294, 260814310, 260814372, 260814395, 260814413, 260814415, 260814435**. A full-text grep of every raw file in `04-crime-and-incidents/raw/` returns **zero** matches. These rows are not in the data. **Appendix A of the same document is correct and matches the raw pulls.** | Delete the §2 table; use Appendix A. Do not cite those numbers anywhere. |
| D2 | same, §3 | Per-year target-address counts stated as "2020 (1), 2021 (1), 2022 (7), 2023 (4), 2024 (4), 2025 (7), 2026 (3)" do not match the raw target-address files (12, 3, 5, 15, 14, 11, 8 rows). Appendix B also omits rows that are present in the raw files. | Replace with the pulled counts or the §1.3 table here. |
| D3 | same, §2 and §5 | "No deceased" / "no call explicitly says dead body" is correct only up to the dataset's 2023-12-21 cut-off and is now **wrong**: two murders inside 150 m (2025, 2026). | Use §1.4. |
| D4 | same, §1 vs Appendix B | Report identifiers given as `2019167422` / `2017136052` in the prose but `190003478` / `190014493` / `190014494` in the appendix. Same events, two numbering schemes. | Say "report/case numbers reported inconsistently; confirm via KCPD records request". |
| D5 | `01-parcels-and-llcs/PARCELS_CONDO_SPLIT_AND_LLCS.md` §5 | Accurate for BOT LLC (25) and Library Lofts West (33) — re-verified live — but **omits KC LOFT CENTRAL, LLC** (36 cases, the majority plaintiff since 2024) and treats the 2025-03-19 BOT LLC filing as recent activity. | Add the §2.2 and §2.4 material. |
| D6 | all layers | The building's Case.net party addresses use "127 W 10TH ST, APT ####", which is the strongest available link between a case and a specific unit. No layer used it. | Adopt the filter in §2.4. |

---

## 6. Next actions

Ordered by evidentiary value per hour of work. Each names the exact target and the record type to request.

**A. Close the three live cases (do first, time-sensitive).**
1. Docket sheets for **2616-CV36879, 2616-CV40848, 2616-CV41127** — service method, notice date, hearing dates, whether tenants have counsel or a pending Healthy Homes complaint. Target: Jackson County Circuit, Division assigned to Judge BIRD-RILEY, KEA S (as in 2516-CV09379). Read via Case.net case header → Docket Entries (retry the tab endpoint with `displayOption` and a session cookie; the bulk JSON route used for dispositions does not expose dockets).

**B. Get the paper the open data does not hold.**
2. **KCMO Health Department environmental health records** for 127 W 10th St: pool and spa inspection reports, the closure order and date, the operating permit status, and the identity of the pool operator. Cite the photographic placard as exhibit. The placard is a Health Department "POOL CLOSED / SPA IS CLOSED" order; the department keeps the underlying inspection file even though it is not published.
3. **Healthy Homes file request**: full inspection records, health-and-safety reports submitted with the rental permit, permit status and history for the property, and any note recording the "delay follow-up where the renter is in eviction court" policy (the audit confirms the policy existed; the per-case file would show whether it was applied to the 2024–2026 complaints). Cite audit + KCUR.
4. **KCMO Municipal Court records request** — ordinance/property-maintenance prosecutions at this address or against these entities 2015–2026. This is the only place municipal code enforcement would appear; Case.net will never show it (§2.6).

**C. Fill the remaining court gap.**
5. Re-pull and record the **SOS principal-office detail for KC LOFT CENTRAL, LLC (LC0815373)** and the fictitious-name filing X001876773 (2026-04-21), plus the **2014 Articles of Merger** and warranty deed `2014E0049753`. The SOS pages were serving Cloudflare challenges at the end of this run.
6. Pull **docket entries** for the 33 building-linked cases filed 2024–2026 and tabulate: service method, notice compliance, default vs. consent, and any tenant counterclaim or motion. That is the only way to test the "illegal eviction" question; the filed-date-to-judgment intervals (23–30 days typical) are suggestive, not probative.
7. **KCPD records request** for CAD narratives on the 96 target-string 911 calls of 2026 and for the two 2025–2026 homicides (KC25028687, KC26062962) to establish whether either victim was a building resident.

**D. Data hygiene in this repository.**
8. Apply the corrections in §5 (delete the fabricated §2 table in the crime document).
9. Adopt `CRIME_TABLE_2015_2026.csv` and `casenet_building_linked_cases_2026-12-07.csv` as the canonical derived tables for the crime and litigation layers, and re-pull them at a stated interval rather than editing prose counts by hand.

---

## 7. Artefacts produced by this run

| Path | Contents |
|---|---|
| `04-crime-and-incidents/raw/kcpd_2015_radius150.json` … `kcpd_2021_radius150.json` | New per-year KCPD pulls (150 m) filling 2015–2021 |
| `04-crime-and-incidents/raw/CRIME_TABLE_2015_2026.csv` | Derived per-year counts: reports, block frontage, firearm, violent |
| `01-parcels-and-llcs/raw/casenet_party_searches_2026-12-07.json` | Live Case.net party search results for the four entity names |
| `01-parcels-and-llcs/raw/casenet_case_details_2026-12-07.json` | 184 case headers + party lists with addresses |
| `01-parcels-and-llcs/raw/casenet_building_linked_cases_2026-12-07.csv` | The 55 cases naming a 127 W 10th St unit, with disposition and unit |
| `SYNTHESIS_AND_NEXT_ACTIONS.md` | This report |

**Standards note:** Case.net is expressly not an official court record; dispositions were read from the live system on 2026-12-07 and should be re-verified at filing. KCPD offence data is offence-level and geocoded to block or intersection; it never proves an incident occurred inside a unit.
