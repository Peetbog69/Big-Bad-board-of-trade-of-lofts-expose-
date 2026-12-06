# Crime & Shooting Incidents — 127 W 10th St / 100-block W 10th St / 10th & Wyandotte

**As of:** 2026-12-06. All raw pulls are in [`raw/`](raw/) with `_meta.api_url` provenance; the exhaustive fetch is reproducible via [`raw/fetch_all_crime.py`](raw/fetch_all_crime.py).

## Method and geocoding caveat

KCPD crime data and the city 911 feed **do not use the street address 127 W 10th St** for most calls: they geocode to **"100-BLK W 10TH ST"**, **"10TH ST / WYANDOTTE ST"**, or **"10TH ST / CENTRAL ST"**. Querying only `127 W 10th` returns zero rows and would falsely suggest no incidents. This pull therefore combines:

- Exact-address/intersection patterns across **every KCPD Crime Data dataset 2020–2026** (`vsgj-uufz`, `w795-ffu6`, `x39y-7d3m`, `bfyq-5nh6`, `isbe-v4d8`, `dmnp-9ajg`, `f7wj-ckmw`) plus the combined 2019–2024 (`egkn-fji8`) and since-2015 (`gqy2-yvmn`) datasets;
- A **150 m radius** at building centroid 39.1020, -94.58514 for every dataset that carries a point geometry;
- **All 96 city 911 calls for service** at the three target location strings from `4cef-rqti` (coverage 2026-01-01 → 2026-11-05; 162,097 calls citywide in the feed);
- **68 KCPD CFS calls within 200 m** (2023 dataset `icgu-nqmt`, no address field) and **120 shots-fired/weapon-related calls in ZIP 64105** in that dataset;
- Earlier 911 extracts (`911_calls_block_100_w10th.json`, `911_calls_intersection_*`, `911_calls_narrative_shots_weapon_100block.json`) and radius crime extracts from 2019–2026.

**Attribution rule:** a 911 call or offense logged to the 100-block, an intersection, or a 150 m radius is *in the immediate building footprint*, but the public data cannot prove which side of the street or which unit. Claims should say "at / immediately outside 127 W 10th St" or "on the 100 block of W 10th St," not "inside the building," unless the record says so.

## Findings

### 1. Exact-address KCPD offenses (only two reports)

The combined 2019–2024 KCPD dataset has **10 offense rows at `127 W 10 ST`, from just 2 reports**, both at unit/building level:

- **Report 2019167422 — 2019-01-14**: 6 offenses at 127 W 10 ST (STE 1401) — **STEALING FROM BUILDING** (attempted/completed), **TRESPASSING**, and transit-related offenses; one charge flagged "MISD / UNCLASSIFIED"; involvement "OFFENDER/ARRESTED" and "VICTIM".
- **Report 2017136052 — 2019-02-26**: 4 offenses at 127 W 10 ST — **TRESPASSING** and **ASSAULT** (arrest on 2019-02-27), involvement "SUSPECT/ARRESTED" and "VICTIM".

### 2. 911 calls at the building footprint (2026 feed), all types

96 calls at the target strings; the feed's own coverage is 2026-01-01 → 2026-11-05. Notable calls:

| Date | Call # | Location | Type / subtype | Disposition / priority |
|---|---|---|---|---|
| 2026-01-01 11:09 | **260001121** | 100-BLK W 10TH ST | **SOUND OF SHOTS / SHOTS FIRED** | "GO TO CALL", priority 2, EPD, beat 321 |
| 2026-02-06 00:31 | **260001877** | 100-BLK W 10TH ST | Disturbance / **WEAPON** | "VERBAL CONTACT", priority 3 |
| 2026-03-02 16:59 | **260001805** | 100-BLK W 10TH ST | **SUSPICIOUS PERSON / FIREARM** | priority 3 |
| 2026-07-05 23:11 | **260814294** | 10TH ST / WYANDOTTE ST | **SOUND OF SHOTS / SHOTS FIRED** | "GO TO CALL", priority 2 |
| 2026-08-27 20:54 | 260814310 | 10TH ST / WYANDOTTE ST | Welfare check (subject suicidal, reported by family) | "NO CONTACT", priority 3 |
| 2026-09-11 13:09 | 260814372 | 10TH ST / WYANDOTTE ST | Suicidal person ("held a gun to head") | "GO TO CALL", priority 2 |
| 2026-10-03 17:03 | 260814395 | 10TH ST / WYANDOTTE ST | KCFD EMS (fall) | priority 2 |
| 2026-10-15 18:45 | 260814413 | 10TH ST / WYANDOTTE ST | Hit and run | "GO TO CALL", priority 3 |
| 2026-10-16 03:17 | 260814415 | 10TH ST / WYANDOTTE ST | KCFD EMS | priority 2 |
| 2026-11-05 08:12 | 260814435 | 10TH ST / WYANDOTTE ST | KCFD EMS | priority 2 |

The full 96-call list, including welfare checks, property-damage, fraud, theft, alarms, auto-theft and traffic calls, is in Appendix A. **No call type explicitly says "dead body" or "overdose"** at the target strings; the closest are four suicidal-person calls and ten KCFD EMS calls.

### 3. KCPD offense records at the 100-block / intersections (2020–2026)

Target-pattern rows by dataset: 2020 (1), 2021 (1), 2022 (7), 2023 (4), 2024 (4), 2025 (7), 2026 (3); combined 2019–2024 (54) and since-2015 (39). Offenses include **burglary, robbery, theft, trespass, wanton endangerment, destruction of property, aggravated assault (with firearm), possession of controlled substances, minor in possession, and traffic/DUI offenses**. A 2025 aggravated-assault case at **10TH ST / CENTRAL ST** is flagged **firearm used** with four offenders and three victims. See Appendix B and the per-year JSON/CSV files.

### 4. News-documented violence adjacent to the building

- **2026-10-15, 10th & Baltimore (one block east):** one man died in a shooting; KCPD said the victim was expected to be relocated by police after "a series of crimes" near the area, and a neighbor said it was the **fourth shooting in the area in roughly the last month**.[14][16] A separate report documented charges arising from an assault confrontation before the fatal shooting.[13]
- The KCTV5 piece "Video neighbors detail gunfire in deadly downtown Kansas City shooting" documents residents' accounts of repeated gunfire in the immediate downtown core.[14]
- These news reports corroborate the 911/KCPD pattern but are **not proof that a shot was fired inside Board of Trade Lofts**; the shooting location reported by news is 10th & Baltimore.

### 5. Relocation overlap

KCPD's public statement that the 2026-10-15 homicide victim was to be relocated by police[16] lines up with the "Victim-Witness Relocation Prog" payments catalogued in `02-relocation-contracts/` — an important alternative explanation for "people being moved out" that does not require a second-floor city relocation contract.

## Appendix A — all 96 target-area 911 calls, 2026-01-01 → 2026-11-05 (generated from raw JSON)

| Date/time | Incident # | Location | Type / subtype | Disposition | Priority |
|---|---|---|---|---|---|
| 2026-01-03T00:39 | 260004960 | W 10TH ST / CENTRAL ST | DISTURBANCE /  | HBO | 2 |
| 2026-01-03T12:14 | 260005872 | 100-BLK W 10TH ST | KCFD INCIDENT / DISTURBANCE | HBO | 1 |
| 2026-01-04T03:17 | 260007496 | 100-BLK W 10TH ST | KCFD INCIDENT / INCIDENT WITH EMS | HBO | 1 |
| 2026-01-09T00:47 | 260020552 | W 10TH ST / WYANDOTTE ST | SUSPICIOUS ACTIVITY / PERSON | HBO | 4 |
| 2026-01-10T01:43 | 260023352 | W 10TH ST / WYANDOTTE ST | DISTURBANCE /  | HBO | 2 |
| 2026-01-12T02:41 | 260027701 | 100-BLK W 10TH ST | KCFD INCIDENT / INCIDENT WITH EMS | HBO | 1 |
| 2026-01-16T09:22 | 260038920 | 100-BLK W 10TH ST | AUTO / ABANDONED AUTO | HBO | 5 |
| 2026-01-22T00:56 | 260053379 | W 10TH ST / WYANDOTTE ST | DISTURBANCE /  | HBO | 2 |
| 2026-01-22T05:14 | 260053626 | 100-BLK W 10TH ST | SUSPICIOUS ACTIVITY / HOLDING | HBO | 3 |
| 2026-01-24T07:38 | 260059112 | W 10TH ST / WYANDOTTE ST | DISTURBANCE /  | HBO | 2 |
| 2026-01-31T08:03 | 260076031 | W 10TH ST / WYANDOTTE ST | SUSPICIOUS ACTIVITY / CAR PROWLER | HBO | 4 |
| 2026-02-01T02:00 | 260077998 | W 10TH ST / CENTRAL ST | ACCIDENT / NON-INJURY | REPT | 3 |
| 2026-02-04T01:26 | 260085722 | 100-BLK W 10TH ST | SUSPICIOUS ACTIVITY / HOLDING | ARR | 3 |
| 2026-02-06T20:09 | 260093107 | 100-BLK W 10TH ST | SOUND OF SHOTS /  | UNFD | 1 |
| 2026-02-09T19:13 | 260100771 | 100-BLK W 10TH ST | SOUND OF SHOTS /  | UNFD | 1 |
| 2026-02-14T01:04 | 260112769 | 100-BLK W 10TH ST | SUSPICIOUS ACTIVITY / CAR PROWLER | HBO | 4 |
| 2026-02-19T03:00 | 260125623 | W 10TH ST / WYANDOTTE ST | DISTURBANCE /  | HBO | 2 |
| 2026-02-19T18:17 | 260127480 | 100-BLK W 10TH ST(509) | DISTURBANCE / WEAPON | HBO | 1 |
| 2026-02-20T17:51 | 260129956 | 100-BLK W 10TH ST(1201) | WELFARE CHECK /  | HBO | 3 |
| 2026-02-23T14:59 | 260136676 | 100-BLK W 10TH ST(1201) | WELFARE CHECK /  | HBO | 3 |
| 2026-03-01T12:58 | 260151967 | W 10TH ST / CENTRAL ST | WELFARE CHECK /  | HBO | 3 |
| 2026-03-02T19:58 | 260155337 | 100-BLK W 10TH ST | SOUND OF SHOTS /  | DUP | 1 |
| 2026-03-10T13:00 | 260174635 | W 10TH ST / WYANDOTTE ST | KCFD INCIDENT / MEDICAL NATURE UNK | HBO | 1 |
| 2026-03-17T22:03 | 260193637 | W 10TH ST / WYANDOTTE ST | ACCIDENT / NON-INJURY | REPT | 3 |
| 2026-03-18T00:42 | 260193883 | 100-BLK W 10TH ST(1103) | KCFD INCIDENT / INCIDENT WITH EMS | HBO | 1 |
| 2026-03-18T10:46 | 260194723 | 100-BLK W 10TH ST(1103) | SUICIDAL PERSON /  | HBO | 1 |
| 2026-04-02T10:16 | 260235150 | W 10TH ST / WYANDOTTE ST | KCFD INCIDENT / MEDICAL NATURE UNK | HBO | 1 |
| 2026-04-07T03:01 | 260247107 | 100-BLK W 10TH ST | DISTURBANCE /  | HBO | 2 |
| 2026-04-15T14:36 | 260269515 | W 10TH ST / WYANDOTTE ST | DISTURBANCE / KEEP THE PEACE | HBO | 4 |
| 2026-04-24T07:38 | 260292235 | 100-BLK W 10TH ST | ROBBERY / STRONGARM | HBO | 1 |
| 2026-04-24T15:57 | 260293405 | W 10TH ST / WYANDOTTE ST | AUTO / ILLEGALLY PARKED AUTO | UNFD | 5 |
| 2026-05-05T20:35 | 260322462 | 100-BLK W 10TH ST(903) | WELFARE CHECK /  | HBO | 3 |
| 2026-05-09T21:29 | 260332999 | W 10TH ST / WYANDOTTE ST | SUSPICIOUS ACTIVITY / WEAPON | UNFD | 1 |
| 2026-05-09T22:42 | 260333131 | W 10TH ST / WYANDOTTE ST | REPORTS / PROPERTY DAMAGE | HBO | 5 |
| 2026-05-15T23:27 | 260349505 | 100-BLK W 10TH ST(1204) | DISTURBANCE /  | UNFD | 2 |
| 2026-05-16T09:00 | 260350183 | 100-BLK W 10TH ST(1204) | DISTURBANCE / KEEP THE PEACE | REPT | 4 |
| 2026-05-21T22:12 | 260365591 | 100-BLK W 10TH ST | SUSPICIOUS ACTIVITY / HOLDING | HBO | 3 |
| 2026-05-22T01:15 | 260365886 | 100-BLK W 10TH ST | KCFD INCIDENT / INCIDENT WITH EMS | HBO | 1 |
| 2026-05-23T09:55 | 260368984 | W 10TH ST / WYANDOTTE ST | AUTO / ILLEGALLY PARKED AUTO | HBO | 5 |
| 2026-05-24T07:17 | 260371011 | W 10TH ST / WYANDOTTE ST | DISTURBANCE /  | HBO | 2 |
| 2026-05-30T20:00 | 260388945 | W 10TH ST / WYANDOTTE ST | SUSPICIOUS ACTIVITY / DRUG ACTIVITY | UNFD | 4 |
| 2026-06-01T04:46 | 260392249 | W 10TH ST / WYANDOTTE ST | SUSPICIOUS ACTIVITY / PERSON | UNFD | 4 |
| 2026-06-06T01:18 | 260406259 | W 10TH ST / WYANDOTTE ST | SUSPICIOUS ACTIVITY / STREET RACING / SIDESHOW | UNFD | 3 |
| 2026-06-08T06:56 | 260411549 | 100-BLK W 10TH ST | DISTURBANCE /  | HBO | 2 |
| 2026-06-09T09:52 | 260414750 | 100-BLK W 10TH ST | SUSPICIOUS ACTIVITY / PERSON | HBO | 4 |
| 2026-06-09T13:43 | 260415403 | 100-BLK W 10TH ST | KCFD INCIDENT / INCIDENT WITH EMS | HBO | 1 |
| 2026-06-10T05:03 | 260417028 | 100-BLK W 10TH ST | DISTURBANCE /  | HBO | 2 |
| 2026-06-12T22:18 | 260425621 | W 10TH ST / WYANDOTTE ST | WELFARE CHECK /  | HBO | 3 |
| 2026-06-16T03:14 | 260434699 | W 10TH ST / WYANDOTTE ST | KCFD INCIDENT / INCIDENT WITH EMS | HBO | 1 |
| 2026-06-19T15:47 | 260445514 | 100-BLK W 10TH ST | KCFD INCIDENT / INCIDENT WITH EMS | REPT | 1 |
| 2026-06-20T16:11 | 260448417 | 100-BLK W 10TH ST(806) | SUSPICIOUS ACTIVITY / PROWLER | HBO | 2 |
| 2026-06-21T07:20 | 260450214 | W 10TH ST / WYANDOTTE ST | WELFARE CHECK /  | UNFD | 3 |
| 2026-06-21T09:17 | 260450385 | W 10TH ST / WYANDOTTE ST | DISTURBANCE /  | HBO | 2 |
| 2026-06-27T05:06 | 260467530 | W 10TH ST / WYANDOTTE ST | SUSPICIOUS ACTIVITY / PERSON | HBO | 4 |
| 2026-07-05T02:39 | 260491173 | 100-BLK W 10TH ST | SUSPICIOUS ACTIVITY / WEAPON | HBO | 1 |
| 2026-07-07T16:40 | 260498537 | W 10TH ST / WYANDOTTE ST | DISTURBANCE /  | HBO | 2 |
| 2026-07-10T12:11 | 260506783 | 100-BLK W 10TH ST(611) | REPORTS / RESIDENTIAL BURGLARY | HBO | 4 |
| 2026-07-16T20:28 | 260525172 | 100-BLK W 10TH ST(1403) | REPORTS / HARASSMENT OR THREATS | HBO | 5 |
| 2026-07-19T21:47 | 260533027 | W 10TH ST / WYANDOTTE ST | SUICIDAL PERSON /  | HBO | 1 |
| 2026-07-22T00:34 | 260538950 | W 10TH ST / WYANDOTTE ST | DISTURBANCE /  | HBO | 2 |
| 2026-07-22T02:44 | 260539090 | 100-BLK W 10TH ST | DISTURBANCE /  | UNFD | 2 |
| 2026-08-03T01:15 | 260568534 | 100-BLK W 10TH ST | DISTURBANCE /  | UNFD | 2 |
| 2026-08-03T23:45 | 260570898 | 100-BLK W 10TH ST | REPORTS / STEALING | HBO | 5 |
| 2026-08-05T20:44 | 260575701 | 100-BLK W 10TH ST | DISTURBANCE /  | HBO | 2 |
| 2026-08-12T08:22 | 260591995 | 100-BLK W 10TH ST(410) | SUICIDAL PERSON /  | HBO | 1 |
| 2026-08-14T11:06 | 260597739 | 100-BLK W 10TH ST | DISTURBANCE /  | HBO | 2 |
| 2026-08-20T01:40 | 260612811 | 100-BLK W 10TH ST(APT 601) | SUICIDAL PERSON /  | HBO | 1 |
| 2026-08-22T17:56 | 260619713 | 100-BLK W 10TH ST | DISTURBANCE / WEAPON | UNFD | 1 |
| 2026-08-25T07:44 | 260625959 | W 10TH ST / WYANDOTTE ST | ACCIDENT / NON-INJURY | HBO | 3 |
| 2026-08-25T08:15 | 260626045 | W 10TH ST / WYANDOTTE ST | DISTURBANCE /  | HBO | 2 |
| 2026-08-27T06:41 | 260631537 | W 10TH ST / WYANDOTTE ST | WELFARE CHECK /  | HBO | 2 |
| 2026-08-28T23:54 | 260636537 | 100-BLK W 10TH ST(812) | KCFD INCIDENT / INCIDENT WITH EMS | HBO | 1 |
| 2026-09-03T08:33 | 260650167 | W 10TH ST / CENTRAL ST | AUTO / ILLEGALLY PARKED AUTO | TKT | 4 |
| 2026-09-05T17:33 | 260656443 | 100-BLK W 10TH ST | SUSPICIOUS ACTIVITY / PERSON | HBO | 4 |
| 2026-09-11T08:41 | 260671059 | W 10TH ST / CENTRAL ST | AUTO / ILLEGALLY PARKED AUTO | TKT | 5 |
| 2026-09-19T11:23 | 260692172 | 100-BLK W 10TH ST(401) | DISTURBANCE / EMOTIONALLY DISTURBED PERSON | HBO | 2 |
| 2026-09-23T02:10 | 260701379 | W 10TH ST / WYANDOTTE ST | SUSPICIOUS ACTIVITY / PERSON | HBO | 4 |
| 2026-09-23T22:25 | 260703915 | 100-BLK W 10TH ST(1103) | REPORTS / HARASSMENT OR THREATS | REPT | 5 |
| 2026-09-24T14:08 | 260705518 | 100-BLK W 10TH ST(608) | REPORTS / HARASSMENT OR THREATS | REPT | 5 |
| 2026-09-27T22:49 | 260713996 | W 10TH ST / WYANDOTTE ST | DISTURBANCE /  | HBO | 2 |
| 2026-10-01T08:02 | 260722857 | W 10TH ST / CENTRAL ST | AUTO / ILLEGALLY PARKED AUTO | ABAN | 5 |
| 2026-10-01T08:09 | 260722875 | 100-BLK W 10TH ST(201) | WELFARE CHECK /  | HBO | 3 |
| 2026-10-01T11:41 | 260723314 | 100-BLK W 10TH ST(401) | DISTURBANCE / WEAPON | HBO | 1 |
| 2026-10-03T22:00 | 260729854 | 100-BLK W 10TH ST(1205) | KCFD INCIDENT / INCIDENT WITH EMS | HBO | 1 |
| 2026-10-05T13:21 | 260733682 | 100-BLK W 10TH ST | DISTURBANCE /  | HBO | 2 |
| 2026-10-08T09:46 | 260741110 | 100-BLK W 10TH ST | NATURE UNKNOWN /  | HBO | 1 |
| 2026-10-09T14:44 | 260744497 | W 10TH ST / CENTRAL ST | AUTO / ILLEGALLY PARKED AUTO | ABAN | 5 |
| 2026-10-09T17:36 | 260744906 | 100-BLK W 10TH ST(312) | KCFD INCIDENT / INCIDENT WITH EMS | HBO | 1 |
| 2026-10-23T11:22 | 260781428 | 100-BLK W 10TH ST(812) | REPORTS / HARASSMENT OR THREATS | HBO | 5 |
| 2026-10-25T11:09 | 260786214 | 100-BLK W 10TH ST | SUSPICIOUS ACTIVITY / PERSON | HBO | 4 |
| 2026-10-27T12:41 | 260791226 | W 10TH ST / WYANDOTTE ST | SUSPICIOUS ACTIVITY / PERSON | UNFD | 3 |
| 2026-10-31T09:28 | 260801959 | 100-BLK W 10TH ST | AUTO / ILLEGALLY PARKED AUTO | HBO | 5 |
| 2026-10-31T17:46 | 260802958 | W 10TH ST / WYANDOTTE ST | WELFARE CHECK /  | HBO | 3 |
| 2026-11-01T23:41 | 260806040 | W 10TH ST / WYANDOTTE ST | SUSPICIOUS ACTIVITY / PERSON | UNFD | 4 |
| 2026-11-02T20:02 | 260808328 | 100-BLK W 10TH ST(710) | SUSPICIOUS ACTIVITY / PERSON | HBO | 4 |
| 2026-11-03T22:18 | 260811344 | W 10TH ST / WYANDOTTE ST | KCFD INCIDENT / MEDICAL NATURE UNK | UNFD | 1 |


## Appendix B — KCPD offense rows matching exact address / 100-block / intersections (generated from raw JSON)

| Reported | Report # | Address | Offense | Firearm | Involvement | Dataset |
|---|---|---|---|---|---|---|
| 2020-02-24 | KC20014085 | W 10TH ST and WYANDOTTE ST | Property Damage | False | VIC | 2020 |
| 2020-02-24 | KC20014076 | W 10TH ST and CENTRAL ST | Property Damage | False | VIC | 2020 |
| 2020-02-17 | KC20012067 | W 10TH ST and WYANDOTTE ST | Property Damage | False | VIC | 2020 |
| 2020-06-20 | KC20040708 | W 10TH ST and CENTRAL ST | Stolen Auto | False | CMP VIC | 2020 |
| 2020-06-20 | KC20040929 | W 10TH ST and WYANDOTTE ST | Assault (Non-Aggravated) | False | VIC | 2020 |
| 2020-08-15 | KC20054979 | W 10TH ST and WYANDOTTE ST | Assault (Non-Aggravated) | False | SUS | 2020 |
| 2020-08-17 | KC20055530 | W 10TH ST and CENTRAL ST | Stolen Auto | False | VIC | 2020 |
| 2020-09-30 | KC20066944 | W 10TH ST and WYANDOTTE ST | Stealing from Auto (Theft from Auto) | False | VIC | 2020 |
| 2020-09-02 | KC20059900 | W 10TH ST and WYANDOTTE ST | Stealing from Auto (Theft from Auto) | False | VIC | 2020 |
| 2021-03-16 | KC21016945 | W 10TH ST and CENTRAL ST | Stealing from Auto (Theft from Auto) | — | VIC | 2021 |
| 2021-04-09 | KC21022433 | W 10TH ST and CENTRAL ST | Recovered Property | — | VIC | 2021 |
| 2021-03-24 | KC21018740 | W 10TH ST and WYANDOTTE ST | Stealing from Auto (Theft from Auto) | — | VIC | 2021 |
| 2021-11-28 | KC22600974 | W 10TH ST and WYANDOTTE ST | Stealing - Other | False | CMP VIC | 2022 |
| 2022-05-07 | KC22030271 | W 10TH ST and CENTRAL ST | Property Damage | False | VIC | 2022 |
| 2022-05-24 | KC22034460 | W 10TH ST and CENTRAL ST | Property Damage | False | VIC | 2022 |
| 2022-12-17 | KC22084206 | W 10TH ST and WYANDOTTE ST | Alcohol Influence Report | False | ARR CHA SUS | 2022 |
| 2022-12-28 | KC22086365 | W 10TH ST and CENTRAL ST | Stealing from Auto (Auto Part or Accessory) | False | VIC | 2022 |
| 2023-05-15 | KC23030480 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC A02 | 2023 |
| 2023-03-28 | KC23018989 | W 10TH ST and WYANDOTTE ST | Stealing from Auto (Auto Part or Accessory) | False | VIC | 2023 |
| 2023-06-22 | KC23040286 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | 2023 |
| 2023-06-04 | KC23035521 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | 2023 |
| 2023-07-30 | KC23050346 | W 10TH ST and CENTRAL ST | Possession of Drug Paraphernalia | False | ARR CHA SUS | 2023 |
| 2023-07-22 | KC23048249 | W 10TH ST and WYANDOTTE ST | Stealing from Auto (Theft from Auto) | False | VIC | 2023 |
| 2023-10-13 | KC23070178 | W 10TH ST and WYANDOTTE ST | Property Damage | False | VIC | 2023 |
| 2023-08-16 | KC23055383 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | 2023 |
| 2023-10-02 | KC23067530 | W 10TH ST and CENTRAL ST | Stealing from Auto (Theft from Auto) | False | VIC | 2023 |
| 2023-11-06 | KC23075963 | W 10TH ST and WYANDOTTE ST | Stealing from Auto (Theft from Auto) | False | VIC | 2023 |
| 2023-12-02 | KC23081890 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | 2023 |
| 2023-07-21 | KC23604897 | W 10TH ST and WYANDOTTE ST | Stealing from Auto (Theft from Auto) | False | CMP VIC | 2023 |
| 2024-02-16 | KC24010359 | W 10TH ST and CENTRAL ST | Stolen Auto | False | VIC | 2024 |
| 2024-05-18 | KC24031741 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | 2024 |
| 2024-06-16 | KC24039093 | W 10TH ST and CENTRAL ST | Stolen Auto | False | VIC A02 | 2024 |
| 2024-06-09 | KC24037356 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | 2024 |
| 2024-07-22 | KC24056955 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | 2024 |
| 2024-07-30 | KC24058925 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC A01 | 2024 |
| 2024-10-12 | KC24077306 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | 2024 |
| 2024-09-24 | KC24072850 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | 2024 |
| 2024-10-14 | KC24077739 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | 2024 |
| 2024-10-24 | KC24080206 | W 10TH ST and WYANDOTTE ST | Assault (Aggravated) | False | SUS | 2024 |
| 2024-10-10 | KC24076667 | W 10TH ST and CENTRAL ST | Property Damage | False | VIC | 2024 |
| 2024-10-07 | KC24076067 | W 10TH ST and WYANDOTTE ST | Stealing from Auto (Theft from Auto) | False | VIC | 2024 |
| 2025-01-03 | KC25000579 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | 2025 |
| 2025-04-23 | KC25024913 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | 2025 |
| 2025-06-02 | KC25034394 | W 10TH ST and WYANDOTTE ST | Burning or Exploding | False | VIC | 2025 |
| 2025-10-23 | KC25067732 | W 10TH ST and CENTRAL ST | Outside State Warrant Arrest | False | ARR CHA SUS | 2025 |
| 2025-10-21 | KC25067203 | W 10TH ST and WYANDOTTE ST | Obstructing and Resisting an Officer | False | ARR CHA SUS | 2025 |
| 2025-11-18 | KC25073576 | W 10TH ST and WYANDOTTE ST | Alcohol Influence Report | False | ARR CHA SUS | 2025 |
| 2025-10-22 | KC25067445 | W 10TH ST and CENTRAL ST | Property Damage | False | SUS | 2025 |
| 2025-10-21 | KC25607497 | W 10TH ST and WYANDOTTE ST | Property Damage | False | CMP VIC | 2025 |
| 2026-05-16 | KC26028628 | W 10TH ST and WYANDOTTE ST | Vehicular - Injury | False | ARR CHA SUS VDR | 2026 |
| 2026-05-09 | KC26027291 | W 10TH ST and WYANDOTTE ST | Property Damage | False | VIC | 2026 |
| 2026-06-16 | KC26035690 | W 10TH ST and WYANDOTTE ST | Assault (Non-Aggravated) | False | VIC OTH | 2026 |
| 2026-08-12 | KC26048583 | W 10TH ST and WYANDOTTE ST | Property Damage | False | SUS | 2026 |
| 2026-10-17 | KC26063388 | W 10TH ST and WYANDOTTE ST | Possession of Drug Paraphernalia | False | ARR CHA SUS | 2026 |
| 2021-03-16 | KC21016945 | W 10TH ST and CENTRAL ST | Stealing from Auto (Theft from Auto) | False | VIC | combined_2019_2024 |
| 2021-04-09 | KC21022433 | W 10TH ST and CENTRAL ST | Recovered Property | False | VIC | combined_2019_2024 |
| 2021-03-24 | KC21018740 | W 10TH ST and WYANDOTTE ST | Stealing from Auto (Theft from Auto) | False | VIC | combined_2019_2024 |
| 2023-05-15 | KC23030480 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC A02 | combined_2019_2024 |
| 2023-03-28 | KC23018989 | W 10TH ST and WYANDOTTE ST | Stealing from Auto (Auto Part or Accessory) | False | VIC | combined_2019_2024 |
| 2023-06-04 | KC23035521 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | combined_2019_2024 |
| 2023-06-22 | KC23040286 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | combined_2019_2024 |
| 2023-07-30 | KC23050346 | W 10TH ST and CENTRAL ST | Possession of Drug Paraphernalia | False | VIC OTH | combined_2019_2024 |
| 2023-07-22 | KC23048249 | W 10TH ST and WYANDOTTE ST | Stealing from Auto (Theft from Auto) | False | VIC | combined_2019_2024 |
| 2023-10-02 | KC23067530 | W 10TH ST and CENTRAL ST | Stealing from Auto (Theft from Auto) | False | VIC | combined_2019_2024 |
| 2024-02-16 | KC24010359 | W 10TH ST and CENTRAL ST | Stolen Auto | False | VIC | combined_2019_2024 |
| 2023-07-21 | KC23604897 | W 10TH ST and WYANDOTTE ST | Stealing from Auto (Theft from Auto) | False | CMP VIC | combined_2019_2024 |
| 2021-11-28 | KC22600974 | W 10TH ST and WYANDOTTE ST | Stealing - Other | False | CMP VIC | combined_2019_2024 |
| 2022-05-07 | KC22030271 | W 10TH ST and CENTRAL ST | Property Damage | False | VIC | combined_2019_2024 |
| 2022-05-24 | KC22034460 | W 10TH ST and CENTRAL ST | Property Damage | False | VIC | combined_2019_2024 |
| 2022-12-17 | KC22084206 | W 10TH ST and WYANDOTTE ST | Alcohol Influence Report | False | ARR CHA SUS | combined_2019_2024 |
| 2022-12-28 | KC22086365 | W 10TH ST and CENTRAL ST | Stealing from Auto (Auto Part or Accessory) | False | VIC | combined_2019_2024 |
| 2019-04-21 | KC19029022 | W 10TH ST and WYANDOTTE ST | Domestic Violence Assault (Non-Aggravated) | False | VIC A02 VPA | combined_2019_2024 |
| 2019-04-09 | KC19025901 | W 10TH ST and CENTRAL ST | City/Municipal Warrant Arrest | False | ARR CHA SUS | combined_2019_2024 |
| 2019-06-07 | KC19042527 | W 10TH ST and CENTRAL ST | Stealing from Auto (Auto Part or Accessory) | False | VIC | combined_2019_2024 |
| 2019-12-30 | KC19098571 | W 10TH ST and CENTRAL ST | Domestic Violence Assault (Non-Aggravated) | False | SUS | combined_2019_2024 |
| 2019-09-16 | KC19070858 | W 10TH ST and CENTRAL ST | Outside State Warrant Arrest | False | ARR CHA SUS | combined_2019_2024 |
| 2019-10-28 | KC19082784 | W 10TH ST and WYANDOTTE ST | Property Damage | False | VIC | combined_2019_2024 |
| 2019-09-22 | KC19072444 | W 10TH ST and WYANDOTTE ST | Stealing from Auto (Auto Part or Accessory) | False | VIC | combined_2019_2024 |
| 2019-01-14 | 190003478 | 127 W 10 ST #1401 | Stealing from Buildi | False | VIC | combined_2019_2024 |
| 2019-02-26 | 190014493 | 127 W 10 ST | Trespassing | False | ARR | combined_2019_2024 |
| 2019-02-26 | 190014493 | 127 W 10 ST | Resisting an Officer | False | VIC | combined_2019_2024 |
| 2019-02-26 | 190014494 | 127 W 10 ST | Non Aggravated Assau | False | ARR | combined_2019_2024 |
| 2023-11-06 | KC23075963 | W 10TH ST and WYANDOTTE ST | Stealing from Auto (Theft from Auto) | False | VIC | combined_2019_2024 |
| 2023-08-16 | KC23055383 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | combined_2019_2024 |
| 2023-10-13 | KC23070178 | W 10TH ST and WYANDOTTE ST | Property Damage | False | VIC | combined_2019_2024 |
| 2023-12-02 | KC23081890 | W 10TH ST and WYANDOTTE ST | Stolen Auto | False | VIC | combined_2019_2024 |
| 2019-01-14 | 190003478 | 127 W 10 ST #1401 | NA | False | S1/V1/D0 | combined_since2015 |
| 2019-02-26 | 190014493 | 127 W 10 ST | NA | False | S0/V4/D0 | combined_since2015 |
| 2019-02-26 | 190014494 | 127 W 10 ST | NA | False | S0/V0/D0 | combined_since2015 |
| 2019-04-09 | KC19025901 | W 10TH ST and CENTRAL ST | NA | False | S1/V0/D0 | combined_since2015 |
| 2019-04-21 | KC19029022 | W 10TH ST and WYANDOTTE ST | Simple Assault | False | S1/V1/D0 | combined_since2015 |
| 2019-06-07 | KC19042527 | W 10TH ST and CENTRAL ST | Theft of Vehicle Parts and Accessories | False | S0/V1/D0 | combined_since2015 |
| 2019-09-16 | KC19070858 | W 10TH ST and CENTRAL ST | NA | False | S1/V0/D0 | combined_since2015 |
| 2019-09-22 | KC19072444 | W 10TH ST and WYANDOTTE ST | Theft From Motor Vehicle | False | S0/V1/D0 | combined_since2015 |
| 2019-10-28 | KC19082784 | W 10TH ST and WYANDOTTE ST | Theft From Motor Vehicle | False | S0/V1/D0 | combined_since2015 |
| 2019-12-30 | KC19098571 | W 10TH ST and CENTRAL ST | Aggravated Assault | False | S1/V1/D0 | combined_since2015 |
| 2020-02-17 | KC20012067 | W 10TH ST and WYANDOTTE ST | Vandalism/Destruction of Property | False | S0/V1/D0 | combined_since2015 |
| 2020-02-24 | KC20014076 | W 10TH ST and CENTRAL ST | Vandalism/Destruction of Property | False | S0/V1/D0 | combined_since2015 |
| 2020-02-24 | KC20014085 | W 10TH ST and WYANDOTTE ST | Vandalism/Destruction of Property | False | S0/V1/D0 | combined_since2015 |
| 2020-06-20 | KC20040929 | W 10TH ST and WYANDOTTE ST | Simple Assault | False | S0/V2/D0 | combined_since2015 |
| 2020-06-20 | KC20040708 | W 10TH ST and CENTRAL ST | Motor Vehicle Theft | False | S0/V1/D0 | combined_since2015 |
| 2020-08-15 | KC20054979 | W 10TH ST and WYANDOTTE ST | Simple Assault | False | S2/V1/D0 | combined_since2015 |
| 2020-08-17 | KC20055530 | W 10TH ST and CENTRAL ST | Motor Vehicle Theft | False | S0/V1/D0 | combined_since2015 |
| 2020-09-02 | KC20059900 | W 10TH ST and WYANDOTTE ST | Theft From Motor Vehicle | False | S0/V1/D0 | combined_since2015 |
| 2020-09-30 | KC20066944 | W 10TH ST and WYANDOTTE ST | Theft From Motor Vehicle | False | S0/V1/D0 | combined_since2015 |
| 2021-03-16 | KC21016945 | W 10TH ST and CENTRAL ST | Theft From Motor Vehicle | False | S0/V1/D0 | combined_since2015 |
| 2021-03-24 | KC21018740 | W 10TH ST and WYANDOTTE ST | Theft From Motor Vehicle | False | S0/V1/D0 | combined_since2015 |
| 2021-04-09 | KC21022433 | W 10TH ST and CENTRAL ST | NA | False | S0/V1/D0 | combined_since2015 |
| 2021-11-28 | KC22600974 | W 10TH ST and WYANDOTTE ST | All Other Larceny | False | S0/V1/D0 | combined_since2015 |
| 2022-05-07 | KC22030271 | W 10TH ST and CENTRAL ST | Vandalism/Destruction of Property | False | S0/V1/D0 | combined_since2015 |
| 2022-05-24 | KC22034460 | W 10TH ST and CENTRAL ST | Vandalism/Destruction of Property | False | S0/V1/D0 | combined_since2015 |
| 2022-12-17 | KC22084206 | W 10TH ST and WYANDOTTE ST | Driving Under the Influence | False | S1/V0/D0 | combined_since2015 |
| 2022-12-28 | KC22086365 | W 10TH ST and CENTRAL ST | Theft of Vehicle Parts and Accessories | False | S0/V1/D0 | combined_since2015 |
| 2023-03-28 | KC23018989 | W 10TH ST and WYANDOTTE ST | Theft of Vehicle Parts and Accessories | False | S0/V1/D0 | combined_since2015 |
| 2023-05-15 | KC23030480 | W 10TH ST and WYANDOTTE ST | Motor Vehicle Theft | False | S0/V1/D0 | combined_since2015 |
| 2023-06-04 | KC23035521 | W 10TH ST and WYANDOTTE ST | Motor Vehicle Theft | False | S0/V1/D0 | combined_since2015 |
| 2023-06-22 | KC23040286 | W 10TH ST and WYANDOTTE ST | Motor Vehicle Theft | False | S0/V1/D0 | combined_since2015 |
| 2023-07-21 | KC23604897 | W 10TH ST and WYANDOTTE ST | Theft From Motor Vehicle | False | S0/V1/D0 | combined_since2015 |
| 2023-07-22 | KC23048249 | W 10TH ST and WYANDOTTE ST | Theft From Motor Vehicle | False | S0/V1/D0 | combined_since2015 |
| 2023-07-30 | KC23050346 | W 10TH ST and CENTRAL ST | Disorderly Conduct | False | S2/V2/D0 | combined_since2015 |
| 2023-08-16 | KC23055383 | W 10TH ST and WYANDOTTE ST | Motor Vehicle Theft | False | S0/V1/D0 | combined_since2015 |
| 2023-10-02 | KC23067530 | W 10TH ST and CENTRAL ST | Theft From Motor Vehicle | False | S0/V1/D0 | combined_since2015 |
| 2023-10-13 | KC23070178 | W 10TH ST and WYANDOTTE ST | Vandalism/Destruction of Property | False | S0/V1/D0 | combined_since2015 |
| 2023-11-06 | KC23075963 | W 10TH ST and WYANDOTTE ST | Theft From Motor Vehicle | False | S0/V1/D0 | combined_since2015 |
| 2023-12-02 | KC23081890 | W 10TH ST and WYANDOTTE ST | Motor Vehicle Theft | False | S0/V1/D0 | combined_since2015 |

## Sources

[13] https://reviews.birdeye.com/old-board-of-trade-lofts-156793690344453
[14] https://www.kctv5.com/2026/10/16/video-neighbors-detail-gunfire-deadly-downtown-kansas-city-shooting
[16] https://www.kctv5.com/2026/10/16/least-one-dead-after-shooting-downtown-kansas-city-kcpd-says
