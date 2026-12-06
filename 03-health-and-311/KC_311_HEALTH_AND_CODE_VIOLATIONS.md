# KCMO 311, Healthy Homes & Code/Health Violations — 127 W 10th St

**Property:** Board of Trade Lofts / The Board of Trade Condominiums, 127 W 10th St, Kansas City, MO 64105.
**As of:** 2026-12-06. Raw extracts and the reproducible fetch script are in [`raw/`](raw/).

## Method

Queried KCMO Open Data (Socrata SODA) via [`raw/fetch_all_socrata.py`](raw/fetch_all_socrata.py):

| Source | Dataset | Filter | Raw |
|---|---|---|---|
| 311 current (unit-level) | `d4px-6rwg` | `upper(incident_address) like '%127 W 10TH%'`, `$q='Board of Trade'`, 150 m radius | [`311_current_address_127w10th.json`](raw/311_current_address_127w10th.json), [`311_current_q_board_of_trade.json`](raw/311_current_q_board_of_trade.json), [`311_current_radius_150m.json`](raw/311_current_radius_150m.json) |
| 311 historic (2007–2021) | `7at3-sxhp` | address / parcel PINs / radius | [`311_historic_address_127w10th.json`](raw/311_historic_address_127w10th.json), [`311_historic_parcel_pins.json`](raw/311_historic_parcel_pins.json) |
| Archived property violations | `nhtf-e75a` | 150 m radius; PIN filter | [`property_violations_archived_radius_150m.json`](raw/property_violations_archived_radius_150m.json) |
| NPD (Neighborhood Preservation) cases | `vq3e-m9ge` | 150 m radius; PIN filter | [`npd_violations_radius_150m.json`](raw/npd_violations_radius_150m.json) |
| Dangerous buildings | `ax3m-jhxx` | address / PIN / radius | [`dangerous_buildings_address.json`](raw/dangerous_buildings_address.json) |
| Building permits | `ntw8-aacc` | address filter | [`building_permits_address.json`](raw/building_permits_address.json) |
| Food/spa permits | `sz9c-c5ux` | address / `$q` | [`food_permits_address.json`](raw/food_permits_address.json) |

The Socrata catalog was searched for "healthy homes", "pool", "spa", "swimming", "elevator", "fire inspection" and "health department": **no dedicated dataset exists** for those categories; the only health-related records are the 311 issue types (`Healthy Homes`, `Health Code Violations`) plus the Health Department's physical closure placard photographed at the building's indoor pool/spa (see below).

## Key findings

1. **61 current 311 cases** were filed against the exact address between **2021-03-30 and 2026-10-14**: 13 streetlight, 10 health-code, 6 Healthy Homes, 5 street-maintenance, 5 sidewalk/curb, 4 pothole, 4 right-of-way, 3 water-service, 3 vehicle/parking, plus one each of trees, animal services, illegal dumping, property violations, traffic signs, graffiti and traffic calming. [`311_current_address_127w10th.json`](raw/311_current_address_127w10th.json)
2. **Six Healthy Homes rental-inspection complaints** at this address, four of them explicitly naming this complex:
   - **1310066** (2022-12-14, STE 907): inside issue "Pests"; asked whether eviction filed ("No").
   - **1326691** (2022-12-28, C-101 → reported unit **916**): inside issue **"Water"**; complex named **"Board of trade lofts"**; eviction "No"; resolved 2023-01-23 (26 days).
   - **1672391** (2023-08-19): inside issue "Other".
   - **2346508** (2024-10-14, C-101 → reported unit **610**): inside issue **"Mold"**; complex **"Board of Trade Lofts"**; eviction "NO"; Health Environmental Services; resolved 2024-10-16.
   - **2533874** (2025-01-23, STE 610): inside issue **"Mold"**; complex entered as **"KCLoftCentral"**, management phone 816-842-6544.
   - **3467127** (2026-10-14, C-201 → reported unit **702**): issues **"Kitchen or Bathroom, Heating or Ventilation, Water, Pests, Mold"**; manager entered as **"KC Loft Central"**.
3. **Mold recurs across three separate years/units (2024, 2025, 2026)**, with the 2025 complaint routing through the same manager brand now leasing the building. The 2024–2026 cases are consistent with the city audit's finding that Healthy Homes missed required inspections and landlord checks.[21]
4. **Health-code complaints**: 10 total — eight **Noise** (mostly STE 410/409, repeated "Music" calls in Oct 2023–Jan 2024, some marked ongoing), **Rats/infestation** at STE 907 (1275292, 2022-11-14), and **2152146** (2024-06-27, C-101) reporting **hot tub "Cleanliness"** at a facility named **"Library Loft"** — the same "Library Lofts West LLC" entity that owns the condominium parent parcel in `01-parcels-and-llcs/`. [`311_current_address_127w10th.json`](raw/311_current_address_127w10th.json)
5. **Water and building-access complaints**: 1330059 no water (STE 1207, 2022-12-30), 1626588 no water (FL 3, 2023-07-21), 3038014 damaged hydrant (STE 1001, 2025-12-15), 2216336 (2024-08-01, STE 907) — **"The back door to my apartment building which is a emergency fire exit is being partially blocked by dumpsters"** — and 3259932 illegal dumping in the alley (2026-06-02). All resolved/closed in the 311 feed; resolution means the call was closed, not that a code case was opened. [`311_current_address_127w10th.json`](raw/311_current_address_127w10th.json)
6. **Health Department pool/spa closure**: candidate photo in [`../../evidence/photos/2026-12-06_kc-health-dept-pool-spa-closed.jpg`](../../evidence/photos/2026-12-06_kc-health-dept-pool-spa-closed.jpg) shows an indoor pool and neglected hot tub with a freestanding orange **"NOTICE / SPA IS CLOSED AT THIS TIME"** placard and a blue **"CITY OF KANSAS CITY, MO. HEALTH DEPARTMENT / POOL CLOSED"** sign. The photograph is repository evidence; no permit/closure record was found in Socrata, so the exact closure date and case number are **unverified**. Pair it with 311 case 2152146 (hot tub cleanliness, 2024-06-24 observation).
7. **Historic 311**: 57 cases at the address from 2007-12-17 to 2020-11-23 — see [`311_historic_address_127w10th.json`](raw/311_historic_address_127w10th.json) for the full case list (water, sewer, trash/pest, elevator/vehicle and inspection-related request types).
8. **Formal code cases**: the 54 archived property-violation rows and 23 NPD rows within 150 m resolve to **neighboring addresses** (928/924/918/915/913 Wyandotte, 1009/1016 Baltimore, 101 W 11th) — **none pinned to a Board of Trade PIN**. Dangerous-building queries returned **0 rows**. The property-maintenance issue at this building appears only as the 311 call (2216336), not as a Socrata code case.
9. **Permits baseline**: 107 permit records at the address, including the 2003-11-28 change of occupancy to **168 dwelling units** and a 2004-11-02 suite #101 tenant finish ($91,575). No elevator/fire-sprinkler/pool permit was found in the fetched permit set. [`building_permits_address.json`](raw/building_permits_address.json)

## Evidentiary caution

311 issue types and the "resolved" status are **self-reported complaints and call dispositions**, not adjudicated findings. The absence of a published pool permit or elevator-inspection dataset is a **records gap**, not evidence that no inspection or closure occurred. Tenant complaints make a *report*; they do not establish the underlying condition.

## Appendix A — all 61 current 311 cases at 127 W 10th St (generated from raw JSON)

| Opened | Case # | Address / unit | Issue | Detail | Status | Caller input |
|---|---|---|---|---|---|---|
| 2021-03-30 | 567549 | 127 W 10th St, STE 1109 Kansas City 64105 | Street Maintenance — Pothole |  | resolved | Location:Street|Number of Potholes:One Pothole |
| 2021-06-09 | 656115 | 127 W 10th St, C-103 Kansas City 64105 | Right-of-Way / Inspections — Street Utility/Contractor Work Site |  | resolved | Problem:Cones\/Signage Issue |
| 2021-10-15 | 813101 | 127 W 10th St STE 1109 Kansas City 64105 | Street Maintenance — Pothole |  | resolved | Location:Street|Number of Potholes:One Pothole |
| 2022-01-10 | 896177 | 127 W 10th St C-101 Kansas City 64105 | Health Code Violations — Noise |  | resolved | When did this occur?:09-28-2021 05:15 AM|Is this an ongoing problem?:No|Type of noise:Trash collection |
| 2022-02-27 | 945908 | 127 W 10th St C-101 Kansas City 64105 | Right-of-Way / Inspections — Street Plates |  | resolved | What is the issue?:Plate Not Covering Hole|Open Hole |
| 2022-04-04 | 989904 | 127 W 10th St STE 1109 Kansas City 64105 | Street Maintenance — Pothole |  | resolved | caption:Number of Potholes|type:4|sort_order:1|enterdValue:One Pothole|caption:Location|type:4|sort_order:2|enterdValue:Street |
| 2022-04-07 | 994781 | 127 W 10th St C-101 Kansas City 64105 | Street Maintenance — Pothole |  | resolved | caption:Number of Potholes|type:4|sort_order:1|enterdValue:One Pothole|caption:Location|type:4|sort_order:2|enterdValue:Street |
| 2022-05-23 | 1052832 | 127 W 10th St C-101 Kansas City 64105 | Sidewalks and Curbs — Curb Repair or Replacement |  | resolved | caption:Was this damaged by a City vehicle snowplow| etc?|type:1|sort_order:1|enterdValue:0 |
| 2022-06-27 | 1098269 | 127 W 10th St STE 1109 Kansas City 64105 | Street Maintenance — Pothole |  | resolved | caption:Number of Potholes|type:4|sort_order:1|enterdValue:One Pothole|caption:Location|type:4|sort_order:2|enterdValue:Street |
| 2022-06-28 | 1100772 | 127 W 10th St C-101 Kansas City 64105 | Traffic Signs and Street Markings — Pavement Markings |  | resolved | Which markings need to be repainted?:Other |
| 2022-07-28 | 1140521 | 127 W 10th St STE 1109 Kansas City 64105 | Sidewalks and Curbs — Curb Repair or Replacement |  | resolved | caption:Was this damaged by a City vehicle snowplow| etc?|type:1|sort_order:1|enterdValue:0 |
| 2022-11-14 | 1275292 | 127 W 10th St STE 907 Kansas City 64105 | Health Code Violations — Rats |  | resolved | caption:Concern|type:4|sort_order:1|enterdValue:Infestation|caption:Location|type:4|sort_order:2|enterdValue:Outdoor |
| 2022-12-14 | 1310066 | 127 W 10th St STE 907 Kansas City 64105 | Healthy Homes — Rental Property - Healthy Homes Rental Inspection |  | resolved | What issues are the inside the home?:Pests|Is this an apartment complex?:No|If yes| provide the name of the complex:1|If yes| provide the unit number:1|Has an eviction been filed?:No|Please provide contact information for the prop |
| 2022-12-20 | 1318629 | 127 W 10th St STE 1109 Kansas City 64105 | Streetlights — 2 to 4 lights out |  | resolved |  |
| 2022-12-28 | 1326691 | 127 W 10th St C-101 Kansas City 64105 | Healthy Homes — Rental Property - Healthy Homes Rental Inspection |  | resolved | What issues are the inside the home?:Water|Is this an apartment complex?:Yes|If yes| provide the name of the complex:Board of trade lofts|If yes| provide the unit number:916|Has an eviction been filed?:No|Please provide contact in |
| 2022-12-30 | 1330059 | 127 W 10th St STE 1207 Kansas City 64105 | Water Service — No Water |  | resolved | When did you experience the loss of service?:12-30-2022 06:30 PM|Do you know if others in your area are without water?:1 |
| 2023-02-07 | 1379169 | 127 W 10th St STE 302 Kansas City 64105 | Vehicles and Parking — Parking Meter |  | resolved | caption:Issue|type:4|sort_order:1|enterdValue:Other|caption:Side of Street|type:4|sort_order:2|enterdValue:Unsure|caption:When was issue observed?|type:6|sort_order:3|enterdValue:02-07-2023|caption:Parking Meter ID|type:3|sort_ord |
| 2023-02-08 | 1381370 | 127 W 10th St C-101 Kansas City 64105 | Streetlights — 5 or more lights out |  | resolved |  |
| 2023-07-17 | 1615412 | 127 W 10th St Kansas City 64105 | Trees City Row — Declining Tree |  | resolved |  |
| 2023-07-21 | 1626588 | 127 W 10th St FL 3 Kansas City 64105 | Water Service — No Water |  | closed | When did you experience the loss of service?:07-21-2023 09:01 PM|Do you know if others in your area are without water?:1 |
| 2023-08-02 | 1645111 | 127 W 10th St C-103 Kansas City 64105 | Sidewalks and Curbs — Curb Repair or Replacement |  | resolved | Was this damaged by a City vehicle snowplow| etc?:0 |
| 2023-08-02 | 1645113 | 127 W 10th St C-103 Kansas City 64105 | Sidewalks and Curbs — Curb Repair or Replacement |  | resolved | Was this damaged by a City vehicle snowplow| etc?:0 |
| 2023-08-19 | 1672391 | 127 W 10th St Kansas City 64105 | Healthy Homes — Rental Property - Healthy Homes Rental Inspection |  | resolved | What issues are the inside the home?:Other|Is this an apartment complex?:No|If yes| provide the name of the complex:1|If yes| provide the unit number:1|Has an eviction been filed?:No|Please provide contact information for the prop |
| 2023-09-09 | 1705396 | 127 W 10th St FL 1 Kansas City 64105 | Right-of-Way / Inspections — Obstruction |  | resolved | What is the obstruction?:Traffic Control Signs|Where is the problem?:Sidewalk |
| 2023-09-10 | 1706085 | 127 W 10th St STE 1109 Kansas City 64105 | Right-of-Way / Inspections — Obstruction |  | resolved | What is the obstruction?:Traffic Control Signs|Where is the problem?:Sidewalk |
| 2023-10-09 | 1749602 | 127 W 10th St STE 410 Kansas City 64105 | Health Code Violations — Noise |  | resolved | When did this occur?:10-06-2023 02:45 AM|Is this an ongoing problem?:1|Type of noise:Music |
| 2023-10-28 | 1780157 | 127 W 10th St STE 410 Kansas City 64105 | Health Code Violations — Noise |  | resolved | When did this occur?:10-28-2023 10:50 PM|Is this an ongoing problem?:Yes|Type of noise:Music |
| 2023-11-04 | 1789355 | 127 W 10th St STE 410 Kansas City 64105 | Health Code Violations — Noise |  | resolved | When did this occur?:11-04-2023 01:00 AM|Is this an ongoing problem?:Yes|Type of noise:Music |
| 2023-11-04 | 1789401 | 127 W 10th St STE 410 Kansas City 64105 | Health Code Violations — Noise |  | resolved | When did this occur?:11-04-2023 06:50 AM|Is this an ongoing problem?:1|Type of noise:Music |
| 2023-12-03 | 1825756 | 127 W 10th St STE 410 Kansas City 64105 | Health Code Violations — Noise |  | resolved | When did this occur?:12-03-2023 06:00 AM|Is this an ongoing problem?:0|Type of noise:Music |
| 2024-01-13 | 1877736 | 127 W 10th St STE 409 Kansas City 64105 | Health Code Violations — Noise |  | resolved | When did this occur?:01-13-2024 06:30 AM|Is this an ongoing problem?:No|Type of noise:Music |
| 2024-01-19 | 1886989 | 127 W 10th St STE 410 Kansas City 64105 | Health Code Violations — Noise |  | resolved | When did this occur?:01-19-2024 12:15 PM|Is this an ongoing problem?:No|Type of noise:Music |
| 2024-01-27 | 1903313 | 127 W 10th St Kansas City 64105 | Streetlights — 5 or more lights out |  | resolved |  |
| 2024-01-27 | 1903378 | 127 W 10th St STE 302 Kansas City 64105 | A Pothole — Pothole in the Street |  | resolved | Number of Potholes:Entire block |
| 2024-02-17 | 1936896 | 127 W 10th St C-103 Kansas City 64105 | Sidewalks and Curbs — Obstruction |  | resolved | What is the obstruction?:Other|Where is the problem?:Sidewalk |
| 2024-03-14 | 1976282 | 127 W 10th St FL 14 Kansas City 64105 | A Pothole — Pothole in the Street |  | resolved | Number of Potholes:One pothole |
| 2024-03-30 | 2000919 | 127 W 10th St C-103 Kansas City 64105 | Traffic Signs and Street Markings — Traffic Sign - Essential |  | resolved | Type of Sign:Stop|Issue:Damaged |
| 2024-06-27 | 2152146 | 127 W 10th St C-101 Kansas City 64105 | Health Code Violations — Swimming Pool/Aquatic Facility |  | resolved | Name of Facility:Library Loft|When did you visit?:06-24-2024 11:00 PM|Issue Observed:Cleanliness|Type of facility:Hot tub |
| 2024-07-12 | 2178536 | 127 W 10th St Kansas City 64105 | Streetlights — 2 to 4 lights out |  | resolved |  |
| 2024-07-16 | 2186813 | 127 W 10th St C-101 Kansas City 64105 | Streetlights — 1 light out |  | canceled |  |
| 2024-08-01 | 2216336 | 127 W 10th St STE 907 Kansas City 64105 | Property Violations — Other Property Maintenance Issues |  | resolved | Is this private property not owned by the City| Land Bank| or Homesteading Authority?:1|Please describe the property issues at this location:The back door to my apartment buildong which is a emergency fire exit is being partially  |
| 2024-08-21 | 2251580 | 127 W 10th St FL 14 Kansas City 64105 | A Pothole — Pothole in the Street |  | resolved | Number of Potholes:Multiple pothole |
| 2024-10-14 | 2346508 | 127 W 10th St C-101 Kansas City 64105 | Healthy Homes — Rental Property - Healthy Homes Rental Inspection |  | resolved | What issues are the inside the home?:Mold|Is this an apartment complex?:YES|If yes| provide the name of the complex:Board of Trade Lofts|If yes| provide the unit number:610|Has an eviction been filed?:NO|Please provide contact inf |
| 2024-10-17 | 2353278 | 127 W 10th St C-101 Kansas City 64105 | Traffic Calming or Concerns — Request Traffic Calming |  | resolved | Please describe the location and reason for the traffic calming request.:People are doing donuts in cars at this intersection. |
| 2024-11-13 | 2396700 | 127 W 10th St C-101 Kansas City 64105 | Streetlights — 1 light out |  | resolved |  |
| 2024-11-30 | 2423570 | 127 W 10th St STE 1001 Kansas City 64105 | Streetlights — 1 light out |  | resolved |  |
| 2024-12-02 | 2426567 | 127 W 10th St C-201 Kansas City 64105 | Streetlights — 2 to 4 lights out |  | resolved |  |
| 2025-01-23 | 2533874 | 127 W 10th St STE 610 Kansas City 64105 | Healthy Homes — Rental Property - Healthy Homes Rental Inspection |  | resolved | What issues are the inside the home?:Mold|Is this an apartment complex?:YES|If yes| provide the name of the complex:KCLoftCentral |If yes| provide the unit number:610|Has an eviction been filed?:NO|Please provide contact informati |
| 2025-03-17 | 2626513 | 127 W 10th St Kansas City 64105 | Streetlights — 2 to 4 lights out |  | resolved |  |
| 2025-03-28 | 2647973 | 127 W 10th St Kansas City 64105 | Streetlights — 1 light out |  | canceled |  |
| 2025-04-03 | 2659001 | 127 W 10th St C-103 Kansas City 64105 | Streetlights — 1 light out |  | resolved |  |
| 2025-04-07 | 2662605 | 127 W 10th St C-101 Kansas City 64105 | A Pothole — Pothole in the Street |  | resolved | Number of Potholes:One pothole |
| 2025-05-06 | 2718651 | 127 W 10th St FL 1 Kansas City 64105 | Streetlights — 1 light out |  | resolved |  |
| 2025-06-27 | 2809266 | 127 W 10th St C-101 Kansas City 64105 | Graffiti — Public Property |  | new | Does the graffiti contain hate speech or obscenities?:NO |
| 2025-10-03 | 2952097 | 127 W 10th St C-201 Kansas City 64105 | Streetlights — 2 to 4 lights out |  | resolved |  |
| 2025-12-15 | 3038014 | 127 W 10th St STE 1001 Kansas City 64105 | Water Service — Hydrant Leak or Issue |  | resolved | Issue:Damaged hydrant|Is there any type of nearby repair work?:NO |
| 2026-01-16 | 3075249 | 127 W 10th St Kansas City 64105 | Vehicles and Parking — Abandoned on Street |  | resolved | Is vehicle damaged?:No |
| 2026-01-16 | 3075292 | 127 W 10th St C-101 Kansas City 64105 | Vehicles and Parking — Abandoned on Street |  | resolved | Is vehicle damaged?:Yes |
| 2026-06-02 | 3259932 | 127 W 10th St STE 907 Kansas City 64105 | Illegal Dumping — Dumping in the Alley |  | resolved | Please select items that were dumped:Other|Did you see the dumping occur?:NO |
| 2026-10-06 | 3455520 | 127 W 10th St 9TH N Kansas City 64105 | Animal Services — Stray Confined |  | received | Description of the animals:medium black mutt collar with no tag|Address or Intersection where animal was last seen:127 W 10th St |
| 2026-10-14 | 3467127 | 127 W 10th St C-201 Kansas City 64105 | Healthy Homes — Rental Property  Healthy Homes Rental Inspection |  | resolved | What issues are the inside the home?:Kitchen or Bathroom| Heating or Ventilation| Water| Pests| Mold|Is this an apartment complex?:YES|If yes| provide the name of the complex:KC Loft Central|If yes| provide the unit number:702|Ple |


## Appendix B — archived property-violation / NPD cases within 150 m (addresses are neighbors, not the subject building)

| Opened / entered | Case # | Address (neighbor) | PIN | Code / description | Status |
|---|---|---|---|---|---|
| 2016-01-04 | 2016000317 | 928 Wyandotte St | 122521 | NSZPAINT04 / PEELING, CRACKED, BLISTERED PAINT | Closed |
| 2016-01-04 | 2016000317 | 928 Wyandotte St | 122521 | NSZGUTT02 / SECTION(S) OF GUTTERING MISSING | Closed |
| 2017-07-28 | 2017093963 | 1009 Baltimore Ave | 122556 | NSINTWALL5 / INTERIOR WALL IS NOT CLEAN | Closed |
| 2012-04-05 | 2012042844 | 101 W 11th St | 262053 | NSEXELTFIX / EXTERIOR ELECTRICAL FIXTURE IN DISREPAIR | Closed |
| 2015-04-20 | 2015040795 | 913 WYANDOTTE ST | 219849 | NSZWALL01 / EXTERIOR WALL IN DISREPAIR | Closed |
| 2016-01-04 | 2016000317 | 928 Wyandotte St | 122521 | NSZGUTT01 / GUTTER(S) IN DISREPAIR | Closed |
| 2011-01-25 | 2011019260 | 101 W 11th St | 262053 | NSOPENBLDG / ANY BUILDING OR STRUCTURE OPEN TO ENTRY | Closed |
| 2020-08-25 | 2020115171 | 915 Wyandotte St | 122496 | NSWLOPSTOR / UNAPPROVED STORAGE | Closed |
| 2012-04-05 | 2012042844 | 101 W 11th St | 262053 | NSZWIND04 / PANES OF WINDOW ARE BROKEN | Closed |
| 2017-07-28 | 2017093963 | 1009 Baltimore Ave | 122556 | NSCEILNG02 / DISREPAIR (CEILING) | Closed |
| 2015-04-20 | 2015040795 | 913 WYANDOTTE ST | 219849 | NSZWIND / WINDOW ALLOWS ENTRY OF WEATHER | Closed |
| 2015-04-20 | 2015040795 | 913 WYANDOTTE ST | 219849 | NSWLTRASH / LITTER, TRASH, REFUSE, AND RUBBISH | Closed |
| 2012-04-05 | 2012042844 | 101 W 11th St | 262053 | NSWLWEED1 / RANK WEEDS | Closed |
| 2012-04-05 | 2012042844 | 101 W 11th St | 262053 | NSZPAINT04 / PEELING, CRACKED, BLISTERED PAINT | Closed |
| 2012-04-05 | 2012042844 | 101 W 11th St | 262053 | NSZWALL09 / STUCCO BROKEN ON EXTERIOR WALL | Closed |
| 2011-09-01 | 2011185350 | 915 Wyandotte St | 122496 | NSWINDOW01 / PANES ARE CRACKED, BROKEN OR MISSING | Closed |
| 2016-01-04 | 2016000317 | 928 Wyandotte St | 122521 | NSZWALL02 / BRICKS CRACKED ON EXTERIOR WALL | Closed |
| 2012-08-29 | 2012121168 | 101 W 11th St | 262053 | NSWINDOW01 / PANES ARE CRACKED, BROKEN OR MISSING | Closed |
| 2011-09-01 | 2011185350 | 915 Wyandotte St | 122496 | NSWINDOW01 / PANES ARE CRACKED, BROKEN OR MISSING | Closed |
| 2011-10-18 | 2011208048 | 101 W 11th St | 262053 | NSOPENBLDG / ANY BUILDING OR STRUCTURE OPEN TO ENTRY | Closed |
| 2012-04-05 | 2012042844 | 101 W 11th St | 262053 | NSZWALL02 / BRICKS CRACKED ON EXTERIOR WALL | Closed |
| 2016-01-04 | 2016000317 | 928 Wyandotte St | 122521 | NSZTRASH03 / IMPROPER STORAGE OF TRASH | Closed |
| 2015-04-20 | 2015040795 | 913 WYANDOTTE ST | 219849 | NSZWIND04 / PANES OF WINDOW ARE BROKEN | Closed |
| 2015-04-20 | 2015040795 | 913 WYANDOTTE ST | 219849 | NSZPAINT03 / EXTERIOR SURFACE MATERIAL NOT PROTECTED | Closed |
| 2017-07-28 | 2017093963 | 1009 Baltimore Ave | 122556 | NSINTWALL2 / INTERIOR WALL IS WATER DAMAGED | Closed |
| 2012-08-29 | 2012121168 | 101 W 11th St | 262053 | NSZWALL01 / EXTERIOR WALL IN DISREPAIR | Closed |
| 2015-04-20 | 2015040795 | 913 WYANDOTTE ST | 219849 | NSZWIND03 / PANES OF WINDOW ARE CRACKED | Closed |
| 2012-08-29 | 2012121168 | 101 W 11th St | 262053 | NSZWIND / WINDOW ALLOWS ENTRY OF WEATHER | Closed |
| 2012-04-05 | 2012043163 | 101 W 11th St | 262053 | NSXWLBKS02 / CRACKS IN BRICKS ON EXTERIOR WALL | Closed |
| 2016-01-04 | 2016000317 | 928 Wyandotte St | 122521 | NSZEAVES02 / SOFFIT BOARDS ROTTED | Closed |
| 2020-08-25 | 2020115171 | 915 Wyandotte St | 122496 | NSWLTRASH / LITTER, TRASH, REFUSE, AND RUBBISH | Closed |
| 2020-08-25 | 2020115171 | 915 Wyandotte St | 122496 | NSWLOPSTOR / UNAPPROVED STORAGE | Closed |
| 2018-09-06 | 2018119609 | 915 Wyandotte St | 122496 | NSWLOPSTOR / UNAPPROVED STORAGE | Closed |
| 2012-04-23 | 2012052350 | 928 Wyandotte St | 122521 | NSSEWER01 / BROKEN PRIVATE SEWER LINE | Closed |
| 2016-10-31 | 2016134594 | 210 W 10th St | 122519 | NSWLWEED / RANK WEEDS OR UNATTENDED GROWTH | Closed |
| 2020-08-17 | 2020111911 | 912 Baltimore Ave | 253273 | NSWLTRASH / LITTER, TRASH, REFUSE, AND RUBBISH | Closed |
| 2012-08-29 | 2012121168 | 101 W 11th St | 262053 | NSWINDOW01 / PANES ARE CRACKED, BROKEN OR MISSING | Closed |
| 2016-01-04 | 2016000317 | 928 Wyandotte St | 122521 | NSZWALL01 / EXTERIOR WALL IN DISREPAIR | Closed |
| 2015-04-20 | 2015040795 | 913 WYANDOTTE ST | 219849 | NSZPAINT03 / EXTERIOR SURFACE MATERIAL NOT PROTECTED | Closed |
| 2012-04-05 | 2012042844 | 101 W 11th St | 262053 | NSZWALL10 / STUCCO CRACKED ON EXTERIOR WALL | Closed |
| 2012-08-29 | 2012121168 | 101 W 11th St | 262053 | NSZWIND / WINDOW ALLOWS ENTRY OF WEATHER | Closed |
| 2015-04-20 | 2015040795 | 913 WYANDOTTE ST | 219849 | NSZWIND04 / PANES OF WINDOW ARE BROKEN | Closed |
| 2016-01-04 | 2016000317 | 928 Wyandotte St | 122521 | NSZTRASH03 / IMPROPER STORAGE OF TRASH | Closed |
| 2011-06-06 | 2011133787 | 101 W 11th St | 262053 | NSOPENBLDG / ANY BUILDING OR STRUCTURE OPEN TO ENTRY | Closed |
| 2012-08-29 | 2012121168 | 101 W 11th St | 262053 | NSWINDOW01 / PANES ARE CRACKED, BROKEN OR MISSING | Closed |
| 2012-04-05 | 2012042844 | 101 W 11th St | 262053 | NSZWIND05 / PANE OF WINDOW IS MISSING | Closed |
| 2017-07-28 | 2017093963 | 1009 Baltimore Ave | 122556 | NSINTWALL4 / INTERIOR WALL HAS HOLE | Closed |
| 2017-07-28 | 2017093963 | 1009 Baltimore Ave | 122556 | NSCEILNG06 / WATER DAMAGE (CEILING) | Closed |
| 2015-04-20 | 2015040795 | 913 WYANDOTTE ST | 219849 | NSGRAF03 / A BUILDING IS MARKED WITH GRAFFITI | Closed |
| 2016-01-04 | 2016000317 | 928 Wyandotte St | 122521 | NSWLOPSTOR / UNAPPROVED STORAGE | Closed |
| 2011-09-01 | 2011185350 | 915 Wyandotte St | 122496 | NSWLWEED / RANK WEEDS OR UNATTENDED GROWTH | Closed |
| 2011-09-01 | 2011185350 | 915 Wyandotte St | 122496 | NSWLWEED / RANK WEEDS OR UNATTENDED GROWTH | Closed |
| 2012-08-29 | 2012121168 | 101 W 11th St | 262053 | NSZWALL01 / EXTERIOR WALL IN DISREPAIR | Closed |
| 2012-08-29 | 2012121168 | 101 W 11th St | 262053 | NSZWIND / WINDOW ALLOWS ENTRY OF WEATHER | Closed |
| 2022-11-28 | NPD-2022-10671 | 924 Wyandotte St | 122500 | 48 /  | — |
| 2021-07-13 | NPD-2021-09063 | 924 Wyandotte St | 122500 | 48 /  | — |
| 2022-12-28 | NPD-2022-16595 | 1016 Baltimore Ave | 122535 | 48 /  | — |
| 2021-06-01 | NPD-2021-06325 | 915 Wyandotte St | 122496 | 48 /  | — |
| 2022-08-02 | NPD-2022-10671 | 924 Wyandotte St | 122500 | 48 /  | — |
| 2023-11-27 | NPD-2023-17658 | 928 Wyandotte St | 122521 | 48 /  | — |
| 2023-11-27 | NPD-2023-17658 | 928 Wyandotte St | 122521 | 48 /  | — |
| 2021-12-02 | NPD-2021-16331 | 918 Wyandotte St | 122499 | 48 /  | — |
| 2022-10-07 | NPD-2022-10671 | 924 Wyandotte St | 122500 | 48 /  | — |
| 2022-03-15 | NPD-2022-01723 | 928 Wyandotte St | 122521 | 48 /  | — |
| 2022-12-28 | NPD-2022-16595 | 1016 Baltimore Ave | 122535 | 48 /  | — |
| 2023-11-27 | NPD-2023-17971 | 934 Wyandotte St | 248809 | 48 /  | — |
| 2023-09-22 | NPD-2022-10671 | 924 Wyandotte St | 122500 | 48 /  | — |
| 2023-01-27 | NPD-2022-10671 | 924 Wyandotte St | 122500 | 48 /  | — |
| 2021-06-01 | NPD-2021-06325 | 915 Wyandotte St | 122496 | 48 /  | — |
| 2022-03-15 | NPD-2022-01723 | 928 Wyandotte St | 122521 | 48 /  | — |
| 2021-08-25 | NPD-2021-16331 | 918 Wyandotte St | 122499 | 48 /  | — |
| 2022-10-07 | NPD-2022-01723 | 928 Wyandotte St | 122521 | 48 /  | — |
| 2024-03-11 | NPD-2022-10671 | 924 Wyandotte St | 122500 | 48 /  | — |
| 2024-09-18 | NPD-2024-12774 | 928 Wyandotte St | 122521 | 48 /  | — |
| 2023-04-05 | NPD-2023-02080 | 915 Wyandotte St | 122496 | 48 /  | — |
| 2022-08-02 | NPD-2022-01723 | 928 Wyandotte St | 122521 | 48 /  | — |
| 2024-02-12 | NPD-2024-00866 | 915 Wyandotte St | 122496 | 48 /  | — |

## Sources

[21] https://www.kcur.org/housing-development-section/2026-11-20/kansas-city-audit-finds-healthy-homes-program-misses-required-inspections-and-landlord-checks
